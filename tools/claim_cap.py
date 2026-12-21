"""Enforce the contributor cap on open federal block issues. Dry run by default."""
import argparse
import json
import re
import subprocess
from pathlib import Path

LIMIT = 2
TITLE = re.compile(r"(Claim|Lift|Meaning):\s*`?([a-z0-9-]+)`?\s*", re.I)


def excess(issues, registry):
    groups = {}
    for issue in sorted(issues, key=lambda i: (i["created_at"], i["number"])):
        if "pull_request" in issue or issue["state"] != "open":
            continue
        match = TITLE.fullmatch(issue["title"])
        if not match:
            continue
        layer, block = (s.lower() for s in match.groups())
        # Retired split parents, fixes and jurisdiction claims have no block.
        if block not in registry or (registry[block] == "done") != (layer in {"lift", "meaning"}):
            continue
        key = (issue["user"]["login"].lower(), layer)
        held = groups.setdefault(key, [])
        if len(held) < LIMIT:
            held.append(issue["number"])
        else:
            yield issue, layer, block, held


def in_review(issue, block, pulls):
    number = issue["number"]
    author = issue["user"]["login"].lower()
    for pr in pulls:
        text = f'{pr["title"]}\n{pr["body"] or ""}'
        # Preserve draft PRs, explicit links from collaborators and branches
        # named for the block even if the contributor omitted the issue link.
        if re.search(rf"(?:#|/issues/){number}\b", text):
            return True
        if pr["user"]["login"].lower() == author and re.search(
            rf"\b{re.escape(block)}\b", text + "\n" + pr["head"]["ref"], re.I
        ):
            return True
    return False


def api(path, *args):
    return json.loads(subprocess.check_output(
        ["gh", "api", "repos/{owner}/{repo}/" + path, *args]
    ))


def pages(resource):
    data = api(resource + "?state=open&per_page=100&sort=created&direction=asc",
               "--paginate", "--slurp")
    return [item for page in data for item in page]


def enforce(apply):
    registry = json.loads(Path("docs/rules-blocks.json").read_text())
    blocks = {b["id"]: b["status"] for b in registry["blocks"]}
    candidates = list(excess(pages("issues"), blocks))
    for issue, layer, block, held in candidates:
        n = issue["number"]
        # Check again before writing. A claim may have changed or a slot
        # may have opened since the scan, especially during a backlog sweep.
        if apply:
            current = [api(f"issues/{i}") for i in [*held, n]]
            if (current[-1]["title"] != issue["title"] or
                    not list(excess(current, blocks))):
                continue
        if in_review(issue, block, pages("pulls")):
            print(f"Keeping #{n} under review")
            continue
        print(f"Over cap: #{n}, after #{held[0]} and #{held[1]}")
        if apply:
            name = {"claim": "rules (Layer 2)", "lift": "lift (Layer 3)", "meaning": "Meaning (Layer 4)"}[layer]
            reason = (f"The {name} limit is two open claims per contributor. "
                      f"#{held[0]} and #{held[1]} already occupy those slots. "
                      "This reservation is being released. You can claim the block "
                      "again if it is available when a slot opens.")
            api(f"issues/{n}/comments", "-f", f"body={reason}")
            api(f"issues/{n}", "-X", "PATCH", "-f", "state=closed",
                "-f", "state_reason=not_planned")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    enforce(parser.parse_args().apply)
