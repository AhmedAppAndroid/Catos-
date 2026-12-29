# CATOS 17 desktop features

## Taskbar blur

The upstream LineageOS PC image includes a translucent glass treatment for the taskbar, top bar, app library and notification shade.

To configure it on the running PC image:

1. Open **Settings**.
2. Go to **System > Taskbar**.
3. Open **Transparency and blur**.
4. Adjust the effect or turn it off.

The upstream changelog also notes that the blur is not kept active beneath an opaque taskbar, reducing unnecessary GPU work.

## Terminal

The upstream PC image includes the **Terminal** app. Open the app launcher and search for **Terminal**.

Terminal is an upstream-provided app in the current base image; this repository does not yet contain a CATOS-customized Terminal fork.

## What CATOS changes today

The workflow in this repository downloads the upstream LineageOS PC 24 / Android 17 ISO and verifies its published SHA-256 checksum. It does not currently patch the taskbar, build a new Terminal app, or compile a custom Android system image.

## Upstream references

- PC device tree: https://github.com/mateusseiboth/android_device_pc_x86_64/tree/lineage-24.0
- Upstream updates and changelog: https://github.com/mateusseiboth/lineage-pc-updates
- Upstream PC ISO: https://download.capivapp.com.br/ISO/lineageos-pc-latest.iso

The upstream changelog for build **20261228-1403** documents the Terminal app and the taskbar's blur behavior. Earlier upstream release notes document the glass effect and its setting at **Settings > System > Taskbar > Transparency and blur**.

## Remaining CATOS work

- Build a reproducible CATOS-specific Android image instead of only renaming the upstream ISO artifact.
- Add CATOS branding and defaults while preserving upstream PC functionality and licenses.
- Test the image on the Dell Chromebox 11 Candy before claiming compatibility.
