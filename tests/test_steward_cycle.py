import json
import unittest
from unittest.mock import patch

from tools import steward_cycle as s


BASE = "# The error-pattern library\n"
ENTRY = "\n### 1. Boundary mismatch\n\nFinding #51. Check the wording.\n"
HEAD = "a" * 40
MAIN = "b" * 40
FILES = {s.CAT, "CaLaw/Rules/Test.lean", "tools/rules_test.py", "results/test-rules.json"}
RECORD = dict(head=HEAD, base=MAIN, finding=51, reporter="Google", reproducer="OpenAI",
              fixer="Google", judge="OpenAI", determination=4, second_reading=5,
              judgment=6, verdict="approved")


def pr(draft=False):
    return dict(state="OPEN", baseRefName="main", baseRefOid=MAIN, headRefOid=HEAD,
                isDraft=draft, mergeable="MERGEABLE", reviewDecision="", latestReviews=[],
                mergeStateStatus="DRAFT" if draft else "CLEAN",
                statusCheckRollup=[dict(__typename="CheckRun", name=n, conclusion="SUCCESS")
                                   for n in ("build", "generated-files", "publish", "design-rules", "semantic-checks")])


class TestSteward(unittest.TestCase):
    def test_append(self):
        main = BASE + ENTRY.replace("51", "61").replace("Boundary", "Other")
        merged = s.catalog(BASE, BASE + ENTRY, main)
        self.assertTrue(merged.startswith(main))
        self.assertIn("### F-51. Boundary", merged)

    def test_ambiguous_catalog(self):
        for head, main in [(ENTRY, BASE), (BASE+ENTRY, BASE+ENTRY), (BASE+ENTRY+ENTRY, BASE),
                           (BASE+ENTRY.replace("#51", "#51 and Finding #52"), BASE)]:
            with self.assertRaises(s.Hold):
                s.catalog(BASE, head, main)

    def test_registry(self):
        def doc(a, b):
            return json.dumps({"blocks": [{"id": "a", "n": a}, {"id": "b", "n": b}]})
        result = s.registry(doc(1, 1), doc(1, 2), doc(3, 1))
        self.assertEqual(json.loads(result), json.loads(doc(3, 2)))
        with self.assertRaises(s.Hold):
            s.registry(doc(1, 1), doc(2, 1), doc(3, 1))
        with self.assertRaises(s.Hold):
            s.registry(doc(1, 1), '{"blocks":[]}', doc(3, 1))

    def test_imports(self):
        a = "import CaLaw.Basic\n"
        b = "import CaLaw.B\n"
        c = "import CaLaw.C\n"
        self.assertEqual(s.imports(a, a+b, a+c), a+c+b)
        with self.assertRaises(s.Hold):
            s.imports(a, a+"#eval foo\n", a+c)

    def test_attestation(self):
        s.proof(RECORD, HEAD, MAIN, ENTRY, "writer")
        for diff in [dict(head=MAIN), dict(base=HEAD), dict(finding=99), dict(judge="Google"),
                     dict(reproducer="Google"), dict(judgment=5), dict(verdict="hold")]:
            with self.assertRaises(s.Hold):
                s.proof(dict(RECORD, **diff), HEAD, MAIN, ENTRY, "writer")
        with self.assertRaises(s.Hold):
            s.proof(RECORD, HEAD, MAIN, ENTRY, s.OWNER)

    def test_checks(self):
        s.checks(pr(), FILES)
        for diff in [dict(mergeStateStatus="BEHIND"), dict(reviewDecision="REVIEW_REQUIRED"),
                     dict(latestReviews=[dict(state="CHANGES_REQUESTED")]),
                     dict(statusCheckRollup=pr()["statusCheckRollup"][:-1])]:
            with self.assertRaises(s.Hold):
                s.checks(dict(pr(), **diff), FILES)
        for result in ["CANCELLED", "FAILURE", "NEUTRAL", "SKIPPED", None]:
            bad = pr()
            bad["statusCheckRollup"][0]["conclusion"] = result
            with self.assertRaises(s.Hold):
                s.checks(bad, FILES)

    def test_workflow_origin(self):
        check = pr()
        check["statusCheckRollup"] = [dict(name="build", detailsUrl=f"https://github.com/{s.REPO}/actions/runs/123/job/456")]
        run = dict(path=".github/workflows/lean.yml", event="pull_request", head_sha=HEAD, conclusion="success")
        with patch.object(s, "api", return_value=run):
            s.workflow_checks(check)
            run["head_sha"] = MAIN
            with self.assertRaises(s.Hold):
                s.workflow_checks(check)

    def test_evidence(self):
        signal = dict(user=dict(login=s.OWNER), created_at="2", updated_at="2",
                      body=s.PREFIX + json.dumps(RECORD))
        def comment(n, body):
            return dict(user=dict(login="reviewer"), issue_url=f"repo/issues/{n}", body=body, updated_at="1")
        data = [dict(title="Finding: sample"), comment(51, "OpenAI\nVerdict: Confirmed"),
                comment(12, HEAD+"\nSecond reading: PASS"), comment(12, HEAD+" OpenAI\nJudgment: APPROVED")]
        with patch.object(s, "command", return_value=json.dumps([[signal]])):
            with patch.object(s, "api", side_effect=data):
                s.evidence(12, HEAD, MAIN, ENTRY, "writer", dict(title="Fixes #51", body=""))
            data[1]["body"] = "OpenAI\nVerdict: Not confirmed"
            with patch.object(s, "api", side_effect=data), self.assertRaises(s.Hold):
                s.evidence(12, HEAD, MAIN, ENTRY, "writer", dict(title="Fixes #51", body=""))

    def test_one_transition(self):
        p = dict(number=12, base=dict(ref="main"), head=dict(sha=HEAD), user=dict(login="writer"))
        for draft, apply, expected in [(True, True, "ready"), (False, True, "merge"), (False, False, None)]:
            with patch.object(s, "candidate", return_value=("tree", FILES, False)), \
                    patch.object(s, "read_blob", return_value=ENTRY), patch.object(s, "evidence"), \
                    patch.object(s, "current", return_value=pr(draft)), patch.object(s, "workflow_checks"), \
                    patch.object(s, "command") as cmd:
                s.reconcile(p, MAIN, apply, None)
                if expected:
                    self.assertEqual(cmd.call_count, 1)
                    self.assertEqual(cmd.call_args.args[2], expected)
                    self.assertNotIn("--admin", cmd.call_args.args)
                    if not draft:
                        self.assertEqual(cmd.call_args.args[-2:], ("--match-head-commit", HEAD))
                else:
                    cmd.assert_not_called()


class TestQueueIntegration(unittest.TestCase):
    def test_finding_routes(self):
        for body in ("Related to #51.", "Closes #51", "Finding **#51**", "https://github.com/x/y/issues/51"):
            self.assertEqual(s.linked(dict(title="", body=body)), {"51"})
        p = dict(title="Fixes #51", body="", head=dict(sha=HEAD))
        with patch.object(s, "api", return_value=dict(title="Finding: sample")), \
                patch.object(s, "command", return_value='[[{"body":"## Gate 3 independent determination — Confirmed"}]]'):
            self.assertIn("second reading", s.route(p, []))
            self.assertIn("judgment", s.route(p, [[dict(body=HEAD+"\nSecond reading: PASS")]]))

    def test_fork_bundle(self):
        import os
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            previous = os.getcwd()
            self.addCleanup(os.chdir, previous)
            try:
                os.chdir(directory)
                s.git("init", "-q", "-b", "main")
                s.git("config", "user.name", "Tester")
                s.git("config", "user.email", "test@example.invalid")
                Path("docs").mkdir()
                def commit(text):
                    Path(s.CAT).write_text(text)
                    s.git("add", s.CAT)
                    s.git("commit", "-qm", "test")
                    return s.git("rev-parse", "HEAD").strip()
                ancestor = commit(BASE)
                main = commit(BASE + ENTRY.replace("51", "70").replace("Boundary", "Other"))
                s.git("switch", "-qc", "fix/test", ancestor)
                head = commit(BASE + ENTRY)
                p = dict(number=10, base=dict(ref="main"),
                         head=dict(sha=head, repo=dict(full_name="contributor/fork")))
                status = s.reconcile(p, main, True, Path("."))
                self.assertIn("bundle", status)
                s.git("bundle", "verify", "10.bundle")
                self.assertEqual(s.git("rev-parse", "HEAD").strip(), head)
                self.assertIn("### F-51.", s.read_blob("refs/steward/repair-10", s.CAT))
                self.assertIn("Other mismatch", s.read_blob("refs/steward/repair-10", s.CAT))
                self.assertFalse(s.git("diff", "--name-only"))
            finally:
                os.chdir(previous)


class MeaningAttribution(unittest.TestCase):
    def test_route(self):
        for name in (*s.MEANING["MODELS"], "Other Model 4.2"):
            label = "model: " + (name if name != "Other Model 4.2" else "other")
            p = dict(title="Meaning: ita-cwb", number=42, base={"ref":"main"},
                     head={"sha": HEAD}, body=f"Closes #1\nModel family and version: {name}",
                     labels=[{"name": label}])
            self.assertIn(name, s.reconcile(p, MAIN, True, None))
            p["labels"] = []
            self.assertIn("hold", s.reconcile(p, MAIN, True, None))

    def test_invalid(self):
        for body in ("", "Model family and version: <model>", "Model family and version: Codex",
                     "Model family and version: Opus 5.5\nModel family and version: Fable 5.2"):
            self.assertIsNone(s.MEANING["declaration"]({"body": body}))

    def test_retag(self):
        calls = []
        def request(*args):
            calls.append(args)
            return "[]"
        p = dict(title="Meaning: ita-cwb", number=42, labels=[{"name":"model: Opus 5.5"}, {"name":"other-work"}],
                 body="Model family and version: Fable 5.2")
        s.MEANING["sync"](p, request)
        self.assertEqual(calls[0], ("DELETE", "issues/42/labels/model%3A%20Opus%205.5"))
        self.assertEqual(calls[-1], ("POST", "issues/42/labels", {"labels":["model: Fable 5.2"]}))
        self.assertEqual(sum(c[0]=="DELETE" for c in calls), 1)
