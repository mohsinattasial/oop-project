"""Regression coverage for the shares displayed by the Streamlit calculator."""
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import MagicMock, patch


APP = Path(__file__).resolve().parents[1] / "streamlit_cloud" / "app.py"


class BillSplitTests(unittest.TestCase):
    def displayed_shares(self, total, days):
        ui = MagicMock()
        ui.columns.return_value = [MagicMock(), MagicMock()]
        ui.button.return_value = True
        ui.number_input.return_value = total
        ui.text_area.return_value = "\n".join(
            f"Flatmate {i}, {stay}" for i, stay in enumerate(days)
        )
        with patch.dict(sys.modules, {"streamlit": ui}):
            runpy.run_path(str(APP))
        ui.dataframe.assert_called_once()
        rows = ui.dataframe.call_args.args[0]
        return [row["Share (PKR)"] for row in rows]

    def test_three_paisa_for_five_equal_stays(self):
        self.assertEqual(self.displayed_shares(0.03, [1] * 5), [0.01, 0.01, 0.01, 0, 0])

    def test_one_paisa_goes_to_the_largest_remainder(self):
        self.assertEqual(self.displayed_shares(0.01, [4, 3, 3]), [0.01, 0, 0])

    def test_example_bill_splits_by_days(self):
        self.assertEqual(self.displayed_shares(6000, [30, 20, 10]), [3000, 2000, 1000])

    def test_half_paisa_totals_round_to_the_nearest_even_paisa(self):
        for amount, expected in [(1.015, 1.02), (1.225, 1.22)]:
            with self.subTest(amount=amount):
                self.assertEqual(self.displayed_shares(amount, [1]), [expected])
