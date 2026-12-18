# PRACTICAL 19: Writing Your First Automated Tests (unittest)
# Run this file anytime to check your progress:
#   py practice.py

import unittest


# Function under test (already implemented for you — do not modify!)
def calculate_discounted_price(price: float, percent_off: float) -> float:
    if price < 0:
        raise ValueError("Price cannot be negative")
    if percent_off < 0 or percent_off > 100:
        raise ValueError("Discount percent must be between 0 and 100")
    return round(price * (1 - percent_off / 100), 2)


class TestDiscountCalculator(unittest.TestCase):
    # TODO 1: Test the normal happy path
    #   - Use `self.assertEqual(...)` to check that:
    #     `calculate_discounted_price(200, 25)` equals `150.0`
    def test_standard_discount(self):
        # Replace self.fail(...) with your self.assertEqual(...) check!
        self.fail("TODO 1 not written yet")

    # TODO 2: Test boundary edge cases (0% off and 100% off)
    #   - Check `calculate_discounted_price(50, 0)` equals `50.0`
    #   - Check `calculate_discounted_price(50, 100)` equals `0.0`
    def test_boundary_discounts(self):
        self.fail("TODO 2 not written yet")

    # TODO 3: Test invalid inputs using `with self.assertRaises(ValueError):`
    #   - Verify `calculate_discounted_price(100, -10)` raises `ValueError`
    #   - Verify `calculate_discounted_price(100, 120)` raises `ValueError`
    #   - Verify `calculate_discounted_price(-5, 10)` raises `ValueError`
    def test_invalid_inputs_raise_value_error(self):
        self.fail("TODO 3 not written yet")


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 19: Automated Unit Testing ===\n")
    unittest.main(verbosity=2)
