# ── create_list_dirs.py ────────────────────────────────────────────────────────
# Create, navigate, list, and remove directories using os and pathlib
# ───────────────────────────────────────────────────────────────────────────────

import os
import shutil
from pathlib import Path

BASE = Path("project_demo")

# ── Create nested directories ─────────────────────────────────────────────────
print("=== Creating nested directories ===")

# os.mkdir — one level at a time (parent must exist)
BASE.mkdir(exist_ok=True)
os.mkdir(BASE / "level1")
print(f"os.mkdir      → {BASE}/level1")

# os.makedirs — creates ALL intermediate folders at once
os.makedirs(BASE / "src" / "utils" / "helpers", exist_ok=True)
os.makedirs(BASE / "tests" / "unit",             exist_ok=True)
os.makedirs(BASE / "docs",                        exist_ok=True)
print(f"os.makedirs   → {BASE}/src/utils/helpers  (and parents)")

# pathlib equivalent (cleaner)
(BASE / "data" / "raw").mkdir(parents=True, exist_ok=True)
print(f"Path.mkdir    → {BASE}/data/raw")

# ── Plant some files ──────────────────────────────────────────────────────────
(BASE / "src" / "main.py").write_text("# entry point\n")
(BASE / "src" / "utils" / "math_utils.py").write_text("# math helpers\n")
(BASE / "src" / "utils" / "helpers" / "io_helper.py").write_text("# io helpers\n")
(BASE / "tests" / "unit" / "test_math.py").write_text("# unit tests\n")
(BASE / "docs" / "README.md").write_text("# Docs\n")
(BASE / "data" / "raw" / "data.csv").write_text("col1,col2\n1,2\n")

# ── List directory contents ───────────────────────────────────────────────────
print("\n=== os.listdir (flat, current dir only) ===")
for name in sorted(os.listdir(BASE)):
    print(f"  {name}")

print("\n=== os.walk (recursive tree) ===")
for root, dirs, files in os.walk(BASE):
    depth = root.replace(str(BASE), "").count(os.sep)
    indent = "  " * depth
    print(f"{indent}{os.path.basename(root)}/")
    for fname in sorted(files):
        print(f"{indent}  {fname}")

# ── Find files by extension ───────────────────────────────────────────────────
print("\n=== Find all .py files (pathlib.rglob) ===")
for py_file in sorted(BASE.rglob("*.py")):
    print(f"  {py_file}")

print("\n=== Find all .md files ===")
for md_file in sorted(BASE.rglob("*.md")):
    print(f"  {md_file}")

# ── os.getcwd / os.chdir ──────────────────────────────────────────────────────
print("\n=== Current working directory ===")
original_cwd = os.getcwd()
print(f"  os.getcwd() → {original_cwd}")

os.chdir(BASE)
print(f"  After chdir → {os.getcwd()}")
os.chdir(original_cwd)          # always restore!
print(f"  Restored    → {os.getcwd()}")

# ── os.rmdir vs shutil.rmtree ─────────────────────────────────────────────────
print("\n=== Removing directories ===")
empty_dir = BASE / "level1"
os.rmdir(empty_dir)             # only works on EMPTY directories
print(f"os.rmdir (empty)   → removed {empty_dir}")

try:
    os.rmdir(BASE / "src")      # not empty → raises OSError
except OSError as e:
    print(f"os.rmdir (non-empty) → {e}")

shutil.rmtree(BASE)             # removes everything recursively
print(f"shutil.rmtree      → removed {BASE} and all contents")

print("\nDone.")