# PRACTICAL 07: Cafe Menu & Vote Counter (Dictionaries)
# Run this file anytime to check your progress:
#   py practice.py

CAFE_MENU = {
    "espresso": 3.00,
    "latte": 4.50,
    "matcha": 5.25,
    "croissant": 3.75,
}


# TODO 1: Safely look up a drink's price on the menu
#   - Step A: Normalize `drink_name` with `.strip().lower()`
#   - Step B: Look up the price using `menu.get(clean_name)`
#   - Step C: If price is `None`, return "Not on menu"
#             Otherwise return `f"${price:.2f}"`
def get_drink_price(menu, drink_name):
    # Your code here...

    clean_name = drink_name.lower().strip()
    price = menu.get(clean_name)

    if clean_name not in menu:
        return "Not on menu"
    else:
        return f"${price:.2f}"



# TODO 2: Count how many votes each food option received
#   - Example: ["pizza", "tacos", "pizza"] -> {"pizza": 2, "tacos": 1}
#   - Step A: Create an empty dict `tally = {}`
#   - Step B: Loop `for choice in votes:`
#   - Step C: Set `tally[choice] = tally.get(choice, 0) + 1`
#   - Step D: Return `tally`
def count_votes(votes):
    # Your code here...

    tally = {}

    for choice in votes:
        tally[choice] = tally.get(choice, 0) + 1

    return tally


# TODO 3: Sum the total cost of a customer's shopping cart dictionary
#   - `cart` looks like: {"latte": 2, "croissant": 1}
#   - Loop `for item, qty in cart.items():`
#   - Multiply `menu.get(item, 0.0) * qty` and add to `total`
#   - Return `round(total, 2)`
def calculate_cart_total(menu, cart):

    total = 0

    for item, qty in cart.items():
        total += menu.get(item, 0.0) * qty

    
    return round(total, 2)


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 07: Cafe Menu & Vote Counter ===")

    checks = [
        ("TODO 1a (found drink)", get_drink_price(CAFE_MENU, "  Latte "), "$4.50"),
        ("TODO 1b (missing drink)", get_drink_price(CAFE_MENU, "boba"), "Not on menu"),
        (
            "TODO 2 (count_votes)",
            count_votes(["pizza", "tacos", "pizza", "sushi", "tacos", "pizza"]),
            {"pizza": 3, "tacos": 2, "sushi": 1},
        ),
        (
            "TODO 3 (calculate_cart_total)",
            calculate_cart_total(CAFE_MENU, {"latte": 2, "croissant": 1, "free_water": 1}),
            12.75,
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
