# Boot and hardware notes

CATOS currently targets x86-64 PCs as a Debian Live-based prototype.

## Dell Chromebox 11 Candy / Coreboot

The ISO is intended for testing on compatible x86-64 firmware, including Coreboot systems. Compatibility is **not yet verified** on the Dell Chromebox 11 Candy.

Before testing:
- Confirm the exact board and firmware configuration.
- Keep recovery media available.
- Test the ISO from USB first; do not install to the internal drive.
- Do not repartition or format the internal eMMC during prototype testing.

Coreboot configurations differ. A machine may boot in legacy/SeaBIOS mode or UEFI mode depending on its firmware setup. This first workflow uses Debian live-build defaults, so boot support must be checked on the target device.

## Kernel and services

The prototype uses Debian's linux-image-amd64 kernel and systemd services. catosctl is a small command-line interface for listing services and checking, starting, stopping, or restarting a named service.

This is not a custom kernel yet. Kernel customization and a graphical CATOS control center are future development tasks.
