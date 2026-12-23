import unittest
from copy import deepcopy
from tools import manitoba_owner_review as m


class ManitobaOwnerReview(unittest.TestCase):
    def setUp(self):
        self.key = "mb-pair-a7"
        self.full = "richardsondx/lean-manitoba-law"
        self.head = "a" * 40
        self.pr = dict(number=1, user=dict(id=m.OWNER_ID), merged_by=dict(id=m.OWNER_ID),
                       head=dict(sha=self.head), merge_commit_sha="b" * 40,
                       merged_at="2026-12-23T10:00:00Z")
        self.files = [dict(status="added", filename=f"contributions/{self.key}/text.md")]
        self.comment = dict(user=dict(id=m.OWNER_ID), created_at="2026-12-23T09:00:00Z",
                            updated_at="2026-12-23T09:00:00Z",
                            body=f"Manitoba owner approval: text {self.head}\n"
                            + "\n".join(f"Model review {model}: PASS — Verified source and scope for this revision."
                                        for model in m.MODELS))

    def get(self, path, many=False):
        if "/comments?" in path:
            return [self.comment]
        return dict(sha="c" * 40)

    def approved(self):
        return m.approved(self.get, self.full, self.pr, self.key, "text", self.files, [])

    def test_valid(self):
        self.assertTrue(self.approved())

    def test_scope_and_identity(self):
        for field, value in [("user", dict(id=7)), ("merged_by", dict(id=7))]:
            with self.subTest(field=field):
                prior = self.pr[field]
                self.pr[field] = value
                self.assertFalse(self.approved())
                self.pr[field] = prior
        self.full = "richardsondx/lean-ontario-law"
        self.assertFalse(self.approved())
        self.full = "richardsondx/lean-manitoba-law"
        self.files[0]["filename"] = "README.md"
        self.assertFalse(self.approved())

    def test_stale_and_missing_model(self):
        original = self.comment["body"]
        for body in [original.replace(self.head, "d" * 40), original.splitlines()[0],
                     original.replace(m.MODELS[0], "another-model")]:
            self.comment["body"] = body
            self.assertFalse(self.approved())

    def test_late_or_wrong_comment(self):
        self.comment["updated_at"] = "2026-12-24T00:00:00Z"
        self.assertFalse(self.approved())
        self.comment["updated_at"] = self.comment["created_at"]
        self.comment["user"]["id"] = 7
        self.assertFalse(self.approved())

    def test_later_owner_rejection_and_partial_scope(self):
        rejection = dict(self.comment, id=2, updated_at="2026-12-23T09:30:00Z",
                         body=f"Manitoba owner rejection: text {self.head}")
        def rejected(path, many=False):
            return [self.comment, rejection] if "/comments?" in path else dict(sha="c" * 40)
        self.assertFalse(m.approved(rejected, self.full, self.pr, self.key, "text", self.files, []))
        self.files[0]["filename"] = f"contributions/{self.key}/rules.lean"
        self.comment["body"] = self.comment["body"].replace("approval: text", "approval: rules")
        self.assertFalse(m.approved(self.get, self.full, self.pr, self.key, "rules", self.files, []))
        self.comment["body"] += "\nManitoba coverage: full registered scope"
        self.assertTrue(m.approved(self.get, self.full, self.pr, self.key, "rules", self.files, []))

    def test_conflicting_lines(self):
        original = self.comment["body"]
        for extra in [f"Manitoba owner rejection: text {self.head}",
                      f"Model review {m.MODELS[0]}: FAIL — Incorrect source."]:
            self.comment["body"] = original + "\n" + extra
            self.assertFalse(self.approved())

    def test_changes_requested_and_changed_blob(self):
        self.assertFalse(m.approved(self.get, self.full, self.pr, self.key, "text",
                                    self.files, [dict(id=1, state="CHANGES_REQUESTED", user=dict(id=7), submitted_at="2026-12-23T09:00:00Z")]))
        def changed(path, many=False):
            if "/comments?" in path:
                return [self.comment]
            return dict(sha=path)
        self.assertFalse(m.approved(changed, self.full, self.pr, self.key, "text", self.files, []))


if __name__ == "__main__":
    unittest.main()
