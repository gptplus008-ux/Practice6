# ── read_files.py ──────────────────────────────────────────────────────────────
# Demonstrates all ways to read files in Python
# ───────────────────────────────────────────────────────────────────────────────

import os

SAMPLE = "sample.txt"

# ── 1. Create a sample file to work with ──────────────────────────────────────
with open(SAMPLE, "w", encoding="utf-8") as f:
    f.write("Line 1: Hello, World!\n")
    f.write("Line 2: Python file handling\n")
    f.write("Line 3: Reading is fundamental\n")
    f.write("Line 4: Last line here\n")

print("=== read() — entire file as one string ===")
with open(SAMPLE, "r", encoding="utf-8") as f:
    content = f.read()
print(content)

print("=== read(n) — first 20 characters only ===")
with open(SAMPLE, "r", encoding="utf-8") as f:
    chunk = f.read(20)
print(repr(chunk))

print("\n=== readline() — one line at a time ===")
with open(SAMPLE, "r", encoding="utf-8") as f:
    while True:
        line = f.readline()
        if not line:
            break
        print(repr(line))

print("\n=== readlines() — list of all lines ===")
with open(SAMPLE, "r", encoding="utf-8") as f:
    lines = f.readlines()
print(lines)

print("\n=== Iterate directly (most Pythonic) ===")
with open(SAMPLE, "r", encoding="utf-8") as f:
    for i, line in enumerate(f, start=1):
        print(f"  [{i}] {line.rstrip()}")

# ── Cleanup ────────────────────────────────────────────────────────────────────
os.remove(SAMPLE)
print("\nDone — sample file removed.")