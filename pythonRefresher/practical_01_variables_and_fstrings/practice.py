# PRACTICAL 01: Coffee Receipt Builder (Variables, Math & f-Strings)
# Run this file anytime to check your progress:
#   py practice.py


# TODO 1: Calculate the subtotal for an item
#   - Multiply `quantity` by `unit_price` and store it in a variable called `subtotal`
#   - Return `subtotal`
def calculate_subtotal(quantity, unit_price):
    subtotal = quantity * unit_price
    return subtotal


# TODO 2: Build a welcome badge using an f-string
#   - Given `name` (e.g. "Alex") and `is_vip` (e.g. True)
#   - Return the exact string: "Welcome, Alex! (VIP: True)"
#   - Hint: f"Welcome, {name}! (VIP: {is_vip})"
def build_welcome_badge(name, is_vip):
    welcome_badge = f"Welcome, {name}! (VIP: {is_vip})"
    return welcome_badge


# TODO 3: Format a clean coffee receipt line with 2 decimal places
#   - Step A: Calculate `total = quantity * unit_price`
#   - Step B: Return an f-string formatted like:
#             "3x Latte @ $4.50 = $13.50"
#   - Hint: Use `{unit_price:.2f}` and `{total:.2f}` so 4.5 prints as 4.50!
def format_receipt_line(item_name, quantity, unit_price):

    total = quantity * unit_price
    receipt_line = f"{quantity}x {item_name} @ ${unit_price:.2f} = ${total:.2f}"

    return receipt_line


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 01: Coffee Receipt Builder ===")

    checks = [
        ("TODO 1 (calculate_subtotal)", calculate_subtotal(3, 4.5), 13.5),
        ("TODO 2 (build_welcome_badge)", build_welcome_badge("Alex", True), "Welcome, Alex! (VIP: True)"),
        ("TODO 3 (format_receipt_line)", format_receipt_line("Latte", 3, 4.5), "3x Latte @ $4.50 = $13.50"),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
