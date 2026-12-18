# Practical 18: Personal Bookmark Database (`sqlite3` Basics)

Python ships with a full SQL database engine built right in: **`sqlite3`**! You don't need to install Postgres or run a database server—it saves everything into a single `.db` file (or `:memory:` for quick practice).

---

## Quick Cheat Sheet

### 1. Creating a Table & Inserting Rows Safely
**Golden Security Rule:** Never put variables into SQL using f-strings! Always use `?` placeholders and pass a tuple `(val1, val2)` as the second argument to `.execute(...)`:

```python
import sqlite3

conn = sqlite3.connect(":memory:")   # In-memory DB (or pass "bookmarks.db")

with conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            tag TEXT NOT NULL
        )
    """)

    # Safe ? placeholders!
    conn.execute(
        "INSERT INTO tasks (title, tag) VALUES (?, ?)",
        ("Learn SQLite", "python"),
    )
```

### 2. Querying Rows (`fetchall()`)
```python
cursor = conn.execute(
    "SELECT title, tag FROM tasks WHERE tag = ?",
    ("python",),     # Note the trailing comma for a 1-item tuple!
)
rows = cursor.fetchall()   # [("Learn SQLite", "python")]
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`init_db`)**: Run `CREATE TABLE IF NOT EXISTS bookmarks (...)` with columns `id`, `title`, `url`, and `tag`.
- **TODO 2 (`add_bookmark`)**: Insert `(title, url, tag)` into `bookmarks` using safe `?` placeholders inside `with conn:`.
- **TODO 3 (`get_bookmarks_by_tag`)**: Query `SELECT title, url FROM bookmarks WHERE tag = ? ORDER BY id ASC` and return `.fetchall()`.

---

## Run & Check Your Work

```powershell
py practice.py
```
