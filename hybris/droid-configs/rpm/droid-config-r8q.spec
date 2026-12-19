%define device r8q
%define vendor samsung

%define vendor_pretty Samsung
%define device_pretty Galaxy S20 FE

# Community HW adaptation
%define community_adaptation 1

# Android 14 (hybris-21.0) base -> includes droid-configs-device/sparse-14
%define android_version_major 14

# 1080x2400 6.5" AMOLED (~407 ppi) -> pixel_ratio 1.75
%define pixel_ratio 1.75

# Use pulseaudio-modules-droid-hidl on Android 14
Obsoletes: audioflingerglue
Obsoletes: pulseaudio-modules-droid-glue

# droid-hal-configs ships /etc/ofono/binder.conf & ril_subscription.conf
Provides: ofono-configs
Obsoletes: ofono-configs-binder
Conflicts: ofono-configs-binder

%define ofono_enable_plugins bluez5,hfp_ag_bluez5
%define ofono_disable_plugins bluez4,dun_gw_bluez4,hfp_ag_bluez4,hfp_bluez4,dun_gw_bluez5,hfp_bluez5

%include droid-configs-device/droid-configs.inc
%include patterns/patterns-sailfish-device-adaptation-r8q.inc
%include patterns/patterns-sailfish-device-configuration-r8q.inc
