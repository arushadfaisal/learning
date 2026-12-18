# Practical 17: Memory-Friendly CSV Sales Reader (`csv.DictReader` & `yield`)

Spreadsheet exports (`.csv` files) are everywhere in data work. And when a CSV has 1,000,000 rows, Python's **`yield`** keyword lets you stream rows **one at a time** without filling up your computer's RAM!

---

## Quick Cheat Sheet

### 1. Reading CSV Columns by Name (`csv.DictReader`)
Every value read from a CSV starts as a **`str`**, so remember to convert numbers with `int(...)` or `float(...)`:

```python
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        # row looks like {"product": "Keyboard", "category": "Tech", "amount": "85.00"}
        amount = float(row["amount"])
```

### 2. What Does `yield` Do? (Generators)
Instead of building a giant `results = []` list and `return`ing all items at the end, **`yield`** hands back one item at a time and pauses until the loop asks for the next one!

```python
def even_numbers(limit):
    for n in range(limit):
        if n % 2 == 0:
            yield n          # Pauses here and hands out `n`!

list(even_numbers(6))        # [0, 2, 4]
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`stream_sales_rows`)**: Open `csv_path` (`newline=""`, `encoding="utf-8"`), read with `csv.DictReader`, and `yield` a clean dict with `"amount"` converted to `float`.
- **TODO 2 (`filter_high_value_sales`)**: Loop over `sales_stream` and `yield` only records where `sale["amount"] >= min_amount`.
- **TODO 3 (`revenue_by_category`)**: Consume `stream_sales_rows(csv_path)` and build a `{category: total_amount}` summary dictionary!

---

## Run & Check Your Work

```powershell
py practice.py
```
