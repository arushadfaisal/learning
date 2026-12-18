# Practical 10: Leaderboard & Product Sorter (`sorted`, `lambda`, `any` & `all`)

How do you sort a list of dictionaries by price or score in Python? You pass a tiny inline helper function called a **`lambda`** (Python's arrow function `x => x.price`) into `sorted(..., key=...)`!

---

## Quick Cheat Sheet

### 1. `sorted()` + `lambda`
`sorted(items)` always returns a **brand-new sorted list** without mutating your original data:

```python
players = [
    {"name": "Sara", "score": 120},
    {"name": "Liam", "score": 250},
]

# Python's `lambda p: p["score"]` is just like JS `(p) => p.score`!
low_to_high = sorted(players, key=lambda p: p["score"])
high_to_low = sorted(players, key=lambda p: p["score"], reverse=True)

# Works on max() and min() too!
champion = max(players, key=lambda p: p["score"])   # {"name": "Liam", "score": 250}
```

### 2. `any()` & `all()` (Like JS `.some()` & `.every()`)
```python
scores = [85, 92, 78]

any_perfect = any(s == 100 for s in scores)   # False (Did AT LEAST ONE match?)
all_passed  = all(s >= 60 for s in scores)    # True  (Did EVERY SINGLE ONE match?)
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`sort_by_price_asc`)**: Use `sorted(products, key=lambda ...)` to return products ordered from cheapest to most expensive.
- **TODO 2 (`find_mvp_player`)**: Use `max(players, key=lambda ...)` to return the player dictionary with the highest `"points"` (or `None` if `players` is empty).
- **TODO 3 (`audit_inventory`)**: Use `any(...)` and `all(...)` to check whether any item has `stock == 0` and whether all items have `price > 0`.

---

## Run & Check Your Work

```powershell
py practice.py
```
