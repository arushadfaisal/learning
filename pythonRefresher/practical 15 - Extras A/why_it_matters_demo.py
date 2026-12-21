# PRACTICAL 15 — EXTRAS A: Live Demo ("Why Do These Actually Matter?")
# Run this script to SEE the real-world bugs that @dataclass and @property prevent:
#   py why_it_matters_demo.py

from dataclasses import asdict, dataclass


def section(title: str) -> None:
    print(f"\n{'=' * 65}")
    print(f"  {title}")
    print("=" * 65)


# =====================================================================
# EXPERIMENT 1: Raw Dictionary Typo Bug vs. @dataclass Guardrail
# =====================================================================
section("1. Raw Dictionary Silent Bug vs. @dataclass")

# With a raw dict, a tiny typo silently creates a brand-new key!
cart_dict = {"name": "Latte", "unit_price": 4.50, "quantity": 1}
cart_dict["quantty"] = 4  # <-- TYPO! Python does NOT warn you at all!
dict_total = cart_dict["unit_price"] * cart_dict["quantity"]
print(f"[Dict]      Updated 'quantty'=4, but total is still: ${dict_total:.2f} (WRONG!)")
print(f"[Dict]      Look at the messy dict now: {cart_dict}")


@dataclass
class OrderItem:
    name: str
    unit_price: float
    quantity: int = 1


try:
    bad_item = OrderItem(name="Latte", unit_price=4.50, quantty=4)  # type: ignore[call-arg]
except TypeError as err:
    print(f"[Dataclass] Caught the typo IMMEDIATELY -> TypeError: {err}")


# =====================================================================
# EXPERIMENT 2: Plain Class vs. @dataclass (Logging & == Comparison)
# =====================================================================
section("2. Plain Class vs. @dataclass (print & == Equality)")


class PlainBooking:
    def __init__(self, guest: str, nights: int):
        self.guest = guest
        self.nights = nights


@dataclass
class SmartBooking:
    guest: str
    nights: int


p1 = PlainBooking("Maya", 3)
p2 = PlainBooking("Maya", 3)
print(f"[Plain class] print(p1) -> {p1}")
print(f"[Plain class] p1 == p2  -> {p1 == p2}  (False! Compares memory address, not data!)")

s1 = SmartBooking("Maya", 3)
s2 = SmartBooking("Maya", 3)
print(f"[Dataclass]   print(s1) -> {s1}")
print(f"[Dataclass]   s1 == s2  -> {s1 == s2}   (True! Compares actual field values!)")
print(f"[Dataclass]   Duplicate check (s2 in [s1]) -> {s2 in [s1]}")


# =====================================================================
# EXPERIMENT 3: The Stale Data Bug vs. Live @property
# =====================================================================
section("3. Stale Stored Total vs. Live @property")


class StaleInvoice:
    """Stores total once in __init__ — breaks as soon as quantity changes!"""

    def __init__(self, item: str, price: float, qty: int):
        self.item = item
        self.price = price
        self.qty = qty
        self.total = round(price * qty, 2)  # Frozen snapshot!


@dataclass
class LiveInvoice:
    """Computes total on demand via @property — ALWAYS accurate!"""

    item: str
    price: float
    qty: int

    @property
    def total(self) -> float:
        return round(self.price * self.qty, 2)


stale = StaleInvoice("Headphones", 50.0, 1)
live = LiveInvoice("Headphones", 50.0, 1)

print(f"Start (qty=1) -> StaleInvoice: ${stale.total:.2f} | LiveInvoice: ${live.total:.2f}")

# Customer changes quantity from 1 to 4 in their cart:
stale.qty = 4
live.qty = 4

print(f"After qty=4   -> StaleInvoice: ${stale.total:.2f} (STALE BUG!) | LiveInvoice: ${live.total:.2f} (ALWAYS FRESH!)")

# Bonus: @property is also read-only by default!
try:
    live.total = 0.01  # type: ignore[misc]
except AttributeError as err:
    print(f"Read-only guard -> Trying `live.total = 0.01` blocked: {err}")


# =====================================================================
# EXPERIMENT 4: Bonus Real-World Patterns (@setter & asdict for JSON)
# =====================================================================
section("4. Bonus: @property + @setter Guard & asdict() for APIs")


class Product:
    """Callers still use `p.price` like a normal variable, but validation runs silently!"""

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price  # Calls the @price.setter below!

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError(f"Price cannot be negative (got {value})")
        self._price = round(value, 2)


mug = Product("Coffee Mug", 12.5)
print(f"[Setter] Valid price read like a normal field: mug.price = {mug.price}")
try:
    mug.price = -5.0
except ValueError as err:
    print(f"[Setter] Blocked invalid update `mug.price = -5.0` -> ValueError: {err}")

# Turning a @dataclass into a plain dict for JSON APIs or saving to disk:
print(f"[asdict] Ready for json.dumps -> {asdict(live)}")
