# PRACTICAL 15: Clean Data Models (@dataclass, Type Hints & @property)
# Run this file anytime to check your progress:
#   py practice.py

from dataclasses import dataclass


# TODO 1: Complete the `OrderItem` dataclass fields:
#   - `name: str`
#   - `unit_price: float`
#   - `quantity: int = 1`
#
# TODO 2: Inside `OrderItem`, add a `@property` named `line_total(self) -> float`
#   - Return `round(self.unit_price * self.quantity, 2)`
@dataclass
class OrderItem:
    # Replace `pass` with your fields and @property!
    name: str
    unit_price: float
    quantity: int = 1

    @property
    def line_total(self) -> float:
        return round(self.unit_price * self.quantity, 2)


# TODO 3: Sum `item.line_total` across a list of `OrderItem` objects
#   - Hint: `return round(sum(item.line_total for item in items), 2)`
def summarize_order(items: list[OrderItem]) -> float:
    # Your code here...
    return round(sum(item.line_total for item in items) ,2)


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 15: Clean Data Models (@dataclass) ===")

    try:
        coffee = OrderItem("Latte", 4.5, 3)
        cookie = OrderItem("Cookie", 2.25)  # Uses default quantity=1
        dataclass_ok = (
            coffee.name == "Latte"
            and coffee.quantity == 3
            and cookie.quantity == 1
        )
        prop_val = getattr(coffee, "line_total", None)
        if callable(prop_val):
            prop_val = "Forgot @property decorator!"
        total_val = summarize_order([coffee, cookie]) if isinstance(prop_val, float) else None
    except TypeError:
        dataclass_ok = False
        prop_val = None
        total_val = None

    checks = [
        ("TODO 1 (OrderItem @dataclass fields)", dataclass_ok, True),
        ("TODO 2 (coffee.line_total @property)", prop_val, 13.5),
        ("TODO 3 (summarize_order total)", total_val, 15.75),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
