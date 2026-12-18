# PRACTICAL 20: Mini Capstone — Personal Expense Tracker
# Run this file anytime to check your progress:
#   py practice.py

import json
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Expense:
    title: str
    category: str
    amount: float


class ExpenseTracker:
    def __init__(self):
        self.expenses: list[Expense] = []

    # TODO 1: Validate and add a new Expense to `self.expenses`
    #   - Step A: Strip spaces from `title`; if empty, `raise ValueError("Title is required")`
    #   - Step B: If `amount <= 0`, `raise ValueError("Amount must be positive")`
    #   - Step C: Normalize `category = category.strip().lower()`
    #   - Step D: Create `item = Expense(clean_title, clean_category, round(float(amount), 2))`
    #   - Step E: Append `item` to `self.expenses` and return `item`
    def add_expense(self, title: str, category: str, amount: float) -> Expense:
        # Your code here...
        return None  # type: ignore

    # TODO 2: Return a `{category: total_amount}` dictionary across all expenses
    #   - Sum amounts per `expense.category` (round each category total to 2 decimals)
    def totals_by_category(self) -> dict[str, float]:
        # Your code here...
        return {}

    # TODO 3: Return the top `n` largest `Expense` items ordered from highest `amount` to lowest
    #   - Hint: `sorted(self.expenses, key=lambda e: e.amount, reverse=True)[:n]`
    def top_expenses(self, n: int = 3) -> list[Expense]:
        # Your code here...
        return []

    # TODO 4a: Save `self.expenses` to `json_path`
    #   - Convert each `Expense` to a dict using `[asdict(e) for e in self.expenses]`
    #   - Write to `json_path` (`encoding="utf-8"`) with `json.dump(data, file, indent=2)`
    def save_to_json(self, json_path: Path) -> None:
        # Your code here...
        pass

    # TODO 4b: Load expenses from `json_path` into a new `ExpenseTracker`
    #   - Create `tracker = ExpenseTracker()`
    #   - Try opening `json_path` and loading raw dicts with `json.load(file)`
    #   - Reconstruct `tracker.expenses = [Expense(**row) for row in raw_list]`
    #   - If `FileNotFoundError`, just return the empty `tracker`!
    @classmethod
    def load_from_json(cls, json_path: Path) -> "ExpenseTracker":
        # Your code here...
        return cls()


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 20: Personal Expense Tracker Capstone ===")

    tracker = ExpenseTracker()
    added = tracker.add_expense("  Lunch Bowl ", "Food", 14.5)
    tracker.add_expense("Bus Pass", "Transport", 25.0)
    tracker.add_expense("Groceries", "food", 42.25)
    tracker.add_expense("Flight Ticket", "Travel", 310.0)

    bad_rejected = False
    try:
        tracker.add_expense("", "Food", -10)
    except ValueError:
        bad_rejected = True

    top_two_titles = [e.title for e in tracker.top_expenses(2) if e is not None]

    with tempfile.TemporaryDirectory() as tmp:
        save_path = Path(tmp) / "expenses.json"
        missing_path = Path(tmp) / "missing.json"
        tracker.save_to_json(save_path)
        reloaded = ExpenseTracker.load_from_json(save_path)
        empty_loaded = ExpenseTracker.load_from_json(missing_path)

    checks = [
        (
            "TODO 1a (add_expense cleans & appends)",
            added == Expense("Lunch Bowl", "food", 14.5) and len(tracker.expenses) == 4,
            True,
        ),
        ("TODO 1b (rejects empty/negative expense)", bad_rejected, True),
        (
            "TODO 2 (totals_by_category)",
            tracker.totals_by_category(),
            {"food": 56.75, "transport": 25.0, "travel": 310.0},
        ),
        ("TODO 3 (top 2 largest expenses)", top_two_titles, ["Flight Ticket", "Groceries"]),
        (
            "TODO 4 (save & reload JSON persistence)",
            len(reloaded.expenses) == 4
            and reloaded.expenses[0] == Expense("Lunch Bowl", "food", 14.5)
            and len(empty_loaded.expenses) == 0,
            True,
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
