%define device r8q
%define vendor samsung

%define vendor_pretty Samsung
%define device_pretty Galaxy S20 FE

%define droid_target_aarch64 1
%define installable_zip 1
%define enable_dtbo_update 1

# Adreno 650 GPU quirks for Sailfish OS Browser and QtWebEngine/Gecko
%define android_config \
#define WANT_ADRENO_QUIRKS 1\
%{nil}

# Dynamic partitions live inside rootfs via droid-system-r8q; skip android logical mounts
%define makefstab_skip_entries / /system /system_ext /product /vendor /odm /metadata /carrier /dqmdbg /spu

%define straggler_files \
/apex\
/bootstrap-apex\
/bugreports\
/cache\
/carrier\
/d\
/dqmdbg\
/efs\
/init.environ.rc\
/metadata\
/misc\
/odm\
/omr\
/optics\
/persist\
/prism\
/product\
/sdcard\
/spu\
/system_ext\
/vendor\
/linkerconfig\
/selinux_version\
/service_contexts\
%{nil}

%include rpm/dhd/droid-hal-device.inc
