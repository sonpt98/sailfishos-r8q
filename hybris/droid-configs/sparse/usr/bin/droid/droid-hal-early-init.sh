#!/bin/sh
# Pre-init preparation for Android 14 (hybris-21.0) droid-hal-init on r8q

# Clean up first-stage nodes so restarts never fail with EEXIST
rm -rf /dev/dm-user /dev/kmsg_debug 2>/dev/null || true

# Runtime notify directory for droid-hal-startup.sh / droid-init-done.sh
mkdir -p /run/droid-hal

# Ensure binderfs is mounted and binder symlinks exist for gbinder / Android HALs
mkdir -p /dev/binderfs
if ! mountpoint -q /dev/binderfs 2>/dev/null; then
    mount -t binder binder /dev/binderfs -o stats=global 2>/dev/null || \
    mount -t binder binder /dev/binderfs 2>/dev/null || true
fi
chmod 0755 /dev/binderfs 2>/dev/null || true
for b in binder hwbinder vndbinder; do
    if [ -e "/dev/binderfs/$b" ]; then
        chmod 0666 "/dev/binderfs/$b" 2>/dev/null || true
        ln -sfn "/dev/binderfs/$b" "/dev/$b"
    fi
done

# Ensure Android /data and /apex runtime directories exist
mkdir -p /data/vendor/display /data/vendor/media /data/vendor/camera /data/vendor/qcam \
         /data/misc/apexdata /data/apex/active /data/apex/sessions /data/apex/decompressed \
         /dev/boringssl/selftest /apex /bootstrap-apex /linkerconfig
chown 1000:1003 /data/vendor/display 2>/dev/null || true
chmod 0775 /data/vendor/display 2>/dev/null || true
chmod 0775 /data/vendor/media 2>/dev/null || true
chown 1047:1006 /data/vendor/camera /data/vendor/qcam 2>/dev/null || true
chmod 0775 /data/vendor/camera /data/vendor/qcam 2>/dev/null || true

# Ensure loop control exists for apexd
if [ ! -e /dev/loop-control ]; then
    mknod -m 0660 /dev/loop-control c 10 237 2>/dev/null || true
fi

# Symlink vendor Wi-Fi (QCA6390), SDX55M modem, and ADSP/CDSP/Venus firmware into /lib/firmware before droid-hal-init
mkdir -p /lib/firmware
for f in /vendor/firmware/* /vendor/firmware-modem/image/* /vendor/firmware_mnt/image/*; do
    [ -e "$f" ] || continue
    ln -sfn "$f" "/lib/firmware/$(basename "$f")"
done

exit 0
