"""Steward queue. Never check out, import or run code from a contribution."""
import argparse
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

MEANING = runpy.run_path(str(Path(__file__).with_name("meaning_model.py")))
REPO = "richardsondx/lean-canadian-law"
OWNER = REPO.split("/")[0]
CAT = "docs/error-patterns.md"
REG = "docs/rules-blocks.json"
IMPORTS = "CaLaw.lean"
SAFE = {CAT, REG, IMPORTS}
PREFIX = "/steward verified "
SHA = re.compile(r"[0-9a-f]{40}")


class Hold(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Hold(message)


def command(*args, data=None, env=None):
    return subprocess.run(args, input=data, text=True, capture_output=True,
                          check=True, env=env).stdout


def git(*args, **kw):
    return command("git", *args, **kw)


def api(path):
    return json.loads(command("gh", "api", f"repos/{REPO}/{path}"))


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate key")
    return obj


def registry(base, head, main):
    docs = [json.loads(v, object_pairs_hook=unique) for v in (base, head, main)]
    blocks = [d.pop("blocks") for d in docs]
    require(docs[0] == docs[1] == docs[2], "registry metadata changed")
    maps = [unique([(b["id"], b) for b in group]) for group in blocks]
    old, new, live = maps
    for group in (new, live):
        require([k for k in group if k in old] == list(old), "registry deletion or reorder")
    result = dict(live)
    for key, record in new.items():
        if old.get(key) != record:
            require(live.get(key) in (old.get(key), record), "same block edited twice")
            result[key] = record
    doc = json.loads(main)
    doc["blocks"] = list(result.values())
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def finding_ids(text):
    return set(re.findall(r"\b[Ff]inding\s+#([1-9]\d*)\b", text))


def catalog(base, head, main):
    require(head.startswith(base) and main.startswith("# The error-pattern library"), "catalogue edits overlap")
    entry = head[len(base):].strip()
    ids = finding_ids(entry)
    match = re.fullmatch(r"### (?:\d+|F-\d+)\. ([^\n]+)\n(.+)", entry, re.S)
    require(match and len(ids) == 1 and not re.search(r"^#", match[2], re.M),
            "need one appended pattern for one finding")
    number = ids.pop()
    require(re.search(r"^### F-"+number+r"\.", head, re.M) or
            not re.search(r"(?i)pattern\s+#?"+re.escape(entry.split()[1].rstrip("."))+r"\b", match[2]),
            "entry cites its own number")
    require(number not in finding_ids(main) and match[1].casefold() not in main.casefold()
            and f"### F-{number}." not in main, "existing finding or heading")
    require(not re.search(r"(?i)pattern\s+#?\d+", entry.splitlines()[0]), "numbered cross-reference")
    return main.rstrip("\n") + f"\n\n### F-{number}. " + match[1] + "\n" + match[2] + "\n"


def imports(base, head, main):
    require(head.startswith(base) and main.startswith(base), "imports are not append-only")
    lines = head[len(base):].splitlines()
    require(lines and all(re.fullmatch(r"import CaLaw\.[A-Za-z0-9_.]+", s) for s in lines),
            "unexpected import edit")
    return main.rstrip("\n") + "\n" + "".join(s + "\n" for s in lines if s not in main.splitlines())


def read_blob(tree, path):
    require(git("ls-tree", tree, "--", path).startswith("100644 blob "), "missing or nonregular file")
    return git("show", tree + ":" + path)


def candidate(base, head):
    ancestor = git("merge-base", "--all", base, head).strip()
    require(SHA.fullmatch(ancestor), "ambiguous merge base")
    r = subprocess.run(["git", "merge-tree", "--write-tree", "--name-only", "-z", head, base],
                       capture_output=True, text=True)
    require(r.returncode in (0, 1), "merge simulation failed")
    tree, *paths = r.stdout.split("\0\0", 1)[0].rstrip("\0").split("\0")
    require(SHA.fullmatch(tree) and bool(paths) == bool(r.returncode), "unexpected merge output")
    require(set(paths) <= SAFE, "source or generated conflict needs review")
    changed = set(git("diff", "--name-only", "-z", ancestor, head).rstrip("\0").split("\0"))
    if CAT in changed and CAT not in paths:
        titles = re.findall(r"^### (\d+|F-\d+)\. ", read_blob(tree, CAT), re.M)
        if len(set(titles)) != len(titles):
            paths.append(CAT)
    require(tree != git("rev-parse", base + "^{tree}").strip(), "empty change")
    if not paths:
        return tree, changed, False
    require(all(re.fullmatch(r"(?:CaLaw/Rules/[\w-]+\.lean|results/[\w-]+-rules\.json|tools/rules_[\w-]+\.py)", p)
                for p in changed - SAFE), "mixed scope needs review")
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=tmp + "/index")
        git("read-tree", tree, env=env)
        for path in paths:
            inputs = [read_blob(ref, path) for ref in (ancestor, head, base)]
            text = {CAT: catalog, REG: registry, IMPORTS: imports}[path](*inputs)
            oid = git("hash-object", "-w", "--stdin", data=text).strip()
            git("update-index", "--cacheinfo", f"100644,{oid},{path}", env=env)
        tree = git("write-tree", env=env).strip()
    git("diff", "--check", base, tree)
    return tree, changed, True


def proof(record, head, base, pattern, author):
    """The repository owner attests the actual judgements, never inferred from CI."""
    require(set(record) == set("head base verdict finding reporter reproducer fixer judge determination second_reading judgment".split()),
            "unexpected sign-off fields")
    require(record["head"] == head and record["base"] == base, "stale attestation")
    require(record["verdict"] == "approved" and author != OWNER, "independent sign-off required")
    families = ["reporter", "reproducer", "fixer", "judge"]
    require(all(record[k] in {"OpenAI", "Google", "Anthropic", "xAI", "human"} for k in families),
            "unknown reviewer family")
    require(record["reporter"] != record["reproducer"] and record["fixer"] != record["judge"],
            "cross-family review missing")
    finding = str(record["finding"])
    require(finding in finding_ids(pattern), "pattern missing")
    ids = [record[k] for k in ("determination", "second_reading", "judgment")]
    require(all(type(i) is int and i > 0 for i in ids) and len(set(ids)) == 3,
            "distinct evidence required")
    return finding, ids


def linked(p):
    text = p["title"] + "\n" + (p["body"] or "")
    refs = re.findall(
        r"(?i)\b(?:finding(?:\s+issue)?|closes|fixes|resolves|related to|references)[: ]+#(\d+)\b"
        r"|/issues/(\d+)\b", text.replace("*", "").replace("`", ""))
    return {a or b for a, b in refs}


def route(p, comments):
    """Informational hints only. Never grants permission to write."""
    ids = linked(p)
    if len(ids) != 1:
        return "identify one finding for review"
    finding = ids.pop()
    issue = api("issues/" + finding)
    if not issue["title"].lower().startswith("finding:"):
        return "check finding link"
    notes = json.loads(command("gh", "api", "--paginate", "--slurp",
                               f"repos/{REPO}/issues/{finding}/comments?per_page=100"))
    verdicts = []
    for page in notes:
        for note in page:
            body = note["body"].replace("*", "").replace("#", "")
            verdicts.extend(re.findall(
                r"(?im)^ *(?:verdict|(?:gate 3 )?(?:independent )?determination) *[:—-] *(confirmed|not reproduced|already known|out of scope)\b",
                body.lower()))
    if not verdicts:
        return f"verify independent determination on #{finding}"
    if set(verdicts) != {"confirmed"}:
        return f"reconcile disposition on #{finding}"
    if not any("Second reading: PASS" in c["body"].splitlines() and p["head"]["sha"] in c["body"]
               for page in comments for c in page):
        return f"check second reading on current head for #{finding}"
    if not any("Judgment: APPROVED" in c["body"].splitlines() and p["head"]["sha"] in c["body"]
               for page in comments for c in page):
        return f"check independent judgment for #{finding}"
    return f"verify owner sign-off for #{finding}"


def evidence(n, head, base, pattern, author, p=None):
    comments = json.loads(command("gh", "api", "--paginate", "--slurp",
                                  f"repos/{REPO}/issues/{n}/comments?per_page=100"))
    signals = [c for page in comments for c in page if c["user"]["login"] == OWNER
               and c["body"].startswith("/steward ")]
    if not signals:
        raise Hold(route(p, comments) if p else "awaiting owner verification")
    require(signals[-1]["body"].startswith(PREFIX), "maintainer hold")
    signal = signals[-1]
    require(signal["created_at"] == signal["updated_at"], "edited attestation")
    record = json.loads(signal["body"][len(PREFIX):], object_pairs_hook=unique)
    finding, ids = proof(record, head, base, pattern, author)
    require(p is not None and linked(p) == {finding}, "link one matching finding")
    issue = api("issues/" + finding)
    require(issue["title"].lower().startswith("finding:") and "pull_request" not in issue,
            "invalid finding")
    require(signal["user"]["login"] == OWNER, "untrusted signal")
    for index, cid in enumerate(ids):
        c = api(f"issues/comments/{cid}")
        target = finding if not index else str(n)
        require(c["issue_url"].endswith("/issues/" + target) and c["updated_at"] <= signal["created_at"],
                "missing or changed evidence")
        require(c["user"]["login"] != author or c["user"]["login"] == OWNER,
                "evidence must be independently recorded")
        if index == 0:
            require(re.search(r"(?im)^ *(?:verdict|(?:gate 3 )?(?:independent )?determination) *[:—-] *confirmed[. ]*$", c["body"].replace("*", "").replace("#", "").strip()) and record["reproducer"].lower() in c["body"].lower(),
                    "determination missing")
        else:
            require(head in c["body"], "review is for another revision")
            marker = "Second reading: PASS" if index == 1 else "Judgment: APPROVED"
            require(marker in c["body"].splitlines(), "positive review required")
            if index == 2:
                require(record["judge"].lower() in c["body"].lower(), "judge missing")


def checks(pr, paths):
    require(pr["state"] == "OPEN" and pr["baseRefName"] == "main" and pr["mergeable"] == "MERGEABLE",
            "mergeability not established")
    require(pr["reviewDecision"] in ("", "APPROVED"), "review outstanding")
    require(not any(r["state"] == "CHANGES_REQUESTED" for r in pr["latestReviews"]),
            "changes requested")
    required = {"build", "generated-files", "publish"}
    if any(p.startswith("CaLaw/") for p in paths) or REG in paths:
        required.add("design-rules")
    if any(p.startswith("CaLaw/Rules/") for p in paths):
        required.add("semantic-checks")
    runs = pr["statusCheckRollup"]
    require(required <= {r.get("name") for r in runs}, "missing CI")
    require(all(r.get("conclusion") == "SUCCESS" if r.get("__typename") == "CheckRun"
                else r.get("state") == "SUCCESS" for r in runs), "checks not all green")
    require(pr["mergeStateStatus"] in (("CLEAN", "DRAFT") if pr["isDraft"] else ("CLEAN",)),
            "blocked by GitHub")


def workflow_checks(pr):
    expected = {"build": "lean", "generated-files": "lean", "publish": "site-data",
                "design-rules": "design-rules", "semantic-checks": "semantic-checks"}
    seen = {}
    for check in pr["statusCheckRollup"]:
        name = check.get("name")
        if name not in expected:
            continue
        url = re.fullmatch(r"https://github.com/" + REPO + r"/actions/runs/(\d+)/job/\d+", check["detailsUrl"])
        require(url, "unexpected check provider")
        run_id = url[1]
        if run_id not in seen:
            seen[run_id] = api("actions/runs/" + run_id)
        run = seen[run_id]
        require(run["event"] == "pull_request" and run["head_sha"] == pr["headRefOid"]
                and run["conclusion"] == "success"
                and run["path"] == ".github/workflows/" + expected[name] + ".yml",
                "missing verified workflow run")


def current(n, head, base):
    fields = "state,baseRefName,baseRefOid,headRefOid,mergeable,isDraft,mergeStateStatus,reviewDecision,latestReviews,statusCheckRollup"
    pr = json.loads(command("gh", "pr", "view", str(n), "-R", REPO, "--json", fields))
    require((pr["headRefOid"], pr["baseRefOid"]) == (head, base) and pr["state"] == "OPEN"
            and pr["baseRefName"] == "main", "PR changed")
    return pr


def reconcile(p, base, apply, output):
    n, head = p["number"], p["head"]["sha"]
    require(p.get("state", "open") == "open" and p["base"]["ref"] == "main" and SHA.fullmatch(head), "unexpected target")
    if MEANING["is_meaning"](p):
        return MEANING["route"](p)
    tree, paths, repair = candidate(base, head)
    if repair:
        require(tree != git("rev-parse", base + "^{tree}").strip(), "empty repair")
        commit = git("commit-tree", tree, "-p", head, "-p", base, "-m",
                     f"Reconcile independent metadata changes for PR #{n}").strip()
        ref = f"refs/steward/repair-{n}"
        git("update-ref", ref, commit)
        git("bundle", "create", str(output / f"{n}.bundle"), ref, "^" + head, "^" + base)
        if not apply or not p["head"]["repo"] or p["head"]["repo"]["full_name"] != REPO:
            return "repair bundle ready for maintainer"
        branch = p["head"]["ref"]
        require(branch != "main" and branch.startswith("fix/"), "restricted branch")
        git("check-ref-format", "refs/heads/" + branch)
        current(n, head, base)
        git("push", "origin", commit + ":refs/heads/" + branch)
        return "updated branch, awaiting fresh CI and review"
    require(paths - {CAT, REG}, "no fix delta")
    require(all(re.fullmatch(r"(?:CaLaw/Rules/[\w-]+\.lean|results/[\w-]+-rules\.json|tools/rules_[\w-]+\.py)", path)
                for path in paths - {CAT, REG}), "manual scope review")
    require(len([x for x in paths if x.startswith("tools/rules_")]) == 1
            and len([x for x in paths if x.startswith("results/")]) == 1
            and len([x for x in paths if x.startswith("CaLaw/Rules/")]) == 1,
            "single generated block required")
    block = next(x for x in paths if x.startswith("tools/rules_"))[12:-3]
    require(f"results/{block}-rules.json" in paths, "generator and results mismatch")
    evidence(n, head, base, read_blob(tree, CAT), p["user"]["login"], p)
    pr = current(n, head, base)
    checks(pr, paths)
    workflow_checks(pr)
    require(current(n, head, base) == pr, "status changed during review")
    if not apply:
        return "eligible to promote" if pr["isDraft"] else "eligible to merge"
    # Re-read the latest owner command before mutating. A hold supersedes a sign-off.
    evidence(n, head, base, read_blob(tree, CAT), p["user"]["login"], p)
    require(current(n, head, base) == pr, "status changed before write")
    if pr["isDraft"]:
        command("gh", "pr", "ready", str(n), "-R", REPO)
        return "promoted, recheck next run"
    # No admin flag, auto-merge queue or direct main push.
    command("gh", "pr", "merge", str(n), "-R", REPO, "--merge", "--match-head-commit", head)
    return "merged"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pr", type=int)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    output = Path("steward-output")
    output.mkdir(exist_ok=True)
    for bundle in output.glob("*.bundle"):
        if bundle.stem.isdecimal():
            bundle.unlink()
    require(git("remote", "get-url", "origin").strip() in
            (f"https://github.com/{REPO}", f"https://github.com/{REPO}.git"), "unexpected origin")
    if args.apply:
        require(git("rev-parse", "HEAD").strip() == api("commits/main")["sha"], "trusted checkout is stale")
        require(os.environ.get("GITHUB_ACTIONS") == "true" and os.environ.get("HAS_WRITER") == "true"
                and os.environ.get("GITHUB_REF") == "refs/heads/main", "writes require trusted main workflow")
    require(args.pr is None or args.pr > 0, "invalid PR number")
    if args.pr:
        pulls = [api(f"pulls/{args.pr}")]
    else:
        pages = json.loads(command("gh", "api", "--paginate", "--slurp",
                                   f"repos/{REPO}/pulls?state=open&per_page=100"))
        pulls = [p for page in pages for p in page]
    git("fetch", "--quiet", "--no-tags", "origin", "main:refs/remotes/origin/main",
        *(f"+refs/pull/{p['number']}/head:refs/steward/pull/{p['number']}" for p in pulls))
    base = git("rev-parse", "origin/main").strip()
    if args.apply:
        require(base == git("rev-parse", "HEAD").strip(), "main changed since checkout")
    errors = 0
    with (output / "queue.md").open("w") as f:
        print(f"## Steward at {base[:12]}\n", file=f)
        for p in sorted(pulls, key=lambda x: x["number"]):
            try:
                status = reconcile(p, base, args.apply, output)
            except Hold as exc:
                status = str(exc)
            except (KeyError, ValueError, TypeError, subprocess.CalledProcessError) as exc:
                status = "inspection failed, held (" + type(exc).__name__ + ")"
                errors += 1
            print(f"- #{p['number']} {'draft' if p['draft'] else 'open'} — {status}", file=f, flush=True)
            if status == "merged":
                break
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
