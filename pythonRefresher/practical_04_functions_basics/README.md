# Practical 04: Tip Splitter & Converter Functions (`def` & Default Arguments)

Functions let you package reusable logic under a clean name. You've already been filling in `def` blocks—now let's write functions with **default parameters**, **keyword arguments**, and functions that call other helper functions!

---

## Quick Cheat Sheet

### 1. Defining a Function (`def`)
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Sara")                        # "Hello, Sara!" (uses default greeting)
greet("Sara", "Good morning")        # "Good morning, Sara!"
greet(name="Sara", greeting="Hi")    # Keyword arguments (super readable!)
```

### 2. Returning `None` vs. a Value
In Python, `None` is the equivalent of JavaScript's `null` / `undefined`. If a function finishes without hitting `return`, it automatically returns `None`.

---

## Your Mission (`practice.py`)

- **TODO 1 (`celsius_to_fahrenheit`)**: Convert Celsius to Fahrenheit using `(celsius * 9 / 5) + 32`.
- **TODO 2 (`add_tip`)**: Give `tip_percent` a default value of `15` directly in the `def` signature (`def add_tip(bill, tip_percent=15):`), and return `round(bill * (1 + tip_percent / 100), 2)`.
- **TODO 3 (`split_bill`)**: Reuse your `add_tip(...)` function to split a restaurant bill evenly among `people` (returning `None` if `people <= 0`).

---

## Run & Check Your Work

```powershell
py practice.py
```
