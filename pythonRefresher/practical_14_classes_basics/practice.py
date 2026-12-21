# PRACTICAL 14: Digital Wallet Class (class, __init__, self & __str__)
# Run this file anytime to check your progress:
#   py practice.py


class Wallet:
    # TODO 1: Initialize `self.owner` and `self.balance`
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self.balance = balance
        pass

    # TODO 2a: Add `amount` to `self.balance` (only when `amount > 0`) and return `self.balance`
    def deposit(self, amount):
        if amount > 0 : self.balance += amount 

        return self.balance

    # TODO 2b: Spend money safely
    #   - If `amount <= 0`, return `False`
    #   - If `amount <= self.balance`, subtract `amount` from `self.balance` and return `True`
    #   - Otherwise (not enough money!), do NOT change `self.balance` and return `False`
    def spend(self, amount):
        if amount <= 0 : 
            return False
        elif amount <= self.balance : 
            self.balance -= amount
            return True
        else: 
            return False

    # TODO 3: Return a friendly string like: "Alex's Wallet: $45.50"
    def __str__(self):
        
        return f"Alex's Wallet: ${self.balance:.2f}"


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 14: Digital Wallet Class ===")

    w = Wallet("Alex", 50.0)
    init_ok = getattr(w, "owner", None) == "Alex" and getattr(w, "balance", None) == 50.0

    after_deposit = w.deposit(25.5) if init_ok else None
    bought_lunch = w.spend(30.0) if init_ok else None
    bought_laptop = w.spend(999.0) if init_ok else None

    checks = [
        ("TODO 1 (__init__ attributes)", init_ok, True),
        ("TODO 2a (deposit $25.50 -> 75.5)", after_deposit, 75.5),
        ("TODO 2b (spend $30.00 -> True)", bought_lunch, True),
        ("TODO 2c (overspend $999 -> False)", bought_laptop, False),
        ("TODO 3 (str(wallet) display)", str(w) if init_ok else "", "Alex's Wallet: $45.50"),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
