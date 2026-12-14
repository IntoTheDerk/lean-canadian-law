#!/usr/bin/env python3
"""Tests for the provinces table in tools/make_readme_status.py."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

README = """# T

<!-- blocks-status:start -->
old
<!-- blocks-status:end -->

<!-- provinces:start -->
old
<!-- provinces:end -->
"""


def _run(jurisdictions):
    """Run the script on a scratch copy and return the README it writes."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "tools").mkdir()
        (root / "docs").mkdir()
        shutil.copy(REPO_ROOT / "tools" / "make_readme_status.py", root / "tools")
        (root / "README.md").write_text(README, encoding="utf-8")
        (root / "docs" / "rules-blocks.json").write_text(
            json.dumps({"blocks": [{"status": "done"}]}), encoding="utf-8"
        )
        (root / "docs" / "jurisdictions-status.json").write_text(
            json.dumps({"jurisdictions": jurisdictions}), encoding="utf-8"
        )
        subprocess.run(
            [sys.executable, str(root / "tools" / "make_readme_status.py")],
            check=True,
            capture_output=True,
        )
        return (root / "README.md").read_text(encoding="utf-8")


class ProvincesTable(unittest.TestCase):
    def test_link_defaults_to_the_maintainer_account(self):
        out = _run([{"name": "A", "repo": "lean-a-law", "repo_exists": True, "status": "Done"}])
        self.assertIn("| A | [lean-a-law](https://github.com/richardsondx/lean-a-law) | Done |", out)

    def test_owner_field_changes_the_link_account(self):
        out = _run([{"name": "B", "repo": "lean-b-law", "owner": "someone",
                     "repo_exists": True, "status": "Pilot"}])
        self.assertIn("| B | [lean-b-law](https://github.com/someone/lean-b-law) | Pilot |", out)

    def test_no_link_when_the_repo_does_not_exist(self):
        out = _run([{"name": "C", "repo": "lean-c-law", "owner": "someone",
                     "repo_exists": False, "status": "Not started"}])
        self.assertIn("| C | lean-c-law | Not started |", out)


if __name__ == "__main__":
    unittest.main()
