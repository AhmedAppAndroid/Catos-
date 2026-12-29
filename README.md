# CATOS

**CATOS** is an experimental x86-64 Linux-based operating system project for PCs, with the Dell Chromebox 11 Candy running Coreboot as an intended test target.

## Current prototype

- Debian Bookworm Live system built with live-build
- Linux amd64 kernel from Debian
- XFCE desktop and LightDM login
- NetworkManager and basic system utilities
- CATOS service interface: catosctl
- GitHub Actions workflow to build a BIOS + UEFI bootable hybrid ISO and verify its boot entries

## Build the ISO

1. Open the **Actions** tab.
2. Select **Build CATOS ISO**.
3. Choose **Run workflow** (or push a change to main).
4. When the workflow succeeds, open its run and download the **catos-amd64-iso** artifact.

The workflow produces a prototype ISO artifact after checking for BIOS and UEFI boot entries; it does not publish a prebuilt ISO in the repository.

## Service interface

Open a terminal and run:

    catosctl status
    catosctl list
    catosctl start NetworkManager
    catosctl stop NetworkManager
    catosctl restart NetworkManager

Starting, stopping, and restarting services may require administrator permissions.

## Dell Chromebox 11 Candy / Coreboot

The target is x86-64, but boot compatibility has **not yet been tested** on the Dell Chromebox 11 Candy. Test from USB first. Keep recovery media ready and do not install or repartition the internal drive until the ISO has been successfully tested.

## Project status

This is an early prototype, not a finished operating system or custom kernel. See docs/BOOT-AND-HARDWARE.md for limitations.
