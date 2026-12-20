import unittest
from unittest.mock import patch

from tools import semantic_coverage as coverage


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(semantic_id=sid, state="VERIFIED", action="verified")
                     for sid in coverage.REQUIRED]

    def test_no_double_counting(self):
        data = coverage.report(self.rows)
        targets = coverage.read("semantic/targets.json").values()
        unique = {(t["block"], t["rule"]) for t in targets if t["rule"]}
        self.assertEqual(data["totals"]["verified"], len(unique))
        for group in (data["acts"].values(), data["blocks"]):
            for key in ("encoded", "verified"):
                self.assertEqual(sum(x[key] for x in group), data["totals"][key])
        self.assertIn("pilot-cc", {b["block"] for b in data["blocks"]})

    def test_requires_complete_fresh_run(self):
        for bad in [self.rows[:-1], self.rows + self.rows[:1],
                    [dict(self.rows[0], action="skipped")] + self.rows[1:],
                    [dict(self.rows[0], state="REFUTED")] + self.rows[1:]]:
            with self.assertRaises(ValueError):
                coverage.report(bad)

    def test_invalid_mapping_and_pin(self):
        read = coverage.read
        for path in ("semantic/targets.json", "semantic/bindings.json"):
            data = read(path)
            if isinstance(data, list):
                data[0]["sources"].pop()
            else:
                next(iter(data.values()))["rule"] = "UNKNOWN"
            with patch.object(coverage, "read", lambda p: data if p == path else read(p)):
                with self.assertRaises(ValueError):
                    coverage.report(self.rows)
