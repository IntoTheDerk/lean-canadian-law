#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 438–443 (claim #1461)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]


BLOCK = "cc-maritime-property-boundaries"
MODULE = "CcMaritimePropertyBoundaries"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("438", "439", "440", "441", "442", "443")
SOURCE_DATES = ("2003-01-01", "2003-01-01", "2019-09-19", "2019-09-19", "2003-01-01", "2003-01-01")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"

PERSON = "CC-2-PERSON"
PART_XI_PROPERTY = "CC-428"
PART_XI_WILFUL = "CC-429-1"
EXTERNAL_DEFINITIONS = {
    "cc-appeals-supreme-court": {PERSON},
    "cc-mischief-general": {PART_XI_PROPERTY, PART_XI_WILFUL},
}


def rule(provision, kind, actor, statement, quote, *, suffix="", conditions=(), overrides=(), definitions=()):
    return {
        "id": "CC-" + provision.replace("(", "-").replace(")", "") + suffix,
        "provision": provision,
        "section": provision.split("(")[0],
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "defLinks": list(definitions),
        "amounts": [],
        "formula": None,
    }


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


ACTOR = "every person"
GUILT_COURT = "the court determining guilt"
PENALTY_COURT = "the sentencing court"
VESSEL = "The vessel is wrecked, stranded, abandoned or in distress."
NAVIGATION = "The signal, buoy or other sea-mark is used for navigation."
HARBOUR_BAR = "The material forms a natural bar necessary to the existence of a public harbour or a natural protection for that bar."
NO_PERMISSION = "The removal takes place without the Minister of Transport’s written permission."
PREJUDICE = "The intentional conduct prejudices a mortgagee, a hypothecary creditor or an owner in the shared statutory scope."
SURVEYOR = "The person acts in their operations as a land surveyor."
SURVEYOR_MARK = "The mark is a paragraph 443(1)(b) boundary mark lawfully placed by a land surveyor."
RESTORE = "In the common case, the surveyor carefully replaces the mark in its former position as it was before."
WORK_CONSTRAINT = "When completed, the highway or other work will make it impossible or impracticable for the mark to occupy its original position."
ORIGINAL_RECORD = "The surveyor establishes a permanent record sufficient to ascertain the original position in the clear shared case."


DATA = [
    rule(
        "438(1)(a)", "prohibition", ACTOR,
        "Intentionally preventing or impeding, or intentionally endeavouring to prevent or impede, the saving of a vessel that is wrecked, stranded, abandoned or in distress constitutes an offence.",
        "the saving of a vessel that is wrecked, stranded, abandoned or in distress",
        conditions=(VESSEL, "The person intentionally prevents or impedes, or intentionally endeavours to prevent or impede, the saving of the vessel."),
        definitions=(PERSON,),
    ),
    rule(
        "438(1)(b)", "prohibition", ACTOR,
        "Intentionally preventing or impeding, or intentionally endeavouring to prevent or impede, a person attempting to save a vessel that is wrecked, stranded, abandoned or in distress constitutes an offence.",
        "a person who attempts to save a vessel that is wrecked, stranded, abandoned or in distress",
        conditions=(VESSEL, "A person attempts to save the vessel and the actor intentionally prevents or impedes them or intentionally endeavours to do so."),
        definitions=(PERSON,),
    ),
    rule(
        "438(1)", "penalty", PENALTY_COURT,
        "On indictment, either branch of the subsection 438(1) offence is punishable by imprisonment for up to five years.",
        "guilty of an indictable offence and liable to imprisonment for a term of not more than five years",
        suffix="-INDICTABLE",
        conditions=("The person is convicted on indictment of the offence in subsection 438(1).",),
    ),
    rule(
        "438(1)", "penalty", PENALTY_COURT,
        "Either branch of the subsection 438(1) offence is punishable on summary conviction if prosecuted summarily.",
        "is guilty of an offence punishable on summary conviction",
        suffix="-SUMMARY",
        conditions=("The person is convicted summarily of the offence in subsection 438(1).",),
    ),
    rule(
        "438(2)", "prohibition", ACTOR,
        "Wilfully preventing or impeding, or wilfully endeavouring to prevent or impede, the saving of wreck is an offence punishable on summary conviction. Wreck takes its inclusive meaning from section 2.",
        "wilfully prevents or impedes or wilfully endeavours to prevent or impede the saving of wreck",
        conditions=("The object of the saving activity is wreck within section 2.", "The actor wilfully prevents or impedes, or wilfully endeavours to prevent or impede, the saving of the wreck."),
        definitions=(PERSON, PART_XI_WILFUL),
    ),
    rule(
        "439(1)", "prohibition", ACTOR,
        "Making a vessel or boat fast to a signal, buoy or other sea-mark used for navigation is an offence punishable on summary conviction.",
        "a signal, buoy or other sea-mark that is used for purposes of navigation",
        conditions=(NAVIGATION, "The person makes a vessel or boat fast to that navigation mark."),
        definitions=(PERSON,),
    ),
    rule(
        "439(2)", "prohibition", ACTOR,
        "Intentionally altering, removing or concealing a signal, buoy or other sea-mark used for navigation constitutes an offence.",
        "intentionally alters, removes or conceals",
        conditions=(NAVIGATION, "The person intentionally alters, removes or conceals that navigation mark."),
        definitions=(PERSON,),
    ),
    rule(
        "439(2)(a)", "penalty", PENALTY_COURT,
        "On indictment, the subsection 439(2) offence is punishable by imprisonment for up to ten years.",
        "liable to imprisonment for a term of not more than 10 years",
        conditions=("The person is convicted on indictment of the offence in subsection 439(2).",),
    ),
    rule(
        "439(2)(b)", "penalty", PENALTY_COURT,
        "The subsection 439(2) offence is punishable on summary conviction if prosecuted summarily.",
        "an offence punishable on summary conviction",
        conditions=("The person is convicted summarily of the offence in subsection 439(2).",),
    ),
    rule(
        "440", "prohibition", ACTOR,
        "Knowingly removing material that forms a natural bar necessary to the existence of a public harbour or a natural protection for it constitutes an offence when the Minister of Transport has not given written permission.",
        "knowingly and without the written permission of the Minister of Transport",
        conditions=("The person knowingly removes stone, wood, earth or other material.", HARBOUR_BAR, NO_PERMISSION),
        definitions=(PERSON,),
    ),
    rule(
        "440(a)", "penalty", PENALTY_COURT,
        "On indictment, the section 440 offence is punishable by imprisonment for up to two years.",
        "liable to imprisonment for a term of not more than two years",
        conditions=("The person is convicted on indictment of the section 440 offence.",),
    ),
    rule(
        "440(b)", "penalty", PENALTY_COURT,
        "The section 440 offence is punishable on summary conviction if prosecuted summarily.",
        "an offence punishable on summary conviction",
        conditions=("The person is convicted summarily of the section 440 offence.",),
    ),
    rule(
        "441", "prohibition", "the person in possession or occupation of the dwelling-house or other building",
        "Intentionally pulling down, demolishing or removing all or part of a dwelling-house or other building in the person’s possession or occupation, to the prejudice of a mortgagee, hypothecary creditor or owner, constitutes an offence. Dwelling-house has its section 2 meaning. French uses ‘créancier hypothécaire ou propriétaire’. Cases turning on a difference in the creditor language remain reserved.",
        "all or any part of a dwelling-house or other building of which they are in possession or occupation",
        suffix="-BUILDING",
        conditions=("The person intentionally pulls down, demolishes or removes all or part of a dwelling-house or other building in their possession or occupation.", PREJUDICE),
        definitions=(PERSON,),
    ),
    rule(
        "441", "prohibition", ACTOR,
        "Intentional severance to the prejudice of a mortgagee, hypothecary creditor or owner is an offence within this branch. English covers severing a fixture from the freehold to which it is fixed or severing movable property from the immovable property to which it is permanently attached or joined. French refers to a thing permanently fixed to or incorporated in the real property. Cases turning on these descriptions, the named creditor wording or a disputed possession or occupation requirement in the severance branch remain reserved.",
        "any movable property permanently attached or joined to the immovable property",
        suffix="-SEVERANCE",
        conditions=(
            PREJUDICE,
            "The person intentionally severs a fixture from the freehold to which it is fixed or severs movable property from the immovable property to which it is permanently attached or joined in the shared case.",
        ),
        definitions=(PERSON, PART_XI_PROPERTY),
    ),
    rule(
        "441(a)", "penalty", PENALTY_COURT,
        "On indictment, the section 441 offence is punishable by imprisonment for up to five years.",
        "liable to imprisonment for a term of not more than five years",
        conditions=("The person is convicted on indictment of the section 441 offence.",),
    ),
    rule(
        "441(b)", "penalty", PENALTY_COURT,
        "The section 441 offence is punishable on summary conviction if prosecuted summarily.",
        "an offence punishable on summary conviction",
        conditions=("The person is convicted summarily of the section 441 offence.",),
    ),
    rule(
        "442", "prohibition", ACTOR,
        "Wilfully pulling down, defacing, altering or removing an object planted or set up as the boundary line or part of the boundary line of land is an offence punishable on summary conviction.",
        "anything planted or set up as the boundary line or part of the boundary line of land",
        conditions=(
            "An object is planted or set up as the boundary line or part of the boundary line of land.",
            "The person wilfully pulls down, defaces, alters or removes that object.",
        ),
        definitions=(PERSON, PART_XI_WILFUL),
    ),
    rule(
        "443(1)(a)", "prohibition", ACTOR,
        "Intentionally pulling down, defacing, altering or removing a boundary mark lawfully placed to mark an international, provincial, county or municipal boundary constitutes an offence.",
        "a boundary mark lawfully placed to mark any international, provincial, county or municipal boundary",
        conditions=(
            "The mark is lawfully placed to mark an international, provincial, county or municipal boundary.",
            "The person intentionally pulls down, defaces, alters or removes that mark.",
        ),
        definitions=(PERSON,),
    ),
    rule(
        "443(1)(b)", "prohibition", ACTOR,
        "Intentionally pulling down, defacing, altering or removing a boundary mark lawfully placed by a land surveyor to mark a limit, boundary or angle of a concession, range, lot or parcel of land constitutes an offence, subject to the surveyor protections in subsection (2).",
        "a boundary mark lawfully placed by a land surveyor",
        conditions=(
            "A land surveyor lawfully placed the mark to indicate a limit, boundary or angle of a concession, range, lot or parcel of land.",
            "The person intentionally pulls down, defaces, alters or removes that mark.",
        ),
        definitions=(PERSON,),
    ),
    rule(
        "443(1)", "penalty", PENALTY_COURT,
        "On indictment, either branch of the subsection 443(1) offence is punishable by imprisonment for up to five years.",
        "guilty of an indictable offence and liable to imprisonment for a term of not more than five years",
        suffix="-INDICTABLE",
        conditions=("The person is convicted on indictment under subsection 443(1).",),
    ),
    rule(
        "443(1)", "penalty", PENALTY_COURT,
        "Either branch of the subsection 443(1) offence is punishable on summary conviction if prosecuted summarily.",
        "an offence punishable on summary conviction",
        suffix="-SUMMARY",
        conditions=("The person is convicted summarily under subsection 443(1).",),
    ),
    rule(
        "443(2)", "saving", GUILT_COURT,
        "A land surveyor does not commit the subsection 443(1) offence when a paragraph 443(1)(b) mark is taken up in the surveyor’s operations and the circumstances satisfy paragraph (2)(a) or (b). Each route carries its own limits.",
        "A land surveyor does not commit an offence under subsection (1) where, in his operations as a land surveyor",
        conditions=(SURVEYOR, SURVEYOR_MARK, "The circumstances satisfy paragraph 443(2)(a) or 443(2)(b)."),
        overrides=(
            edge("exception", "protection from the subsection 443(1) offence in the specified land surveyor operations", "A land surveyor does not commit an offence under subsection (1)", "The two stated exceptions concern only marked objects under paragraph (1)(b)."),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "443(2)(a)", "applicationGate", GUILT_COURT,
        "Apply the surveyor’s exclusion under subsection (2) if the surveyor takes up a paragraph 443(1)(b) mark when necessary in those operations and carefully restores it within the shared wording. English requires careful replacement ‘as it was before’; French specifies careful replacement in the former position. Cases turning on the form or extent of restoration are reserved.",
        "carefully replaces it as it was before he took it up",
        conditions=(SURVEYOR, SURVEYOR_MARK, "The surveyor takes up the mark when necessary.", RESTORE),
        definitions=(PERSON,),
    ),
    rule(
        "443(2)(b)", "applicationGate", GUILT_COURT,
        "Apply the surveyor’s exclusion if the paragraph 443(1)(b) mark is taken up while surveying for a highway or other work whose completion will make the original position impossible or impracticable, and the surveyor establishes a permanent record sufficient to ascertain that position. English says ‘permanent record’ and French ‘levé permanent’. A case turning on whether a record other than a survey is sufficient remains reserved.",
        "he establishes a permanent record of the original position sufficient to permit that position to be ascertained",
        conditions=(SURVEYOR, SURVEYOR_MARK, "The surveyor takes up the mark while surveying for a highway or other work.", WORK_CONSTRAINT, ORIGINAL_RECORD),
        definitions=(PERSON,),
    ),
]

COMBINATIONS = [
    ("CC-443-2", "protection from the subsection 443(1) offence in the specified land surveyor operations", "exception"),
]

GOLDEN_KINDS = [
    ("wrecked_vessel_route", "CC-438-1-a", "prohibition"),
    ("rescuer_route", "CC-438-1-b", "prohibition"),
    ("wreck_route", "CC-438-2", "prohibition"),
    ("navigation_attachment_route", "CC-439-1", "prohibition"),
    ("navigation_interference_route", "CC-439-2", "prohibition"),
    ("boundary_line", "CC-442", "prohibition"),
    ("surveyor_exclusion", "CC-443-2", "saving"),
]

GOLDEN_CONDITIONS = [
    ("vessel_status", "CC-438-1-b", VESSEL),
    ("navigation_use", "CC-439-2", NAVIGATION),
    ("harbour_bar", "CC-440", HARBOUR_BAR),
    ("written_permission_gate", "CC-440", NO_PERMISSION),
    ("protected_interest", "CC-441-BUILDING", PREJUDICE),
    ("survey_marker_only", "CC-443-2", SURVEYOR_MARK),
    ("restored_position", "CC-443-2-a", RESTORE),
    ("work_completion", "CC-443-2-b", WORK_CONSTRAINT),
    ("record_sufficient", "CC-443-2-b", ORIGINAL_RECORD),
]

def load_operating_sections(xml_path):
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    if body is None or root.get("{http://justice.gc.ca/lims}pit-date") != "2026-07-18":
        raise ValueError(f"Missing operative Criminal Code Body or wrong source pin in {xml_path}")
    sections = {}
    for section in body.iter("Section"):
        label = section.findtext("Label")
        if label not in SCOPE:
            continue
        if label in sections or section.get("in-force") == "no":
            raise ValueError(f"Duplicate or inactive Body section {label} in {xml_path}")
        sections[label] = section
    if set(sections) != set(SCOPE):
        raise ValueError(f"Incomplete operative scope in {xml_path}: {list(sections)}")
    dates = dict(zip(SCOPE, SOURCE_DATES, strict=True))
    for label, date in dates.items():
        if sections[label].get("{http://justice.gc.ca/lims}inforce-start-date") != date:
            raise ValueError(f"Incorrect source version for section {label} in {xml_path}")
    namespace = "{http://justice.gc.ca/lims}"
    amended = find_labelled(sections["439"], "2")
    if amended is None or amended.get(namespace + "inforce-start-date") != "2019-09-19":
        raise ValueError(f"Wrong subsection 439(2) version in {xml_path}")
    for label in ("438", "443"):
        subsection = find_labelled(sections[label], "1")
        paragraph = find_labelled(subsection, "b") if subsection is not None else None
        lang = root.get("{http://www.w3.org/XML/1998/namespace}lang")
        expected = {"en": "2019-09-19", "fr": "2003-01-01"}[lang]
        if paragraph is None or paragraph.get(namespace + "inforce-start-date") != expected:
            raise ValueError(f"Wrong source marker for section {label} in {xml_path}")
    parents = {child: parent for parent in body.iter() for child in parent}
    return sections, parents


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_name(rule_id):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", rule_id.replace(".", "_dot_"))


def words(value):
    return " ".join(value.split())


def render(rules, definitions):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Claim Claim #1461, parent stmt-671411fd. Criminal Code ss. 438–443.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "",
        f"namespace CaLaw.Rules.{MODULE}",
        "open CaLaw.Rules",
        "",
        f"def definitionIds : List String := [{', '.join(map(lean_str, sorted(definitions)))}]",
        "",
    ]
    for item in rules:
        lines.append(f"def {lean_name(item['id'])} : Rule :=")
        lines.append(f"  {{ id := {lean_str(item['id'])},")
        lines.append(f"    provision := {lean_str(item['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(item['section'])},")
        lines.append(f"    kind := .{item['kind']},")
        for field in ("actor", "statement"):
            lines.append(f"    {field} := {lean_str(item[field])},")
        conditions = ", ".join(map(lean_str, item["conditions"]))
        lines.append(f"    conditions := [{conditions}],")
        edges = []
        for override in item["overrides"]:
            encoded = str(override["targetEncoded"]).lower()
            edges.append(
                f"{{ kind := .{override['kind']}, target := {lean_str(override['target'])}, "
                f"targetEncoded := {encoded}, words := {lean_str(override['words'])}, "
                f"note := {lean_str(override['note'])} }}"
            )
        lines.append(f"    overrides := [{', '.join(edges)}],")
        lines.append(f"    quote := {lean_str(item['quote'])},")
        links = ", ".join(map(lean_str, item["defLinks"]))
        lines.extend([f"    defLinks := [{links}] }}", ""])
    names = ", ".join(lean_name(item["id"]) for item in rules)
    lines.extend([
        f"def sectionLabels : List String := [{', '.join(map(lean_str, SCOPE))}]",
        f"def rules : List Rule := [{names}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])
    for i, (rule_id, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(
            f"theorem combo_{i} : edgeExists rules {lean_str(rule_id)} "
            f"{lean_str(target)} .{kind} = true := by decide"
        )
    for label, rule_id, kind in GOLDEN_KINDS:
        lines.append(f"theorem golden_{label} : {lean_name(rule_id)}.kind = .{kind} := by decide")
    for label, rule_id, condition in GOLDEN_CONDITIONS:
        lines.append(
            f"theorem golden_{label} : {lean_str(condition)} ∈ {lean_name(rule_id)}.conditions := by decide"
        )
    lines.extend(["", f"end CaLaw.Rules.{MODULE}", ""])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    sources = {
        lang: load_operating_sections(SOURCE / folder / "C-46.xml")
        for lang, folder in (("en", "eng/acts"), ("fr", "fra/lois"))
    }
    rules = {item["id"]: item for item in DATA}
    if len(rules) != len(DATA) or len({lean_name(rid) for rid in rules}) != len(DATA):
        raise ValueError("Duplicate rule or Lean name")
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Rules do not cover the approved section labels")
    definitions = {item["id"] for item in DATA if item["kind"] == "definition"}
    for block, links in EXTERNAL_DEFINITIONS.items():
        export = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        existing = {entry["id"] for entry in export if entry["kind"] == "definition"}
        if not links <= existing:
            raise ValueError(f"Missing external definitions in {block}: {sorted(links - existing)}")
        definitions.update(links)
    for item in DATA:
        section = item["section"]
        subsections = re.findall(r"\(([\w.]+)\)", item["provision"][len(section):])
        for sections, _ in sources.values():
            element = sections[section]
            for component in subsections:
                element = find_labelled(element, component)
                if element is None:
                    raise ValueError(f"Missing bilingual provision: {item['provision']}")
        sections, parents = sources["en"]
        packet = packet_element(sections[section], parents, item)
        if packet is None:
            raise ValueError(f"No provision text for {item['id']}")
        text = words(" ".join(packet.itertext()))
        if words(item["quote"]) not in text:
            raise ValueError(f"Quote missing from {item['id']}: {item['quote']}")
        for override in item["overrides"]:
            if words(override["words"]) not in text:
                raise ValueError(f"Override words missing from {item['id']}: {override['words']}")
            override["targetEncoded"] = (
                override["kind"] != "deeming"
                and any(other is not item and other["provision"] == override["target"] for other in DATA)
            )
        if set(item["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link: {item['id']}")
    for rid, target, kind in COMBINATIONS:
        if not any(o["target"] == target and o["kind"] == kind for o in rules[rid]["overrides"]):
            raise ValueError(f"Missing golden edge: {rid} -> {target}")
    for name, rid, kind in GOLDEN_KINDS:
        if rules[rid]["kind"] != kind:
            raise ValueError(f"Wrong golden kind: {name}")
    for name, rid, condition in GOLDEN_CONDITIONS:
        if condition not in rules[rid]["conditions"]:
            raise ValueError(f"Missing golden condition: {name}")
    render(DATA, definitions)
    RULE_JSON.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [o for item in DATA for o in item["overrides"]]
    resolved = sum(o["targetEncoded"] for o in edges)
    kinds = Counter(item["kind"] for item in DATA)
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(kinds.items()))}; "
          f"{len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combinations; {len(GOLDEN_KINDS) + len(GOLDEN_CONDITIONS)} golden theorems")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
