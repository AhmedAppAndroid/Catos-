# CATOS 17

**CATOS 17** is an experimental x86_64 PC operating-system project based on the **LineageOS PC 24.0 / Android 17** platform.

## Base platform

CATOS 17 uses the upstream LineageOS 24.0 for x86_64 PCs device project maintained by Mateus Seiboth:

- Source/device tree: https://github.com/mateusseiboth/android_device_pc_x86_64
- Upstream branch: `lineage-24.0`
- Android version: Android 17
- CPU architecture: x86_64
- Upstream live ISO: https://download.capivapp.com.br/ISO/lineageos-pc-latest.iso

The upstream project supplies the PC device configuration, kernel integration, graphics stack, boot environment and installer. CATOS 17 currently packages the verified upstream ISO as its base; it does **not** yet contain a separate CATOS launcher, artwork, apps, or custom kernel. The upstream image is not modified by this workflow.

## Prepare the CATOS 17 base ISO

1. Open the **Actions** tab.
2. Select **Prepare CATOS 17 ISO**.
3. Tap **Run workflow**.
4. When it succeeds, download the artifact **CATOS-17-Android-17-x86_64**.

The workflow downloads the upstream image and verifies it against the checksum published beside that image. It does not compile Android from source.

## Hardware target

The intended test device is the Dell Chromebox 11 Candy with Coreboot. x86_64 support does not guarantee that this particular Chromebox, its graphics, Wi-Fi, audio, or firmware configuration will work. Test only as a live USB system first. Do not run the installer or change internal eMMC partitions as part of this test.

## Important

This repository's earlier Debian/XFCE prototype has been superseded by the CATOS 17 Android-based direction. The downloaded ISO remains an upstream LineageOS PC 24 image until CATOS-specific system customization is implemented and tested.

See [docs/BASE-PLATFORM.md](docs/BASE-PLATFORM.md) for architecture and next steps.
