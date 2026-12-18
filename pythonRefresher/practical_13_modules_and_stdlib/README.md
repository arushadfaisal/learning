# Practical 13: Invite Codes, Date Countdowns & Tag Counter (Imports & Standard Library)

Python's famous motto is **"Batteries Included"**—meaning you don't need `npm install` for dates, random generators, math, or frequency counters. You just `import` them!

---

## Quick Cheat Sheet

### 1. Random Picks (`random.choices`)
```python
import random

chars = "ABCDEF0123456789"
picked = random.choices(chars, k=6)   # e.g. ["A", "9", "F", "0", "2", "C"]
code = "".join(picked)                # "A9F02C"
```

### 2. Dates & Day Differences (`datetime.date`)
```python
from datetime import date

start = date.fromisoformat("2026-12-18")
deadline = date.fromisoformat("2026-12-31")

diff = deadline - start
print(diff.days)                      # 13
```

### 3. Instant Top-N Frequency Counter (`collections.Counter`)
Remember manually counting votes with a `dict` in Practical 07? `Counter` does it in **one line**:

```python
from collections import Counter

tags = ["python", "react", "python", "css", "python", "react"]
top_two = Counter(tags).most_common(2)
# [("python", 3), ("react", 2)]
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`generate_invite_code`)**: Pick `length` characters from `"ABCDEFGHJKLMNPQRSTUVWXYZ23456789"` with `random.choices(..., k=length)` and join them with `"".join(...)`.
- **TODO 2 (`days_until`)**: Parse two `"YYYY-MM-DD"` strings with `date.fromisoformat(...)` and return `(target - today).days`.
- **TODO 3 (`top_hashtags`)**: Lowercase all tags and return the top `k` `(tag, count)` pairs using `Counter(...).most_common(k)`.

---

## Run & Check Your Work

```powershell
py practice.py
```
