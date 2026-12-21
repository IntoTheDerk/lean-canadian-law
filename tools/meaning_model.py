"""Maintain model labels from self-reported Meaning PR declarations."""
import json
import os
import re
import subprocess

MODELS = ("GPT 6.3 Astra", "GPT Sol 6.2", "Opus 5.5", "Fable 5.2")
FIELD = re.compile(r"^[ \t]*(?:[-+]\s*)?model family and version[ \t]*:[ \t]*(.*)$", re.I)
PREFIX = "model: "


def is_meaning(pr):
    return bool(re.match(r"^meaning\s*:", pr.get("title", ""), re.I))


def declaration(pr):
    lines = (pr.get("body") or "").replace("*", "").splitlines()
    values = [m[1].strip() for line in lines if (m := FIELD.match(line))]
    if len(values) != 1:
        return None
    value = values[0]
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9 .+/-]{1,41}", value) or not re.search(r"[0-9]", value):
        return None
    return next((m for m in MODELS if m.casefold() == value.casefold()), value)


def model_tag(model):
    # Keep the repository label vocabulary bounded for public contributions.
    return PREFIX + (model if model in MODELS else "other")


def tags(pr):
    return {label["name"] for label in pr["labels"] if label["name"].startswith(PREFIX)}


def route(pr):
    model = declaration(pr)
    if not model:
        return "hold Meaning: require one drafting model and version"
    if tags(pr) != {model_tag(model)}:
        return "hold Meaning: verify drafting model label"
    return f"Meaning drafted by {model} (declared) — independent proof review required"


def sync(pr, request):
    old = tags(pr) & {model_tag(m) for m in (*MODELS, "other")}
    if not is_meaning(pr):
        return
    model = declaration(pr)
    wanted = {model_tag(model)} if model else set()
    if old != wanted:
        from urllib.parse import quote
        path = f"issues/{pr['number']}/labels"
        for label in old - wanted:
            request("DELETE", path + "/" + quote(label, safe=""))
        if wanted:
            # The issue labels endpoint only attaches existing repository labels.
            label = model_tag(model)
            labels = json.loads(request("GET", "labels?per_page=100"))
            if not any(item["name"] == label for item in labels):
                try:
                    request("POST", "labels", {"name": label, "color": "E9DDF6"})
                except subprocess.CalledProcessError:
                    request("GET", "labels/" + quote(label, safe=""))
            request("POST", path, {"labels": sorted(wanted)})
    if not model:
        raise SystemExit("Declare one drafting model in 'Model family and version: ...'.")


if __name__ == "__main__":
    def api(method, path, body=None):
        args = ["gh", "api", "--method", method, "repos/" + os.environ["GITHUB_REPOSITORY"] + "/" + path]
        if body:
            args += ["--input", "-"]
        return subprocess.check_output(args, input=json.dumps(body).encode() if body else None)

    sync(json.loads(api("GET", "pulls/" + str(int(os.environ["PR_NUMBER"])))), api)
