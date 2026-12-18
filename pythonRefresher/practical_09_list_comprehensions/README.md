# Practical 09: Storefront Filter & Transformer (List & Dict Comprehensions)

If you love `.map()` and `.filter()` in JavaScript/React, **List Comprehensions** are Python's superpower equivalent! Nearly every Python file uses them to transform or filter lists in a single super-readable line.

---

## Quick Cheat Sheet

### 1. Transforming a List (Like JS `.map()`)
```python
nums = [1, 2, 3, 4]

# [ <what_to_produce> for <item> in <list> ]
doubled = [n * 2 for n in nums]              # [2, 4, 6, 8]
```

### 2. Filtering + Transforming (Like JS `.filter().map()`)
```python
# [ <what_to_produce> for <item> in <list> if <condition> ]
big_doubled = [n * 2 for n in nums if n >= 3]   # [6, 8]
```

### 3. Dictionary Comprehensions
Use `{ key: value for ... }` with curly braces and a colon to build a lookup dictionary in one line!

```python
prices = [("latte", 4.5), ("mocha", 5.0)]
lookup = {name: price for name, price in prices}
# {"latte": 4.5, "mocha": 5.0}
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`get_uppercase_names`)**: Use a list comprehension to pull `p["name"].upper()` from every product in `products`.
- **TODO 2 (`get_affordable_in_stock`)**: Use a list comprehension with `if` to keep `p["name"]` only for products where `p["in_stock"]` is `True` **and** `p["price"] <= max_price`.
- **TODO 3 (`build_discount_lookup`)**: Use a dict comprehension `{p["sku"]: round(p["price"] * 0.9, 2) for p in products}` to apply a 10% discount keyed by SKU!

---

## Run & Check Your Work

```powershell
py practice.py
```
