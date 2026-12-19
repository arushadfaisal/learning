# PRACTICAL 08: Event Guest List Deduplicator (Tuples, Unpacking & Sets)
# Run this file anytime to check your progress:
#   py practice.py


# TODO 1: Return the (lowest, highest) score as a 2-item tuple
#   - If `len(scores) == 0`, return `(0, 0)`
#   - Otherwise return `(min(scores), max(scores))`
def get_score_bounds(scores):
    # Your code here...

    if len(scores) == 0:
        return (0, 0)
    else:
        return (min(scores), max(scores))


# TODO 2: Unpack (name, department) tuples into badge strings
#   - `staff_tuples` looks like: [("Sara", "Design"), ("Liam", "Backend")]
#   - Loop with tuple unpacking: `for name, dept in staff_tuples:`
#   - Build and return a list of strings like: ["Sara (Design)", "Liam (Backend)"]
def format_staff_badges(staff_tuples):
    # Your code here...

    staff_list = []

    for name, dept in staff_tuples:
        staff_list.append(f"{name} ({dept})")

    return staff_list


# TODO 3: Compare Day 1 and Day 2 guest lists using `set` math
#   - Step A: Convert `day1_guests` and `day2_guests` into sets: `s1 = set(day1_guests)`, `s2 = set(day2_guests)`
#   - Step B: Find guests in BOTH days (`s1 & s2`) and sort them with `sorted(...)`
#   - Step C: Find guests ONLY in Day 1 (`s1 - s2`) and sort them with `sorted(...)`
#   - Step D: Return `{"both_days": ..., "only_day1": ...}`
def analyze_attendance(day1_guests, day2_guests):
    # Your code here...

    s1 = set(day1_guests)
    s2 = set(day2_guests)

    both_days = sorted(s1 & s2)
    only_day1 = sorted(s1 - s2)

    return {"both_days": both_days, "only_day1": only_day1}


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 08: Event Guest List Deduplicator ===")

    checks = [
        ("TODO 1a (score bounds)", get_score_bounds([72, 95, 64, 88]), (64, 95)),
        ("TODO 1b (empty scores)", get_score_bounds([]), (0, 0)),
        (
            "TODO 2 (tuple unpacking)",
            format_staff_badges([("Sara", "Design"), ("Liam", "Backend")]),
            ["Sara (Design)", "Liam (Backend)"],
        ),
        (
            "TODO 3 (set attendance)",
            analyze_attendance(
                ["Sara", "Liam", "Noah", "Sara"],
                ["Liam", "Emma", "Liam"],
            ),
            {"both_days": ["Liam"], "only_day1": ["Noah", "Sara"]},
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
