# ── enumerate_zip_examples.py ──────────────────────────────────────────────────
# Deep dive into enumerate(), zip(), and related iteration tools
# ───────────────────────────────────────────────────────────────────────────────

from itertools import zip_longest

# ══════════════════════════════════════════════════════════════════════════════
# enumerate(iterable, start=0)
# Yields (index, value) pairs — avoids manual counter variables
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 50)
print("enumerate()")
print("=" * 50)

fruits = ["apple", "banana", "cherry", "date"]

# Basic usage
print("Basic (start=0):")
for i, fruit in enumerate(fruits):
    print(f"  [{i}] {fruit}")

# Start from 1 (great for user-facing lists)
print("\nStart from 1:")
for i, fruit in enumerate(fruits, start=1):
    print(f"  {i}. {fruit}")

# Unpacking into a dict
index_map = {name: i for i, name in enumerate(fruits)}
print(f"\nIndex map: {index_map}")

# Conditional logic on index
print("\nMark every other item:")
for i, fruit in enumerate(fruits):
    marker = "★" if i % 2 == 0 else " "
    print(f"  {marker} {fruit}")

# Enumerate over string characters
print("\nCharacters of 'Python':")
for i, ch in enumerate("Python"):
    print(f"  pos {i}: {ch!r}")

# ══════════════════════════════════════════════════════════════════════════════
# zip(*iterables)
# Pairs up elements from multiple iterables; stops at the shortest
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("zip()")
print("=" * 50)

names  = ["Alice", "Bob", "Charlie"]
scores = [95, 87, 72]
grades = ["A",  "B",  "C"]

# Basic zip
print("Zip 3 lists:")
for name, score, grade in zip(names, scores, grades):
    print(f"  {name:10s} scored {score}  → {grade}")

# zip stops at shortest
extras = [1, 2, 3, 4, 5]
short  = ["a", "b"]
print(f"\nzip stops at shortest: {list(zip(extras, short))}")

# zip_longest fills missing values
print(f"zip_longest fills gaps: {list(zip_longest(extras, short, fillvalue='?'))}")

# ── Unzip (transpose) ─────────────────────────────────────────────────────────
print("\n=== Unzipping (transposing) ===")
pairs = [("x", 10), ("y", 20), ("z", 30)]
keys, values = zip(*pairs)          # * unpacks the list of tuples
print(f"pairs  → {pairs}")
print(f"keys   → {keys}")
print(f"values → {values}")

# ── Build dict from two lists ─────────────────────────────────────────────────
print("\n=== dict from two lists via zip ===")
config_keys = ["host", "port", "debug"]
config_vals = ["localhost", 8080, True]
config = dict(zip(config_keys, config_vals))
print(f"config: {config}")

# ── Parallel iteration with index ─────────────────────────────────────────────
print("\n=== enumerate + zip together ===")
students = ["Ana", "Ben", "Cara"]
maths    = [88, 76, 91]
english  = [74, 85, 88]

print(f"{'#':<4} {'Name':<8} {'Math':>6} {'English':>8} {'Avg':>6}")
print("-" * 35)
for i, (name, m, e) in enumerate(zip(students, maths, english), start=1):
    avg = (m + e) / 2
    print(f"{i:<4} {name:<8} {m:>6} {e:>8} {avg:>6.1f}")

# ══════════════════════════════════════════════════════════════════════════════
# Practical mini-task: read two "columns" from a file and zip them
# ══════════════════════════════════════════════════════════════════════════════
print("\n=== Practical: zip lines from two 'column' files ===")
import tempfile, os, pathlib

col1 = pathlib.Path(tempfile.mktemp(suffix=".txt"))
col2 = pathlib.Path(tempfile.mktemp(suffix=".txt"))

col1.write_text("Alice\nBob\nCharlie\n")
col2.write_text("95\n87\n72\n")

with open(col1) as f1, open(col2) as f2:
    for name, score in zip(f1, f2):
        print(f"  {name.strip()} → {score.strip()}")

col1.unlink()
col2.unlink()

# ══════════════════════════════════════════════════════════════════════════════
# any() and all()
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("any() and all()")
print("=" * 50)

nums = [2, 4, 6, 8, 10]
print(f"nums: {nums}")
print(f"all even?  all(x % 2 == 0 for x in nums) → {all(x % 2 == 0 for x in nums)}")
print(f"any > 9?   any(x > 9 for x in nums)       → {any(x > 9 for x in nums)}")
print(f"any > 100? any(x > 100 for x in nums)     → {any(x > 100 for x in nums)}")

# Short-circuit: stops as soon as result is determined
big = [1_000_000] * 10_000_000   # 10 million elements
import time
t = time.perf_counter()
result = any(x == 1_000_000 for x in big)   # stops at first element!
print(f"\nany() on 10M list: {result} in {time.perf_counter()-t:.6f}s  (short-circuit!)")