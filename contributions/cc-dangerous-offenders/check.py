"""Check the recorded independent verdicts and pre-draft cases against the export."""
from collections import Counter
from pathlib import Path
import json

here = Path(__file__).resolve().parent
def load(path):
    return json.loads(path.read_text())

rows = load(here.parents[1] / "results/cc-dangerous-offenders-rules.json")
rules = {row["id"]: row for row in rows}
first = load(here / "reading.json")["rules"]
last = load(here / "rejudgment.json")
assert len(first) == len({r["id"] for r in first}) == 72
assert len(rows) == len(rules) == len(last["rules"]) == 75
assert set(rules) == {r["id"] for r in last["rules"]}
assert set(rules) - {r["id"] for r in first} == {
    "CC-2-INTIMATE-PARTNER", "CC-2-PRISON", "CC-2-SUPERIOR-CRIMINAL-COURT"}
assert not last["omissions"] and not any(r["wrong"] for r in last["rules"])
print("First reading",sum(not r["wrong"] for r in first),"/",len(first),
      Counter(field for r in first for field in r["wrong"]))
print("Rejudgment",len(last["rules"]),"/",len(rules))
def check(key, kind, edges, amounts=()):
    r = rules["CC-"+key]
    assert r["kind"] == kind
    assert [(e["kind"], e["target"]) for e in r["overrides"]] == edges
    assert [x[1] for x in r["amounts"]] == list(amounts)
    return " ".join([r["statement"],*r["conditions"]])

notice = check("752.01-B","duty",[],[2])
assert "prior convictions" in notice and "family" in notice and "two years" not in notice
assert len(rules["CC-753-3"]["conditions"]) == 2
assert "after" in check("753-3","permission",[("notwithstanding","752.1(1)")]) or "follow" in rules["CC-753-3"]["statement"]
assert "all other" in check("753.2-1","duty",[("subjectTo","753.2(2)")])
assert "life imprisonment" in check("755-1","prohibition",[])
for key in ("758-2-A","758-2-B"):
    check(key,"power",[("notwithstanding","758(1)")])
check("761-1","duty",[("subjectTo","761(2)")],[7,2])
assert "before October 15, 1977" in check("761-2","duty",[],[1])
print("Six golden cases passed")
