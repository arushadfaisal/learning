# PRACTICAL 09: Storefront Filter & Transformer (Comprehensions)
# Run this file anytime to check your progress:
#   py practice.py

PRODUCTS = [
    {"sku": "KB-01", "name": "Mechanical Keyboard", "price": 85.0, "in_stock": True},
    {"sku": "MS-02", "name": "Wireless Mouse", "price": 35.0, "in_stock": True},
    {"sku": "HB-03", "name": "USB-C Hub", "price": 42.0, "in_stock": False},
    {"sku": "PD-04", "name": "Desk Pad", "price": 20.0, "in_stock": True},
]


# TODO 1: Return a list of all product names in UPPERCASE using a list comprehension
#   - Pattern: `[p["name"].upper() for p in products]`
def get_uppercase_names(products):
    # Your code here...

    upper_list = [p["name"].upper() for p in products]

    return upper_list


# TODO 2: Return names of products that are `in_stock` AND cost `<= max_price`
#   - Pattern: `[p["name"] for p in products if ... and ...]`
def get_affordable_in_stock(products, max_price):
    # Your code here...

    limit_list = [p["name"] for p in products if p["in_stock"] and p["price"] <= max_price]

    return limit_list


# TODO 3: Build a `{sku: discounted_price}` dictionary (10% off) using a dict comprehension
#   - Discounted price formula: `round(p["price"] * 0.9, 2)`
#   - Pattern: `{p["sku"]: ... for p in products}`
def build_discount_lookup(products):
    # Your code here...

    discount = {p["sku"]: round(p["price"] * 0.9, 2) for p in products}

    return discount


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 09: Storefront Filter & Transformer ===")

    checks = [
        (
            "TODO 1 (uppercase names)",
            get_uppercase_names(PRODUCTS),
            ["MECHANICAL KEYBOARD", "WIRELESS MOUSE", "USB-C HUB", "DESK PAD"],
        ),
        (
            "TODO 2 (in-stock <= $50)",
            get_affordable_in_stock(PRODUCTS, 50.0),
            ["Wireless Mouse", "Desk Pad"],
        ),
        (
            "TODO 3 (10% off SKU dict)",
            build_discount_lookup(PRODUCTS),
            {"KB-01": 76.5, "MS-02": 31.5, "HB-03": 37.8, "PD-04": 18.0},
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
