import contextlib
import io
import json
import os
from pathlib import Path
import unittest
from unittest.mock import mock_open, patch

from tools import semantic_ci_verdict as verdict


class VerdictTests(unittest.TestCase):
    def setUp(self):
        bindings = json.loads(Path("semantic/bindings.json").read_text())
        self.rows = [{"semantic_id": b["semantic_id"], "state": "VERIFIED"} for b in bindings]
        self.assertEqual({row["semantic_id"] for row in self.rows}, verdict.REQUIRED)

    def check(self, rows, expected):
        data = json.dumps({"bindings": rows})
        with patch.dict(os.environ, GITHUB_STEP_SUMMARY=""), patch(
            "builtins.open", mock_open(read_data=data)
        ), contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(verdict.main(), expected)
        return output.getvalue()

    def test_all_required(self):
        self.check(self.rows, 0)
        self.check(self.rows + self.rows[:1], 1)
        self.check([None], 1)
        for i, row in enumerate(self.rows):
            rest = self.rows[:i] + self.rows[i + 1:]
            self.assertIn("missing", self.check(rest, 1))
            for state in ("REFUTED", "INSUFFICIENT", "UNSUPPORTED", None):
                output = self.check(rest + [dict(row, state=state)], 1)
                self.assertEqual("FAIL: REFUTED" in output, state == "REFUTED")
