#!/usr/bin/env python3
"""Add CATOS branding and the CatApps system app to an upstream LineageOS PC ISO.

The original hybrid BIOS/UEFI boot records and signed upstream GRUB binaries are preserved.
This remaster changes the GRUB text menu labels/colors and adds CatApps to system.img.
"""
import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


def run(args, capture=True):
    result = subprocess.run(args, text=True, stdout=subprocess.PIPE if capture else None,
                            stderr=subprocess.PIPE if capture else None)
    if result.returncode:
        raise SystemExit(f"Command failed ({result.returncode}): {' '.join(map(str, args[:4]))}\n"
                         f"{result.stderr or ''}")
    return result.stdout or ""


def boot_options(iso):
    options = run(["xorriso", "-indev", str(iso), "-report_el_torito", "as_mkisofs"])
    import shlex
    parsed = shlex.split(options)
    joined = " ".join(parsed)
    if "--modification-date" not in joined or "-e" not in parsed:
        raise SystemExit("Input does not look like the expected hybrid BIOS/UEFI LineageOS PC ISO.")
    return parsed


def patch_grub(path):
    if not path.exists():
        return False
    original = path.read_text(errors="strict")
    if "CATOS 17 custom menu" in original:
        return True
    if 'menuentry "LineageOS' not in original:
        raise SystemExit(f"No expected LineageOS menu entries found in {path}; refusing to guess.")
    header = (
        "# CATOS 17 custom menu - original kernel arguments and boot entries are preserved.\n"
        "set menu_color_normal='light-gray/black'\n"
        "set menu_color_highlight='black/cyan'\n"
    )
    updated = re.sub(r'menuentry "LineageOS', 'menuentry "CATOS 17', original)
    path.write_text(header + updated)
    return True


def debugfs_script(image, apk, work):
    # Verify the expected Android system image layout before modifying it.
    header = run(["dumpe2fs", "-h", str(image)])
    if "Filesystem volume name" not in header or "Block size:" not in header:
        raise SystemExit("system.img is not a readable ext filesystem; refusing to modify it.")
    if "Free blocks:" not in header or "Block size:" not in header:
        raise SystemExit("Could not determine free space in system.img.")
    values = {}
    for line in header.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip()
    free = int(values["Free blocks"]) * int(values["Block size"])
    if free < apk.stat().st_size + (8 << 20):
        raise SystemExit("Not enough free space in system.img for CatApps; no image changes were made.")

    listing = run(["debugfs", "-R", "ls -p /system/app", str(image)])
    if "CatApps" in listing:
        raise SystemExit("CatApps already exists in system.img; refusing to overwrite an existing app.")
    label = work / "selinux-label"
    label.write_bytes(b"u:object_r:system_file:s0\0")
    commands = work / "debugfs.commands"
    commands.write_text("\n".join([
        "mkdir /system/app/CatApps",
        f"write {apk} /system/app/CatApps/CatApps.apk",
        "sif /system/app/CatApps uid 0",
        "sif /system/app/CatApps gid 0",
        "sif /system/app/CatApps mode 040755",
        f"ea_set -f {label} /system/app/CatApps security.selinux",
        "sif /system/app/CatApps/CatApps.apk uid 0",
        "sif /system/app/CatApps/CatApps.apk gid 0",
        "sif /system/app/CatApps/CatApps.apk mode 0100644",
        f"ea_set -f {label} /system/app/CatApps/CatApps.apk security.selinux",
        ""
    ]))
    result = subprocess.run(["debugfs", "-w", "-f", str(commands), str(image)],
                            text=True, capture_output=True)
    errors = [line for line in result.stderr.splitlines()
              if line.strip() and not line.startswith("debugfs ")]
    if result.returncode or errors:
        raise SystemExit("Could not add CatApps to system.img:\n" + "\n".join(errors[:20]))
    run(["e2fsck", "-fn", str(image)])
    stat = run(["debugfs", "-R", "stat /system/app/CatApps/CatApps.apk", str(image)])
    if "CatApps.apk" not in stat:
        raise SystemExit("CatApps APK verification failed after writing system.img.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("upstream_iso", type=Path)
    parser.add_argument("catapps_apk", type=Path)
    parser.add_argument("output_iso", type=Path)
    args = parser.parse_args()
    for tool in ("xorriso", "debugfs", "dumpe2fs", "e2fsck"):
        if not shutil.which(tool):
            raise SystemExit(f"Missing required tool: {tool}")
    if not args.upstream_iso.is_file() or not args.catapps_apk.is_file():
        raise SystemExit("Input ISO or CatApps APK does not exist.")

    original_options = boot_options(args.upstream_iso)
    with tempfile.TemporaryDirectory(prefix="catos-remaster-", dir=args.output_iso.parent) as temp:
        work = Path(temp)
        tree = work / "iso"
        run(["xorriso", "-osirrox", "on", "-indev", str(args.upstream_iso),
             "-extract", "/", str(tree)], capture=False)
        for path in [tree, *tree.rglob("*")]:
            path.chmod(path.stat().st_mode | 0o200)
        (tree / "boot.catalog").unlink(missing_ok=True)

        system = tree / "lineage" / "system.img"
        if not system.is_file():
            raise SystemExit("Expected /lineage/system.img was not found in upstream ISO.")
        debugfs_script(system, args.catapps_apk, work)

        (tree / "catapps").mkdir(exist_ok=True)
        shutil.copy2(Path(__file__).resolve().parents[1] / "catapps" / "catalog.json",
                     tree / "catapps" / "catalog.json")
        (tree / "CATOS-INFO.txt").write_text(
            "CATOS 17\nAndroid 17 / LineageOS PC 24 base\nx86_64 PC live ISO\n"
            "CATOS boot menu and preloaded CatApps catalog app.\n"
            "CatFiles, CatBrowser and CATOS Settings are catalog entries planned for future releases.\n"
        )

        patched = 0
        for relative in ("boot/grub/grub.cfg", "boot/grub/loopback.cfg"):
            if patch_grub(tree / relative):
                patched += 1
        if patched == 0:
            raise SystemExit("No GRUB menu configuration was found; refusing to publish an unbranded ISO.")

        run(["xorriso", "-as", "mkisofs", *original_options, "-r", "-iso-level", "3",
             "-o", str(args.output_iso.resolve()), str(tree)], capture=False)

    print(f"Created {args.output_iso} ({args.output_iso.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
