import copy
import unittest

from regional_merges import nova_owner_round


class NovaOwnerWaiverTests(unittest.TestCase):
    def setUp(self):
        self.key = "ns-r-s-c-45"
        self.full = "richardsondx/lean-nova-scotia-law"
        self.head = "a" * 40
        self.pr = {"number": 2, "user": {"id": 812376},
                   "merged_by": {"id": 812376}, "merged_at": "2026-12-23T20:00:00Z",
                   "head": {"sha": self.head}, "merge_commit_sha": "b" * 40}
        self.files = [{"status": "added", "filename": f"contributions/{self.key}/rules.lean"}]
        self.comments = [{"user": {"id": 812376},
                          "body": f"Nova Scotia owner approval: {self.key} rules {self.head}",
                          "created_at": "2026-12-23T19:00:00Z",
                          "updated_at": "2026-12-23T19:00:00Z"}]
        self.same_blob = True

    def get(self, path, many=False):
        if many:
            return self.comments
        return {"sha": "same" if self.same_blob or path.endswith(self.head) else "different"}

    def accepted(self):
        return nova_owner_round(self.get, self.full, self.pr, self.key, "rules", self.files, [])

    def test_owner_attestation(self):
        self.assertTrue(self.accepted())

    def test_requires_current_head(self):
        self.pr["head"]["sha"] = "c" * 40
        self.assertFalse(self.accepted())

    def test_requires_owner_and_before_merge(self):
        self.comments[0]["user"]["id"] = 123
        self.assertFalse(self.accepted())
        self.comments[0]["user"]["id"] = 812376
        self.comments[0]["updated_at"] = "2026-12-23T21:00:00Z"
        self.assertFalse(self.accepted())

    def test_requires_owner_merge_and_author(self):
        self.pr["merged_by"]["id"] = 123
        self.assertFalse(self.accepted())
        self.pr["merged_by"]["id"] = 812376
        self.pr["user"]["id"] = 123
        self.assertFalse(self.accepted())

    def test_requires_unchanged_single_artifact(self):
        self.same_blob = False
        self.assertFalse(self.accepted())
        self.same_blob = True
        self.files.append({"status": "added", "filename": "other"})
        self.assertFalse(self.accepted())

    def test_other_repos_keys_and_changes_rejected(self):
        self.assertFalse(nova_owner_round(self.get, "other/repo", self.pr, self.key,
                                         "rules", self.files, []))
        self.assertFalse(nova_owner_round(self.get, self.full, self.pr, "other",
                                         "rules", self.files, []))
        self.assertFalse(nova_owner_round(self.get, self.full, self.pr, self.key,
                                         "rules", self.files, [{"state": "CHANGES_REQUESTED"}]))


if __name__ == "__main__":
    unittest.main()
