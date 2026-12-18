# PRACTICAL 03: Movie Ticket & Shipping Rules (if, elif, else)
# Run this file anytime to check your progress:
#   py practice.py


# TODO 1: Return the movie ticket price based on `age`
#   - If `age < 12`  -> return 8
#   - Elif `age >= 65` -> return 10
#   - Else           -> return 15
def get_ticket_price(age):

    if (age < 12):
        return 8
    elif (age >= 65):
        return 10
    else:
        return 15
    


# TODO 2: Calculate shipping cost using `or`
#   - Shipping is FREE (return 0) if `is_vip` is True OR `order_total >= 50`
#   - Otherwise return 7
def shipping_cost(order_total, is_vip):
    # Your code here...

    if ((is_vip)or(order_total>=50)):
        return 0
    else:
        return 7



# TODO 3: Rate a password as "Weak", "Medium", or "Strong"
#   - Step A: If `len(password) < 8`, return "Weak"
#   - Step B: If length is >= 8 AND ("@" in password or "#" in password), return "Strong"
#   - Step C: Otherwise return "Medium"
def check_password_strength(password):

    rating = 0

    if len(password) < 8:
        return "Weak"
    elif ("@" in  password or "#" in password):
        return "Strong"
    else:
        return "Medium"



# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 03: Movie Ticket & Shipping Rules ===")

    checks = [
        ("TODO 1a (child age 9)", get_ticket_price(9), 8),
        ("TODO 1b (adult age 30)", get_ticket_price(30), 15),
        ("TODO 1c (senior age 70)", get_ticket_price(70), 10),
        ("TODO 2a (VIP small order)", shipping_cost(12, True), 0),
        ("TODO 2b (non-VIP $60 order)", shipping_cost(60, False), 0),
        ("TODO 2c (non-VIP $25 order)", shipping_cost(25, False), 7),
        ("TODO 3a (short password)", check_password_strength("abc#1"), "Weak"),
        ("TODO 3b (no symbol)", check_password_strength("superlongpass"), "Medium"),
        ("TODO 3c (long + symbol)", check_password_strength("python#2026"), "Strong"),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
