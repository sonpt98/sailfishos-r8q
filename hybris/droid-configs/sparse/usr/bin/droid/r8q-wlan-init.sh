#!/bin/sh
# Bring up Qualcomm qca_cld3 WLAN driver on Samsung Galaxy S20 FE (r8q / QCA6390)
for i in $(seq 1 30); do
    if [ -e /dev/wlan ]; then
        echo ON > /dev/wlan 2>/dev/null || true
        break
    fi
    sleep 1
done
if [ -e /sys/kernel/boot_wlan/boot_wlan ]; then
    echo 1 > /sys/kernel/boot_wlan/boot_wlan 2>/dev/null || true
fi
exit 0
