# Practical 03: Movie Ticket & Shipping Rules (`if`, `elif`, `else`)

Now let's make decisions in Python! Python doesn't use curly braces `{ }` or parentheses `( )` around conditions—instead, it uses a colon `:` and **4 spaces of indentation**.

---

## Quick Cheat Sheet

### 1. `if` / `elif` / `else`
```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 75:    # Python says "elif" instead of "else if"
    grade = "B"
else:
    grade = "C"
```

### 2. Logical Words (`and`, `or`, `not`)
Python uses plain English words instead of `&&`, `||`, and `!`:

```python
is_weekend = True
has_coupon = False

if is_weekend and not has_coupon:
    print("Regular weekend price")

if is_weekend or has_coupon:
    print("At least one is True!")
```

### 3. String Length & Substring Check (`len` & `in`)
```python
password = "secret#123"
print(len(password))         # 10  (in Python it's len(x), NOT x.length!)
print("#" in password)       # True
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`get_ticket_price`)**: Return `8` for children under 12, `10` for seniors 65+, and `15` for everyone else.
- **TODO 2 (`shipping_cost`)**: Return `0` (free shipping) if `is_vip` is `True` **or** `order_total >= 50`; otherwise return `7`.
- **TODO 3 (`check_password_strength`)**: Check length (`len(password)`) and whether `"@"` or `"#"` is inside `password` to return `"Weak"`, `"Medium"`, or `"Strong"`.

---

## Run & Check Your Work

```powershell
py practice.py
```
