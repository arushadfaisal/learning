# PRACTICAL 12: Persistent Notes & Todo Saver (Files & JSON)
# Run this file anytime to check your progress:
#   py practice.py

import json
import tempfile
from pathlib import Path


# TODO 1: Write `lines` to `file_path` (one per line) and read them back stripped
#   - Step A: Open `file_path` with `open(file_path, "w", encoding="utf-8")`
#             and write each line + "\n"
#   - Step B: Open `file_path` with `open(file_path, "r", encoding="utf-8")`
#             and return `[line.strip() for line in file if line.strip()]`
def save_and_read_lines(file_path, lines):
    # Your code here...

    with open(file_path, "w", encoding="utf-8") as f:

        for line in lines:
            f.write(line + "\n")

    with open(file_path, "r", encoding="utf-8") as f:

        return [line.strip() for line in f if line.strip()]
    
    return None


# TODO 2: Save a list of todo dictionaries to `json_path` as pretty JSON
#   - Open `json_path` in `"w"` mode with `encoding="utf-8"`
#   - Call `json.dump(todos, file, indent=2)`
#   - Return `True` when done
def save_todos_json(json_path, todos):
    # Your code here...

    with open(json_path, "w", encoding="utf-8") as file:

        json.dump(todos, file, indent=2)

    return True


# TODO 3: Load todos from `json_path` (returning `[]` if the file doesn't exist!)
#   - Inside `try:`, open `json_path` in `"r"` mode (`encoding="utf-8"`) and `return json.load(file)`
#   - Inside `except FileNotFoundError:`, `return []`
def load_todos_json(json_path):
    # Your code here...

    try:
        with open(json_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    return None


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 12: Persistent Notes & Todo Saver ===")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        txt_file = tmp_dir / "shopping.txt"
        json_file = tmp_dir / "todos.json"
        missing_file = tmp_dir / "does_not_exist.json"

        sample_todos = [
            {"id": 1, "title": "Finish Practical 12", "done": True},
            {"id": 2, "title": "Take a coffee break", "done": False},
        ]

        saved_ok = save_todos_json(json_file, sample_todos)

        checks = [
            (
                "TODO 1 (save_and_read_lines)",
                save_and_read_lines(txt_file, ["Apples", "Bananas", "Coffee"]),
                ["Apples", "Bananas", "Coffee"],
            ),
            ("TODO 2 (save_todos_json)", saved_ok and json_file.exists(), True),
            ("TODO 3a (load existing JSON)", load_todos_json(json_file), sample_todos),
            ("TODO 3b (load missing JSON safely)", load_todos_json(missing_file), []),
        ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
