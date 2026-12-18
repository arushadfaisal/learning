# Python Refresher Lab — From Zero to Confident (20 Guided Practicals)

Welcome to your **Python Mastery Lab**! Just like your `dataFetching` and `beautifulTables` labs, every practical gives you a quick **Cheat Sheet (`README.md`)** and a **Guided Starter File (`practice.py`)** with step-by-step `# TODO` instructions and an instant self-checker built right in.

---

## Quick Start (How to Work Through Each Practical)

1. Open a practical folder (start with `practical_01_variables_and_fstrings`).
2. Read its short **`README.md`** Cheat Sheet (takes ~2 minutes—no prior Python memory required!).
3. Open **`practice.py`** and fill in `# TODO 1`, `# TODO 2`, and `# TODO 3`.
4. Run the file with Python (`py`) to get instant `[PASS]` / `[TODO]` feedback:

```powershell
py practical_01_variables_and_fstrings/practice.py
```

*(Note: On your Windows setup, use **`py`** instead of `python` to launch Python 3.14!)*

---

## Python vs. JavaScript — 60-Second Cheat Sheet

Since you already use JavaScript/React in your other learning folders, here are the 6 biggest everyday differences:

| Concept | JavaScript | Python |
| :--- | :--- | :--- |
| **Variables** | `const userPrice = 4.5;` | `user_price = 4.5` *(no `const`/`let`, no `;`)* |
| **Booleans & Empty** | `true`, `false`, `null` | `True`, `False`, `None` *(capitalized!)* |
| **Blocks & `else if`** | `if (x > 5) { ... } else if { ... }` | `if x > 5:` + **4-space indent** + `elif ...:` |
| **Logic Operators** | `&&`, `\|\|`, `!` | `and`, `or`, `not` |
| **Template Strings** | `` `Hello ${name}` `` | `f"Hello {name}"` |
| **Length & Dict Read** | `arr.length`, `obj.price` | `len(arr)`, `menu["price"]` or `menu.get("price")` |

---

## Your 20 Practicals Roadmap

### Stage 1: First Steps — Variables, Strings, Decisions & Functions
- [ ] **01 — Coffee Receipt Builder** (`practical_01_variables_and_fstrings`) — Variables, math, `f"..."` & `:.2f` decimals
- [ ] **02 — Username & Email Cleaner** (`practical_02_strings_and_cleaning`) — `.strip()`, `.lower()`, `.replace()`, `.split()`, slicing `[-4:]`
- [ ] **03 — Movie Ticket & Shipping Rules** (`practical_03_if_elif_else`) — `if` / `elif` / `else`, indentation, `and` / `or`, `len()`, `in`
- [ ] **04 — Tip Splitter & Converter Functions** (`practical_04_functions_basics`) — `def`, default parameters, keyword arguments, helper calls

### Stage 2: Lists, Loops & Core Collections
- [ ] **05 — Music Playlist Manager** (`practical_05_lists_basics`) — `list`, `.append()`, `.insert()`, `.remove()`, slicing `[:3]`
- [ ] **06 — Daily Step & Savings Tracker** (`practical_06_for_and_while_loops`) — `for` loops, `enumerate(..., start=1)`, `while` loops
- [ ] **07 — Cafe Menu & Vote Counter** (`practical_07_dictionaries`) — `dict`, `.get()` safe lookups, `.items()`, counting frequencies
- [ ] **08 — Event Guest List Deduplicator** (`practical_08_tuples_and_sets`) — `tuple` unpacking, returning `(min, max)`, `set` overlap (`&`, `-`)

### Stage 3: Clean, Pythonic Everyday Patterns
- [ ] **09 — Storefront Filter & Transformer** (`practical_09_list_comprehensions`) — List & dict comprehensions (Python's `.map()` & `.filter()`)
- [ ] **10 — Leaderboard & Product Sorter** (`practical_10_sorting_and_lambdas`) — `sorted()`, `key=lambda`, `max()`, `any()`, `all()`
- [ ] **11 — Crash-Proof Input Parser** (`practical_11_error_handling`) — `try` / `except` specific errors & `raise ValueError(...)`
- [ ] **12 — Persistent Notes & Todo Saver** (`practical_12_files_and_json`) — `pathlib.Path`, `with open(...)`, `json.dump()` & `json.load()`

### Stage 4: Standard Library Batteries, Classes & Modern Python
- [ ] **13 — Invite Codes, Dates & Tag Counter** (`practical_13_modules_and_stdlib`) — `import`, `random.choices`, `datetime.date`, `Counter`
- [ ] **14 — Digital Wallet Class** (`practical_14_classes_basics`) — `class`, `__init__`, `self`, methods & `__str__`
- [ ] **15 — Clean Data Models** (`practical_15_dataclasses_and_properties`) — `@dataclass`, readable type hints & `@property`
- [ ] **16 — Flexible Functions & Simple Decorators** (`practical_16_args_kwargs_decorators`) — `*args`, `**kwargs` & your first `@decorator`

### Stage 5: Real-World Data, Databases, Testing & Mini-Project
- [ ] **17 — Memory-Friendly CSV Sales Reader** (`practical_17_generators_and_csv`) — `csv.DictReader` & streaming rows lazily with `yield`
- [ ] **18 — Personal Bookmark Database** (`practical_18_sqlite_basics`) — Built-in `sqlite3`: `CREATE TABLE`, safe `?` `INSERT`, `SELECT`
- [ ] **19 — Writing Your First Automated Tests** (`practical_19_unit_testing`) — `unittest.TestCase`, `assertEqual`, `assertRaises`
- [ ] **20 — Mini Capstone: Personal Expense Tracker** (`practical_20_mini_project_expense_tracker`) — Combine `@dataclass`, validation, dicts, sorting & JSON persistence!
