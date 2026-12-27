import math
import unittest

from streamlit_cloud.billing import amount_to_paisa


class AmountToPaisaTests(unittest.TestCase):
    def test_converts_normal_amount(self):
        self.assertEqual(amount_to_paisa(12.34), 1234)

    def test_accepts_zero(self):
        self.assertEqual(amount_to_paisa(0), 0)

    def test_rejects_negative_amount(self):
        with self.assertRaisesRegex(ValueError, "non-negative"):
            amount_to_paisa(-0.01)

    def test_rejects_non_finite_amounts(self):
        for value in (math.inf, -math.inf, math.nan):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "finite"):
                    amount_to_paisa(value)

    def test_rejects_amount_whose_paisa_conversion_overflows(self):
        with self.assertRaisesRegex(ValueError, "too large"):
            amount_to_paisa(1e307)


if __name__ == "__main__":
    unittest.main()
