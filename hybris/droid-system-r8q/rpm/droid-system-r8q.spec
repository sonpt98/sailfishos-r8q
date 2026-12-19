Name:       droid-system-r8q
Summary:    Android 14 vendor, odm, and system_ext HAL binaries for Samsung Galaxy S20 FE (r8q)
Version:    21.0
Release:    1
License:    Proprietary
Source0:    droid-system-r8q-21.0.tar
Provides:   droid-system
AutoReqProv: no

%define __find_provides %{nil}
%define __find_requires %{nil}
%define __requires_exclude ^.*$
%define _build_id_links none
%define __strip /bin/true
%define __os_install_post %{nil}
%define debug_package %{nil}

%description
Compiled Android 14 (hybris-21.0 / LineageOS 21) /system, /vendor, /odm, and /system_ext
HAL binaries plus SM8250/r8q proprietary vendor blobs for Samsung Galaxy S20 FE Snapdragon (r8q),
installed directly in Sailfish OS rootfs to avoid dynamic super partition dm-linear dependencies.

%prep
%setup -q -c -T

%build
# Prebuilt in Stage 1 hybris-21.0 build + merged with TheMuppets proprietary blobs

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}
tar -xpf %{SOURCE0} -C %{buildroot}
# Ensure hardware mountpoints exist inside /vendor and /mnt/vendor
mkdir -p %{buildroot}/vendor/firmware_mnt
mkdir -p %{buildroot}/vendor/firmware-modem
mkdir -p %{buildroot}/vendor/dsp
mkdir -p %{buildroot}/mnt/vendor/persist
mkdir -p %{buildroot}/mnt/vendor/efs
mkdir -p %{buildroot}/efs
# Remove mount/mount_all lines in Android init rc files since systemd .mount units handle them
for rcdir in %{buildroot}/vendor/etc/init %{buildroot}/system/etc/init; do
  if [ -d "$rcdir" ]; then
    find "$rcdir" -name '*.rc' -type f -exec \
      sed -i -e '/^[[:space:]]*mount[[:space:]]/s/^/# Removed for Sailfish: /' \
             -e '/^[[:space:]]*mount_all[[:space:]]/s/^/# Removed for Sailfish: /' {} + 2>/dev/null || true
  fi
done

%post
# Restore Android shell group (2000) on vendor/system binaries
[ -d /vendor/bin ] && chown -R 0:2000 /vendor/bin 2>/dev/null || :
[ -d /system/bin ] && chown -R 0:2000 /system/bin 2>/dev/null || :

%files
%defattr(-,root,root,-)
/system
/vendor
/odm
/system_ext
/mnt/vendor/persist
/mnt/vendor/efs
/efs
