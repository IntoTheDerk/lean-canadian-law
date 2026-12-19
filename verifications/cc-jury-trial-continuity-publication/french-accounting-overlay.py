"""Prepare scan-only French quote anchors while preserving the submitted English data."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from accounting import find_labelled, load_sections

rows = json.loads(Path("results/cc-jury-trial-continuity-publication-rules.json").read_text())
sections, _ = load_sections("src-data/laws-lois-xml/fra/lois/C-46.xml", {r["section"] for r in rows})
for row in rows:
    node = sections[row["section"]]
    parent = None
    for label in re.findall(r"\(([^)]+)\)", row["provision"]):
        parent = node
        node = find_labelled(node, label)
        assert node is not None, row["id"]
    row["quote"] = " ".join("".join(node.find("Text").itertext()).split())
    for edge in row["overrides"]:
        anchor_node = parent if row["provision"].startswith("649(2)(") else node
        edge["words"] = " ".join("".join(anchor_node.find("Text").itertext()).split())
Path(sys.argv[1]).write_text(json.dumps(rows, ensure_ascii=False))
