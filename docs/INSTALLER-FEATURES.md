# CATOS 17 installer: system, Google apps and CatApps

## What the installer does today

CATOS 17 currently packages the upstream LineageOS PC 24 / Android 17 live ISO. The installer in that image is the upstream **PcInstaller** app and its privileged **pc-installd** service.

The upstream installer handles installation of the Android PC system. It also offers an **Include Google apps** option. Google apps are supplied by the upstream project's separate `google-apps` add-on; they are not bundled in this repository. The base image includes microG.

Upstream documentation and source:
- PC platform and Google services: https://github.com/mateusseiboth/android_device_pc_x86_64/tree/lineage-24.0
- Installer source: https://github.com/mateusseiboth/android_packages_apps_PcInstaller/tree/lineage-24.0

## Installation flow

1. Boot the CATOS 17 live USB.
2. Open **PcInstaller**.
3. Choose a supported existing partition and an installation folder.
4. Select **Include Google apps** only if you want the upstream Google-apps add-on and it is offered by the installer.
5. Review the destination carefully before confirming.
6. Reboot and choose the CATOS/LineageOS PC entry from the boot menu.

The installer uses a folder-based install on a supported existing partition. It is not a partitioning wizard.

## CatApps

CatApps is the planned CATOS application catalog. It is **not implemented in the current ISO yet**. This repository does not contain a CatApps APK, a signed app repository, or an Android package-manager integration. Do not treat a folder of APKs or an app list as an installed app store.

Before CatApps can be integrated into the actual Android system, it needs:
- a real Android application built for Android 17;
- a catalog format with app name, version, architecture, license and verified download source;
- signature/hash verification before installation;
- a system integration change in the upstream Android source build, followed by a new tested ISO.

## Storage safety

- Test the live USB before installing.
- Do not select the live USB as the install destination.
- Do not format, erase, or repartition the internal eMMC during initial testing.
- LVM and RAID targets are not supported by the upstream installer; do not attempt to bypass that limitation.
- Make a backup and get knowledgeable adult help before any permanent installation.

## Current status

| Feature | Status |
| --- | --- |
| Android 17 PC system | Upstream LineageOS PC 24 base ISO |
| Graphical system installer | Upstream PcInstaller included in base ISO |
| Google apps | Optional upstream add-on; availability depends on installer/setup |
| microG | Included in upstream base image |
| CatApps store | Planned; not yet built or included |
| CATOS-branded installer UI | Not yet implemented |
