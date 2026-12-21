# PRACTICAL 17: Memory-Friendly CSV Sales Reader (csv.DictReader & yield)
# Run this file anytime to check your progress:
#   py practice.py

import csv
import inspect
import tempfile
from pathlib import Path

SAMPLE_CSV = """order_id,category,amount
101,Coffee,12.50
102,Bakery,8.00
103,Coffee,27.50
104,Merch,45.00
105,Bakery,15.00
"""


# TODO 1: Stream parsed rows from `csv_path` one-by-one using `yield`
#   - Open `csv_path` with `open(csv_path, "r", encoding="utf-8", newline="")`
#   - Loop `for row in csv.DictReader(file):`
#   - `yield` a dictionary:
#       `{"order_id": int(row["order_id"]), "category": row["category"], "amount": float(row["amount"])}`
def stream_sales_rows(csv_path):
    # Your code here...

    with open(csv_path, "r", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            yield {"order_id": int(row["order_id"]), "category": row["category"], "amount": float(row["amount"])}    


# TODO 2: Generator that yields only sales with `sale["amount"] >= min_amount`
#   - Loop `for sale in sales_stream:`
#   - If `sale["amount"] >= min_amount`, `yield sale`
def filter_high_value_sales(sales_stream, min_amount):
    # Your code here...

    for sale in sales_stream:
        if sale["amount"] >= min_amount:
            yield sale


# TODO 3: Sum total revenue per category from `csv_path`
#   - Create `totals = {}`
#   - Loop `for sale in stream_sales_rows(csv_path):`
#   - Add `sale["amount"]` to `totals[cat]` (using `totals.get(cat, 0.0)`)
#   - Return `totals`
def revenue_by_category(csv_path):
    # Your code here...

    totals = {}

    for sale in stream_sales_rows(csv_path):
        
        if sale["category"]:
                totals[sale["category"]] = totals.get(sale["category"], 0.0) + sale["amount"]

    return totals


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 17: CSV Reader & Generators ===")

    with tempfile.TemporaryDirectory() as tmp:
        csv_file = Path(tmp) / "sales.csv"
        csv_file.write_text(SAMPLE_CSV, encoding="utf-8")

        all_rows = list(stream_sales_rows(csv_file))
        big_orders = [
            r["order_id"]
            for r in filter_high_value_sales(stream_sales_rows(csv_file), 20.0)
        ]
        summary = revenue_by_category(csv_file)

    checks = [
        (
            "TODO 1 (stream_sales_rows generator)",
            inspect.isgeneratorfunction(stream_sales_rows) and len(all_rows) == 5 and all_rows[0]["amount"] == 12.5,
            True,
        ),
        ("TODO 2 (filter_high_value_sales >= $20)", big_orders, [103, 104]),
        (
            "TODO 3 (revenue_by_category)",
            summary,
            {"Coffee": 40.0, "Bakery": 23.0, "Merch": 45.0},
        ),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
