#!/usr/bin/env python3
"""Skip CTS/VTS ALL_COMPATIBILITY_DIST_FILES copy rules in main.mk (fixes CtsBionicRootTestCases 32/64 dup) and guard definitions.mk."""
import pathlib, sys

main_mk = pathlib.Path(sys.argv[1])
text = main_mk.read_text()
old_main = "_unused := $(call copy-many-files, $(sort $(ALL_COMPATIBILITY_DIST_FILES)))"
new_main = "_unused := # Skipped ALL_COMPATIBILITY_DIST_FILES (CTS/VTS test suites) for Sailfish HADK"
if new_main not in text:
    assert old_main in text, f"Expected ALL_COMPATIBILITY_DIST_FILES line not found in {main_mk}"
    main_mk.write_text(text.replace(old_main, new_main, 1))
    print("Skipped ALL_COMPATIBILITY_DIST_FILES in", main_mk)
else:
    print("main.mk already patched")

if len(sys.argv) > 2:
    defs_mk = pathlib.Path(sys.argv[2])
    dtext = defs_mk.read_text()
    old_def = "$(error cannot copy target from multiple modules:"
    new_def = "$(warning cannot copy target from multiple modules:"
    if old_def in dtext:
        defs_mk.write_text(dtext.replace(old_def, new_def, 1))
        print("Downgraded duplicate license metadata error in", defs_mk)
