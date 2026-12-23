"""The New Brunswick exception is confined to the reviewed owner revisions."""
import base64
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import regional_merges as merges


class NewBrunswickModelRound(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "docs/nb-model-review-evidence").mkdir(parents=True)
        self.key = "nb-2011-c-179"
        self.head = "a" * 40
        self.merge = "b" * 40
        self.raw = {"text": b"text", "rules": b"rules"}
        self.policy = {self.key: {"rules": self.head}}
        (self.root / "docs/nb-model-round.json").write_text(json.dumps(self.policy))
        self.report = {
            "block": self.key,
            "requested_model": "google/gemini-2.5-flash-lite",
            "returned_model": "google/gemini-2.5-flash-lite",
            "review": {"rules": {"verdict": "PASS"}},
            "draft_sha256": {
                k + (".md" if k == "text" else ".lean"): hashlib.sha256(v).hexdigest()
                for k, v in self.raw.items()
            },
        }
        (self.root / "docs/nb-model-review-evidence" / (self.key + ".json")).write_text(
            json.dumps(self.report)
        )
        self.pr = {"head": {"sha": self.head}, "merge_commit_sha": self.merge,
                   "user": {"id": 812376}, "merged_by": {"id": 812376}}
        self.files = [{"status": "added", "filename": f"contributions/{self.key}/rules.lean"}]
        self.patch = patch.object(merges, "__file__", str(self.root / "tools/regional_merges.py"))
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def get(self, path):
        layer = path.split("/")[-1].split(".")[0].split("?")[0]
        return {"type": "file", "encoding": "base64",
                "content": base64.b64encode(self.raw[layer]).decode()}

    def approved(self, full="richardsondx/lean-new-brunswick-law", reviews=None):
        return merges.nb_model_round(self.get, full, self.pr, self.key, "rules",
                                     self.files, reviews or [])

    def test_exact_revision(self):
        self.assertTrue(self.approved())

    def test_wrong_owner_or_head(self):
        self.pr["merged_by"]["id"] = 1
        self.assertFalse(self.approved())
        self.pr["merged_by"]["id"] = 812376
        self.pr["head"]["sha"] = "c" * 40
        self.assertFalse(self.approved())

    def test_wrong_repo_or_review(self):
        self.assertFalse(self.approved("richardsondx/other"))
        self.assertFalse(self.approved(reviews=[{"state": "CHANGES_REQUESTED"}]))

    def test_changed_artifact_or_prerequisite(self):
        for layer in self.raw:
            original = self.raw[layer]
            self.raw[layer] = b"changed"
            self.assertFalse(self.approved())
            self.raw[layer] = original


if __name__ == "__main__":
    unittest.main()
