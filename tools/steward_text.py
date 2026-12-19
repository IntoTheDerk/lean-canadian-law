"""Steward Text audit. Only trusted tools run. PR files are inert bytes."""

import argparse
import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

if __package__:
    from . import regional_merges as merges
    from .steward_text_verifier import NBC, SOURCES, require
else:
    import regional_merges as merges
    from steward_text_verifier import NBC, SOURCES, require

ROOT = Path(__file__).resolve().parents[1]
STEWARD = "1da76dddcc30affb867a55abe018a8b373297a89"
HANDOVER = "702d9ca993ac581c4ae8c73be034ac14506a2e73"
BACKFILLS = {
    "nbc-part3-fire-protection": (
        merges.CENTRAL,
        1738,
        "7c20df802f723c670cdb89e60e6dc746d019819b",
        "f91d94c4ae45a5ae150e7efce636fe98037851d4",
    ),
    "nbc-part9-spatial-separation": (
        merges.CENTRAL,
        1739,
        "b89a441e43f7080a74427304cc2b843b254053d4",
        "d2ce18fca07e49fd9841f2f397ee6d922de46a13",
    ),
}


def audit(key, candidate, bridges, pdfs=None, reference=None):
    """Commit only selected data into a disposable evidence repository for Steward."""
    bridges = Path(bridges).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        evidence = root / "data"
        evidence.mkdir()
        (evidence / "scope").write_text(key)
        (evidence / "candidate").write_bytes(candidate)
        env = {
            "PATH": os.environ["PATH"],
            "HOME": tmp,
            "GIT_CONFIG_NOSYSTEM": "1",
            "HANDOVER_VERIFIER": str(ROOT / "tools/steward_text_verifier.py"),
        }

        def run(*args, data=None):
            return subprocess.check_output(
                args, input=data, cwd=root, env=env, timeout=180
            )

        if key in NBC:
            for lang, (url, digest) in SOURCES.items():
                pdf = root / (lang + ".pdf")
                if pdfs:
                    pdf = Path(pdfs).resolve() / pdf.name
                else:
                    run(
                        "curl",
                        "--proto",
                        "=https",
                        "-fsSL",
                        "--max-time",
                        "90",
                        "--max-filesize",
                        "40000000",
                        "-o",
                        str(pdf),
                        url,
                    )
                require(
                    hashlib.sha256(pdf.read_bytes()).hexdigest() == digest,
                    "Source changed",
                )
                run("pdftotext", "-layout", str(pdf), str(evidence / (lang + ".txt")))
        else:
            require(reference, "Missing independent source")
            (evidence / "reference").write_bytes(reference)
        files = sorted(p.name for p in evidence.iterdir())

        def git(*args):
            return run("git", "-C", str(evidence), *args)

        git("init", "-q")
        git("add", "--", *files)
        git(
            "-c",
            "user.name=Steward",
            "-c",
            "user.email=audit@localhost",
            "commit",
            "-qm",
            "Evidence",
        )
        revision = git("rev-parse", "HEAD").decode().strip()
        bridge = root / "audit.py"
        bridge.write_bytes(
            run(
                "git",
                "-C",
                str(bridges / "steward"),
                "show",
                STEWARD + ":scripts/audit.py",
            )
        )
        payload = {
            "project": str(evidence),
            "revision": revision,
            "files": files,
            "goal": "Verify the registered Text evidence for " + key,
            "answer": "The candidate matches the independently pinned source checks.",
        }
        result = json.loads(
            run(
                sys.executable,
                "-I",
                str(bridge),
                str(bridges / "handover"),
                data=json.dumps(payload).encode(),
            )
        )
        require(
            result.get("status") == "verified"
            and result["revision"] == revision
            and result["review"]["verdict"] == "PASS"
            and not result["absent"],
            "Steward did not verify the evidence",
        )
        return result["review"]


def content(get, full, path, revision):
    row = get(f"{full}/contents/{path}?ref={revision}")
    require(
        row["type"] == "file"
        and row["path"] == path
        and row["encoding"] == "base64"
        and not row.get("target"),
        "Expected regular file",
    )
    return base64.b64decode(row["content"])


def receipt(pr, filename, digest, issue):
    # Changes to the trusted policy invalidate outstanding automation receipts.
    policy = hashlib.sha256(
        (ROOT / "tools/steward_text_verifier.py").read_bytes()
        + json.dumps(
            profiles().get(pr["base"]["repo"]["full_name"] + "/" + filename),
            sort_keys=True,
        ).encode()
    ).hexdigest()
    fields = [
        pr["base"]["repo"]["full_name"],
        pr["number"],
        pr["head"]["sha"],
        pr["user"]["id"],
        filename,
        digest,
        issue,
        STEWARD,
        HANDOVER,
        policy,
    ]
    return "steward-text-v1-" + hashlib.sha256(json.dumps(fields).encode()).hexdigest()


def profiles():
    return json.loads((ROOT / "docs/steward-text.json").read_text())


def inspect_pr(repo, number, bridges, pdfs=None, get=merges.read):
    registry = merges.Registry()
    full = "richardsondx/" + repo
    path = f"{full}/pulls/{number}"
    pr = get(path)
    head = pr["head"]["sha"]
    retro = (
        full,
        number,
        head,
        pr.get("merge_commit_sha"),
    ) in BACKFILLS.values() and pr.get("merged")
    require(
        pr["number"] == number
        and (pr["state"] == "open" or retro)
        and not pr["draft"]
        and pr["base"]["repo"]["full_name"] == full
        and merges.SHA.fullmatch(head)
        and pr["base"]["ref"] == pr["base"]["repo"]["default_branch"]
        and pr["changed_files"] == 1,
        "Not an eligible Text revision",
    )
    files = get(path + "/files?per_page=100", True)
    require(
        len(files) == 1 and files[0]["status"] in ("added", "modified"),
        "Unexpected diff",
    )
    filename = files[0]["filename"]
    profile = profiles().get(full + "/" + filename)
    target = merges.artifact(registry, repo, files)
    issue = None
    if target and target[1] == "text":
        key = target[0]
        refs = merges.CLAIM.findall(pr["body"] or "")
        require(len(refs) == 1, "Missing claim")
        issue = int(refs[0])
        claim = get(f"{merges.CENTRAL}/issues/{issue}")
        require(
            "pull_request" not in claim
            and claim["number"] == issue
            and claim["user"]["id"] == pr["user"]["id"]
            and claim["state"] == "open"
            and merges.parse(claim["title"]) == ("text", key)
            and not registry.regional(key, "text", claim["user"]["login"].lower()),
            "Invalid, blocked or already accepted claim",
        )
    else:
        require(
            profile and profile["repository"] == full and profile["path"] == filename,
            "Outside Text scope",
        )
        key = full + "/" + filename
    candidate = content(get, full, filename, head)
    name = receipt(pr, filename, hashlib.sha256(candidate).hexdigest(), issue)
    if os.getenv("GITHUB_ACTIONS") == "true" and authenticated(get, name):
        print("Previously verified", name)
        return None
    if key in NBC:
        require(
            f"[Claim #{issue}](https://github.com/{merges.CENTRAL}/issues/{issue})".encode()
            in candidate,
            "Wrong claim in evidence",
        )
        reference = None
    else:
        require(
            profile and merges.SHA.fullmatch(profile["revision"]),
            "No trusted reference registered",
        )
        reference = content(
            get, profile["repository"], profile["path"], profile["revision"]
        )
        require(
            hashlib.sha256(reference).hexdigest() == profile["sha256"],
            "Reference mismatch",
        )
    verdict = audit(key, candidate, bridges, pdfs, reference)
    print(key, head, verdict["verdict"], verdict["reason"])
    if os.getenv("GITHUB_ACTIONS") == "true":
        Path("steward-verdict.json").write_text(
            json.dumps(
                {
                    "repository": full,
                    "pr": number,
                    "head": head,
                    "claim": issue,
                    "receipt": name,
                    "review": verdict,
                },
                indent=2,
            )
        )
    return name


def approved(get, pr, files, issue, reviews):
    """Authenticate GitHub's run and artifact metadata, never a comment or status."""
    if len(files) != 1 or any(
        r["state"] in ("CHANGES_REQUESTED", "DISMISSED") for r in reviews
    ):
        return False
    full = pr["base"]["repo"]["full_name"]
    head, merge = pr["head"]["sha"], pr["merge_commit_sha"]
    filename = files[0]["filename"]
    if full + "/" + filename not in profiles() and filename not in {
        f"contributions/{key}/text.md" for key in NBC
    }:
        return False
    try:
        raw = content(get, full, filename, head)
        merged = content(get, full, filename, merge)
    except (KeyError, TypeError, ValueError):
        return False
    if raw != merged:
        return False
    name = receipt(pr, filename, hashlib.sha256(raw).hexdigest(), issue)
    retro = (full, pr["number"], head, merge) in BACKFILLS.values()
    return authenticated(get, name, None if retro else pr["merged_at"])


def authenticated(get, name, cutoff=None):
    actions = merges.CENTRAL + "/actions"
    for item in get(actions + "/artifacts?name=" + name + "&per_page=100")["artifacts"]:
        if item["expired"] or item["name"] != name or not item.get("workflow_run"):
            continue
        run = get(actions + "/runs/" + str(item["workflow_run"]["id"]))
        if (
            run["path"] == ".github/workflows/steward-text.yml"
            and run["event"] in ("schedule", "workflow_dispatch")
            and run["repository"]["full_name"]
            == run["head_repository"]["full_name"]
            == merges.CENTRAL
            and run["head_branch"] == "main"
            and run["conclusion"] == "success"
            and (cutoff is None or item["created_at"] < cutoff)
        ):
            return True
    return False


def queue(get=merges.read):
    registry = merges.Registry()
    repos = json.loads((ROOT / "docs/regional-sources.json").read_text()) + [
        "lean-canadian-law"
    ]
    jobs = []
    registered = profiles()
    for repo in repos:
        full = "richardsondx/" + repo
        for pr in get(full + "/pulls?state=open&per_page=100", True):
            if pr["draft"] or not (
                merges.CLAIM.search(pr["body"] or "")
                or pr["title"].lower().startswith("text:")
            ):
                continue
            path = f"{full}/pulls/{pr['number']}/files?per_page=2"
            files = get(path)
            if len(files) != 1:
                continue
            target = merges.artifact(registry, repo, files)
            indexed = full + "/" + files[0]["filename"] in registered
            if (target and target[1] == "text") or indexed:
                jobs.append({"repo": repo, "number": pr["number"]})
    for key, (_, number, _, _) in BACKFILLS.items():
        if "text" not in registry.reviews.get(key, {}):
            jobs.append({"repo": "lean-canadian-law", "number": number})
    return jobs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", action="store_true")
    parser.add_argument("--repo", default="lean-canadian-law")
    parser.add_argument("--pr", type=int)
    parser.add_argument("--bridges", type=Path)
    parser.add_argument("--pdfs", type=Path)
    args = parser.parse_args()
    if args.queue:
        value = "jobs=" + json.dumps(queue())
    else:
        if not args.pr or not args.bridges:
            parser.error("--pr and --bridges required")
        try:
            name = inspect_pr(args.repo, args.pr, args.bridges, args.pdfs)
            if not name:
                sys.exit(0)
            value = "receipt=" + name
        except (
            ValueError,
            subprocess.CalledProcessError,
            subprocess.TimeoutExpired,
        ) as error:
            print("Manual review required:", str(error)[:240])
            sys.exit(0)
    print(value)
    if os.getenv("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print(value, file=output)
