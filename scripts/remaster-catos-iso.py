#!/usr/bin/env python3
"""Create a CATOS-branded, bootable remaster without altering Android's system image.

The current upstream PC ISO stores Android's read-only system as EROFS.
We preserve that image byte-for-byte and bundle the CatApps APK separately.
Original hybrid BIOS/UEFI boot records and signed upstream boot binaries are retained.
"""
import argparse
import re
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path


def run(args, capture=True):
    result = subprocess.run(
        [str(x) for x in args],
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )
    if result.returncode:
        raise SystemExit(
            f"Command failed ({result.returncode}): {' '.join(map(str, args[:5]))}\n"
            f"{result.stderr or ''}"
        )
    return result.stdout or ""


def boot_options(iso):
    output = run(["xorriso", "-indev", iso, "-report_el_torito", "as_mkisofs"])
    parsed = shlex.split(output)
    if "-e" not in parsed or not any("eltorito" in x.lower() or "boot" in x.lower() for x in parsed):
        raise SystemExit("Could not verify the upstream ISO's hybrid BIOS/UEFI boot records.")
    return parsed


def patch_grub(path):
    if not path.is_file():
        return False
    original = path.read_text(encoding="utf-8")
    if "CATOS 17 custom menu" in original:
        return True

    # GRUB configuration is text; retain every kernel/initrd argument and boot command.
    updated, count = re.subn(
        r"""(menuentry\s+)(['"])LineageOS([^'"]*)(['"])""",
        lambda m: m.group(1) + m.group(2) + "CATOS 17" + m.group(3) + m.group(4),
        original,
        flags=re.IGNORECASE,
    )
    header = (
        "# CATOS 17 custom menu; upstream boot commands and kernel arguments are unchanged.\n"
        "set menu_color_normal='light-gray/black'\n"
        "set menu_color_highlight='black/cyan'\n"
    )
    path.write_text(header + updated, encoding="utf-8")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("upstream_iso", type=Path)
    parser.add_argument("catapps_apk", type=Path)
    parser.add_argument("output_iso", type=Path)
    args = parser.parse_args()

    if not shutil.which("xorriso"):
        raise SystemExit("Missing required tool: xorriso")
    if not args.upstream_iso.is_file() or not args.catapps_apk.is_file():
        raise SystemExit("Input ISO or CatApps APK does not exist.")
    if args.catapps_apk.stat().st_size < 1024:
        raise SystemExit("CatApps APK is unexpectedly small; refusing to publish.")

    original_options = boot_options(args.upstream_iso)
    args.output_iso.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="catos-remaster-", dir=args.output_iso.parent) as temp:
        work = Path(temp)
        tree = work / "iso"
        run([
            "xorriso", "-osirrox", "on", "-indev", args.upstream_iso,
            "-extract", "/", tree
        ], capture=False)

        for path in [tree, *tree.rglob("*")]:
            path.chmod(path.stat().st_mode | 0o200)
        (tree / "boot.catalog").unlink(missing_ok=True)

        system = tree / "lineage" / "system.img"
        if not system.is_file() or system.stat().st_size == 0:
            raise SystemExit("Expected non-empty /lineage/system.img is missing.")
        # Do not try to edit EROFS: it is read-only. Keep the upstream Android image intact.
        with system.open("rb") as stream:
            stream.seek(1024)
            magic = stream.read(4)
        if magic != bytes.fromhex("e2e1f5e0"):
            raise SystemExit(
                "Unexpected system.img format (expected EROFS). "
                "Leaving the upstream image untouched; inspect this new upstream release."
            )

        catapps = tree / "catapps"
        catapps.mkdir(exist_ok=True)
        shutil.copy2(args.catapps_apk, catapps / "CatApps.apk")
        repo_catalog = Path(__file__).resolve().parents[1] / "catapps" / "catalog.json"
        shutil.copy2(repo_catalog, catapps / "catalog.json")

        (tree / "CATOS-INFO.txt").write_text(
            "CATOS 17\n"
            "Android 17 / LineageOS PC 24 base\n"
            "x86_64 PC live ISO\n"
            "CATOS-branded GRUB text menu.\n"
            "CatApps.apk and catalog.json are bundled in /catapps; "
            "CatApps is not preinstalled into the read-only Android system image.\n"
            "The upstream Android system image and signed boot binaries are preserved.\n",
            encoding="utf-8",
        )

        grub_files = [
            tree / "boot" / "grub" / "grub.cfg",
            tree / "boot" / "grub" / "loopback.cfg",
        ]
        patched = sum(1 for path in grub_files if patch_grub(path))
        if patched == 0:
            raise SystemExit("No GRUB configuration found; refusing to publish an unverified ISO.")

        run([
            "xorriso", "-as", "mkisofs", *original_options,
            "-r", "-iso-level", "3", "-o", args.output_iso.resolve(), tree
        ], capture=False)

    if not args.output_iso.is_file() or args.output_iso.stat().st_size < (1 << 30):
        raise SystemExit("Rebuilt ISO is missing or unexpectedly small.")
    print(f"Created {args.output_iso} ({args.output_iso.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
