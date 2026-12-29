# CATOS 17

**CATOS 17** is an experimental x86_64 PC distribution based on **LineageOS PC 24.0 / Android 17**.

## Two ways to use CATOS

- **Live USB:** boot the ISO and run CATOS without installing it. Changes made in a normal live session may not persist.
- **Installed system:** use the included upstream **PcInstaller** to install the Android PC system into a supported folder on an existing partition. After installation, reboot and choose the installed CATOS/LineageOS PC entry. The USB is no longer needed for normal startup.

This is a real installable PC system image, not a CATOS-only live desktop mockup. The installer and installation service come from the upstream LineageOS PC image; this repository does not replace them with a custom installer.

## Desktop

The upstream PC base supplies the translucent taskbar, Terminal, desktop window management, Start menu and PC input support. These are upstream components, not separate CATOS forks.

## CATOS additions

- **CATOS boot menu:** the remaster script changes the GRUB text-menu colors and renames the live entries to CATOS 17 while preserving the upstream boot entries and boot parameters.
- **CatApps:** a small Android launcher app is built from [catapps/app](catapps/app) and bundled at `/catapps/CatApps.apk` alongside the catalog. The upstream Android system image is EROFS and is preserved unchanged; CatApps is not preinstalled.
- **Catalog:** [catapps/catalog.json](catapps/catalog.json) lists the current app catalog. CatFiles, CatBrowser and CATOS Settings are planned entries; Terminal is supplied by the upstream PC image.

CatApps is currently a catalog viewer. It does not yet download or install other APKs. There is no trusted app repository or package-update backend yet.

## Build the customized bootable and installable ISO

Open **Actions → Build CATOS 17 Bootable ISO → Run workflow**. The workflow:

1. Builds the CatApps Android app.
2. Downloads and checksum-verifies the upstream LineageOS PC 24 ISO.
3. Bundles CatApps and applies CATOS branding to the GRUB text menu.
4. Rebuilds the hybrid ISO while preserving the original BIOS/UEFI boot records and signed upstream boot binaries.
5. Creates a single Zstandard-compressed ISO for the GitHub Release, plus SHA-256 checksums.
6. Publishes the original uncompressed ISO as the `CATOS-17-Custom-Bootable-x86_64` Actions artifact (90-day retention).

The ISO is based on upstream Android; this repository does not compile a separate Android framework or kernel fork. The upstream PcInstaller remains inside the unchanged Android system image.

## Download the release ISO

The GitHub Release provides one compressed file named `catos-17-android-17-x86_64.iso.zst` (not numbered `.part-00` files). Download it together with its checksum files.

1. Verify the compressed file:
   ```bash
   sha256sum -c catos-17-android-17-x86_64.iso.zst.sha256
   ```
2. Decompress it (install the `zstd` utility first if needed):
   ```bash
   zstd -d catos-17-android-17-x86_64.iso.zst -o catos-17-android-17-x86_64.iso
   ```
3. Verify the resulting ISO:
   ```bash
   sha256sum -c catos-17-android-17-x86_64.iso.sha256
   ```

**GitHub size limit:** GitHub Releases limits each individual asset to 2 GB. The workflow compresses the ISO and checks its size before publishing. If the compressed ISO is still too large, the release step stops instead of creating numbered parts; the original single ISO remains available as the Actions artifact, or it must be hosted on a service that supports larger files.

## Install CATOS

1. Boot the ISO from a USB and test that the live desktop works.
2. Open **PcInstaller** from the live system.
3. Choose a supported existing partition and installation folder. The installer does not support LVM or RAID targets.
4. Carefully review the selected destination before confirming.
5. When installation completes, reboot and select the installed CATOS/LineageOS PC entry from the boot menu.

**Important:** The installer is folder-based, not a disk-partitioning wizard. It does not convert unsupported LVM storage. Never select the live USB as the destination. On the Dell Chromebox, do not install or change internal storage until compatibility and the exact target have been checked with a knowledgeable adult and important files are backed up.

## Base platform

- Device tree: https://github.com/mateusseiboth/android_device_pc_x86_64
- Branch: `lineage-24.0`
- Architecture: `x86_64`
- Upstream live ISO: https://download.capivapp.com.br/ISO/lineageos-pc-latest.iso
- Upstream updates/changelog: https://github.com/mateusseiboth/lineage-pc-updates
- Installer source: https://github.com/mateusseiboth/android_packages_apps_PcInstaller

## Hardware target and status

The intended test device is the Dell Chromebox 11 Candy with Coreboot. Compatibility on this exact model has not been verified. A successful ISO build proves the image was assembled, not that it has been tested on every PC. Test live boot first; permanent installation on the Chromebox is not yet verified.

The CATOS-branded GRUB menu is text-based; the separate graphics theme draft is not currently embedded.
