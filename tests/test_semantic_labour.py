import hashlib
import tomllib
import unittest

from tools.semantics import labour, v2
from tools.semantic_coverage import report


class LabourTests(unittest.TestCase):
    def test_rule_rendering_and_coverage(self):
        for path, expected in labour.render().items():
            self.assertEqual(path.read_text(), expected)
        rows = [dict(semantic_id=s, state="VERIFIED", action="verified") for s in v2.REQUIRED]
        data = report(rows)
        self.assertEqual(data["acts"]["Canada Labour Code (L-2)"], dict(encoded=4, verified=4))
        checks = [c for c in data["checks"] if c["block"] == "clc-termination"]
        self.assertEqual(len(checks), 4)
        self.assertTrue(all(c["rule"] == c["semantic_id"].removeprefix("calaw-").upper()
                            for c in checks))

    def test_pinned_modules(self):
        vendor = v2.ROOT / "vendor"
        manifest = v2.read(vendor / "lawlib.json")
        config = tomllib.loads((v2.ROOT / "semantica.toml").read_text())
        self.assertEqual(manifest["commit"], config["dependency"]["semantica"]["commit"])
        files = {str(p.relative_to(vendor)): hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in vendor.rglob("*.lean")}
        self.assertEqual(files, manifest["files"])
