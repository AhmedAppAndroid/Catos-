# CATOS 17 root support status

CATOS 17 currently uses the upstream LineageOS PC 24 / Android 17 x86_64 kernel and system image. This repository does **not** currently build that kernel. Therefore no root method is enabled in the ISO yet.

## Root methods tracked

| Method | CATOS status | What is required |
|---|---|---|
| KernelSU | Not integrated | Matching kernel source, config, toolchain and a tested kernel build |
| KernelSU Next | Not integrated | Matching kernel source/config and supported integration for that exact kernel |
| Magisk | Not integrated | A compatible boot image and a verified x86_64 boot-image patching path |
| APatch | Not selected | Verify official architecture and kernel requirements before considering it; do not assume x86_64 support |
| KoWSU | Not integrated | Matching kernel and a KoWSU LKM build that matches its exact release, kernel version and configuration |

KoWSU project: https://github.com/deepongi-labs/KernelSU-KoWSU

## Why the ISO is not marked rooted

A manager APK or a downloaded module is not root by itself. Kernel-based methods need a compatible kernel integration or module, while Magisk needs a compatible boot-image path. Mixing multiple root implementations into one kernel/boot image is not a valid "all enabled" setup and can make the system unbootable.

The current upstream ISO is remastered while preserving its EROFS system image and upstream boot files. The remaster step does not replace the kernel or patch the boot image.

## Required inputs before implementation

1. Exact upstream ISO URL and checksum for the build being tested.
2. Kernel version and architecture extracted from that ISO.
3. Matching kernel source repository, exact branch/commit, and defconfig.
4. Boot image layout and a reproducible way to rebuild and verify it.
5. A separate test target and a recovery route before any device installation.

Until these are available and the resulting image passes automated checks and a USB boot test, CATOS must display **Root: Not enabled / experimental**, not "rooted".

## Safety and compatibility

Do not flash an unverified kernel or boot image to the Dell Chromebox's internal storage. Test only from removable media first, with an adult helping with recovery planning. Keep the original boot media available.
