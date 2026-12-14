#!/usr/bin/env python3
"""Regression cases for named rational amounts in accounting check N1 (#127)."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from accounting import run_checks


def missing(amounts):
    rule = {
        "id": "R", "section": "1", "provision": "1", "kind": "definition",
        "actor": "taxpayer", "statement": "", "conditions": [], "formula": None,
        "amounts": amounts, "overrides": [], "defLinks": [],
    }
    text = "The amount is 1/2 and $2."
    el = ET.fromstring(f"<Section><Label>1</Label><Text>{text}</Text></Section>")
    flags = run_checks([rule], {"R": el}, {"R": text}, {}, None, {})
    return {f["evidence"].split(" in the provision")[0]
            for f in flags if f["check"] == "N1"}


# A denominator alone cannot account for an independent dollar amount.
assert missing([["half", 1, 2]]) == {"dollar amount $2"}
assert missing([["half", 2, 4]]) == {"dollar amount $2"}
assert missing([["other", 2, 5]]) == {"fraction 1/2", "dollar amount $2"}
assert missing([0.5, [2]]) == set()
assert "fraction 1/2" in missing([["invalid", True, 2]])
assert "fraction 1/2" in missing([["invalid", 1, 0]])
print("N1 named amount checks pass")
