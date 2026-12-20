import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import tomllib
import unittest

from tools.semantics import v2


class MigrationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "proof"
        v2.prepare(self.project)
        self.semantic = self.project / "semantic"
        self.manifest = self.semantic / "bindings.json"
        self.revision = (v2.ROOT / "docs/source-commit.txt").read_text().strip()[:7]

    def test_reject_missing_and_unresolved_inputs(self):
        records = v2.read(self.manifest)
        for change in ({"dependencies": ["external"]}, {"assumptions": ["untested"]},
                       {"domain": {"a": "restricted"}}, {"interpretation_bundle_id": "unknown"},
                       {"sources": records[0]["sources"][:-1]}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.manifest.write_text(json.dumps([dict(records[0], **change)] + records[1:]))
                v2.resolve(self.semantic, self.revision)
        self.manifest.write_text(json.dumps(records[:-1]))
        with self.assertRaises(ValueError):
            v2.resolve(self.semantic, self.revision)

    def test_interpretation_text_and_identity_are_pinned(self):
        path = next((self.semantic / "interpretations").glob("*.json"))
        duplicate = path.with_name("duplicate.json")
        shutil.copyfile(path, duplicate)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            v2.resolve(self.semantic, self.revision)
        duplicate.unlink()
        bundle = v2.read(path)
        bundle["spans"][0]["text"] += " changed"
        path.write_text(json.dumps(bundle))
        with self.assertRaisesRegex(ValueError, "changed interpretation"):
            v2.resolve(self.semantic, self.revision)
        ledger = self.semantic / "bundles/contexts.json"
        data = v2.read(ledger)
        for item in data.values():
            if item["bundle"] == bundle["interpretation_bundle_id"]:
                item["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        ledger.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "invalid source span"):
            v2.resolve(self.semantic, self.revision)

    def test_incomplete_checker_package(self):
        with self.assertRaisesRegex(ValueError, "missing Semantica binding schema"):
            v2.check_schema(self.project)

    def test_reject_stale_workspace(self):
        v2.check_inputs(self.project)
        self.manifest.write_text("[]")
        with self.assertRaisesRegex(ValueError, "stale workspace"):
            v2.check_inputs(self.project)

    def test_isolated_workspace_and_protocol_pins(self):
        self.assertFalse((self.semantic / "certificates").exists())
        config = tomllib.loads((self.project / "semantica.toml").read_text())
        dep = config["dependency"]["semantica"]
        pin = dep["commit"]
        workflow = (v2.ROOT / ".github/workflows/semantic-checks.yml").read_text()
        self.assertRegex(pin, "^[0-9a-f]{40}$")
        self.assertIn("semantica-check@" + pin, workflow)
        self.assertIn(f'semantica-ref: "{pin}"', workflow)
        self.assertEqual(dep["envelope_protocol"], "semantica-certificate-envelope/2")
        self.assertEqual(dep["leanproof_protocol"], "semantica-leanproof/2")
        for b in v2.read(self.manifest):
            self.assertEqual(b["project_revision"], config["project"]["revision"])
            for s in b["sources"]:
                path = (self.semantic / "sources" / s["source_id"] /
                        s["revision"] / (s["language"] + ".txt"))
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), s["sha256"])
