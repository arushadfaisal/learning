# PRACTICAL 11: Crash-Proof Input Parser (try, except & raise)
# Run this file anytime to check your progress:
#   py practice.py


# TODO 1: Convert `text` to an `int` safely without crashing
#   - Inside `try:`, `return int(text)`
#   - Inside `except (ValueError, TypeError):`, `return default`
def safe_parse_int(text, default=0):
    # Your code here...

    try:
        return int(text)
    except (ValueError, TypeError):
        return default



# TODO 2: Calculate the average of `numbers`, catching `ZeroDivisionError`
#   - Inside `try:`, compute `avg = sum(numbers) / len(numbers)` and `return round(avg, 2)`
#   - Inside `except ZeroDivisionError:`, `return 0.0`
def safe_average(numbers):
    # Your code here...

    try:
        avg = sum(numbers) / len(numbers)
        return round(avg, 2)
    except ZeroDivisionError:
        return 0.0


# TODO 3: Validate a bank withdrawal and `raise ValueError(...)` on invalid requests
#   - If `amount <= 0`      -> `raise ValueError("Amount must be positive")`
#   - If `amount > balance` -> `raise ValueError("Insufficient funds")`
#   - Otherwise             -> `return balance - amount`
def withdraw_money(balance, amount):
    # Your code here...

    if (amount <= 0):
        raise ValueError("Amount must be positive")
    elif (amount > balance):
        raise ValueError("Insufficient funds")
    else:
        return balance - amount



# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 11: Crash-Proof Input Parser ===")

    def _check_raises(fn, *args):
        try:
            fn(*args)
            return "Did NOT raise ValueError"
        except ValueError as err:
            return str(err)

    checks = [
        ("TODO 1a (valid int '42')", safe_parse_int("42"), 42),
        ("TODO 1b (bad int 'hello')", safe_parse_int("hello", default=-1), -1),
        ("TODO 2a (average [10, 20, 30])", safe_average([10, 20, 30]), 20.0),
        ("TODO 2b (empty list [])", safe_average([]), 0.0),
        ("TODO 3a (valid withdrawal)", withdraw_money(100, 35), 65),
        ("TODO 3b (negative withdrawal)", _check_raises(withdraw_money, 100, -5), "Amount must be positive"),
        ("TODO 3c (overdraft withdrawal)", _check_raises(withdraw_money, 50, 80), "Insufficient funds"),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
