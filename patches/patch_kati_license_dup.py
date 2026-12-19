#!/usr/bin/env python3
"""Skip CTS/VTS compatibility test-suite rules in main.mk, definitions.mk, and compatibility.mk for Sailfish HADK."""
import pathlib, sys

main_mk = pathlib.Path(sys.argv[1])
text = main_mk.read_text()
old_main = "_unused := $(call copy-many-files, $(sort $(ALL_COMPATIBILITY_DIST_FILES)))"
new_main = "_unused := # Skipped ALL_COMPATIBILITY_DIST_FILES (CTS/VTS test suites) for Sailfish HADK"
if new_main not in text:
    assert old_main in text, f"Expected ALL_COMPATIBILITY_DIST_FILES line not found in {main_mk}"
    main_mk.write_text(text.replace(old_main, new_main, 1))
    print("Skipped ALL_COMPATIBILITY_DIST_FILES in", main_mk)

defs_mk = pathlib.Path(sys.argv[2])
dtext = defs_mk.read_text()
old_def = "$(error cannot copy target from multiple modules:"
new_def = "$(warning cannot copy target from multiple modules:"
if old_def in dtext:
    defs_mk.write_text(dtext.replace(old_def, new_def, 1))
    print("Downgraded duplicate license metadata error in", defs_mk)

compat_mk = pathlib.Path(sys.argv[3])
compat_stub = """# Stubbed for Sailfish OS HADK build (CTS/VTS/MTS/CATBOX test suites are omitted)
compatibility_zip := $(HOST_OUT)/$(test_suite_name)/android-$(test_suite_name).zip
compatibility_tests_list_zip := $(HOST_OUT)/$(test_suite_name)/android-$(test_suite_name)-tests_list.zip
test_suite_name :=
test_suite_tradefed :=
test_suite_dynamic_config :=
test_suite_readme :=
test_suite_prebuilt_tools :=
test_suite_tools :=
test_suite_jdk :=
test_suite_jdk_dir :=
host_shared_libs :=
test_suite_extra_deps :=
"""
compat_mk.write_text(compat_stub)
print("Stubbed CTS/VTS compatibility test suite packaging in", compat_mk)

if len(sys.argv) > 4:
    import re
    makefile = pathlib.Path(sys.argv[4])
    mtext = makefile.read_text()
    new_mtext, n = re.subn(r'^[ \t]+\$\(RECOVERY_FROM_BOOT_PATCH\)[ \t]*\\\n', '', mtext, flags=re.MULTILINE)
    assert n > 0, f"RECOVERY_FROM_BOOT_PATCH dep not found in {makefile}"
    makefile.write_text(new_mtext)
    print(f"Removed {n} RECOVERY_FROM_BOOT_PATCH dep(s) from {makefile}")
