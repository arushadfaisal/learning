# PRACTICAL 16: Flexible Functions & Simple Decorators (*args, **kwargs & @decorator)
# Run this file anytime to check your progress:
#   py practice.py

from functools import wraps


# TODO 1: Accept any number of numeric arguments using `*numbers` and return their sum
#   - Example: sum_everything(10, 20, 5) -> 35
#   - Example: sum_everything() -> 0
def sum_everything(*numbers):
    # Your code here...

    total = 0

    for number in numbers:
        total += number

    return total


# TODO 2: Build a user dictionary combining required `username` with any `**extra_fields`
#   - Example: build_user_profile("alex", role="admin", active=True)
#              -> {"username": "alex", "role": "admin", "active": True}
#   - Hint: `return {"username": username, **extra_fields}`
def build_user_profile(username, **extra_fields):
    # Your code here...

    return {"username": username, **extra_fields}


# TODO 3: Complete the `@ensure_non_negative` decorator
#   - Inside `wrapper(*args, **kwargs)`:
#       Step A: Call `result = fn(*args, **kwargs)`
#       Step B: If `result < 0`, return `0`; otherwise return `result`
def ensure_non_negative(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        # Your code here...

        result = fn(*args, **kwargs)

        return (0 if result < 0 else result)

    return wrapper


@ensure_non_negative
def apply_coupon(price, discount):
    return price - discount


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 16: *args, **kwargs & Decorators ===")

    checks = [
        ("TODO 1a (sum 4 numbers)", sum_everything(5, 10, 15, 20), 50),
        ("TODO 1b (sum 0 numbers)", sum_everything(), 0),
        (
            "TODO 2 (build_user_profile **kwargs)",
            build_user_profile("alex", role="admin", country="MV"),
            {"username": "alex", "role": "admin", "country": "MV"},
        ),
        ("TODO 3a (decorator normal result)", apply_coupon(50, 15), 35),
        ("TODO 3b (decorator clamps negative to 0)", apply_coupon(20, 99), 0),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
