# CATOS 17 installer

## Included installer

The CATOS 17 ISO is based on LineageOS PC 24. Its upstream PC build includes:

- **PcInstaller** — the graphical installer app.
- **pc-installd** — its privileged system service.

These are built into the upstream PC image; this repository does not currently maintain a separate CATOS-written installer application.

Upstream source:
- Installer app and service: https://github.com/mateusseiboth/android_packages_apps_PcInstaller
- PC device tree: https://github.com/mateusseiboth/android_device_pc_x86_64/tree/lineage-24.0

## What it supports

The upstream installer can install the PC system into a folder on an existing supported partition, update an existing installation, or remove an installation. It supports BIOS and UEFI boot setups. Its folder-based installation model does not require repartitioning the disk.

## Important storage limitations

The upstream installer does not assemble LVM or RAID volumes. Those volumes are reported as unsupported rather than offered as install targets. Do not try to work around this by formatting, deleting, or repartitioning them.

## Safe CATOS 17 testing

1. First boot the CATOS 17 ISO as a live USB and test the desktop.
2. Do not start installation on the Dell Chromebox internal storage during initial testing.
3. If permanent installation is later considered, have a knowledgeable adult help verify the exact target partition, make a backup, and confirm hardware compatibility first.
4. Never select the live USB itself as the installation destination.

## Current project status

The ISO workflow downloads the upstream LineageOS PC 24 image and verifies its published checksum. The installer inside that ISO is the upstream PcInstaller. CATOS-specific installer branding and changes have not been developed or tested yet.
