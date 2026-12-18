# Practical 12: Persistent Notes & Todo Saver (`pathlib`, Files & `json`)

Variables disappear as soon as your script finishes running. To save data permanently on disk, Python gives you **`pathlib.Path`**, the **`with open(...)`** block (which automatically closes files for you!), and the built-in **`json`** module.

---

## Quick Cheat Sheet

### 1. Reading & Writing Text Files (`pathlib.Path` / `with open`)
```python
from pathlib import Path

note_path = Path("notes.txt")

# Write UTF-8 text safely (closes file automatically when indented block ends!):
with open(note_path, "w", encoding="utf-8") as file:
    file.write("Buy milk\nWalk dog\n")

# Read it back:
with open(note_path, "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file]   # ["Buy milk", "Walk dog"]
```

### 2. Saving & Loading JSON (`json.dump` / `json.load`)
```python
import json

todos = [{"task": "Learn Python", "done": True}]

# Save Python list/dict -> pretty JSON file:
with open("todos.json", "w", encoding="utf-8") as file:
    json.dump(todos, file, indent=2)

# Load JSON file -> Python list/dict:
with open("todos.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`save_and_read_lines`)**: Write each item from `lines` onto its own line in `file_path`, then read the file back and return non-empty stripped lines.
- **TODO 2 (`save_todos_json`)**: Save `todos` into `json_path` using `json.dump(todos, file, indent=2)`.
- **TODO 3 (`load_todos_json`)**: Load and return the list from `json_path`—and if the file does not exist yet (`FileNotFoundError`), safely return `[]`!

---

## Run & Check Your Work

```powershell
py practice.py
```
