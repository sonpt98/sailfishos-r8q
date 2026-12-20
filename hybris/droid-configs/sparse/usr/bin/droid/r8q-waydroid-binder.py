#!/usr/bin/env python3
import fcntl
import os
import struct

BINDERFS = "/dev/binderfs"
NODES = ("puddlejumper", "vndpuddlejumper", "hwpuddlejumper")

# _IOWR('b', 1, struct binderfs_device[264 bytes])
IOC_READ_WRITE = 3
BINDER_CTL_ADD = (IOC_READ_WRITE << 30) | (264 << 16) | (98 << 8) | 1

ctrl_path = os.path.join(BINDERFS, "binder-control")
if not os.path.exists(ctrl_path):
    raise SystemExit(f"Missing {ctrl_path}")

with open(ctrl_path, "rb") as fd:
    for name in NODES:
        req = struct.pack("256sII", name.encode("utf-8"), 0, 0)
        try:
            fcntl.ioctl(fd.fileno(), BINDER_CTL_ADD, req)
        except FileExistsError:
            pass
        dev_node = os.path.join(BINDERFS, name)
        os.chmod(dev_node, 0o666)
        link_path = os.path.join("/dev", name)
        if os.path.islink(link_path) or os.path.exists(link_path):
            if os.path.islink(link_path) and os.readlink(link_path) == dev_node:
                continue
            os.unlink(link_path)
        os.symlink(dev_node, link_path)

print("Allocated isolated Waydroid binder nodes:", ", ".join("/dev/" + n for n in NODES))
