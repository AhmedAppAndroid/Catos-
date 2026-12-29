# CATOS 17: live boot and permanent installation

## Live USB mode

The CATOS 17 ISO is hybrid-bootable and retains the upstream LineageOS PC 24 BIOS/UEFI boot records. Booting the USB starts a live session; this is useful for testing hardware before installing. A normal live session should not be treated as a permanent installation.

## Permanent installation

The ISO includes the upstream **PcInstaller** Android app and its privileged **pc-installd** service from LineageOS PC 24. This is the real system installer used to place the Android PC system on internal or other supported storage. CATOS currently preserves this installer from the upstream system image; it does not provide a separately written installer.

Upstream source:
- Installer app and service: https://github.com/mateusseiboth/android_packages_apps_PcInstaller/tree/lineage-24.0
- PC device tree: https://github.com/mateusseiboth/android_device_pc_x86_64/tree/lineage-24.0

## Installation flow

1. Boot the CATOS ISO from USB and verify that the live desktop works.
2. Open **PcInstaller**.
3. Select a supported existing partition and an installation folder.
4. Review the target carefully and follow the installer's prompts.
5. When it reports completion, reboot and choose the installed CATOS/LineageOS PC entry. The installed system should then start without the live USB.

The upstream installer uses a folder-based installation on a supported existing partition. It is not a general partition manager and does not need to repartition a disk for its normal supported workflow. It supports BIOS and UEFI boot setups.

## Limitations and safety

- LVM and RAID volumes are not supported as install targets. Do not try to bypass this by deleting or formatting partitions.
- Never choose the live USB itself as the installation destination.
- Back up important files and have a knowledgeable adult verify the exact destination before permanent installation.
- The Dell Chromebox 11 Candy/Coreboot target has not been verified. Successful live boot does not guarantee that internal installation or installed boot will work on that model.
- Do not erase the existing operating system as a test. First establish that the installer recognizes a supported target and that a recovery path is available.

## Current status

| Feature | Status |
| --- | --- |
| Live USB boot | Preserved from upstream hybrid BIOS/UEFI ISO; build-time checks are performed by the remaster script |
| Permanent system installer | Upstream PcInstaller and pc-installd preserved in the Android system image |
| Install without USB | Supported by the upstream install flow when used on a supported target; not yet tested on the target Dell Chromebox |
| Google apps | Optional upstream add-on; availability depends on upstream setup |
| CATOS custom installer UI | Not implemented |
| CatApps store | Catalog viewer only; not a working app download/install store |
