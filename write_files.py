# ── write_files.py ─────────────────────────────────────────────────────────────
# Demonstrates writing, overwriting, and appending to files
# File modes:
#   "r"  — read only (default); file must exist
#   "w"  — write; creates new file OR truncates existing
#   "a"  — append; creates if not exists, never truncates
#   "x"  — exclusive create; fails if file already exists
#   "b"  — binary flag, combine with above:  "rb", "wb" …
# ───────────────────────────────────────────────────────────────────────────────

import os

FILE = "notes.txt"

# ── Mode "w": create / overwrite ───────────────────────────────────────────────
print("=== Mode 'w' — write (creates or overwrites) ===")
with open(FILE, "w", encoding="utf-8") as f:
    f.write("First note\n")
    f.write("Second note\n")
    f.writelines(["Third note\n", "Fourth note\n"])   # write a list at once
print("Written. Contents:")
print(open(FILE).read())

# ── Mode "a": append without erasing ──────────────────────────────────────────
print("=== Mode 'a' — append ===")
with open(FILE, "a", encoding="utf-8") as f:
    f.write("Fifth note  (appended)\n")
    f.write("Sixth note  (appended)\n")
print("After append:")
print(open(FILE).read())

# ── Mode "x": exclusive create (fails if exists) ──────────────────────────────
print("=== Mode 'x' — exclusive create ===")
NEW_FILE = "exclusive.txt"
try:
    with open(NEW_FILE, "x", encoding="utf-8") as f:
        f.write("Created fresh with mode 'x'\n")
    print("File created OK.")
    # try again → should raise FileExistsError
    with open(NEW_FILE, "x") as f:
        f.write("This will never run\n")
except FileExistsError as e:
    print(f"Expected error: {e}")

# ── Read + Write mode "r+" ─────────────────────────────────────────────────────
print("\n=== Mode 'r+' — read AND write (no truncation) ===")
with open(FILE, "r+", encoding="utf-8") as f:
    original = f.read()
    print("Original length:", len(original), "chars")
    f.write("\nExtra line via r+\n")   # appended at current position (end)

# ── Cleanup ────────────────────────────────────────────────────────────────────
os.remove(FILE)
os.remove(NEW_FILE)
print("\nDone — temporary files removed.")