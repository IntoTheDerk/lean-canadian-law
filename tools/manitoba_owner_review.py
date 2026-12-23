"""Owner-authorized, revision-specific Manitoba review receipts.

The owner may waive a separate GitHub approver after two model reviews.
The ordinary claim, sequence, merge and source-path checks still apply.
"""
KEYS = frozenset({
    "mb-pair-a7", "mb-c221", "mb-o8", "mb-4-2021", "mb-73-2010",
    "mb-78-2023", "mb-79-2023", "mb-80-2023", "mb-82-2023",
    "mb-121-2013", "mb-208-2014",
})
OWNER_ID = 812376
MODELS = ("gpt-6.2-astra", "gpt-6.3-astra")


def approved(get, full, pr, key, layer, files, reviews):
    if (full != "richardsondx/lean-manitoba-law" or key not in KEYS
            or layer not in ("text", "rules", "logic", "meaning")
            or pr["user"]["id"] != OWNER_ID
            or (pr.get("merged_by") or {}).get("id") != OWNER_ID
            or len(files) != 1 or files[0]["status"] != "added"
            or files[0]["filename"] != f"contributions/{key}/{layer}."
                + ("md" if layer == "text" else "lean")
):
        return False
    head = pr["head"]["sha"]
    marker = f"Manitoba owner approval: {layer} {head}"
    # Review decisions are evaluated as of merge. A later decision by the same
    # reviewer supersedes an earlier request for changes.
    decisions = {}
    for review in sorted(reviews, key=lambda r: r["id"]):
        user = review.get("user") or {}
        if (user.get("id") and review.get("submitted_at")
                and review["submitted_at"] <= pr["merged_at"]
                and review["state"] in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED")):
            decisions[user["id"]] = review["state"]
    if "CHANGES_REQUESTED" in decisions.values():
        return False
    comments = get(f"{full}/issues/{pr['number']}/comments?per_page=100", True)
    decisions = []
    for comment in comments:
        lines = (comment.get("body") or "").splitlines()
        if ((comment.get("user") or {}).get("id") != OWNER_ID
                or not comment.get("created_at") or not comment.get("updated_at")
                or comment["created_at"] > pr["merged_at"]
                or comment["updated_at"] > pr["merged_at"]):
            continue
        if any(line.startswith((f"Manitoba owner approval: {layer} ",
                                f"Manitoba owner rejection: {layer} ")) for line in lines):
            decisions.append((comment["updated_at"], comment.get("id", 0), lines))
    if not decisions:
        return False
    lines = max(decisions, key=lambda d: (d[0], d[1]))[2]
    owner_lines = [line for line in lines if line.startswith(
        ("Manitoba owner approval:", "Manitoba owner rejection:"))]
    if owner_lines != [marker]:
        return False
    # Text reviews attest source provenance. Other layers must explicitly
    # attest the full registered scope, including any documented exclusions.
    if layer != "text" and "Manitoba coverage: full registered scope" not in lines:
        return False
    for model in MODELS:
        verdicts = [line for line in lines if line.startswith(f"Model review {model}:")]
        if (len(verdicts) != 1 or not verdicts[0].startswith(f"Model review {model}: PASS — ")
                or len(verdicts[0].split(" — ", 1)[1].strip()) < 20):
            return False
    path = files[0]["filename"]
    def blob(ref):
        return get(f"{full}/contents/{path}?ref={ref}")["sha"]
    return blob(head) == blob(pr["merge_commit_sha"])
