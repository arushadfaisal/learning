# Practical 02: Username & Email Cleaner (String Methods & Slicing)

User input from web forms is almost always messy—extra spaces, random capital letters, or long numbers that need masking. Python's built-in string tools make cleaning text effortless.

---

## Quick Cheat Sheet

### 1. Handy String Methods
Strings in Python are **immutable** (methods return a *new* string rather than changing the original):

```python
raw = "  Arushad Faisal  "
clean = raw.strip()                  # "Arushad Faisal" (trims outer spaces)
lower = clean.lower()                # "arushad faisal"
handle = lower.replace(" ", "_")     # "arushad_faisal"

# You can chain them together!
handle = raw.strip().lower().replace(" ", "_")
```

### 2. Splitting Strings
```python
email = "alex@company.com"
parts = email.split("@")     # ["alex", "company.com"]
domain = parts[1]            # "company.com"
```

### 3. Indexing & Slicing (`text[start:stop]`)
Python lets you count from the **end** of a string using negative numbers!

```python
card = "4111222233339876"
first_char = card[0]         # "4"
last_char  = card[-1]        # "6"
first_four = card[:4]        # "4111" (from start up to index 4)
last_four  = card[-4:]       # "9876" (last 4 characters!)
```

---

## Your Mission (`practice.py`)

- **TODO 1 (`clean_username`)**: Trim outer spaces, make lowercase, and replace spaces `" "` with underscores `"_"`.
- **TODO 2 (`extract_email_domain`)**: Trim spaces, lowercase the email, split on `"@"`, and return just the domain part (`"company.com"`).
- **TODO 3 (`mask_card_number`)**: Grab the last 4 digits using `card_number[-4:]` and return `"****-****-****-9876"`.

---

## Run & Check Your Work

```powershell
py practice.py
```
