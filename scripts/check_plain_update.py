"""Warn when technical files change without a new entry in Plain-Language-Update.md.

Usage: python scripts/check_plain_update.py [BASE_SHA]
Prints a GitHub Actions warning; never fails the build.
"""
import subprocess, sys

TECH = ("src/", "docs/", "data/", "scripts/", "figures/")
base = sys.argv[1] if len(sys.argv) > 1 else ""
if not base or set(base) == {"0"}:
    base = "HEAD~1"
try:
    out = subprocess.run(["git", "diff", "--name-only", base, "HEAD"], capture_output=True, text=True, check=True).stdout
except subprocess.CalledProcessError:
    print("No earlier commit to compare with; skipping.")
    sys.exit(0)
changed = [line for line in out.splitlines() if line]
tech = [f for f in changed if f.startswith(TECH)]
if tech and "Plain-Language-Update.md" not in changed:
    print("::warning file=Plain-Language-Update.md::Technical files changed (" + ", ".join(tech[:5])
          + (" ..." if len(tech) > 5 else "") + ") but Plain-Language-Update.md was not updated.")
else:
    print("Plain-language update check passed.")
