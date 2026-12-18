# Practical 14: Digital Wallet Class (`class`, `__init__`, `self` & `__str__`)

Classes let you bundle **data** (like an owner's name and balance) together with **actions** (like `deposit` and `spend`) into one clean blueprint.

---

## Quick Cheat Sheet

### 1. Your First Python Class
In Python:
- `__init__` is the constructor (like `constructor()` in JS).
- **`self`** is always the explicit first parameter of every method (like `this` in JS!).

```python
class CounterBox:
    def __init__(self, label, start=0):
        self.label = label       # Save attributes on self!
        self.count = start

    def increment(self, step=1):
        self.count += step
        return self.count

    def __str__(self):
        # Controls what print(box) or str(box) displays!
        return f"{self.label}: {self.count}"

box = CounterBox("Clicks", 10)   # Notice Python does NOT use the `new` keyword!
box.increment(5)                 # 15
print(box)                       # "Clicks: 15"
```

---

## Your Mission (`practice.py`)

Complete the `Wallet` class step-by-step:

- **TODO 1 (`__init__`)**: Save `self.owner = owner` and `self.balance = balance` (default `0.0`).
- **TODO 2 (`deposit` & `spend`)**:
  - `deposit(self, amount)`: Add `amount` to `self.balance` (if `amount > 0`) and return the updated `self.balance`.
  - `spend(self, amount)`: If `amount <= self.balance`, subtract `amount` from `self.balance` and return `True`; otherwise leave balance unchanged and return `False`!
- **TODO 3 (`__str__`)**: Return `f"{self.owner}'s Wallet: ${self.balance:.2f}"`.

---

## Run & Check Your Work

```powershell
py practice.py
```
