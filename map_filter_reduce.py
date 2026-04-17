# ── map_filter_reduce.py ───────────────────────────────────────────────────────
# Higher-order functions: map(), filter(), reduce()
# ───────────────────────────────────────────────────────────────────────────────

from functools import reduce

nums    = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
words   = ["  hello  ", "WORLD", "python", "  Code  "]
prices  = [19.99, 5.49, 120.00, 3.75, 45.00]

# ══════════════════════════════════════════════════════════════════════════════
# map(function, iterable) — transform every element
# Returns a map object (lazy); wrap in list() to materialise
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 50)
print("map()")
print("=" * 50)

# Squares
squares = list(map(lambda x: x ** 2, nums))
print(f"squares:        {squares}")

# Normalise strings
cleaned = list(map(str.strip, words))          # strip whitespace
lowered = list(map(str.lower, cleaned))        # lowercase
print(f"cleaned words:  {cleaned}")
print(f"lowered:        {lowered}")

# Apply tax (map with a regular function)
def apply_tax(price: float, rate: float = 0.12) -> float:
    return round(price * (1 + rate), 2)

with_tax = list(map(apply_tax, prices))
print(f"prices + 12% tax: {with_tax}")

# map over TWO iterables simultaneously
a = [1, 2, 3]
b = [10, 20, 30]
sums = list(map(lambda x, y: x + y, a, b))
print(f"element-wise sum: {sums}")

# ══════════════════════════════════════════════════════════════════════════════
# filter(function, iterable) — keep elements where function returns True
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("filter()")
print("=" * 50)

evens      = list(filter(lambda x: x % 2 == 0, nums))
odds       = list(filter(lambda x: x % 2 != 0, nums))
expensive  = list(filter(lambda p: p > 20, prices))
non_empty  = list(filter(None, [0, 1, "", "hi", None, [], [1]]))  # filter(None) → truthy only

print(f"evens:     {evens}")
print(f"odds:      {odds}")
print(f"expensive: {expensive}")
print(f"truthy:    {non_empty}")

# ══════════════════════════════════════════════════════════════════════════════
# reduce(function, iterable[, initializer])
# Collapses a sequence to a single value by applying function cumulatively
# Step: acc = f(acc, next_element)
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 50)
print("reduce()  (from functools)")
print("=" * 50)

total      = reduce(lambda acc, x: acc + x, nums)
product    = reduce(lambda acc, x: acc * x, nums)
maximum    = reduce(lambda a, b: a if a > b else b, nums)
total_cost = reduce(lambda acc, p: acc + p, prices, 0.0)   # 0.0 = initializer

print(f"sum       : {total}")
print(f"product   : {product}")
print(f"max (manual): {maximum}")
print(f"total cost: {total_cost:.2f}")

# Build a sentence by reducing a list of words
sentence = reduce(lambda a, b: a + " " + b, ["Python", "is", "awesome"])
print(f"sentence  : {sentence}")

# ══════════════════════════════════════════════════════════════════════════════
# Chaining: filter → map → reduce
# Example: sum of squares of even numbers
# ══════════════════════════════════════════════════════════════════════════════
print("\n=== Chained: sum of squares of even numbers ===")
result = reduce(
    lambda acc, x: acc + x,
    map(lambda x: x ** 2,
        filter(lambda x: x % 2 == 0, nums))
)
print(f"Evens: {list(filter(lambda x: x % 2 == 0, nums))}")
print(f"Their squares summed: {result}")

# Equivalent list-comprehension (often preferred in Python)
result_lc = sum(x ** 2 for x in nums if x % 2 == 0)
print(f"Same via comprehension: {result_lc}")

# ══════════════════════════════════════════════════════════════════════════════
# Aggregation built-ins: len, sum, min, max
# ══════════════════════════════════════════════════════════════════════════════
print("\n=== len / sum / min / max ===")
data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
print(f"data  : {data}")
print(f"len   : {len(data)}")
print(f"sum   : {sum(data)}")
print(f"min   : {min(data)}")
print(f"max   : {max(data)}")
print(f"avg   : {sum(data) / len(data):.2f}")

# min/max with key
words2 = ["banana", "apple", "cherry", "date"]
print(f"shortest word : {min(words2, key=len)}")
print(f"longest word  : {max(words2, key=len)}")

# sorted() — returns a NEW list (doesn't mutate)
print("\n=== sorted() ===")
print(f"ascending : {sorted(data)}")
print(f"descending: {sorted(data, reverse=True)}")
print(f"by length : {sorted(words2, key=len)}")

# ══════════════════════════════════════════════════════════════════════════════
# Type conversion functions
# ══════════════════════════════════════════════════════════════════════════════
print("\n=== Type conversion ===")
print(f"int('42')       → {int('42')}")
print(f"float('3.14')   → {float('3.14')}")
print(f"str(100)        → {str(100)!r}")
print(f"bool(0)         → {bool(0)}")
print(f"bool('hi')      → {bool('hi')}")
print(f"list((1,2,3))   → {list((1, 2, 3))}")
print(f"tuple([1,2,3])  → {tuple([1, 2, 3])}")
print(f"set([1,1,2,3])  → {set([1, 1, 2, 3])}")
print(f"dict(a=1, b=2)  → {dict(a=1, b=2)}")
print(f"bin(10)         → {bin(10)}")
print(f"hex(255)        → {hex(255)}")
print(f"ord('A')        → {ord('A')}")
print(f"chr(65)         → {chr(65)}")

# isinstance / type for type checking
value = 3.14
print(f"\ntype(3.14)               → {type(value)}")
print(f"isinstance(3.14, float)  → {isinstance(value, float)}")
print(f"isinstance(3.14, (int, float)) → {isinstance(value, (int, float))}")