# PRACTICAL 13: Invite Codes, Date Countdowns & Tag Counter (Standard Library)
# Run this file anytime to check your progress:
#   py practice.py

import random
from collections import Counter
from datetime import date

SAFE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


# TODO 1: Generate an invite code of length `length` using `SAFE_ALPHABET`
#   - Step A: Pick `length` random characters with `random.choices(SAFE_ALPHABET, k=length)`
#   - Step B: Join the list into a single string with `"".join(...)` and return it
def generate_invite_code(length=6):
    # Your code here...

    code = random.choices(SAFE_ALPHABET, k=length)
    final_list = "".join(code)

    return final_list


# TODO 2: Return how many days remain from `today_iso` until `target_iso`
#   - Example: today_iso="2026-12-18", target_iso="2026-12-31" -> 13
#   - Step A: Convert both strings using `date.fromisoformat(...)`
#   - Step B: Subtract `target_date - today_date` and return `.days`
def days_until(today_iso, target_iso):
    # Your code here...

    today = date.fromisoformat(today_iso)
    target = date.fromisoformat(target_iso)
    difference = target - today

    return difference.days


# TODO 3: Find the top `k` most used hashtags (case-insensitive)
#   - Step A: Normalize tags to lowercase: `lower_tags = [t.lower() for t in tags]`
#   - Step B: Use `Counter(lower_tags).most_common(k)` and return the result
def top_hashtags(tags, k=2):
    # Your code here...

    lower_tags = [t.lower() for t in tags]
    count = Counter(lower_tags).most_common(k)

    return count


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 13: Standard Library Batteries ===")

    random.seed(42)
    code = generate_invite_code(6)
    code_valid = (
        isinstance(code, str)
        and len(code) == 6
        and all(ch in SAFE_ALPHABET for ch in code)
    )

    checks = [
        ("TODO 1 (6-char invite code)", code_valid, True),
        ("TODO 2 (days_until New Year)", days_until("2026-12-18", "2026-12-31"), 13),
        (
            "TODO 3 (top 2 hashtags)",
            top_hashtags(["#Python", "#React", "#python", "#AI", "#REACT", "#python"], k=2),
            [("#python", 3), ("#react", 2)],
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
