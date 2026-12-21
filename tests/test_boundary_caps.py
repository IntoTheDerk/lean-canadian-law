"""Check how tools/boundary.py exercises caps on differences."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import boundary  # noqa: E402


class CapTests(unittest.TestCase):
    def generate(self, diff):
        rule = {"id": "cap", "provision": "1",
                "formula": {"lesser": [{"lit": "1000"}, diff]}}
        lines, report = boundary.generate([rule], "Probe")
        return lines, report["rules"]["cap"]

    def test_equal_baselines_hide_cap_shift(self):
        diff = {"sub": [{"var": "later"}, {"var": "prior"}]}
        lines, report = self.generate(diff)
        self.assertEqual(report["cases"], 3)
        self.assertTrue(report["comparators"][0]["shift_discriminated"])
        case = next(line for line in lines if "boundary_cap_2 " in line)
        self.assertIn(boundary.amount_lit(1000), case)

    def test_do_not_add_a_case_for_an_inert_shift(self):
        total = {"add": [{"var": "x"}, {"var": "y"}]}
        _, report = self.generate({"sub": [total, total]})
        self.assertEqual(report["cases"], 2)
        self.assertTrue(report["comparators"][0]["shift_inert_on_sample"])


if __name__ == "__main__":
    unittest.main()
