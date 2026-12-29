# CATOS 17

**CATOS 17** is an experimental x86_64 PC operating-system project based on **LineageOS PC 24.0 / Android 17**.

## Desktop features

The upstream PC image supplies the desktop shell features CATOS currently uses:

- **Translucent blurred taskbar**: provided by the upstream PC image.
- **Terminal app**: provided by the upstream PC image.
- Desktop window management, Start menu, and PC input support are provided by the upstream platform.

These are inherited upstream features, not CATOS-written forks.

## CATOS customization work

- **Boot menu theme draft:** [boot/grub/catos-theme.txt](boot/grub/catos-theme.txt). This is a GRUB2 theme resource; it is not embedded in the current ISO yet.
- **CatApps catalog:** [catapps/catalog.json](catapps/catalog.json). This is initial app metadata, not an installer. CatFiles, CatBrowser and CATOS Settings are planned; Terminal is listed as an upstream app.
- **CatApps installation:** not implemented. Signed APKs, a trusted catalog and Android's package-installation flow are still required.

## Base platform

- Device tree: https://github.com/mateusseiboth/android_device_pc_x86_64
- Branch: `lineage-24.0`
- Architecture: `x86_64`
- Upstream live ISO: https://download.capivapp.com.br/ISO/lineageos-pc-latest.iso
- Upstream updates/changelog: https://github.com/mateusseiboth/lineage-pc-updates

The current ISO workflow downloads and checksum-verifies the upstream ISO. It does **not** yet inject the CATOS boot theme or build a customized Android system image.

## Build/download the current ISO

1. Open **Actions**.
2. Select **Prepare CATOS 17 ISO**.
3. Select **Run workflow**.
4. Download artifact **CATOS-17-Android-17-x86_64** after the workflow succeeds.

This artifact is a bootable upstream LineageOS PC ISO, not yet a CATOS-customized ISO.

## Installer and Google apps

- **System installation:** provided by upstream PcInstaller in the live ISO.
- **Google apps:** use the upstream Google apps add-on when offered during setup or later through System updates. Google apps are not bundled in this repository.

## Hardware target

The intended test device is the Dell Chromebox 11 Candy with Coreboot. Compatibility on this exact model has not been verified. Boot the live USB first. Do not install to or repartition internal storage during initial testing.

## Project status

The upstream PC ISO is bootable. The CATOS GRUB theme and CatApps catalog drafts are now in the repository, but neither is integrated into the ISO yet. A customized Android system build, ISO theme integration, and working CatApps installer remain unfinished.
