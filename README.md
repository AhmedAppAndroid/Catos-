# CATOS 17

**CATOS 17** is an experimental x86_64 PC operating-system project based on **LineageOS PC 24.0 / Android 17**.

## Desktop features

The upstream PC image already supplies the desktop shell features CATOS uses:

- **Translucent blurred taskbar**: open **Settings > System > Taskbar > Transparency and blur** to adjust or turn off the glass effect.
- **Terminal app**: included in the upstream PC image; open it from the app launcher/search.
- Desktop window management, Start menu, and PC input support are provided by the upstream platform.

These are inherited upstream features, not a CATOS-written taskbar or terminal fork. The upstream changelog documents the glass taskbar and Terminal app.

## Base platform

- Device tree: https://github.com/mateusseiboth/android_device_pc_x86_64
- Branch: `lineage-24.0`
- Architecture: `x86_64`
- Upstream live ISO: https://download.capivapp.com.br/ISO/lineageos-pc-latest.iso
- Upstream updates/changelog: https://github.com/mateusseiboth/lineage-pc-updates

This repository currently downloads and checksum-verifies the upstream ISO; it does not yet build a separately customized CATOS Android image.

## Build/download the ISO

1. Open **Actions**.
2. Select **Prepare CATOS 17 ISO**.
3. Select **Run workflow**.
4. Download artifact **CATOS-17-Android-17-x86_64** after the workflow succeeds.

## Installer, Google apps and CatApps

- **System installation:** provided by upstream PcInstaller in the live ISO.
- **Google apps:** use the upstream Google apps add-on when offered during setup or later through System updates. Google apps are not bundled in this repository.
- **CatApps:** planned CATOS app catalog; no working CatApps APK/store is included yet.

See [docs/INSTALLER-FEATURES.md](docs/INSTALLER-FEATURES.md) for installer status.

## Hardware target

The intended test device is the Dell Chromebox 11 Candy with Coreboot. Compatibility on this exact model has not been verified. Boot the live USB first and do not install to or repartition internal storage during initial testing.

## Project status

CATOS 17 currently packages the upstream LineageOS PC 24 base image and documents CATOS-specific plans. The taskbar blur and Terminal are inherited from upstream. A CATOS-specific system build, custom installer UI, and CatApps remain future work.
