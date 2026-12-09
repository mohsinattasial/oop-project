"""Exercise the desktop Reset button without opening a Tk window."""
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import MagicMock, patch


class ResetTests(unittest.TestCase):
    def test_reset_clears_bill_and_pending_flatmate(self):
        tk = MagicMock()
        tk.END = "end"
        tk.Entry.side_effect = lambda *args, **kwargs: MagicMock()
        with patch.dict(sys.modules, {"tkinter": tk}):
            app = runpy.run_path(str(Path(__file__).resolve().parents[1] / "main.py"))

        app["flatmates"].append(app["Flatmate"]("Ali", 2))
        buttons = {call.kwargs["text"]: call.kwargs["command"]
                   for call in tk.Button.call_args_list}
        buttons["Reset"]()

        self.assertEqual(app["flatmates"], [])
        for field in ("amount_entry", "name_entry", "days_entry", "listbox"):
            with self.subTest(field=field):
                app[field].delete.assert_called_once_with(0, "end")
        app["result_box"].delete.assert_called_once_with("1.0", "end")
