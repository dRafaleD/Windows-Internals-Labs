"""Offline lab smoke runner; each subprocess gets an isolated working directory."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
paths = sorted((ROOT / "labs").glob("*/lab.py"))
if len(paths) != 38:
    raise SystemExit(f"Expected 38 lab.py scripts, found {len(paths)}")
errors = []
for path in paths:
    try:
        result = subprocess.run([sys.executable, str(path)], cwd=path.parent,
                                capture_output=True, text=True, timeout=15, check=False)
        print(("[PASS] " if result.returncode == 0 else "[FAIL] ") + str(path.relative_to(ROOT)))
        if result.returncode:
            errors.append((str(path.relative_to(ROOT)), result.stderr or result.stdout))
    except subprocess.TimeoutExpired:
        errors.append((str(path.relative_to(ROOT)), "timeout"))
for path, error in errors:
    print(path + ": " + error, file=sys.stderr)
if errors:
    raise SystemExit(1)
# Run the new day's regression suite in addition to the existing smoke checks.
new_lab = ROOT / "labs" / "35-filetime-interval-width-and-precision"
subprocess.run([sys.executable, "-m", "unittest", "-v", "test_lab.py"],
               cwd=new_lab, timeout=15, check=True)

# Check day 36's regression suite as well as the previous smoke checks.
latest_lab = ROOT / "labs" / "36-filetime-multiple-source-interval-review"
subprocess.run([sys.executable, "-m", "unittest", "-v", "test_lab.py"],
               cwd=latest_lab, timeout=15, check=True)

print("38/38 Windows Internals offline checks passed.")
