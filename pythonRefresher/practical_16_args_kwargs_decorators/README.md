# Practical 16: Flexible Functions & Simple Decorators (`*args`, `**kwargs` & `@decorator`)

Ever wondered how `print("a", "b", "c", sep="-")` accepts *any* number of items, or what those `@something` tags above functions actually do? Let's demystify `*args`, `**kwargs`, and decorators in plain English!

---

## Quick Cheat Sheet

### 1. `*args` (Any Number of Positional Arguments)
Just like `...args` in JavaScript, `*args` packs extra positional arguments into a **tuple**:

```python
def multiply_all(*numbers):
    result = 1
    for n in numbers:
        result *= n
    return result

multiply_all(2, 3, 4)    # 24
```

### 2. `**kwargs` (Any Number of Named Keyword Arguments)
`**kwargs` packs extra `key=value` arguments into a **dictionary**:

```python
def make_tag(tag_name, **attributes):
    # attributes is {"href": "/home", "target": "_blank"}
    return attributes

# Merging two dicts cleanly (just like { ...base, ...extra } in JS!):
merged = {"username": "alex", **extra_dict}
```

### 3. What Is a `@decorator`?
A decorator is simply a function that **takes a function, wraps extra behavior around it, and returns the wrapper**:

```python
from functools import wraps

def shout_result(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        result = fn(*args, **kwargs)
        return str(result).upper()
    return wrapper

@shout_result
def greet(name):
    return f"hello {name}"

greet("sara")    # "HELLO SARA"
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`sum_everything`)**: Accept `*numbers` and return `sum(numbers)`.
- **TODO 2 (`build_user_profile`)**: Accept `(username, **extra_fields)` and return a dictionary containing `"username": username` merged with all `extra_fields`.
- **TODO 3 (`ensure_non_negative` decorator)**: Wrap any numeric function `fn` so if `fn(*args, **kwargs)` returns a negative number (`< 0`), the wrapper clamps and returns `0` instead!

---

## Run & Check Your Work

```powershell
py practice.py
```
