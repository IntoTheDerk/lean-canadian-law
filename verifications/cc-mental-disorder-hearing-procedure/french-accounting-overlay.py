"""Use exact French anchors in an accounting copy; do not alter the rule export."""
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

sys.path.insert(0, "tools")
from accounting import find_labelled

ROOT = Path("src-data/laws-lois-xml/fra/lois/C-46.xml")
root = ElementTree.parse(ROOT).getroot()
section = next(node for node in root.findall("Body/Section") if node.findtext("Label") == "672.5")
data = json.loads(Path("results/cc-mental-disorder-hearing-procedure-rules.json").read_text())
french_edges = {
    "CC-672.5-9": "Sous réserve du paragraphe (10)",
    "CC-672.5-13.01": "Malgré le paragraphe (13)",
    "CC-672.5-15.1": "sauf s’il est d’avis que cette mesure nuirait à la bonne administration de la justice",
}
for rule in data:
    node = section
    for label in re.findall(r"\(([^)]+)\)", rule["provision"]):
        result = find_labelled(node, label)
        if result is None and rule["provision"] in {"672.5(8)(a)", "672.5(8)(b)"}:
            break
        assert result is not None, rule["id"]
        node = result
    text = " ".join("".join(node.find("Text").itertext()).split())
    rule["quote"] = " ".join(text.split()[:14])
    for edge in rule["overrides"]:
        edge["words"] = french_edges[rule["id"]]
        assert edge["words"] in text
Path(sys.argv[1]).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
