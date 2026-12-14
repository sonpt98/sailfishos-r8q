#!/usr/bin/env python3
"""Guard nil dependency in AOSP 14 build/soong/java/ravenwood.go when ALLOW_MISSING_DEPENDENCIES=true."""
import pathlib, sys

path = pathlib.Path(sys.argv[1])
text = path.read_text()

target = (
    "\t\tlibModule := ctx.GetDirectDepWithTag(lib, ravenwoodLibContentTag)\n"
    "\t\tlibJar := android.OutputFileForModule(ctx, libModule, \"\")"
)
replacement = (
    "\t\tlibModule := ctx.GetDirectDepWithTag(lib, ravenwoodLibContentTag)\n"
    "\t\tif libModule == nil {\n"
    "\t\t\tcontinue\n"
    "\t\t}\n"
    "\t\tlibJar := android.OutputFileForModule(ctx, libModule, \"\")"
)

if "if libModule == nil" in text:
    print("ravenwood.go already patched")
    sys.exit(0)

assert target in text, f"Expected snippet not found in {path}"
path.write_text(text.replace(target, replacement, 1))
print("Successfully patched nil guard in", path)
