# PRACTICAL 15 — EXTRAS A: Real-World Booking Engine (@dataclass, @property & Type Hints)
#
# Tip: Run `py why_it_matters_demo.py` first to see the bugs these tools prevent!
# Run this file anytime to check your progress:
#   py practice.py

from dataclasses import dataclass


# TODO 1: Complete the `RoomBooking` dataclass with typed fields + validation:
#   Fields (in this exact order):
#     - `guest_name: str`
#     - `nightly_rate: float`
#     - `nights: int`
#     - `discount_percent: float = 0.0`
#     - `cleaning_fee: float = 35.0`
#
#   Validation inside `def __post_init__(self) -> None:`:
#     - Raise `ValueError` if `self.nights < 1`
#     - Raise `ValueError` if `self.nightly_rate < 0`
#     - Raise `ValueError` if `not (0 <= self.discount_percent <= 100)`
#
# TODO 2: Inside `RoomBooking`, add 3 live `@property` attributes (no stale data!):
#     - `room_subtotal(self) -> float`:
#         Return `round(self.nightly_rate * self.nights, 2)`
#     - `final_total(self) -> float`:
#         Apply `self.discount_percent` to `self.room_subtotal`, then add `self.cleaning_fee`.
#         Hint: `round(self.room_subtotal * (1 - self.discount_percent / 100) + self.cleaning_fee, 2)`
#     - `is_long_stay(self) -> bool`:
#         Return `True` if `self.nights >= 7`, otherwise `False`
@dataclass
class RoomBooking:
    # Replace `pass` with your fields, __post_init__, and @property methods!
    guest_name: str
    nightly_rate: float
    nights: int
    discount_percent: float = 0.0
    cleaning_fee: float = 35

    def __post_init__(self) -> None:
        if self.nights < 1:
            raise ValueError("Nights must be greater than or equal to 1")
        if self.nightly_rate < 0:
            raise ValueError("Nightly rate should be greater than 0")
        if not (0 <= self.discount_percent <= 100):
            raise ValueError("Discount percentage should be between 0 and 100")


    @property
    def room_subtotal(self) -> float:
        return round(self.nightly_rate * self.nights, 2)

    @property
    def final_total(self) -> float:
        return round(self.room_subtotal * (1 - self.discount_percent/100) + self.cleaning_fee, 2)

    @property
    def is_long_stay(self) -> bool:
        return self.nights >= 7



# TODO 3: Prevent accidental double-bookings using @dataclass's automatic `==`!
#   - Return `True` if `candidate` matches any booking already inside `existing`, else `False`.
#   - Hint: Because `RoomBooking` is a `@dataclass`, Python compares field values automatically,
#     so `return candidate in existing` works out of the box!
def is_duplicate_booking(existing: list[RoomBooking], candidate: RoomBooking) -> bool:
    # Your code here...
    return candidate in existing


# TODO 4: Build a clean revenue summary from a typed list of `RoomBooking` objects.
#   - Return a dict with these exact 3 keys:
#       "booking_count":   total number of bookings (int)
#       "total_revenue":   sum of `b.final_total` across all bookings, rounded to 2 decimals (float)
#       "long_stay_count": number of bookings where `b.is_long_stay` is True (int)
#   - Make sure it works for an empty list `[]` too (returns count 0, revenue 0.0, long stays 0)!
def summarize_bookings(bookings: list[RoomBooking]) -> dict[str, int | float]:
    # Your code here...

    booking_count = 0
    total_revenue = 0.0
    long_stay_count = 0

    for booking in bookings:
        booking_count += 1
        total_revenue += booking.final_total
        if booking.is_long_stay:
            long_stay_count += 1

    myDict = {
        "booking_count" : booking_count,
        "total_revenue" : round(total_revenue, 2),
        "long_stay_count" : long_stay_count,
    }

    return myDict


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 15 (Extras A): Real-World Booking Engine ===")

    # Check 1a & 1b: Dataclass fields, defaults, and __post_init__ validation
    fields_ok = False
    validation_ok = False
    live_props_ok = False
    readonly_ok = False
    duplicate_ok = None
    summary_val = None
    empty_summary_val = None

    try:
        maya = RoomBooking("Maya", 120.0, 3)
        fields_ok = (
            maya.guest_name == "Maya"
            and maya.nightly_rate == 120.0
            and maya.nights == 3
            and maya.discount_percent == 0.0
            and maya.cleaning_fee == 35.0
        )
    except Exception:
        maya = None
        fields_ok = False

    if fields_ok:
        # Test validation guardrails in __post_init__
        rejected_bad_nights = False
        rejected_bad_rate = False
        rejected_bad_discount = False
        try:
            RoomBooking("Bad Nights", 100.0, 0)
        except ValueError:
            rejected_bad_nights = True
        try:
            RoomBooking("Bad Rate", -10.0, 2)
        except ValueError:
            rejected_bad_rate = True
        try:
            RoomBooking("Bad Discount", 100.0, 2, discount_percent=150.0)
        except ValueError:
            rejected_bad_discount = True
        validation_ok = rejected_bad_nights and rejected_bad_rate and rejected_bad_discount

        # Test live @property calculation + mutation (NO stale data!)
        sub = getattr(maya, "room_subtotal", None)
        tot = getattr(maya, "final_total", None)
        long_stay = getattr(maya, "is_long_stay", None)

        if callable(sub) or callable(tot) or callable(long_stay):
            live_props_ok = "Forgot @property decorator!"
        elif sub == 360.0 and tot == 395.0 and long_stay is False:
            # Now simulate guest extending their stay & applying a 10% promo code!
            maya.nights = 7
            maya.discount_percent = 10.0
            # Expected: subtotal = 840.0, 10% off = 756.0, + 35.0 cleaning = 791.0, is_long_stay = True
            live_props_ok = (
                maya.room_subtotal == 840.0
                and maya.final_total == 791.0
                and maya.is_long_stay is True
            )

        # Test read-only protection on @property
        if live_props_ok is True:
            try:
                maya.final_total = 1.0  # type: ignore[misc]
                readonly_ok = False
            except AttributeError:
                readonly_ok = True

        # Test TODO 3: Duplicate detection via automatic dataclass equality
        b1 = RoomBooking("Ali", 95.0, 2)
        b2 = RoomBooking("Sara", 150.0, 8, discount_percent=15.0)
        same_as_b1 = RoomBooking("Ali", 95.0, 2)  # Different object in memory, SAME values!
        brand_new = RoomBooking("Ali", 95.0, 4)

        dup_true = is_duplicate_booking([b1, b2], same_as_b1)
        dup_false = is_duplicate_booking([b1, b2], brand_new)
        if dup_true is not None and dup_false is not None:
            duplicate_ok = (dup_true is True) and (dup_false is False)

        # Test TODO 4: Revenue summary using typed RoomBooking list
        if live_props_ok is True:
            summary_val = summarize_bookings([b1, b2])
            empty_summary_val = summarize_bookings([])

    expected_summary = {
        "booking_count": 2,
        "total_revenue": 1280.0,  # Ali: 190 + 35 = 225.0; Sara: 1200 * 0.85 + 35 = 1055.0
        "long_stay_count": 1,
    }
    expected_empty = {
        "booking_count": 0,
        "total_revenue": 0.0,
        "long_stay_count": 0,
    }

    checks = [
        ("TODO 1a (RoomBooking @dataclass fields & defaults)", fields_ok, True),
        ("TODO 1b (__post_init__ blocks invalid values)", validation_ok, True),
        ("TODO 2a (@property stays fresh after nights/discount change)", live_props_ok, True),
        ("TODO 2b (@property final_total is read-only)", readonly_ok, True),
        ("TODO 3  (is_duplicate_booking uses dataclass ==)", duplicate_ok, True),
        ("TODO 4a (summarize_bookings revenue report)", summary_val, expected_summary),
        ("TODO 4b (summarize_bookings handles empty list)", empty_summary_val, expected_empty),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
