# Sailfish OS 5.0 (HADK / hybris-21.0) for Samsung Galaxy S20 FE Snapdragon (`r8q`)

Community Hardware Adaptation Development Kit (HADK) port of **Sailfish OS 5.0.0.62 (Tampella)** based on **mer-hybris `hybris-21.0` (Android 14 / LineageOS 21)** for the **Samsung Galaxy S20 FE Snapdragon (`r8q` / `SM-G780G` / `SM-G781B`)**.

## Build Pipeline (GitHub Actions)
1. **Stage 1 (`stage1-hybris-hal.yml`)**: Syncs `mer-hybris/android` (`hybris-21.0`) + official LineageOS 21 `r8q` / `sm8250-common` / `kernel_samsung_sm8250` / `TheMuppets` blobs, applies `hybris-patches` + `r8q_sailfish.config` + `fixup-mountpoints`, validates kernel config with `mer-kernel-check`, builds `hybris-hal`, `hybris-boot.img`, `dtbo.img`, and `r8q` vendor HALs, and publishes `hybris-hal-r8q-stage1.tar.zst` to GitHub Releases.
2. **Stage 2 (`stage2-sailfish-image.yml`)**: Runs Jolla Platform SDK (`5.0.0.62` `aarch64`), builds `droid-hal-r8q`, `droid-system-r8q`, `droid-config-r8q`, Hybris middleware RPMs, `droid-hal-version-r8q`, and generates the OrangeFox/TWRP-flashable `sailfishos-r8q-release-5.0.0.62-*.zip`.

## Hardware Notes (`r8q` UFS partition map)
- `boot`: `/dev/block/sda23` (Header v2 + DTB, 64 MB)
- `dtbo`: `/dev/block/sda22` (8 MB)
- `userdata`: `/dev/block/sda36` (unencrypted ext4/f2fs for `/data/.stowaways/sailfishos`)
- `apnhlos` / `modem` / `dsp`: `sda19` / `sda20` / `sda21`
- `persist` / `efs` / `sec_efs`: `sda8` / `sda9` / `sda12`
