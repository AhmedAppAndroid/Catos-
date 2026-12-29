# CATOS boot branding

`grub/catos-theme.txt` is the first CATOS 17 GRUB2 theme draft.

It is a theme resource, not a bootloader binary and not yet embedded in the downloadable ISO. The ISO packaging workflow must copy it into the ISO at:

`/boot/grub/themes/catos/catos-theme.txt`

and update the active GRUB configuration to set that theme. The upstream boot menu entries and boot parameters must be preserved so the PC image remains bootable.

Do not replace the upstream EFI/BIOS boot files with this theme. The theme only changes the menu presentation.
