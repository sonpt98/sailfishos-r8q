#!/bin/sh
# Pre-init preparation for Android 14 (hybris-21.0) droid-hal-init on r8q

rm -rf /dev/dm-user /dev/kmsg_debug 2>/dev/null || true
mkdir -p /run/droid-hal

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

mkdir -p /data/vendor/display /data/vendor/media /data/vendor/wifi/sockets \
         /data/misc/apexdata /data/apex/active /data/apex/sessions \
         /data/apex/decompressed /dev/boringssl/selftest /apex /bootstrap-apex /linkerconfig
chown 1000:1003 /data/vendor/display 2>/dev/null || true
chmod 0775 /data/vendor/display /data/vendor/media 2>/dev/null || true
chown 1010:1010 /data/vendor/wifi/sockets 2>/dev/null || true
chmod 0770 /data/vendor/wifi/sockets 2>/dev/null || true

if [ ! -e /dev/loop-control ]; then
    mknod -m 0660 /dev/loop-control c 10 237 2>/dev/null || true
fi

exit 0
