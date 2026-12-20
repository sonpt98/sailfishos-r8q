#!/usr/bin/env python3
"""Move Sailfish OS Lipstick StatusArea clock to the top-left to clear the r8q center punch-hole camera."""
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "/usr/share/lipstick-jolla-home-qt5/statusarea/StatusArea.qml"
src = open(PATH, "r", encoding="utf-8").read()

if "id: leftClockLoader" in src:
    print("StatusArea.qml already patched for r8q left clock.")
    sys.exit(0)

old_corner = "return Math.max(biggestCorner * 0.7, Theme.paddingMedium)"
new_corner = "return Math.max(biggestCorner * 0.7, Theme.paddingLarge)"
assert old_corner in src, "cornerPadding anchor not found"
src = src.replace(old_corner, new_corner, 1)

old_left = """        Row {
            id: leftIndicators

            x: statusArea.cornerPadding
            height: batteryStatusIndicator.height
            spacing: Theme.paddingSmall

            BatteryStatusIndicator {"""

new_left = """        Row {
            id: leftIndicators

            x: statusArea.cornerPadding
            height: batteryStatusIndicator.height
            spacing: Theme.paddingSmall

            Loader {
                id: leftClockLoader

                anchors.verticalCenter: parent.verticalCenter
                visible: !lockscreenMode && !displayClockOnLauncher.value
                sourceComponent: (!lockscreenMode && !displayClockOnLauncher.value) ? timeText : undefined

                ConfigurationValue {
                    id: displayClockOnLauncher

                    key: "/desktop/sailfish/experimental/display_clock_on_launcher"
                    defaultValue: false
                }
            }

            Item {
                width: Theme.paddingSmall
                height: 1
                visible: leftClockLoader.visible
            }

            BatteryStatusIndicator {"""

assert old_left in src, "leftIndicators block not found"
src = src.replace(old_left, new_left, 1)

old_center = """            Loader {
                // If possible position this item centrally within the iconBar
                x: Math.max((iconBar.width - width)/2 - parent.x, 0)
                y: (parent.height - height) / 2
                sourceComponent: lockscreenMode ? lockIcon
                                                : displayClockOnLauncher.value ? undefined // clock already shown on the launcher header
                                                                               : timeText


                ConfigurationValue {
                    id: displayClockOnLauncher

                    key: "/desktop/sailfish/experimental/display_clock_on_launcher"
                    defaultValue: false
                }
            }"""

new_center = """            Loader {
                // Left-aligned to avoid center punch-hole front camera on r8q
                x: 0
                y: (parent.height - height) / 2
                sourceComponent: lockscreenMode ? lockIcon : undefined
            }"""

assert old_center in src, "centralArea Loader block not found"
src = src.replace(old_center, new_center, 1)

old_width = "width: Math.min(implicitWidth, centralArea.width)"
new_width = "width: implicitWidth"
assert old_width in src, "timeText width not found"
src = src.replace(old_width, new_width, 1)

open(PATH, "w", encoding="utf-8").write(src)
print("Patched", PATH)
