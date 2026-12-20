import base64
import copy
import hashlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import regional_feed
from tools import regional_merges as m
from tools import steward_text as s
from tools.steward_text_verifier import review


class StewardText(unittest.TestCase):
    def setUp(self):
        self.registry = m.Registry()
        self.key = "nbc-part3-fire-protection"
        self.path = f"contributions/{self.key}/text.md"
        self.user = {"id": 7, "login": "author", "type": "User", "avatar_url": "url"}
        self.pr = {
            "number": 1738,
            "state": "closed",
            "merged": True,
            "draft": False,
            "head": {"sha": "a" * 40},
            "merge_commit_sha": "b" * 40,
            "base": {
                "ref": "main",
                "repo": {"default_branch": "main", "full_name": m.CENTRAL},
            },
            "merged_at": "2026-12-19T20:00:00Z",
            "changed_files": 1,
            "user": self.user,
            "body": f"Regional claim: https://github.com/{m.CENTRAL}/issues/1678",
        }
        self.claim = {
            "number": 1678,
            "state": "open",
            "title": "Text: " + self.key,
            "user": self.user,
            "created_at": "2026-12-19T10:00:00Z",
        }
        self.files = [{"filename": self.path, "status": "added", "additions": 2}]
        self.reviews = []
        self.raw = b"index"
        self.merged = self.raw
        self.run = {
            "path": ".github/workflows/steward-text.yml",
            "event": "schedule",
            "head_branch": "main",
            "conclusion": "success",
            "repository": {"full_name": m.CENTRAL},
            "head_repository": {"full_name": m.CENTRAL},
        }
        self.item = {
            "name": s.receipt(
                self.pr, self.path, hashlib.sha256(self.raw).hexdigest(), 1678
            ),
            "expired": False,
            "created_at": "2026-12-19T19:00:00Z",
            "workflow_run": {"id": 5},
        }

    def get(self, path, many=False):
        if "/contents/" in path:
            raw = self.raw if path.endswith(self.pr["head"]["sha"]) else self.merged
            return {
                "type": "file",
                "path": self.path,
                "encoding": "base64",
                "content": base64.b64encode(raw),
            }
        if "/actions/artifacts?" in path:
            return {"artifacts": [self.item]}
        if path.endswith("/actions/runs/5"):
            return self.run
        if "/issues/" in path:
            return self.claim
        if "/files?" in path:
            return self.files
        if "/reviews?" in path:
            return self.reviews
        return self.pr

    def reconcile(self):
        return m.reconcile(
            self.registry, "lean-canadian-law", self.pr["number"], self.get
        )

    def test_preserves_reserved_work_and_dependencies(self):
        before = copy.deepcopy(self.registry.__dict__)
        for key in s.NBC:
            self.registry.reviews.pop(key, None)
        with patch.dict(self.pr, {"state": "open", "merged": False}):
            self.assertEqual(self.reconcile(), "not a verified merge")
        self.assertEqual(self.reconcile(), "accepted")
        self.assertEqual(self.reconcile(), "already recorded")
        with patch.object(regional_feed, "Registry", return_value=self.registry):
            gates = regional_feed.snapshot([self.claim])
        self.assertEqual(gates[self.key]["title"], "Review: " + self.key)
        self.assertIn(self.key, gates["tor-813-12f"]["blockers"])
        self.assertTrue(self.registry.regional(self.key, "rules", "other"))
        self.assertIsNone(self.registry.regional(self.key, "rules", "other", True))
        self.registry.reviews.pop(self.key)
        before["reviews"].pop(self.key, None)
        before["reviews"].pop("nbc-part9-spatial-separation", None)
        self.assertEqual(self.registry.__dict__, before)

    def test_fail_closed(self):
        self.registry.reviews.pop(self.key, None)
        for obj, change in [
            (self.item, {"expired": True}),
            (self.item, {"name": "spoofed"}),
            (self.run, {"event": "pull_request_target"}),
            (self.run, {"head_branch": "topic"}),
            (self.run, {"conclusion": "failure"}),
            (self.run, {"path": "other.yml"}),
            (self.run, {"head_repository": {"full_name": "someone/fork"}}),
            (self.pr, {"head": {"sha": "d" * 40}}),
            (self.pr, {"changed_files": 2}),
            (self.item, {"created_at": "2026-12-20T00:00:00Z"}),
            (self.claim, {"user": {"id": 9}}),
        ]:
            with self.subTest(change=change), patch.dict(obj, change):
                self.assertNotEqual(self.reconcile(), "accepted")
        self.merged = b"changed by conflict resolution"
        self.assertNotEqual(self.reconcile(), "accepted")
        self.merged = self.raw
        self.reviews.append({"id": 1, "state": "CHANGES_REQUESTED", "user": self.user})
        self.assertNotEqual(self.reconcile(), "accepted")
        self.assertNotIn(self.key, self.registry.reviews)

    def test_registered_source_index_routes(self):
        for route, profile in s.profiles().items():
            with (
                self.subTest(route=route),
                patch.dict(os.environ, GITHUB_ACTIONS="false"),
            ):
                self.path = profile["path"]
                self.files[0]["filename"] = self.path
                self.pr["base"]["repo"]["full_name"] = profile["repository"]
                self.pr.update(state="open", merged=False)
                profile = dict(profile, sha256=hashlib.sha256(self.raw).hexdigest())
                with (
                    patch.object(s, "profiles", return_value={route: profile}),
                    patch.object(
                        s, "audit", return_value={"verdict": "PASS", "reason": "test"}
                    ) as audit,
                ):
                    name = s.inspect_pr(
                        profile["repository"].split("/")[1], 1738, None, get=self.get
                    )
                    self.assertTrue(name.startswith("steward-text-v1-"))
                    audit.assert_called_once_with(route, self.raw, None, None, self.raw)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scope").write_text("index")
            (root / "candidate").write_bytes(b"modified")
            (root / "reference").write_bytes(b"trusted")
            with self.assertRaises(ValueError):
                review(root)

    def test_only_exact_part9_revision_can_be_reviewed_late(self):
        full, n, head, merge = s.BACKFILLS["nbc-part9-spatial-separation"]
        self.key = "nbc-part9-spatial-separation"
        self.registry.reviews.pop(self.key, None)
        self.pr.update(
            number=n,
            head={"sha": head},
            merge_commit_sha=merge,
            body=f"Regional claim: https://github.com/{full}/issues/1677",
        )
        self.path = f"contributions/{self.key}/text.md"
        self.files[0]["filename"] = self.path
        self.claim.update(number=1677, title="Text: " + self.key)
        self.item.update(
            created_at="2026-12-21T00:00:00Z",
            name=s.receipt(
                self.pr, self.path, hashlib.sha256(self.raw).hexdigest(), 1677
            ),
        )
        with patch.dict(self.pr, merge_commit_sha="c" * 40):
            self.assertNotEqual(self.reconcile(), "accepted")
        self.assertEqual(self.reconcile(), "accepted")
        self.assertEqual(self.registry.catalog[self.key]["draft"], "done")
        self.assertIsNone(self.registry.regional(self.key, "rules", "other", True))
        self.assertTrue(self.registry.regional(self.key, "rules", "other"))

    def test_regional_text_requires_its_own_reference(self):
        for key in ("ab-acts-a14", "tor-ch363-building-permits"):
            self.pr["merge_commit_sha"] = hashlib.sha1(key.encode()).hexdigest()
            repo = self.registry.catalog[key]["repo"]
            full = "richardsondx/" + repo
            self.path = f"contributions/{key}/text.md"
            self.files[0]["filename"] = self.path
            self.pr["base"]["repo"]["full_name"] = full
            self.pr.update(state="open", merged=False)
            self.claim.update(title="Text: " + key)
            self.registry.catalog[key].update(missing=False, requires=[])
            with (
                patch.object(m, "Registry", return_value=self.registry),
                patch.dict(os.environ, GITHUB_ACTIONS="false"),
            ):
                with self.assertRaisesRegex(ValueError, "No trusted reference"):
                    s.inspect_pr(repo, 1738, None, get=self.get)
                profile = {
                    "repository": full,
                    "revision": "c" * 40,
                    "path": self.path,
                    "sha256": hashlib.sha256(self.raw).hexdigest(),
                }
                with (
                    patch.object(
                        s, "profiles", return_value={full + "/" + self.path: profile}
                    ),
                    patch.object(
                        s, "audit", return_value={"verdict": "PASS", "reason": "test"}
                    ),
                ):
                    self.item["name"] = s.inspect_pr(repo, 1738, None, get=self.get)
                    self.pr.update(state="closed", merged=True)
                    self.assertEqual(
                        m.reconcile(self.registry, repo, 1738, self.get), "accepted"
                    )
                    self.assertIsNone(
                        self.registry.regional(key, "rules", "other", True)
                    )
