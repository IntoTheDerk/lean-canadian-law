"""Optional read-only integration with real GitHub revisions and NRC publications."""

import copy
import os
import unittest
from unittest.mock import patch

from tools import regional_feed
from tools import regional_merges as m
from tools import steward_text as s


@unittest.skipUnless(
    os.getenv("STEWARD_REPLAY_DIR"), "requires local bridge checkouts and gh"
)
class NbcReplay(unittest.TestCase):
    def test_nbc(self):
        registry = m.Registry()
        before = copy.deepcopy(registry.__dict__)
        issues = []
        cache = {}

        def get(path, many=False):
            if path not in cache:
                cache[path] = m.read(path, many)
            return cache[path]

        for n, issue in [(1738, 1678), (1739, 1677)]:
            pr = get(f"{m.CENTRAL}/pulls/{n}")
            claim = get(f"{m.CENTRAL}/issues/{issue}")
            key = m.parse(claim["title"])[1]
            issues.append(claim)
            self.assertEqual(pr["state"], "open" if n == 1738 else "closed")
            with patch.object(regional_feed, "Registry", return_value=registry):
                prior = regional_feed.snapshot(issues)
            self.assertEqual(prior[key]["next"], "text")
            self.assertEqual(prior[key]["work"]["name"], claim["user"]["login"])
            with patch.dict(os.environ, GITHUB_ACTIONS="false"):
                name = s.inspect_pr(
                    "lean-canadian-law",
                    n,
                    os.environ["STEWARD_REPLAY_DIR"],
                    os.getenv("STEWARD_PDFS"),
                    get,
                )
            url = m.CENTRAL + "/actions/artifacts?name=" + name + "&per_page=100"
            cache[url] = {"artifacts": []}

            def reconcile(n=n):
                return m.reconcile(registry, "lean-canadian-law", n, get)

            # The open Part 3 PR has no real merge. Use the reviewed bytes as the fixture.
            if n == 1738:
                self.assertEqual(reconcile(), "not a verified merge")
                pr.update(
                    state="closed",
                    merged=True,
                    merged_at="2026-12-21T00:00:00Z",
                    merge_commit_sha=pr["head"]["sha"],
                )
            self.assertEqual(reconcile(), "no independent approval of final revision")
            # Simulate only the Actions transport of the local verifier's result.
            cache[url]["artifacts"] = [
                {
                    "expired": False,
                    "name": name,
                    "workflow_run": {"id": 123},
                    "created_at": "2026-12-20T00:00:00Z",
                }
            ]
            cache[m.CENTRAL + "/actions/runs/123"] = {
                "path": ".github/workflows/steward-text.yml",
                "event": "schedule",
                "repository": {"full_name": m.CENTRAL},
                "head_repository": {"full_name": m.CENTRAL},
                "head_branch": "main",
                "conclusion": "success",
            }
            self.assertEqual(reconcile(), "accepted")
            self.assertEqual(reconcile(), "already recorded")
            with patch.object(regional_feed, "Registry", return_value=registry):
                after = regional_feed.snapshot(issues)
            self.assertEqual(after[key]["next"], "rules")
            self.assertEqual(after[key]["title"], "Review: " + key)
            self.assertIsNone(registry.regional(key, "rules", "tester", True))
            self.assertTrue(registry.regional(key, "rules", "tester"))
            self.assertEqual({k for k in prior if prior[k] != after[k]}, {key})
            self.assertEqual(
                registry.reviews.pop(key), {"text": pr["merge_commit_sha"]}
            )
            self.assertEqual(before, registry.__dict__)
