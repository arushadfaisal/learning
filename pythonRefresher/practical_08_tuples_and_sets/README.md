# Practical 08: Event Guest List Deduplicator (Tuples, Unpacking & Sets)

Besides `list` and `dict`, Python has two super-handy collections you'll see everywhere:
- **`tuple` `(a, b)`**: A fixed, unchangeable pair/group—perfect for returning multiple values from a function and unpacking them cleanly!
- **`set` `{a, b}`**: A collection of **unique** items—instant duplicate removal and instant overlap comparisons!

---

## Quick Cheat Sheet

### 1. Tuples & Unpacking
```python
user_record = ("Sara", "Designer", 95000)

# Unpack straight into named variables!
name, role, salary = user_record

# Returning 2+ values from a function returns a tuple automatically:
def min_and_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = min_and_max([10, 4, 25])   # lowest=4, highest=25
```

### 2. Sets (Unique Items & Overlap Operators)
```python
rsvps = ["a@test.com", "b@test.com", "a@test.com"]
unique_emails = set(rsvps)    # {"a@test.com", "b@test.com"}

day1 = {"Sara", "Liam", "Noah"}
day2 = {"Liam", "Emma"}

both_days   = day1 & day2     # {"Liam"}           (Intersection: in BOTH)
only_day1   = day1 - day2     # {"Sara", "Noah"}   (Difference: in day1 but NOT day2)
all_guests  = day1 | day2     # {"Sara", "Liam", "Noah", "Emma"} (Union: everyone)
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`get_score_bounds`)**: Return a `(lowest, highest)` tuple using Python's built-in `min(scores)` and `max(scores)` (or `(0, 0)` if empty).
- **TODO 2 (`format_staff_badges`)**: Loop through `(name, department)` tuples, unpacking each pair right in the `for` loop (`for name, dept in staff_tuples:`)!
- **TODO 3 (`analyze_attendance`)**: Use `set` operators (`&` and `-`) to find guests who attended **both** days and guests who attended **only Day 1**.

---

## Run & Check Your Work

```powershell
py practice.py
```
