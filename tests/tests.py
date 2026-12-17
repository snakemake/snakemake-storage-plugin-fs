import os
from typing import Optional, Type
import uuid

import pytest
from snakemake_interface_common.exceptions import WorkflowError
from snakemake_interface_storage_plugins.tests import TestStorageBase
from snakemake_interface_storage_plugins.storage_provider import StorageProviderBase
from snakemake_interface_storage_plugins.settings import StorageProviderSettingsBase
from snakemake_storage_plugin_fs import StorageProvider


class TestStorageNoSettings(TestStorageBase):
    __test__ = True
    retrieve_only = False
    touch = True

    def get_query(self, tmp_path) -> str:
        parent = f"{tmp_path}/storage/test/"
        os.makedirs(parent, exist_ok=True)
        return f"{parent}/test.txt"

    def get_query_not_existing(self, tmp_path) -> str:
        return f"{tmp_path}/storage/test/{uuid.uuid4().hex}"

    def get_storage_provider_cls(self) -> Type[StorageProviderBase]:
        return StorageProvider

    def get_storage_provider_settings(self) -> Optional[StorageProviderSettingsBase]:
        return None

    @pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="FIFOs are not supported")
    @pytest.mark.parametrize("symlink", [False, True])
    def test_store_rejects_fifo_before_removing_destination(self, tmp_path, symlink):
        query = self.get_query(tmp_path)
        obj = self._get_obj(tmp_path, query)
        obj.query_path.write_text("existing output")
        local_path = obj.local_path()
        local_path.parent.mkdir(parents=True)
        fifo = local_path.with_name("fifo") if symlink else local_path
        os.mkfifo(fifo)
        if symlink:
            local_path.symlink_to(fifo)

        with pytest.raises(WorkflowError, match="named pipe"):
            obj.store_object()

        assert obj.query_path.read_text() == "existing output"
