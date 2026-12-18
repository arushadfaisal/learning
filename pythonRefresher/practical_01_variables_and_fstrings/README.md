# Practical 01: Coffee Receipt Builder (Variables, Math & f-Strings)

Welcome to Day 1 of Python! In this first practical, you'll learn how to store values in variables, do basic math, and build formatted text using **f-strings**.

---

## Quick Cheat Sheet

### 1. Variables & Basic Types
In Python, you don't write `const` or `let`, and you don't need semicolons `;` at the end of lines:

```python
customer_name = "Alex"   # str (text)
cups = 3                 # int (whole number)
price_per_cup = 4.50     # float (decimal number)
is_vip = True            # bool (notice capital T in True and F in False!)
```

> **Coming from JavaScript?** Notice Python uses `True` / `False` (capitalized) and `snake_case` (`price_per_cup`) instead of `camelCase`.

### 2. Basic Math
```python
subtotal = cups * price_per_cup   # 13.5
rounded = round(13.567, 2)        # 13.57
```

### 3. f-Strings (Formatting Text)
Put an `f` right before the opening quote to drop variables inside `{ }` (just like `` `${name}` `` in JS!):

```python
greeting = f"Hello, {customer_name}!"          # "Hello, Alex!"
price_tag = f"Total: ${subtotal:.2f}"          # "Total: $13.50"  (:.2f forces 2 decimal places!)
```

---

## Your Mission (`practice.py`)

Open `practice.py` in this folder and complete the 3 small `TODO`s:

- **TODO 1 (`calculate_subtotal`)**: Multiply `quantity` by `unit_price` and return the result.
- **TODO 2 (`build_welcome_badge`)**: Return an f-string matching `"Welcome, Alex! (VIP: True)"`.
- **TODO 3 (`format_receipt_line`)**: Calculate the line total and return an f-string with 2 decimal places matching `"3x Latte @ $4.50 = $13.50"`.

---

## Run & Check Your Work

From this folder, run:

```powershell
py practice.py
```

When all 3 `TODO`s pass, you're ready for **Practical 02**!
