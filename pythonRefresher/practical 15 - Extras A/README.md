# Practical 15 — Extras A: Real-World Use Cases of `@dataclass`, `@property` & Type Hints

If Practical 15 felt a little abstract—*"Why didn't I just use a dictionary or a normal class? Why bother with `@property`?"*—that is a **completely normal** feeling! Small examples hide the real problems these tools were built to solve.

This extra lab shows you **where these tools actually save you from real bugs** in apps, APIs, and business logic.

---

## 1. Why `@dataclass`? (vs. Dictionaries & Plain Classes)

Imagine you are building an app with orders, users, or hotel bookings. You have 3 ways to store one booking:

| Approach | Looks Like | What Goes Wrong in Real Apps |
| :--- | :--- | :--- |
| **Plain `dict`** | `{"guest": "Maya", "rate": 120, "nights": 3}` | **Silent typo bugs!** Writing `booking["nghts"] = 5` does NOT crash—it silently creates a wrong key while your code keeps reading the old `3`. No autocomplete either! |
| **Plain `class`** *(Practical 14)* | `class Booking: def __init__(self, ...): ...` | **Boilerplate & surprises:** You have to write `self.x = x` over and over, `print(b)` prints useless `<Booking object at 0x000...>`, and `Booking("Maya", 120, 3) == Booking("Maya", 120, 3)` is **`False`** unless you hand-write `__eq__`! |
| **`@dataclass`** *(Practical 15)* | `@dataclass class RoomBooking: ...` | **Best of all worlds:** Zero `__init__` boilerplate, clean `print()` logs, automatic `==` value comparison, IDE autocomplete, and immediate error on typos! |

> **JavaScript / TypeScript mental model:** A `@dataclass` is like combining a **TypeScript `interface`** (strict field names + types) with an **auto-generated JS `class`** that also gives you clean `console.log` output and deep value comparison for free.

### Where you see `@dataclass` in real Python projects:
- **Database rows & API payloads** (`User`, `Product`, `Invoice`, `RoomBooking`)
- **App configuration objects** (`DatabaseConfig`, `EmailSettings`)
- **Duplicate detection & unit tests** (because `expected == actual` compares *values*, not memory addresses!)
- **JSON export** using `from dataclasses import asdict` (you'll use this in Practical 20!)

---

## 2. Why `@property`? (vs. Storing a Field or Writing a Regular Method)

This is the #1 question learners ask: *"Why write `@property def final_total(self):` instead of just computing `self.final_total = ...` once in `__init__`?"*

### Real-World Reason #1: **No Stale Data Bugs!** (Most Important)
Suppose a booking starts at **3 nights** (`$395`). Later, the guest extends their stay to **7 nights** (`booking.nights = 7`) and applies a **10% promo code** (`booking.discount_percent = 10.0`).
- If `final_total` was saved as a normal variable in `__init__`, it would stay stuck at **`$395`** — now your app undercharges the guest!
- With **`@property`**, `booking.final_total` recalculates on the spot from the current fields—just like a **spreadsheet formula (`=B2*C2`)** or **derived values in React** (instead of duplicating state in `useState`).

### Real-World Reason #2: **Read-Only Protection**
Nobody should be able to do `booking.final_total = 1.00` and bypass pricing rules. A `@property` (without a setter) is **read-only**—trying to overwrite it raises an `AttributeError` immediately.

### Real-World Reason #3: **Clean Vocabulary & Future-Proofing**
- Use **normal methods** (`wallet.spend(10)`, `booking.cancel()`) for **actions** that *do* something or *change* state.
- Use **`@property`** (`booking.final_total`, `booking.is_long_stay`, `user.full_name`) for **facts/attributes** calculated from the object's data.
- Bonus: If an attribute like `product.price` starts as a plain field and months later you need to add validation ("price can't be negative!"), you can switch it to `@property` + `@price.setter` without breaking any code that reads `product.price` or writes `product.price = 25`!

---

## 3. Why Type Hints (`name: str`, `bookings: list[RoomBooking] -> ...`)?

Python doesn't crash at runtime if you pass the wrong type to a normal function—so why write type hints?

1. **`@dataclass` literally needs them!** Without `: str` / `: float`, `@dataclass` ignores the line and won't add it to `__init__`.
2. **IDE Autocomplete & Early Catching:** When a function says `def summarize_bookings(bookings: list[RoomBooking])`, typing `b.` inside your loop immediately pops up `.guest_name`, `.final_total`, `.is_long_stay`—and warns you if you mistype a field name before running the code.
3. **Human Readability:** `def summarize(items)` leaves you guessing *"list of dicts? strings? numbers?"*. `def summarize(bookings: list[RoomBooking]) -> dict[str, int | float]` tells the whole story in one line.
4. **Modern Python Frameworks Rely on Them:** Libraries like **FastAPI** and **Pydantic** read these exact type hints to auto-validate incoming web API JSON and generate API docs.

---

## Quick Cheat Sheet for This Extra Practice

### 1. `@dataclass` + `__post_init__` Validation
`__post_init__` runs automatically right after `@dataclass`'s generated `__init__`. Real apps use it to block bad data at the front door!

```python
from dataclasses import dataclass

@dataclass
class Ticket:
    event: str
    price: float
    seats: int = 1

    def __post_init__(self) -> None:
        if self.seats < 1:
            raise ValueError("seats must be at least 1")
        if self.price < 0:
            raise ValueError("price cannot be negative")
```

### 2. Live `@property` Depending on Another `@property`
Properties can cleanly reuse other properties!

```python
@dataclass
class Ticket:
    event: str
    price: float
    seats: int = 1
    discount_percent: float = 0.0

    @property
    def subtotal(self) -> float:
        return round(self.price * self.seats, 2)

    @property
    def total(self) -> float:
        return round(self.subtotal * (1 - self.discount_percent / 100), 2)
```

### 3. Free Value Equality (`==` and `in`)
Because `@dataclass` writes `__eq__` for you, checking if a matching object already exists in a list is just one line:

```python
t1 = Ticket("Concert", 50.0, 2)
t2 = Ticket("Concert", 50.0, 2)

print(t1 == t2)        # True! (Same field values)
print(t2 in [t1])      # True! (Great for duplicate-submission checks!)
```

---

## Step 1: Run the Live "Why It Matters" Demo First!

Before coding, run the demo script to watch real dict/class/stale-data bugs happen live—and see how `@dataclass` and `@property` prevent them:

```powershell
py why_it_matters_demo.py
```

---

## Step 2: Your Mission (`practice.py` — Hotel Stay Booking Engine)

Open `practice.py` and complete the 4 real-world `# TODO`s:

- **TODO 1 (`RoomBooking` `@dataclass` + `__post_init__`)**:
  - Add typed fields:
    - `guest_name: str`
    - `nightly_rate: float`
    - `nights: int`
    - `discount_percent: float = 0.0`
    - `cleaning_fee: float = 35.0`
  - Add `__post_init__(self) -> None` to raise `ValueError` if `self.nights < 1`, `self.nightly_rate < 0`, or `not (0 <= self.discount_percent <= 100)`.
- **TODO 2 (Live `@property` Computed Attributes)**:
  - `room_subtotal` -> `round(self.nightly_rate * self.nights, 2)`
  - `final_total` -> `round(self.room_subtotal * (1 - self.discount_percent / 100) + self.cleaning_fee, 2)`
  - `is_long_stay` -> `self.nights >= 7`
- **TODO 3 (`is_duplicate_booking`)**:
  - Given `existing: list[RoomBooking]` and `candidate: RoomBooking`, return `True` if an identical booking is already in `existing` (using dataclass value equality!).
- **TODO 4 (`summarize_bookings`)**:
  - Given `bookings: list[RoomBooking]`, return a summary dictionary:
    ```python
    {
        "booking_count": ...,
        "total_revenue": ...,
        "long_stay_count": ...,
    }
    ```

---

## Run & Check Your Work

```powershell
py practice.py
```
