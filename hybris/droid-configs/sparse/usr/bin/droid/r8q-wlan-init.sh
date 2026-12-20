#!/bin/sh
# Safe QCA6390 Wi-Fi 6 bring-up for Samsung Galaxy S20 FE (r8q)
# MUST wait for qrtr-ns + cnss-daemon BEFORE triggering fs_ready=1!

mkdir -p /lib/firmware /lib/firmware/wlan/qca_cld/qca6390 /data/vendor/wifi/sockets
chown 1010:1010 /data/vendor/wifi/sockets 2>/dev/null || true
chmod 0770 /data/vendor/wifi/sockets 2>/dev/null || true

for f in /vendor/firmware/*; do
  b=$(basename "$f")
  ln -sfn "$f" "/lib/firmware/$b"
done
ln -sfn /vendor/etc/wifi/WCNSS_qcom_cfg.ini /lib/firmware/wlan/qca_cld/WCNSS_qcom_cfg.ini
ln -sfn /vendor/etc/wifi/WCNSS_qcom_cfg.ini /lib/firmware/wlan/qca_cld/qca6390/WCNSS_qcom_cfg.ini

# Read factory Wi-Fi MAC from EFS (read-only) and provision wlan_mac.bin for qca_cld3
MAC_COLON=""
if [ -r /mnt/vendor/efs/wifi/.mac.info ]; then
  RAW_MAC=$(tr -d ' \t\r\n' < /mnt/vendor/efs/wifi/.mac.info 2>/dev/null || true)
  case "$RAW_MAC" in
    [0-9A-Fa-f][0-9A-Fa-f]:[0-9A-Fa-f][0-9A-Fa-f]:[0-9A-Fa-f][0-9A-Fa-f]:[0-9A-Fa-f][0-9A-Fa-f]:[0-9A-Fa-f][0-9A-Fa-f]:[0-9A-Fa-f][0-9A-Fa-f])
      MAC_COLON=$(echo "$RAW_MAC" | tr 'A-F' 'a-f')
      MAC_HEX=$(echo "$RAW_MAC" | tr -d ':' | tr 'a-f' 'A-F')
      printf 'Intf0MacAddress=%s\nEND\n' "$MAC_HEX" > /lib/firmware/wlan/qca_cld/wlan_mac.bin
      printf 'Intf0MacAddress=%s\nEND\n' "$MAC_HEX" > /lib/firmware/wlan/qca_cld/qca6390/wlan_mac.bin
      ;;
  esac
fi

# Wait for BOTH qrtr-ns AND cnss-daemon AND /dev/wlan
READY=0
for i in $(seq 1 30); do
  if pgrep -f qrtr-ns >/dev/null 2>&1 && pgrep -f cnss-daemon >/dev/null 2>&1 && [ -e /dev/wlan ]; then
    READY=1
    break
  fi
  sleep 1
done

if [ "$READY" -ne 1 ]; then
  echo "r8q-wlan-init: qrtr-ns or cnss-daemon not ready, aborting safely" >&2
  exit 0
fi

sleep 2

# Trigger QCA6390 cold-boot calibration ONLY after qrtr-ns is live
if ! dmesg | grep -q "Calibration completed successfully"; then
  echo 1 > /sys/devices/platform/soc/b0000000.qcom,cnss-qca6490/fs_ready 2>/dev/null || true
  CAL_OK=0
  for i in $(seq 1 20); do
    if dmesg | grep -q "Calibration completed successfully"; then
      CAL_OK=1
      break
    fi
    sleep 1
  done
  if [ "$CAL_OK" -ne 1 ]; then
    echo "r8q-wlan-init: calibration did not complete, skipping /dev/wlan ON safely" >&2
    exit 0
  fi
fi

sleep 1
echo ON > /dev/wlan 2>/dev/null || true

# Wait up to 8s for wlan0 (and recover if udev ever renamed it to wlp*)
for i in $(seq 1 8); do
  if [ -e /sys/class/net/wlan0 ]; then
    break
  fi
  for w in /sys/class/net/wlp*; do
    if [ -e "$w" ]; then
      wname=$(basename "$w")
      ip link set "$wname" down 2>/dev/null || true
      ip link set "$wname" name wlan0 2>/dev/null || true
      ip link set wlan0 up 2>/dev/null || true
      break
    fi
  done
  sleep 1
done

# Ensure wlan0 uses the persistent factory MAC if driver fell back to random 00:03:7f:*
if [ -n "$MAC_COLON" ] && [ -r /sys/class/net/wlan0/address ]; then
  CUR_MAC=$(cat /sys/class/net/wlan0/address 2>/dev/null | tr 'A-F' 'a-f')
  if [ "$CUR_MAC" != "$MAC_COLON" ]; then
    ip link set wlan0 down 2>/dev/null || true
    ip link set wlan0 address "$MAC_COLON" 2>/dev/null || true
    ip link set wlan0 up 2>/dev/null || true
  fi
fi

exit 0
