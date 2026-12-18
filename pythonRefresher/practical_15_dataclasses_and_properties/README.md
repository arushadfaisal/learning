# Practical 15: Clean Data Models (`@dataclass`, Type Hints & `@property`)

Writing `self.a = a`, `self.b = b`, `self.c = c` inside `__init__` gets repetitive fast! Modern Python includes **`@dataclass`**, which writes `__init__`, nice `print()` formatting, and `==` comparisons for you automatically using **type hints** (`name: str`).

---

## Quick Cheat Sheet

### 1. `@dataclass` + Type Hints
```python
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    pages: int
    price: float = 9.99    # Optional field with a default value!

b = Book("Python Crash Course", 544)
print(b)                   # Book(title='Python Crash Course', pages=544, price=9.99)
```

### 2. Computed Fields with `@property`
Adding `@property` above a method lets you access a calculated value like a normal attribute (`item.subtotal` instead of `item.subtotal()`):

```python
@dataclass
class CartItem:
    name: str
    price: float
    qty: int = 1

    @property
    def subtotal(self) -> float:
        return round(self.price * self.qty, 2)

item = CartItem("Latte", 4.50, 2)
print(item.subtotal)       # 9.0  (no parentheses needed!)
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`OrderItem` `@dataclass`)**: Add typed fields `name: str`, `unit_price: float`, and `quantity: int = 1`.
- **TODO 2 (`line_total` `@property`)**: Add a `@property` on `OrderItem` returning `round(self.unit_price * self.quantity, 2)`.
- **TODO 3 (`summarize_order`)**: Given `items: list[OrderItem]`, return the grand total of `item.line_total` across all items!

---

## Run & Check Your Work

```powershell
py practice.py
```
