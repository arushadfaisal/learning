# Practical 20: Mini Capstone — Personal Expense Tracker

Congratulations on reaching **Practical 20**! Let's combine everything you've learned—**`@dataclass`**, **validation (`raise ValueError`)**, **dictionaries**, **list comprehensions & `sorted()`**, and **JSON file persistence**—into one clean, real-world **Personal Expense Tracker**!

---

## What You're Combining

| Skill | Where You Learned It | How You'll Use It Here |
| :--- | :--- | :--- |
| `@dataclass` & Type Hints | Practical 15 | Defining the `Expense` model (`title`, `category`, `amount`) |
| Validation & `ValueError` | Practical 11 | Rejecting empty titles or `amount <= 0` in `add_expense` |
| Dictionaries & `.get()` | Practical 07 | Grouping total spending per category (`totals_by_category`) |
| Comprehensions & `sorted()` | Practicals 09–10 | Finding top expenses (`top_expenses`) |
| `json.dump` / `json.load` | Practical 12 | Saving and reloading your `ExpenseTracker` to/from a `.json` file! |

---

## Your Mission (`practice.py`)

Complete the 4 guided `TODO`s on `ExpenseTracker`:

- **TODO 1 (`add_expense`)**: Validate `title.strip()` is not empty and `amount > 0` (raising `ValueError` if invalid), append a new `Expense(clean_title, category.strip().lower(), round(amount, 2))` to `self.expenses`, and return it.
- **TODO 2 (`totals_by_category`)**: Loop over `self.expenses` and return a dictionary like `{"food": 32.5, "transport": 15.0}` rounded to 2 decimal places.
- **TODO 3 (`top_expenses`)**: Sort `self.expenses` by `e.amount` descending (`reverse=True`) using `sorted(..., key=lambda e: e.amount, reverse=True)` and slice `[:n]`.
- **TODO 4 (`save_to_json` & `load_from_json`)**: Convert `Expense` objects to plain dicts with `asdict(e)` when saving JSON, and reconstruct `Expense(**item)` objects when loading JSON (returning an empty tracker if the file doesn't exist yet!).

---

## Run & Check Your Work

```powershell
py practice.py
```
