# CATOS 17 base platform

## Version mapping

- CATOS project release name: **CATOS 17**
- Android base: **Android 17**
- Platform base: **LineageOS 24.0 for x86_64 PCs**
- Upstream branch: `lineage-24.0`
- Target architecture: `x86_64`

## Upstream source

The PC device tree and build manifest are maintained at:

https://github.com/mateusseiboth/android_device_pc_x86_64/tree/lineage-24.0

The upstream README describes syncing LineageOS 24.0 with its PC local manifest. Its build includes a PC-specific kernel, initrd/GRUB boot setup, graphics integration and PC services. CATOS should build on this maintained device tree rather than trying to turn a Debian Live image into Android.

## Current repository behavior

The GitHub Actions workflow downloads the upstream live ISO and verifies its published SHA-256 checksum. It publishes that exact upstream ISO under a CATOS 17 artifact name. It does not alter the system image, rebuild Android, or add CATOS branding inside Android.

## Dell Chromebox 11 Candy

The target is an x86_64 Coreboot device. Compatibility has not been verified on this exact model. The upstream project's hardware support varies by GPU, firmware, Wi-Fi and other components.

Use live USB testing only for initial validation. Do not install to or repartition the internal eMMC during this stage. Keep a recovery plan available.

## Planned CATOS-specific work

1. Add CATOS 17 boot artwork and product identity while preserving upstream boot requirements.
2. Add CATOS launcher/theme and system settings branding.
3. Add CATOS apps and configuration overlays.
4. Build and test a reproducible CATOS-specific image from the upstream source tree.
5. Test on the Dell Chromebox 11 Candy before claiming hardware support.

Follow the upstream project's license and preserve its attribution and notices when redistributing modified builds.
