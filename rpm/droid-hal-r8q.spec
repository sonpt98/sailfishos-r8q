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

# Remove directories owned by Sailfish filesystem RPM or droid-system-r8q RPM
%define custom_install_cmds \
rm -rf $RPM_BUILD_ROOT/tmp $RPM_BUILD_ROOT/mnt $RPM_BUILD_ROOT/system $RPM_BUILD_ROOT/vendor $RPM_BUILD_ROOT/system_ext $RPM_BUILD_ROOT/efs\
%{nil}

# Exact remaining root/ entries from Stage 1 hybris-21.0 build
%define straggler_files \
/acct\
/bugreports\
/cache\
/carrier\
/config\
/d\
/data_mirror\
/debug_ramdisk\
/dqmdbg\
/linkerconfig\
/metadata\
/misc\
/odm_dlkm\
/oem\
/omr\
/optics\
/postinstall\
/prism\
/product\
/sdcard\
/second_stage_resources\
/spu\
/storage\
/system_dlkm\
/vendor_dlkm\
%{nil}

%include rpm/dhd/droid-hal-device.inc
