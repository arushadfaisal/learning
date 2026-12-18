# Practical 06: Daily Step & Savings Tracker (`for` Loops, `enumerate` & `while`)

Loops let you repeat an action for every item in a list—or keep repeating until a goal is reached. Python's `for` loop reads almost like plain English!

---

## Quick Cheat Sheet

### 1. Looping Over a List (`for item in items:`)
```python
prices = [10, 20, 30]
total = 0

for price in prices:
    total += price       # Same as: total = total + price
```

### 2. Looping With Numbers (`enumerate`)
Need both the **position number** (`1, 2, 3...`) and the **item**? Use `enumerate(..., start=1)` instead of manual `i = 0` counters!

```python
runners = ["Sara", "Liam", "Noah"]

for rank, name in enumerate(runners, start=1):
    print(f"{rank}. {name}")
# 1. Sara
# 2. Liam
# 3. Noah
```

### 3. `while` Loops (Repeat Until a Condition Changes)
```python
balance = 0
weeks = 0

while balance < 100:
    balance += 25
    weeks += 1
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`count_goal_days`)**: Loop through `daily_steps` and count how many days reached `>= goal` (default `10000`).
- **TODO 2 (`format_leaderboard`)**: Use `enumerate(players, start=1)` to build a list of strings like `["#1: Sara", "#2: Liam"]`.
- **TODO 3 (`weeks_to_reach_goal`)**: Use a `while` loop to add `weekly_deposit` to `current_savings` until it reaches `>= target_amount`, returning how many weeks it took!

---

## Run & Check Your Work

```powershell
py practice.py
```
