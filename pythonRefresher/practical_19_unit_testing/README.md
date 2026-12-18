# Practical 19: Writing Your First Automated Tests (`unittest`)

Up until now, the Self-Check Runner at the bottom of each file tested your code for you. Now let's peek behind the curtain and write **your own automated unit tests** using Python's built-in `unittest` module!

---

## Quick Cheat Sheet

### 1. Writing a `unittest.TestCase`
Every test method name **must start with `test_`**:

```python
import unittest

class TestMathHelpers(unittest.TestCase):
    def test_normal_discount(self):
        # Check that two values match:
        self.assertEqual(apply_discount(100, 20), 80.0)

    def test_negative_discount_raises_error(self):
        # Check that invalid input raises ValueError!
        with self.assertRaises(ValueError):
            apply_discount(100, -10)
```

### 2. The 3 Kinds of Cases Every Good Developer Tests
1. **Happy Path**: Normal expected inputs (`apply_discount(100, 20) -> 80.0`).
2. **Edge / Boundary Cases**: Zero price (`0`), `0%` discount, or `100%` discount (`0.0`).
3. **Error Cases**: Invalid inputs (`-5%` or `150%` discount) raising `ValueError`.

---

## Your Mission (`practice.py`)

We've already written `calculate_discounted_price(price, percent_off)` at the top of `practice.py`. Your job is to fill in the **3 unit test methods** inside `TestDiscountCalculator`:

- **TODO 1 (`test_standard_discount`)**: Assert that `calculate_discounted_price(200, 25)` equals `150.0`.
- **TODO 2 (`test_boundary_discounts`)**: Assert both `0%` off (`calculate_discounted_price(50, 0) == 50.0`) and `100%` off (`calculate_discounted_price(50, 100) == 0.0`).
- **TODO 3 (`test_invalid_inputs_raise_value_error`)**: Use `with self.assertRaises(ValueError):` to verify that `percent_off = -10`, `percent_off = 120`, and `price = -5` each raise `ValueError`!

---

## Run & Check Your Work

```powershell
py practice.py
```
