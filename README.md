# CATOS 17

**CATOS 17** is an experimental x86_64 PC operating-system project based on **LineageOS PC 24.0 / Android 17**.

## Base platform

- Device tree: https://github.com/mateusseiboth/android_device_pc_x86_64
- Branch: `lineage-24.0`
- Architecture: `x86_64`
- Upstream live ISO: https://download.capivapp.com.br/ISO/lineageos-pc-latest.iso

The upstream image provides the PC kernel, boot environment, desktop and PcInstaller. This repository currently downloads and checksum-verifies that upstream ISO; it does not yet build a separately customized CATOS Android image.

## Build/download the ISO

1. Open **Actions**.
2. Select **Prepare CATOS 17 ISO**.
3. Select **Run workflow**.
4. Download artifact **CATOS-17-Android-17-x86_64** after the workflow succeeds.

## Installer, Google apps and CatApps

- **System installation:** provided by upstream PcInstaller in the live ISO.
- **Google apps:** the upstream installer offers an optional **Include Google apps** add-on. microG is already included in the base image. Google apps are not bundled in this repository.
- **CatApps:** planned CATOS app catalog; no working CatApps APK/store is included yet.

See [docs/INSTALLER-FEATURES.md](docs/INSTALLER-FEATURES.md) for the actual install flow and current feature status.

## Hardware target

The intended test device is the Dell Chromebox 11 Candy with Coreboot. Compatibility on this exact model has not been verified. Boot the live USB first and do not install to or repartition internal storage during initial testing.

## Project status

CATOS 17 is currently an upstream LineageOS PC 24 base image with CATOS project documentation. CATOS branding, a custom installer UI, CatApps, and a separately built CATOS system image remain future work.
