#!/usr/bin/env bash
set -Eeuo pipefail

# CATOS 17 source build for a prepared Fedora x86_64 build machine.
# Requires repo, Git, Python 3, Java, Fedora host tools, Rust, Meson,
# at least 32 GiB RAM (64 GiB recommended), and 400 GiB free disk.
ROOT="${CATOS_WORKSPACE:-$PWD/catos17-src}"
mkdir -p "$ROOT"
cd "$ROOT"

if ! command -v repo >/dev/null 2>&1; then
  echo "ERROR: install Google's repo launcher before running this script." >&2
  exit 2
fi

repo init -u https://github.com/LineageOS/android.git -b lineage-24.0 --git-lfs
mkdir -p .repo/local_manifests
curl --fail --location --retry 3 \
  https://raw.githubusercontent.com/mateusseiboth/android_device_pc_x86_64/lineage-24.0/local_manifest.xml \
  -o .repo/local_manifests/pc.xml

repo sync -c --no-tags
device/pc/pc_x86_64/patches/apply.sh

# Prepare Secure Boot material and PC-specific kernel inputs.
device/pc/pc_x86_64/secureboot/make_keys.sh
device/pc/pc_x86_64/secureboot/fetch_shim.sh
device/pc/pc_x86_64/kernel/stage_firmware.sh
device/pc/pc_x86_64/kernel/build_kernel.sh
device/pc/pc_x86_64/kernel/fetch_microcode.sh

# Build Android 17 PC system image and a bootable live ISO.
source build/envsetup.sh
lunch lineage_pc_x86_64-cp2a-userdebug
m systemimage
python3 device/pc/pc_x86_64/iso/build_iso.py out/catos-17-pc.iso

mkdir -p "$OLDPWD/out-catos"
cp -f out/catos-17-pc.iso "$OLDPWD/out-catos/"
sha256sum "$OLDPWD/out-catos/catos-17-pc.iso" > "$OLDPWD/out-catos/catos-17-pc.iso.sha256"
echo "CATOS build finished: $OLDPWD/out-catos/catos-17-pc.iso"
