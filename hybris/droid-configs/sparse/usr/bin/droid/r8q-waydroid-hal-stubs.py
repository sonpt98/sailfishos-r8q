#!/usr/bin/env python3
import gbinder
from gi.repository import GLib


def fail_cb(req, code, flags):
    return -1, req.new_reply()


sms = {}
kept = []


def register_one(dev, iface, instance="default"):
    if dev not in sms:
        sms[dev] = gbinder.ServiceManager(dev)
    sm = sms[dev]
    svcs = sm.list_sync() or []
    if f"{iface}/{instance}" not in svcs:
        obj = sm.new_local_object([iface, "android.hidl.base@1.0::IBase"], fail_cb)
        st = sm.add_service_sync(instance, obj)
        print(f"Registered {dev} {iface}/{instance}: {st}", flush=True)
        kept.append(obj)


# Host /dev/hwbinder stubs ONLY for non-running HIDL manifests so Waydroid HALIUM_13 never blocks on host_hwbinder
for iface in (
    "android.hardware.thermal@1.0::IThermal",
    "android.hardware.thermal@2.0::IThermal",
    "android.hardware.sensors@1.0::ISensors",
    "android.hardware.sensors@2.0::ISensors",
    "android.hardware.sensors@2.1::ISensors",
    "android.hardware.gnss@1.0::IGnss",
    "android.hardware.gnss@1.1::IGnss",
    "android.hardware.gnss@2.0::IGnss",
    "android.hardware.gnss@2.1::IGnss",
    "android.hardware.usb@1.0::IUsb",
    "android.hardware.usb@1.1::IUsb",
    "android.hardware.usb@1.2::IUsb",
    "android.hardware.usb@1.3::IUsb",
    "android.hardware.nfc@1.0::INfc",
    "android.hardware.nfc@1.1::INfc",
    "android.hardware.nfc@1.2::INfc",
    "android.hardware.drm@1.0::IDrmFactory",
    "android.hardware.drm@1.1::IDrmFactory",
    "android.hardware.drm@1.2::IDrmFactory",
    "android.hardware.drm@1.3::IDrmFactory",
    "android.hardware.drm@1.0::ICryptoFactory",
    "android.hardware.drm@1.1::ICryptoFactory",
    "android.hardware.drm@1.2::ICryptoFactory",
    "android.hardware.drm@1.3::ICryptoFactory",
    "android.hardware.bluetooth.audio@2.0::IBluetoothAudioProvidersFactory",
    "android.hardware.bluetooth.audio@2.1::IBluetoothAudioProvidersFactory",
):
    register_one("/dev/hwbinder", iface)


def try_container_stubs():
    try:
        register_one("/dev/hwpuddlejumper", "android.hardware.sensors@1.0::ISensors")
    except Exception:
        pass
    return True


try_container_stubs()
GLib.timeout_add_seconds(5, try_container_stubs)
GLib.MainLoop().run()
