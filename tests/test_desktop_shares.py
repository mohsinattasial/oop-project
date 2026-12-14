"""Check the amounts printed by the desktop calculator without opening a window."""
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import MagicMock, patch


class DesktopShareTests(unittest.TestCase):
    def displayed_shares(self, bill, days):
        with patch.dict(sys.modules, {"tkinter": MagicMock()}):
            app = runpy.run_path(str(Path(__file__).resolve().parents[1] / "main.py"))
        app["amount_entry"].get.return_value = bill
        for index, stay in enumerate(days):
            app["flatmates"].append(app["Flatmate"](str(index), stay))

        app["calculate_split"]()
        output = "".join(call.args[1] for call in app["result_box"].insert.call_args_list)
        return [line.split(" pays: Rs ")[1] for line in output.splitlines() if " pays: Rs " in line]

    def test_equal_stays_share_a_hundred_rupees_to_the_last_paisa(self):
        self.assertEqual(self.displayed_shares("100", [1, 1, 1]), ["33.34", "33.33", "33.33"])

    def test_bill_smaller_than_number_of_flatmates(self):
        self.assertEqual(self.displayed_shares("0.02", [1, 1, 1]), ["0.01", "0.01", "0.00"])

    def test_largest_remainder_can_belong_to_a_later_flatmate(self):
        self.assertEqual(self.displayed_shares("0.01", [1, 4, 2]), ["0.00", "0.01", "0.00"])
