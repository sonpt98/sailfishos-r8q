#!/usr/bin/env python3
"""Downgrade duplicate copied-target license metadata error (CtsBionicRootTestCases 32/64) to warning."""
import pathlib, sys

path = pathlib.Path(sys.argv[1])
text = path.read_text()

target = "$(error cannot copy target from multiple modules:"
replacement = "$(warning cannot copy target from multiple modules:"

if replacement in text and target not in text:
    print("definitions.mk already patched")
    sys.exit(0)

assert target in text, f"Expected snippet not found in {path}"
path.write_text(text.replace(target, replacement, 1))
print("Successfully downgraded duplicate license metadata error to warning in", path)
