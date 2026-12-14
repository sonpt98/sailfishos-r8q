%package -n patterns-sailfish-device-configuration-r8q
Summary: Jolla Configuration r8q (Samsung Galaxy S20 FE Snapdragon)
Requires: patterns-sailfish-device-configuration-common-r8q
Requires: patterns-sailfish-device-adaptation-r8q

# Cellular apps
Requires: patterns-sailfish-cellular-apps

# Developer / debugging tools (essential for bring-up & SSH over USB)
Requires: patterns-sailfish-device-tools

Requires: sailfish-content-graphics-z%{icon_res}

# 3rd-party accounts & generic consumer apps
Requires: jolla-settings-accounts-extensions-3rd-party-all
Requires: patterns-sailfish-consumer-generic

# Online location service
Requires: geoclue-provider-mlsdb

%description -n patterns-sailfish-device-configuration-r8q
Pattern with packages for Samsung Galaxy S20 FE (r8q) configurations

%files -n patterns-sailfish-device-configuration-r8q
