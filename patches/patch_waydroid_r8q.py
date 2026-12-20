#!/usr/bin/env python3
"""Apply r8q Sailfish OS 5.1 Waydroid compatibility patches (MAINLINE + isolated binderfs)."""
import os
import shutil

# 1. drivers.py: stop at first matched binder node so puddlejumper wins over host /dev/binder
drivers_path = "/usr/lib/waydroid/tools/helpers/drivers.py"
if os.path.isfile(drivers_path):
    if not os.path.exists(drivers_path + ".orig"):
        shutil.copy2(drivers_path, drivers_path + ".orig")
    s = open(drivers_path).read()
    for var in ("BINDER_DRIVER", "VNDBINDER_DRIVER", "HWBINDER_DRIVER"):
        old = f"                args.{var} = node\n"
        new = f"                args.{var} = node\n                break\n"
        if new not in s:
            s = s.replace(old, new)
    open(drivers_path, "w").write(s)

# 2. images.py: do not bind-mount host /vendor/lib{,64}/egl or /odm when vendor_type == MAINLINE
images_path = "/usr/lib/waydroid/tools/helpers/images.py"
if os.path.isfile(images_path):
    if not os.path.exists(images_path + ".orig"):
        shutil.copy2(images_path, images_path + ".orig")
    s = open(images_path).read()
    if 'cfg["waydroid"].get("vendor_type") != "MAINLINE"' not in s:
        lines = s.splitlines(True)
        out = []
        i = 0
        while i < len(lines):
            if 'for egl_path in ["/vendor/lib/egl", "/vendor/lib64/egl"]:' in lines[i]:
                out.append('    if cfg["waydroid"].get("vendor_type") != "MAINLINE":\n')
                while i < len(lines) and "make_prop(" not in lines[i]:
                    out.append(("    " + lines[i]) if lines[i].strip() else lines[i])
                    i += 1
                continue
            out.append(lines[i])
            i += 1
        open(images_path, "w").write("".join(out))

# 3. waydroid-net.sh: ignore missing xt_CHECKSUM kernel target on Android 4.19 kernel
net_path = "/usr/lib/waydroid/data/scripts/waydroid-net.sh"
if os.path.isfile(net_path):
    if not os.path.exists(net_path + ".orig"):
        shutil.copy2(net_path, net_path + ".orig")
    s = open(net_path).read()
    lines = []
    for line in s.splitlines(True):
        if "--checksum-fill" in line and "|| true" not in line:
            line = line.rstrip("\n") + " || true\n"
        lines.append(line)
    open(net_path, "w").write("".join(lines))

# 4. gbinder config: Android 13 (LineageOS 20.0) uses aidl4 ServiceManager
gbinder_path = "/etc/gbinder.d/anbox-hybris.conf"
os.makedirs(os.path.dirname(gbinder_path), exist_ok=True)
open(gbinder_path, "w").write(
    "[Protocol]\n"
    "/dev/puddlejumper = aidl3\n"
    "/dev/vndpuddlejumper = aidl3\n"
    "/dev/hwpuddlejumper = hidl\n\n"
    "[ServiceManager]\n"
    "/dev/puddlejumper = aidl4\n"
    "/dev/vndpuddlejumper = aidl4\n"
    "/dev/hwpuddlejumper = hidl\n"
)
print("Applied all r8q Waydroid patches successfully.")
