#!/usr/bin/env python3
"""Regression cases for repeated provision labels in accounting packets (#132)."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from accounting import packet_element


section = ET.fromstring("""
<Section><Label>39</Label>
  <Subsection><Label>(1)</Label>
    <Paragraph><Label>(a)</Label>
      <Clause><Label>(B)</Label><Text>Nested</Text></Clause>
    </Paragraph>
    <Paragraph><Label>(b)</Label><Text>Direct</Text></Paragraph>
  </Subsection>
  <Subsection><Label>(2)</Label>
    <Group><Paragraph><Label>(b)</Label><Text>Wrapped</Text></Paragraph></Group>
  </Subsection>
</Section>
""")
parents = {child: parent for parent in section.iter() for child in parent}


def select(path):
    rule = {"section": "39", "provision": "39" + path}
    return packet_element(section, parents, rule).findtext("Text")


assert select("(1)(b)") == "Direct"
assert select("(1)(a)(b)") == "Nested"
assert select("(2)(b)") == "Wrapped"
print("Provision path checks pass")
