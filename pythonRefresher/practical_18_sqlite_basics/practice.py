# PRACTICAL 18: Personal Bookmark Database (sqlite3 Basics)
# Run this file anytime to check your progress:
#   py practice.py

import sqlite3


# TODO 1: Create the `bookmarks` table if it does not exist yet
#   - Columns:
#       id INTEGER PRIMARY KEY AUTOINCREMENT
#       title TEXT NOT NULL
#       url TEXT NOT NULL
#       tag TEXT NOT NULL
def init_db(conn):
    # Your code here...
    pass


# TODO 2: Insert a new bookmark row safely using `?` placeholders
#   - Use `with conn:` so SQLite commits the transaction automatically
#   - Execute: `"INSERT INTO bookmarks (title, url, tag) VALUES (?, ?, ?)"`
#     with `(title, url, tag)`
def add_bookmark(conn, title, url, tag):
    # Your code here...
    pass


# TODO 3: Fetch `(title, url)` tuples matching a given `tag`
#   - Execute: `"SELECT title, url FROM bookmarks WHERE tag = ? ORDER BY id ASC"`
#     passing `(tag,)` (remember the comma in a 1-item tuple!)
#   - Return `cursor.fetchall()`
def get_bookmarks_by_tag(conn, tag):
    # Your code here...
    return None


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 18: Personal Bookmark Database (SQLite) ===")

    connection = sqlite3.connect(":memory:")
    try:
        init_db(connection)
        table_check = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='bookmarks'"
        ).fetchone()
        table_exists = table_check is not None

        if table_exists:
            add_bookmark(connection, "Python Docs", "https://docs.python.org", "python")
            add_bookmark(connection, "MDN Web Docs", "https://developer.mozilla.org", "web")
            add_bookmark(connection, "Real Python", "https://realpython.com", "python")
            count_row = connection.execute("SELECT COUNT(*) FROM bookmarks").fetchone()
            row_count = count_row[0] if count_row else 0
            py_links = get_bookmarks_by_tag(connection, "python")
        else:
            row_count = 0
            py_links = None
    finally:
        connection.close()

    checks = [
        ("TODO 1 (bookmarks table created)", table_exists, True),
        ("TODO 2 (3 bookmarks inserted)", row_count, 3),
        (
            "TODO 3 (filter bookmarks by 'python' tag)",
            py_links,
            [
                ("Python Docs", "https://docs.python.org"),
                ("Real Python", "https://realpython.com"),
            ],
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
