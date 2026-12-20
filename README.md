# Sailfish OS 5.1 (HADK / hybris-21.0) for Samsung Galaxy S20 FE Snapdragon (`r8q`)

Community Hardware Adaptation Development Kit (HADK) port of **Sailfish OS 5.1.0.11 (Pispala)** (`aarch64`) based on **mer-hybris `hybris-21.0` (Android 14 / LineageOS 21)** for the **Samsung Galaxy S20 FE Snapdragon (`r8q` / `SM-G780G` / `SM-G781B`)**.

**Verified booting on real hardware (`SM-G780G` / `XXV`)**:
- Kernel `4.19.318` + `droid-hal-init` + `apexd` (`/apex/com.android.runtime`) + `servicemanager` / `hwservicemanager` / `vndservicemanager`
- Display & GPU: `vendor.qti.hardware.display.composer-service` (`IComposer@2.4`) + `allocator@4.0` + Adreno 650 Wayland-EGL (`lipstick` 1080x2400)
- AMOLED backlight (`mce` -> `/sys/class/backlight/panel0-backlight`, `0..486`)
- Touchscreen (`sec_touchscreen` via `evdevtouch`), hardware keys (`qpnp_pon`, `gpio_keys`), battery/charging (`max77705`), sensors (`sensorfwd` + `samsung-multihal`), USB CDC-NCM (`192.168.2.15`)

## Build Pipeline (GitHub Actions)
1. **Stage 1 (`stage1-hybris-hal.yml`)**: Syncs `mer-hybris/android` (`hybris-21.0`) + official LineageOS 21 `r8q` / `sm8250-common` / `kernel_samsung_sm8250` / `TheMuppets` blobs, applies `hybris-patches` + `r8q_sailfish.config` + `fixup-mountpoints`, validates kernel config with `mer-kernel-check`, builds `hybris-hal`, `hybris-boot.img`, `dtbo.img`, and `r8q` vendor HALs, and publishes `hybris-hal-r8q-stage1.tar.zst` to GitHub Releases (`stage1-latest`).
2. **Stage 2 (`stage2-sailfish-image.yml`)**: Runs Jolla Platform SDK (`5.1.0.11` `aarch64`), builds `droid-hal-r8q`, `droid-system-r8q`, `droid-config-r8q`, Hybris middleware RPMs, `droid-hal-version-r8q`, and generates the flashable `sailfishos-r8q-release-5.1.0.11-*.zip` (`sfos-r8q-latest`).

## Hardware & Bring-Up Notes (`r8q` UFS partition map)
- `boot`: `/dev/block/sda23` (64 MiB, Header v2 + DTB) — Samsung ABL requires exact load addresses (`kernel_addr=0x00008000`, `ramdisk_addr=0x02000000`, `tags_addr=0x01e00000`, `dtb_addr=0x01f00000`), `SEANDROIDENFORCE` trailer, and full partition-sized image with valid `AVB0`/`AVBf` SHA-256 footer so no stale AVB footer remains.
- `dtbo`: `/dev/block/sda22` (10 MiB, full partition-sized image with valid `AVB0`/`AVBf` footer).
- `userdata`: `/dev/block/sda36` (unencrypted `ext4` for `/data/.stowaways/sailfishos`).
- `apnhlos` / `modem` / `dsp`: `sda19` / `sda20` / `sda21` (mount VFAT with `dmask=022,fmask=133` so GPU/ADSP/Wi-Fi firmware is readable).
- `persist` / `efs` / `sec_efs`: `sda8` / `sda9` / `sda12`.
- **Android 14 `droid-hal-init` bring-up requirements**:
  - `plat_property_contexts` & `service_contexts` under `/system/etc/selinux/` and `/vendor/etc/selinux/`, plus `/system/{system_ext,vendor,product,odm}` symlinks.
  - `setenv LD_PRELOAD /system/lib64/libselinux_stubs.so` on `servicemanager` & `hwservicemanager` (and `/vendor/lib64/libselinux_stubs.so` on `vndservicemanager`).
  - Disable `reboot_on_failure`, `init.boringssl.*`, and `wait_for_prop odsign.key.done 1` in `/usr/libexec/droid-hybris/system/etc/init/hw/init.rc` & `apexd.rc`.
  - Provide `libGLESv3.so` (SONAME `libGLESv3.so`) for `vendor.qti.hardware.display.composer-service`, `vendor.qti.hardware.display.mapper@2.0.so` for `eglSubDriverAndroid.so`, and add `/vendor/lib64/egl` to `HYBRIS_LD_LIBRARY_PATH`.
  - Mask `bluetooth.service`/`bluebinder.service` until `af_bluetooth.c:71` raw HCI bug in kernel `4.19.318` is patched.
