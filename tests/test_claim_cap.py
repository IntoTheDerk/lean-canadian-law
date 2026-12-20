import unittest
from unittest.mock import patch

from tools import claim_cap as cap


def claim(n, title=None, author="Alice"):
    return dict(number=n, title=title or f"Claim: cc-{n}", state="open",
                created_at="2026-12-15", user={"login": author})


class CapTests(unittest.TestCase):
    def setUp(self):
        self.blocks = {f"cc-{n}": "unclaimed" for n in range(13)}
        self.blocks.update({f"done-{n}": "done" for n in range(4)})

    def test_backlog_and_layer_isolation(self):
        issues = [claim(n) for n in reversed(range(13))]
        issues += [claim(13+n, f"Lift: done-{n}", "ALICE") for n in range(3)]
        issues += [claim(20, "Claim: cc-1", "Bob")]
        over = list(cap.excess(issues, self.blocks))
        self.assertEqual([i["number"] for i, *_ in over], [*range(2, 13), 15])
        self.assertEqual(over[0][-1], [0, 1])
        self.assertEqual(over[-1][-1], [13, 14])

    def test_meaning_has_its_own_slots(self):
        issues = [claim(1, "Lift: done-0"), claim(2, "Meaning: cc-2")]
        issues += [claim(3+n, f"Meaning: done-{n}") for n in range(3)]
        over = list(cap.excess(issues, self.blocks))
        self.assertEqual([(i["number"], layer, held) for i, layer, _, held in over],
                         [(5, "meaning", [3, 4])])

    def test_only_current_federal_claims(self):
        issues = [claim(1), claim(2, "Claim: `cc-2`", "ALICE"),
                  dict(claim(3), state="closed"), dict(claim(4), pull_request={}),
                  claim(5, "Claim: fix-oas"), claim(6, "Claim: lean-yukon-law"),
                  claim(7, "Claim: done-1"), claim(8, "Lift: cc-8"), claim(9)]
        self.assertEqual([i["number"] for i, *_ in cap.excess(issues, self.blocks)], [9])

    def test_pr_protection(self):
        pr = dict(title="Draft", body="Closes #3", user={"login": "Bob"},
                  head={"ref": "rules/cc-3"}, draft=True)
        self.assertTrue(cap.in_review(claim(3), "cc-3", [pr]))
        pr["body"] = "Claim #30"
        self.assertFalse(cap.in_review(claim(3), "cc-3", [pr]))
        pr["user"]["login"] = "alice"
        self.assertTrue(cap.in_review(claim(3), "cc-3", [pr]))

    @patch("tools.claim_cap.api")
    @patch("tools.claim_cap.pages")
    def test_recheck_before_closing(self, pages, api):
        issues = [claim(i) for i in range(3)]
        pages.side_effect = [issues, issues, []]
        api.side_effect = [dict(issues[0], state="closed"), *issues[1:], *issues, {}, {}]
        with patch("tools.claim_cap.Path.read_text", return_value=cap.json.dumps({
            "blocks": [dict(id=k, status=v) for k, v in self.blocks.items()]
        })):
            cap.enforce(True)
            self.assertEqual(api.call_count, 3)
            cap.enforce(True)
            self.assertEqual(api.call_args_list[-2].args[0], "issues/2/comments")
            self.assertEqual(api.call_args.args[0], "issues/2")
            self.assertIn("state=closed", api.call_args.args)
