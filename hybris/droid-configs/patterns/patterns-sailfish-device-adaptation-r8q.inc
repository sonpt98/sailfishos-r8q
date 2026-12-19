%package -n patterns-sailfish-device-adaptation-r8q
Summary: Jolla HW Adaptation r8q (Samsung Galaxy S20 FE Snapdragon)
Requires: droid-hal-r8q
Requires: droid-hal-r8q-img-boot
Requires: droid-hal-r8q-kernel-modules
Requires: droid-hal-r8q-kernel-dtbo
Requires: droid-hal-r8q-tools
Requires: droid-system-r8q
Requires: droid-config-r8q-sailfish
Requires: droid-config-r8q-pulseaudio-settings
Requires: droid-config-r8q-policy-settings
Requires: droid-config-r8q-preinit-plugin
Requires: droid-config-r8q-flashing
Requires: droid-config-r8q-bluez5
Requires: droid-hal-version-r8q

# Hybris graphics / Wayland / HWC2
Requires: libhybris-libEGL
Requires: libhybris-libGLESv2
Requires: libhybris-libwayland-egl
Requires: qt5-qtwayland-wayland_egl
Requires: qt5-qpa-hwcomposer-plugin
Requires: qtscenegraph-adaptation

# Touchscreen / input
Requires: qt5-plugin-generic-evdev

# Audio (HIDL)
Requires: pulseaudio-modules-droid
Requires: pulseaudio-modules-droid-hidl
Requires: audiosystem-passthrough-dummy-af

# Bluetooth
Requires: bluebinder

# Telephony / RIL (Binder)
Requires: ofono-binder-plugin
Requires: dummy_netd

# Sensors & Haptics
Requires: hybris-libsensorfw-qt5
Requires: ngfd-plugin-native-vibrator
Requires: libngf-qt5-qtfeedback

# Location
Requires: geoclue-provider-hybris

# Power / MCE / USB / Wi-Fi suspend
Requires: mce-plugin-libhybris
Requires: usb-moded
Requires: rfkill
Requires: sailfish-connman-plugin-suspend
Requires: libgbinder-tools

# Device lock (allow untrusted software during bring-up)
Requires: jolla-devicelock-daemon-encsfa

# Splash (optional; keep disabled until first boot verified)
#Requires: yamuisplash

# Media (enable after initial GUI bring-up)
#Requires: gstreamer1.0-droid
#Requires: qt5-qtmultimedia-plugin-mediaservice-gstmediacapture

%description -n patterns-sailfish-device-adaptation-r8q
Pattern with packages for Samsung Galaxy S20 FE (r8q) HW Adaptation

%files -n patterns-sailfish-device-adaptation-r8q
