# PRACTICAL 10: Leaderboard & Product Sorter (sorted, lambda, any & all)
# Run this file anytime to check your progress:
#   py practice.py

ITEMS = [
    {"name": "Monitor", "price": 220.0, "stock": 5},
    {"name": "Cable", "price": 12.0, "stock": 0},
    {"name": "Webcam", "price": 65.0, "stock": 8},
]

PLAYERS = [
    {"name": "Sara", "points": 42},
    {"name": "Liam", "points": 58},
    {"name": "Noah", "points": 39},
]


# TODO 1: Sort a list of item dicts from cheapest to most expensive
#   - Return a new list using `sorted(items, key=lambda item: item["price"])`
def sort_by_price_asc(items):
    # Your code here...

    sorted_list = sorted(items, key=lambda item: item["price"])

    return sorted_list


# TODO 2: Find the MVP player dictionary with the highest `"points"`
#   - If `len(players) == 0`, return `None`
#   - Otherwise use `max(players, key=lambda p: p["points"])`
def find_mvp_player(players):
    # Your code here...

    if len(players) == 0:
        return None
    else:
        mvp = max(players, key=lambda player: player["points"])

    return mvp


# TODO 3: Audit inventory health using `any()` and `all()`
#   - `has_sold_out`: True if ANY item has `item["stock"] == 0`
#   - `all_prices_valid`: True if ALL items have `item["price"] > 0`
#   - Return `{"has_sold_out": has_sold_out, "all_prices_valid": all_prices_valid}`
def audit_inventory(items):
    # Your code here...

    if any(item["stock"] == 0 for item in items):
        has_sold_out = True

    if all(item["price"] > 0 for item in items):
        all_prices_valid = True


    return {"has_sold_out": has_sold_out, "all_prices_valid": all_prices_valid}


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 10: Leaderboard & Product Sorter ===")

    checks = [
        (
            "TODO 1 (sort_by_price_asc)",
            [i["name"] for i in (sort_by_price_asc(ITEMS) or [])],
            ["Cable", "Webcam", "Monitor"],
        ),
        ("TODO 2a (find_mvp_player)", find_mvp_player(PLAYERS), {"name": "Liam", "points": 58}),
        ("TODO 2b (empty players)", find_mvp_player([]), None),
        (
            "TODO 3 (audit_inventory)",
            audit_inventory(ITEMS),
            {"has_sold_out": True, "all_prices_valid": True},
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
