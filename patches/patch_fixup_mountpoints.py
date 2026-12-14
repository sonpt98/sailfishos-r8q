#!/usr/bin/env python3
"""Patch mer-hybris/hybris-boot/fixup-mountpoints to add Samsung Galaxy S20 FE (r8q) UFS partition map."""
import pathlib, sys

target = pathlib.Path(sys.argv[1])
text = target.read_text()

if "r8q)" in text:
    print("r8q already present in fixup-mountpoints")
    sys.exit(0)

r8q_case = """    r8q)
        sed -i \\
            -e 's block/bootdevice/by-name/modemst1 sda1 ' \\
            -e 's block/bootdevice/by-name/modemst2 sda2 ' \\
            -e 's block/bootdevice/by-name/persist sda8 ' \\
            -e 's block/bootdevice/by-name/efs sda9 ' \\
            -e 's block/bootdevice/by-name/param sda10 ' \\
            -e 's block/bootdevice/by-name/sec_efs sda12 ' \\
            -e 's block/bootdevice/by-name/misc sda13 ' \\
            -e 's block/bootdevice/by-name/dqmdbg sda18 ' \\
            -e 's block/bootdevice/by-name/apnhlos sda19 ' \\
            -e 's block/bootdevice/by-name/modem sda20 ' \\
            -e 's block/bootdevice/by-name/dsp sda21 ' \\
            -e 's block/bootdevice/by-name/dtbo sda22 ' \\
            -e 's block/bootdevice/by-name/boot sda23 ' \\
            -e 's block/bootdevice/by-name/recovery sda24 ' \\
            -e 's block/bootdevice/by-name/metadata sda28 ' \\
            -e 's block/bootdevice/by-name/super sda29 ' \\
            -e 's block/bootdevice/by-name/prism sda30 ' \\
            -e 's block/bootdevice/by-name/optics sda31 ' \\
            -e 's block/bootdevice/by-name/cache sda32 ' \\
            -e 's block/bootdevice/by-name/omr sda33 ' \\
            -e 's block/bootdevice/by-name/spu sda34 ' \\
            -e 's block/bootdevice/by-name/userdata sda36 ' \\
            -e 's block/platform/soc/1d84000.ufshc/by-name/metadata sda28 ' \\
            -e 's block/platform/soc/1d84000.ufshc/by-name/userdata sda36 ' \\
            -e 's block/platform/soc/1d84000.ufshc/by-name/boot sda23 ' \\
            "$@"
        ;;
    *)"""

assert "    *)" in text, "Could not find fallback case in fixup-mountpoints"
target.write_text(text.replace("    *)", r8q_case, 1))
print("Successfully patched r8q into", target)
