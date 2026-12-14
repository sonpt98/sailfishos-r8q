#!/usr/bin/env python3
"""Cap soong_build Go heap memory inside main() so Android 14 WriteBuildFile fits in 16 GB RAM without swap-thrashing."""
import pathlib, sys

path = pathlib.Path(sys.argv[1])
text = path.read_text()

if "debug.SetMemoryLimit" in text:
    print("soong_build/main.go already patched")
    sys.exit(0)

# 1. Import runtime/debug
imp_target = '\t"path/filepath"\n'
imp_repl = '\t"path/filepath"\n\t"runtime/debug"\n'
assert imp_target in text, f"Expected import line not found in {path}"
text = text.replace(imp_target, imp_repl, 1)

# 2. Configure tight GC + 12 GiB soft memory limit at start of main()
# Note: soong_ui runs soong_build with `env -i`, so env vars GOGC/GOMEMLIMIT are stripped;
# calling runtime/debug directly inside main() guarantees the limit takes effect.
main_target = "func main() {\n\tflag.Parse()\n"
main_repl = (
    "func main() {\n"
    "\tdebug.SetGCPercent(25)\n"
    "\tdebug.SetMemoryLimit(12 << 30)\n"
    "\tflag.Parse()\n"
)
assert main_target in text, f"Expected main() header not found in {path}"
text = text.replace(main_target, main_repl, 1)

path.write_text(text)
print("Successfully patched SetGCPercent(25) + SetMemoryLimit(12 GiB) in", path)
