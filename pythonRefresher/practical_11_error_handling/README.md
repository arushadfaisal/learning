# Practical 11: Crash-Proof Input Parser (`try`, `except` & `raise`)

Real programs receive bad inputs all the time: someone types `"twenty"` into an age box or divides by an empty list. Instead of letting your program crash, Python uses **`try` / `except`** (like `try` / `catch` in JS) and **`raise`** (like `throw new Error(...)`).

---

## Quick Cheat Sheet

### 1. Catching Specific Errors (`try` / `except`)
In Python, it's best practice to name the **exact error type** you expect (`ValueError`, `ZeroDivisionError`, `KeyError`) rather than catching everything blindly:

```python
text = "abc"

try:
    number = int(text)      # Tries to parse "abc" -> raises ValueError!
except ValueError:
    number = 0              # Safe fallback!
```

### 2. Raising Your Own Helpful Errors (`raise`)
```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`safe_parse_int`)**: Try converting `text` with `int(text)`, returning `default` if a `ValueError` (or `TypeError`) happens.
- **TODO 2 (`safe_average`)**: Try returning `round(sum(numbers) / len(numbers), 2)`, catching `ZeroDivisionError` to return `0.0` when `numbers` is empty.
- **TODO 3 (`withdraw_money`)**: Validate `amount`:
  - If `amount <= 0`, `raise ValueError("Amount must be positive")`
  - If `amount > balance`, `raise ValueError("Insufficient funds")`
  - Otherwise return `balance - amount`.

---

## Run & Check Your Work

```powershell
py practice.py
```
