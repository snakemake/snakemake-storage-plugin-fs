# Changelog

## [1.1.7](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.1.6...v1.1.7) (2026-12-30)


### Bug Fixes

* fix environment ([0767375](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/076737565932b4af50c2a8dbb12c827b05f534c4))

## [1.1.6](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.1.5...v1.1.6) (2026-12-30)


### Bug Fixes

* modernize publishing via twine ([1f0d926](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/1f0d92652c56f1d38998fee453e0f85cfa9a35d9))

## [1.1.5](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.1.4...v1.1.5) (2026-12-27)


### Bug Fixes

* use pixi for release publishing ([f3819f7](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/f3819f7f29be218c98fe2cc42efbced22b886699))

## [1.1.4](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.1.3...v1.1.4) (2026-12-27)


### Bug Fixes

* provide proper error message in case of fifos passed to store_object; raise error if query path does not exist upon symlinking ([#42](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/42)) ([6ee17e0](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/6ee17e02a419763d4f3f442a454f241a5ad1a029))

## [1.1.3](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.1.2...v1.1.3) (2025-10-31)


### Bug Fixes

* be more explicit about rsync args and ensure that symlinks are copied (avoiding that they point to non-existing files); to not copy permissions and ownership (thanks [@landerini](https://github.com/landerini)) ([#38](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/38)) ([505d868](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/505d868ce10ada945167bad03db66e33d7becbfa))

## [1.1.2](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.1.1...v1.1.2) (2025-03-27)


### Documentation

* update prefix setting description ([6971446](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/6971446cc0336ed9779a408afeb6969fb0c505c1))

## [1.1.1](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.1.0...v1.1.1) (2025-03-21)


### Bug Fixes

* trying to clarify usage of remotly used env vars ([#30](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/30)) ([ef89d0e](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/ef89d0e1bf8eab95cc07b2cfb0c7959a8b96cbc6))

## [1.1.0](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.0.6...v1.1.0) (2025-03-20)


### Features

* on demand retrieval (via symlinking) in case input is annotated as on-demand eligible by Snakemake (e.g. because of sequential access being annotated by the developer ([#32](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/32)) ([e69267c](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/e69267c52dcac00f801881c5c9578b04ca93180e))


### Bug Fixes

* adapt to interface	version	4.0 ([fc6f499](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/fc6f499658bd8e459acf7f21a01acd9f0bbfebf6))
* proper use of relpath to define symlink ([2295f7f](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/2295f7fdcbebaef9ae523fcca3a0bf6dcd356eb7))

## [1.0.6](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.0.5...v1.0.6) (2024-08-16)


### Bug Fixes

* clean up target path upon storage in order to avoid merges of directories ([#25](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/25)) ([5a9bd27](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/5a9bd27a40377b0cadfc51fd576ae98c9ee06668))

## [1.0.5](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.0.4...v1.0.5) (2024-07-04)


### Bug Fixes

* fix touch and retrieval of mtime for directories ([#20](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/20)) ([898d367](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/898d367ddff01282ab0808a66e7d5fe086272b2e))

## [1.0.4](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.0.3...v1.0.4) (2024-04-25)


### Bug Fixes

* inherit ownership and permissions from "remote"/destination dir ([289a739](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/289a73974b60cf5b6d02c1bc50894e7bc8521478))

## [1.0.3](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.0.2...v1.0.3) (2024-04-17)


### Bug Fixes

* fix query validation (used deprecated API) ([9bbeaaa](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/9bbeaaa302683fc08b15c27f1de5b4ab4492f2aa))

## [1.0.2](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.0.1...v1.0.2) (2024-04-16)


### Miscellaneous Chores

* release 1.0.2 ([173ce62](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/173ce62626d49f17fb99fc94519ec981339ffc1e))

## [1.0.1](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v1.0.0...v1.0.1) (2024-04-16)


### Bug Fixes

* do not consider URL-like queries as valid ([bb0cd39](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/bb0cd390ac288600f61ed4fb7236b8dc2bfdbc03))

## [1.0.0](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v0.2.0...v1.0.0) (2024-02-24)


### ⚠ BREAKING CHANGES

* remove latency wait support as this should rather be handled in main Snakemake (as it is already done). The reason is that the plugin cannot distinguish between cases where latency has to be taken into accound and where not, leading to overall much slower processing when latency wait is applied regardless of the context. This introduces a breaking change because this plugin now does not offer any settings anymore. ([#13](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/13))

### Bug Fixes

* remove latency wait support as this should rather be handled in main Snakemake (as it is already done). The reason is that the plugin cannot distinguish between cases where latency has to be taken into accound and where not, leading to overall much slower processing when latency wait is applied regardless of the context. This introduces a breaking change because this plugin now does not offer any settings anymore. ([#13](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/13)) ([1c78d88](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/1c78d880925ad1af08195d4035028a9117755551))
* respect permissions of the target dir, especially setgid ([#11](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/11)) ([2132a5a](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/2132a5a845f865fd076235620f8e2a91a2300206))

## [0.2.0](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v0.1.5...v0.2.0) (2024-02-19)


### Features

* add touch support ([#9](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/9)) ([7ed5a6a](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/7ed5a6a5a6d4208124f946ae9269e72ab0d9e509))
* provide setting for latency wait ([#8](https://github.com/snakemake/snakemake-storage-plugin-fs/issues/8)) ([9ac5c8d](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/9ac5c8ddc89d6a35c36dc991bdc24f1965f42a16))

## [0.1.5](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v0.1.4...v0.1.5) (2023-12-20)


### Documentation

* add license to metadata ([ac8cc98](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/ac8cc9893590f59d45d2f9b3bbd1660dd5f9fd55))
* update metadata ([9a66b33](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/9a66b3341fdbd58aa1211da2f8f0de0cd0057b4c))

## [0.1.4](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v0.1.3...v0.1.4) (2023-12-08)


### Documentation

* refactor docs ([aeeee93](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/aeeee9331ae1910e8c4d0a1d76d835043fbfb9f5))

## [0.1.3](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v0.1.2...v0.1.3) (2023-12-05)


### Bug Fixes

* adapt to interface change ([6b1bee0](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/6b1bee0174f8157a85751fe4ce405890168f474e))

## [0.1.2](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v0.1.1...v0.1.2) (2023-11-20)


### Bug Fixes

* create directory if not yet existing ([e8d959f](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/e8d959faeea27face12dcb785679cfc7fa45595d))
* fix inventory ([25e56ba](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/25e56ba4b4b5edf44c7838915b3b6ea6f2c95bb8))

## [0.1.1](https://github.com/snakemake/snakemake-storage-plugin-fs/compare/v0.1.0...v0.1.1) (2023-11-17)


### Bug Fixes

* fixed query validation ([04aba41](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/04aba41f4ec858cae4692de3eb8f36077a7ee4f7))

## 0.1.0 (2023-11-15)


### Bug Fixes

* adapt to interface changes, fix implementation ([7883f07](https://github.com/snakemake/snakemake-storage-plugin-fs/commit/7883f078edc4a441c317a14cf0cc63499e2af9b3))
