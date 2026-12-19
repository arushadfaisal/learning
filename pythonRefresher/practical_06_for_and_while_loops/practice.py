# PRACTICAL 06: Daily Step & Savings Tracker (for, enumerate & while)
# Run this file anytime to check your progress:
#   py practice.py

WEEKLY_STEPS = [8400, 12300, 10050, 6200, 15100, 9900, 11000]


# TODO 1: Count how many days met or beat the daily step goal
#   - Step A: Create a counter `hit_days = 0`
#   - Step B: Loop with `for steps in daily_steps:`
#   - Step C: If `steps >= goal`, add 1 to `hit_days` (`hit_days += 1`)
#   - Step D: Return `hit_days`
def count_goal_days(daily_steps, goal=10000):
    # Your code here...

    hit_days = 0

    for steps in daily_steps:
        if steps >= goal:
            hit_days += 1

    return hit_days


# TODO 2: Build a numbered leaderboard list using `enumerate`
#   - Example: ["Sara", "Liam"] -> ["#1: Sara", "#2: Liam"]
#   - Step A: Create an empty list `lines = []`
#   - Step B: Loop with `for rank, name in enumerate(players, start=1):`
#   - Step C: Append `f"#{rank}: {name}"` to `lines`
#   - Step D: Return `lines`
def format_leaderboard(players):
    # Your code here...

    lines = []

    for rank, name in enumerate(players, start = 1):
        lines.append(f"#{rank}: {name}")

    return lines


# TODO 3: Simulate weekly savings with a `while` loop
#   - Given `starting_balance`, `weekly_deposit`, and `target_amount`
#   - Keep adding `weekly_deposit` to `balance` while `balance < target_amount`
#   - Count how many weeks it takes and return `weeks`
#   - Example: start=20, deposit=30, target=100 -> Week 1 (50), Week 2 (80), Week 3 (110) -> returns 3
def weeks_to_reach_goal(starting_balance, weekly_deposit, target_amount):
    # Your code here...

    running_balance = starting_balance
    weeks = 0

    while (running_balance < target_amount):

        running_balance += weekly_deposit
        weeks += 1


    return weeks


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 06: Daily Step & Savings Tracker ===")

    checks = [
        ("TODO 1 (count_goal_days)", count_goal_days(WEEKLY_STEPS, 10000), 4),
        (
            "TODO 2 (format_leaderboard)",
            format_leaderboard(["Sara", "Liam", "Noah"]),
            ["#1: Sara", "#2: Liam", "#3: Noah"],
        ),
        ("TODO 3a (weeks_to_reach_goal)", weeks_to_reach_goal(20, 30, 100), 3),
        ("TODO 3b (already at target)", weeks_to_reach_goal(150, 25, 100), 0),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
