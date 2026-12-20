#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 431–432 (claim #1456)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]


BLOCK = "cc-part-xi-protected-premises-recording"
MODULE = "CcPartXiProtectedPremisesRecording"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("431", "431.1", "431.2", "432")
SOURCE_DATES = ("2003-01-01", "2003-01-01", "2003-01-01", "2007-06-22")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"

PERSON = "CC-2-PERSON"
AG = "CC-2-AG"
DEVICE = "CC-431.2-1-DEVICE"
INFRASTRUCTURE = "CC-431.2-1-INFRASTRUCTURE"
MILITARY = "CC-431.2-1-MILITARY"
PUBLIC_USE = "CC-431.2-1-PUBLIC-USE"
PUBLIC_TRANSPORT = "CC-431.2-1-PUBLIC-TRANSPORT"
EXTERNAL_DEFINITIONS = {
    "cc-appeals-supreme-court": {PERSON},
    "cc-foundations-general": {AG},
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


PERSON_ACTOR = "every person"
GUILT_COURT = "the court determining guilt"
SENTENCING_COURT = "the sentencing court"
DEVICE_SCOPE = "The definition is used for section 431.2."
PROTECTED_PERSON = "The person connected with the premises, private accommodation or means of transport is internationally protected within section 2."
UN_PERSON = "The person connected with the premises, private accommodation or means of transport is a member of United Nations personnel or associated personnel within section 2."
LIKELY_DANGER = "The violent attack is likely to endanger that protected person’s life or liberty."
OFFENCE_CONDUCT = "The actor engages in one of the acts named in subsection 431.2(2) involving a device within subsection (1)."
PLACE = "The act involves a place of public use, a government or public facility within section 2, a public transportation system or an infrastructure facility, within the shared scope of the two texts."
PERSONAL_INTENT = "The actor intends to cause death or serious bodily injury."
DESTRUCTION_INTENT = "The actor intends extensive destruction of the relevant place, facility or system of a kind resulting in or likely to result in major economic loss. A case turning on whether the destruction must have occurred remains reserved."
RECORDING = "The person records in a movie theatre a performance of a cinematographic work within Copyright Act section 2, or its soundtrack, in the shared theatre-projection case."
NO_CONSENT = "The theatre manager did not consent to the recording."
COMMERCIAL_PURPOSE = "The person records for the purpose of sale, rental or other commercial distribution of a copy of the cinematographic work."
SECTION_432_CONVICTION = "A person is convicted of a section 432 offence."
USED_FOR_OFFENCE = "The thing was used in the commission of that offence."
OFFICIAL_DUTIES = "Military forces of a state undertake the activity in the exercise of their official duties."
OTHER_INTERNATIONAL_LAW = "The activity is governed by other rules of international law to the extent at issue."


DATA = [
    rule(
        "431", "prohibition", PERSON_ACTOR,
        "A violent attack on an internationally protected person’s official premises, private accommodation or means of transport is an offence if it is likely to endanger that person’s life or liberty. ‘Internationally protected person’ has the meaning in section 2. English says ‘such a person’ and French says ‘cette personne’. The record covers danger to the same qualifying person. A case involving danger to a different qualifying person is reserved.",
        "that is likely to endanger the life or liberty of such a person",
        suffix="-OFFENCE",
        conditions=(PROTECTED_PERSON, "The person commits a violent attack on the specified premises, accommodation or means of transport.", LIKELY_DANGER),
        definitions=(PERSON,),
    ),
    rule(
        "431", "penalty", SENTENCING_COURT,
        "The section 431 offence is indictable and carries a maximum of fourteen years’ imprisonment.",
        "is guilty of an indictable offence and liable to imprisonment for a term of not more than fourteen years",
        suffix="-PENALTY",
        conditions=("The person commits the section 431 offence.",),
    ),
    rule(
        "431.1", "prohibition", PERSON_ACTOR,
        "A violent attack on the official premises, private accommodation or means of transport of a member of United Nations personnel or associated personnel is an offence if it is likely to endanger that member’s life or liberty. These two personnel classes take their meanings from section 2. English says ‘such a person’ and French says ‘cette personne’. The record covers danger to the same qualifying member. A case involving danger to a different qualifying member is reserved.",
        "that is likely to endanger the life or liberty of such a person",
        suffix="-OFFENCE",
        conditions=(UN_PERSON, "The person commits a violent attack on the specified premises, accommodation or means of transport.", LIKELY_DANGER),
        definitions=(PERSON,),
    ),
    rule(
        "431.1", "penalty", SENTENCING_COURT,
        "The section 431.1 offence is indictable and carries a maximum of fourteen years’ imprisonment.",
        "is guilty of an indictable offence and liable to imprisonment for a term of not more than fourteen years",
        suffix="-PENALTY",
        conditions=("The person commits the section 431.1 offence.",),
    ),
    rule(
        "431.2(1)", "definition", "the Act",
        "For section 431.2, the first device category is an explosive or incendiary weapon or device designed to cause, or capable of causing, death, serious bodily injury or substantial material damage. The alternative is a weapon or device meeting the same design or capability standard through the effects of a hazardous agent or material described in paragraph (b).",
        "explosive or other lethal device means",
        suffix="-DEVICE",
        conditions=(DEVICE_SCOPE, "The item meets either statutory device category and the designated design or capability standard."),
    ),
    rule(
        "431.2(1)", "definition", "the Act",
        "For section 431.2, an infrastructure facility is a publicly or privately owned facility providing or distributing services for public benefit. The listed service categories are illustrative.",
        "a publicly or privately owned facility that provides or distributes services for the benefit of the public",
        suffix="-INFRASTRUCTURE",
        conditions=(DEVICE_SCOPE,),
    ),
    rule(
        "431.2(1)", "definition", "the Act",
        "For section 431.2, military forces of a state are armed forces organized, trained and equipped by the state in accordance with its law for the primary purpose of national defence or security, and persons supporting those forces under their formal command, control and responsibility.",
        "military forces of a state means the armed forces",
        suffix="-MILITARY",
        conditions=(DEVICE_SCOPE,),
        definitions=(PERSON,),
    ),
    rule(
        "431.2(1)", "definition", "the Act",
        "For section 431.2, a place of public use encompasses the parts of land, a building, street, waterway or other location open or accessible to members of the public continuously, periodically or occasionally. The statute’s examples remain subject to this public-access criterion.",
        "accessible or open to members of the public, whether on a continuous, periodic or occasional basis",
        suffix="-PUBLIC-USE",
        conditions=(DEVICE_SCOPE,),
    ),
    rule(
        "431.2(1)", "definition", "the Act",
        "For section 431.2, a public transportation system is a publicly or privately owned facility, conveyance or other thing used for publicly available services transporting persons or cargo.",
        "used in connection with publicly available services for the transportation of persons or cargo",
        suffix="-PUBLIC-TRANSPORT",
        conditions=(DEVICE_SCOPE,),
        definitions=(PERSON,),
    ),
    rule(
        "431.2(2)", "prohibition", PERSON_ACTOR,
        "The conduct specified in subsection 431.2(2), involving a statutory device and the named place or facility classes, is an offence on intent to cause death or serious bodily injury. English expressly says ‘public transportation system’ and names several directional relationships to the protected places. French says ‘système de transport’ in subsection (2) and ‘dans ou contre’, while subsection (1) defines the public transportation term. A case turning on the location or directional wording is reserved.",
        "with intent to cause death or serious bodily injury",
        suffix="-HARM",
        conditions=(OFFENCE_CONDUCT, PLACE, PERSONAL_INTENT),
        definitions=(PERSON, DEVICE, INFRASTRUCTURE, PUBLIC_USE, PUBLIC_TRANSPORT),
    ),
    rule(
        "431.2(2)", "prohibition", PERSON_ACTOR,
        "The other route through subsection 431.2(2) requires the specified conduct involving a statutory device and a named place or facility class, with intent to cause extensive destruction of a kind resulting in or likely to result in major economic loss. This loss qualification applies to the destruction-intent route. Cases involving unrealized destruction that turn on whether completion is necessary are reserved. The transportation and locative wording reservations also apply.",
        "with intent to cause extensive destruction of such a place, system or facility",
        suffix="-DESTRUCTION",
        conditions=(OFFENCE_CONDUCT, PLACE, DESTRUCTION_INTENT),
        definitions=(PERSON, DEVICE, INFRASTRUCTURE, PUBLIC_USE, PUBLIC_TRANSPORT),
    ),
    rule(
        "431.2(2)", "penalty", SENTENCING_COURT,
        "Both section 431.2(2) routes constitute an indictable offence punishable by imprisonment up to life.",
        "is guilty of an indictable offence and liable to imprisonment for life",
        suffix="-PENALTY",
        conditions=("The person commits the offence under subsection 431.2(2).",),
    ),
    rule(
        "431.2(3)", "applicationGate", GUILT_COURT,
        "Subsection 431.2(2) does not apply to an act or omission during armed conflict that conforms at its time and place to the customary or conventional international law applicable to that conflict.",
        "committed during an armed conflict",
        suffix="-ARMED-CONFLICT",
        conditions=(
            "An act or omission is committed during an armed conflict.",
            "At the time and place of its commission, the act or omission accords with the customary or conventional international law applicable to that conflict.",
        ),
        overrides=(
            edge("exception", "431.2(2)", "For greater certainty, subsection (2) does not apply", "The cited subsection is excluded when the armed-conflict conditions are fulfilled."),
        ),
    ),
    rule(
        "431.2(3)", "applicationGate", GUILT_COURT,
        "Subsection 431.2(2) does not apply to activities undertaken by military forces of a state in the exercise of their official duties to the extent those activities are governed by other international-law rules.",
        "activities undertaken by military forces of a state in the exercise of their official duties",
        suffix="-OFFICIAL-DUTIES",
        conditions=(OFFICIAL_DUTIES, OTHER_INTERNATIONAL_LAW),
        overrides=(
            edge("exception", "431.2(2)", "For greater certainty, subsection (2) does not apply", "The non-application extends only to the activity governed by other rules of international law."),
        ),
        definitions=(MILITARY,),
    ),
    rule(
        "432(1)", "prohibition", "the person making the recording in a movie theatre",
        "It is an offence to record in a movie theatre a performance of a cinematographic work within Copyright Act section 2, or its soundtrack, without the theatre manager’s consent. English locates the recording in the theatre. French describes the recorded work as projected in a theatre. The shared case covers recording that projection or its soundtrack in the theatre. A case turning on recording from outside the theatre is reserved.",
        "without the consent of the theatre manager",
        conditions=(RECORDING, NO_CONSENT),
        definitions=(PERSON,),
    ),
    rule(
        "432(1)(a)", "penalty", SENTENCING_COURT,
        "On indictment, the subsection 432(1) offence is punishable by imprisonment up to two years.",
        "liable to imprisonment for a term of not more than two years",
        conditions=("The person commits the subsection 432(1) offence and is prosecuted by indictment.",),
    ),
    rule(
        "432(1)(b)", "penalty", SENTENCING_COURT,
        "The subsection 432(1) offence may be prosecuted as an offence punishable on summary conviction.",
        "is guilty of an offence punishable on summary conviction",
        conditions=("The person commits the subsection 432(1) offence and is prosecuted summarily.",),
    ),
    rule(
        "432(2)", "prohibition", "the person making the recording in a movie theatre",
        "Recording a qualifying in-theatre performance or its soundtrack without the theatre manager’s consent is an offence under subsection 432(2) when done with the purpose of sale, rental or other commercial distribution of a copy of the cinematographic work. English locates the recording in the theatre. French describes the work as projected in a theatre. A case turning on recording from outside the theatre is reserved here as well.",
        "for the purpose of the sale, rental or other commercial distribution of a copy of the cinematographic work",
        conditions=(RECORDING, NO_CONSENT, COMMERCIAL_PURPOSE),
        definitions=(PERSON,),
    ),
    rule(
        "432(2)(a)", "penalty", SENTENCING_COURT,
        "On indictment, the subsection 432(2) offence is punishable by imprisonment up to five years.",
        "liable to imprisonment for a term of not more than five years",
        conditions=("The person commits the subsection 432(2) offence and is prosecuted by indictment.",),
    ),
    rule(
        "432(2)(b)", "penalty", SENTENCING_COURT,
        "The subsection 432(2) offence may be prosecuted as an offence punishable on summary conviction.",
        "is guilty of an offence punishable on summary conviction",
        conditions=("The person commits the subsection 432(2) offence and is prosecuted summarily.",),
    ),
    rule(
        "432(3)", "power", "the court dealing with the section 432 conviction",
        "In addition to any punishment, the court may order forfeiture of a thing used in the offence to the Crown in right of the province. English refers to the province where proceedings are taken and French to the province where the prosecution was instituted. A transferred proceeding that turns on the difference is reserved. Subsection (4) limits the order where a non-party owns the thing.",
        "the court may order that anything that is used in the commission of the offence be forfeited",
        suffix="-FORFEITURE",
        conditions=(SECTION_432_CONVICTION, USED_FOR_OFFENCE),
        definitions=(PERSON,),
    ),
    rule(
        "432(3)", "power", "the Attorney General",
        "Direct the disposal of a thing after its forfeiture under subsection 432(3). The forfeited thing may be disposed of as directed.",
        "Anything that is forfeited may be disposed of as the Attorney General directs",
        suffix="-DISPOSAL",
        conditions=("The thing is forfeited under subsection 432(3).",),
        definitions=(AG,),
    ),
    rule(
        "432(4)", "prohibition", "the court considering a subsection 432(3) forfeiture order",
        "Do not order forfeiture under subsection 432(3) of property owned by a non-party to the offence. English uses ‘not a party to the offence’ and French uses ‘n’a pas participé à l’infraction’. A dispute turning on participation versus legal party status is reserved.",
        "No order may be made under subsection (3)",
        conditions=("The thing is owned by a person who is not a party to the offence in the clear shared case.",),
        overrides=(
            edge("exception", "power to order forfeiture under subsection 432(3)", "No order may be made under subsection (3)", "Limits the power to make the forfeiture order, before the separate disposal power. It protects a non-party’s property regardless of use in the offence."),
        ),
        definitions=(PERSON,),
    ),
]

COMBINATIONS = [
    ("CC-431.2-3-ARMED-CONFLICT", "431.2(2)", "exception"),
    ("CC-431.2-3-OFFICIAL-DUTIES", "431.2(2)", "exception"),
    ("CC-432-4", "power to order forfeiture under subsection 432(3)", "exception"),
]

GOLDEN_KINDS = [
    ("protected_person_offence", "CC-431-OFFENCE", "prohibition"),
    ("un_personnel_offence", "CC-431.1-OFFENCE", "prohibition"),
    ("public_use_definition", "CC-431.2-1-PUBLIC-USE", "definition"),
    ("personal_harm_route", "CC-431.2-2-HARM", "prohibition"),
    ("destruction_route", "CC-431.2-2-DESTRUCTION", "prohibition"),
    ("forfeiture_power", "CC-432-3-FORFEITURE", "power"),
    ("innocent_owner_bar", "CC-432-4", "prohibition"),
]

GOLDEN_CONDITIONS = [
    ("protected_danger", "CC-431-OFFENCE", LIKELY_DANGER),
    ("un_danger", "CC-431.1-OFFENCE", LIKELY_DANGER),
    ("harm_intent", "CC-431.2-2-HARM", PERSONAL_INTENT),
    ("economic_loss", "CC-431.2-2-DESTRUCTION", DESTRUCTION_INTENT),
    ("military_official_duties", "CC-431.2-3-OFFICIAL-DUTIES", OFFICIAL_DUTIES),
    ("military_external_law", "CC-431.2-3-OFFICIAL-DUTIES", OTHER_INTERNATIONAL_LAW),
    ("manager_consent_gate", "CC-432-1", NO_CONSENT),
    ("commercial_purpose", "CC-432-2", COMMERCIAL_PURPOSE),
    ("conviction_forfeiture", "CC-432-3-FORFEITURE", SECTION_432_CONVICTION),
    ("used_for_offence", "CC-432-3-FORFEITURE", USED_FOR_OFFENCE),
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
        "-- Claim Claim #1456, parent stmt-671411fd. Criminal Code ss. 431–432.",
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
