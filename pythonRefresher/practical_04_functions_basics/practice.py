# PRACTICAL 04: Tip Splitter & Converter Functions (def & Defaults)
# Run this file anytime to check your progress:
#   py practice.py


# TODO 1: Convert Celsius to Fahrenheit
#   - Formula: (celsius * 9 / 5) + 32
#   - Example: 0 -> 32.0, 100 -> 212.0
def celsius_to_fahrenheit(celsius):
    # Your code here...

    fahrenheit = (celsius * 9 / 5) + 32

    return fahrenheit


# TODO 2: Calculate total bill after adding a tip
#   - Notice `tip_percent=15` already has a default value of 15!
#   - Formula: bill + (bill * tip_percent / 100)
#   - Wrap the result in `round(..., 2)` so cents stay clean.
def add_tip(bill, tip_percent=15):
    # Your code here...

    total_bill = round(bill + (bill * tip_percent/100), 2)

    return total_bill


# TODO 3: Split the tipped bill evenly across `people`
#   - Step A: If `people <= 0`, return `None` (can't divide by zero people!)
#   - Step B: Call your `add_tip(bill, tip_percent)` helper to get the grand total
#   - Step C: Divide by `people` and return `round(per_person, 2)`
def split_bill(bill, people, tip_percent=15):
    # Your code here...

    if people == 0:
        return None

    grand_total = add_tip(bill, tip_percent)
    per_person = grand_total / people

    return per_person


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 04: Tip Splitter & Converter Functions ===")

    checks = [
        ("TODO 1a (0C -> 32F)", celsius_to_fahrenheit(0), 32.0),
        ("TODO 1b (25C -> 77F)", celsius_to_fahrenheit(25), 77.0),
        ("TODO 2a (default 15% tip)", add_tip(100), 115.0),
        ("TODO 2b (custom 20% tip)", add_tip(50, 20), 60.0),
        ("TODO 3a (split $100 + 15% by 4)", split_bill(100, 4), 28.75),
        ("TODO 3b (keyword args 20% by 3)", split_bill(bill=90, people=3, tip_percent=20), 36.0),
        ("TODO 3c (0 people guard)", split_bill(100, 0), None),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
