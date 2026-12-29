# CatApps

CatApps is the planned app catalog for CATOS 17.

The initial `catalog.json` defines the first app entries and their status. It is deliberately not presented as an installer or app store yet.

## Current status

- Catalog metadata: available.
- CATOS Settings, CatFiles and CatBrowser: planned; no APKs are supplied.
- Terminal: listed as an upstream app, when present in the base PC image.
- Package installation, APK signature verification and update delivery: not implemented.

## Safety and integrity

Before CatApps can install anything, CATOS needs a trusted signing key, signed release metadata, APK hash verification, and an installer flow that uses Android's supported package installation APIs. Never install APKs from an untrusted catalog source.

## ISO packaging

The CATOS ISO builder bundles `CatApps.apk` and `catalog.json` in the ISO's `/catapps` directory. The upstream PC system image is EROFS (read-only), so the remaster does not inject the APK into Android's system partition. Installing CatApps from the live environment is a separate feature and is not claimed to be implemented.
