# CATOS 17

**CATOS 17** is an experimental x86_64 PC distribution based on **LineageOS PC 24.0 / Android 17**.

## Desktop

The upstream PC base supplies the translucent taskbar, Terminal, desktop window management, Start menu and PC input support. These are upstream components, not separate CATOS forks.

## CATOS additions

- **CATOS boot menu:** the remaster script changes the GRUB text-menu colors and renames the live entries to CATOS 17 while preserving the upstream boot entries and boot parameters.
- **CatApps:** a small Android launcher app is built from [catapps/app](catapps/app) and bundled at `/catapps/CatApps.apk` alongside the catalog. The upstream Android system image is EROFS and is preserved unchanged; CatApps is not preinstalled.
- **Catalog:** [catapps/catalog.json](catapps/catalog.json) lists the current app catalog. CatFiles, CatBrowser and CATOS Settings are planned entries; Terminal is supplied by the upstream PC image.

CatApps is currently a catalog viewer. It does not yet download or install other APKs. There is no trusted app repository or package-update backend yet.

## Root support

Root is **not enabled** in the current ISO. KernelSU, KernelSU Next, Magisk, APatch and KoWSU are tracked as separate possible implementations; they cannot simply all be switched on together. The current project does not build the upstream Android kernel or patch its boot image.

See [docs/ROOT-SUPPORT.md](docs/ROOT-SUPPORT.md) for the exact prerequisites and compatibility status, including the KoWSU project link.

## Build the customized bootable ISO

Open **Actions → Build CATOS 17 Bootable ISO → Run workflow**. The workflow:

1. Builds the CatApps Android app.
2. Downloads and checksum-verifies the upstream LineageOS PC 24 ISO.
3. Bundles CatApps and applies CATOS branding to the GRUB text menu.
4. Rebuilds the hybrid ISO while preserving the original BIOS/UEFI boot records and signed upstream GRUB binaries.
5. Publishes `CATOS-17-Custom-Bootable-x86_64` with a SHA-256 checksum (90-day artifact retention).

The first customized artifact is not considered tested until the workflow succeeds and the ISO is boot-tested on a PC. The ISO is based on upstream Android; this repository does not yet compile a separate Android framework or kernel fork.

## Base platform

- Device tree: https://github.com/mateusseiboth/android_device_pc_x86_64
- Branch: `lineage-24.0`
- Architecture: `x86_64`
- Upstream live ISO: https://download.capivapp.com.br/ISO/lineageos-pc-latest.iso
- Upstream updates/changelog: https://github.com/mateusseiboth/lineage-pc-updates

## Installer and Google apps

- System installation uses the upstream PcInstaller.
- Google apps are not bundled; use the upstream Google apps add-on when offered during setup or later through System updates.

## Hardware target

The intended test device is the Dell Chromebox 11 Candy with Coreboot. Compatibility on this exact model has not been verified. Test from a USB first; do not repartition or install to internal storage until the live system has been tested successfully.

## Project status

The CatApps source app, catalog and ISO remaster workflow are committed. The actual customized ISO is produced by a successful Actions run; it is not built merely by committing source files. The CATOS-branded GRUB menu is text-based; the separate graphics theme draft is not currently embedded.
