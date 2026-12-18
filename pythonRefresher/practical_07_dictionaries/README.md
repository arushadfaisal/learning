# Practical 07: Cafe Menu & Vote Counter (Dictionaries)

A **`dict`** (dictionary) stores **key-value pairs**—similar to a JavaScript Object `{ latte: 4.50 }`, with two important Python differences:
1. String keys **must** have quotes around them (`{"latte": 4.50}`).
2. You read fields using square brackets `menu["latte"]` or `.get("latte")`, **not** dot notation `menu.latte`!

---

## Quick Cheat Sheet

### 1. Reading & Updating Keys Safely
```python
menu = {"espresso": 3.00, "latte": 4.50}

# Direct lookup (crashes with KeyError if "mocha" doesn't exist!):
price = menu["latte"]                  # 4.5

# Safe lookup with .get(key, fallback):
mocha_price = menu.get("mocha", 0.0)   # 0.0 (no crash!)

# Add or update a key:
menu["mocha"] = 5.00
```

### 2. Looping Over Both Keys & Values (`.items()`)
```python
for drink, price in menu.items():
    print(f"{drink}: ${price:.2f}")
```

### 3. The Classic Counting Pattern
```python
counts = {}
for word in ["yes", "no", "yes"]:
    counts[word] = counts.get(word, 0) + 1
# {"yes": 2, "no": 1}
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`get_drink_price`)**: Look up `drink_name` (lowercased!) in `menu` safely using `.get(...)`, returning `"Not on menu"` if missing or `f"${price:.2f}"` if found.
- **TODO 2 (`count_votes`)**: Count how many times each choice appears in `votes` and return a dictionary like `{"pizza": 3, "tacos": 2}`.
- **TODO 3 (`calculate_cart_total`)**: Loop over `cart.items()` (`drink, qty`) and sum up `menu.get(drink, 0) * qty`.

---

## Run & Check Your Work

```powershell
py practice.py
```
