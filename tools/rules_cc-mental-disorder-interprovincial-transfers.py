#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 672.86–672.89 (claim #1424)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-interprovincial-transfers"
MODULE = "CcMentalDisorderInterprovincialTransfers"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("672.86", "672.87", "672.88", "672.89")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
ACCUSED = "CC-672.1-ACCUSED"
COURT = "CC-672.1-COURT"
DISPOSITION = "CC-672.1-DISPOSITION"
HOSPITAL = "CC-672.1-HOSPITAL"
REVIEW_BOARD = "CC-672.1-REVIEW-BOARD"
AG_REFERENCE = "CC-672.1-AG-REFERENCE"
ATTORNEY_GENERAL = "CC-2-AG"
EXTERNAL_DEFINITIONS = {
    "cc-mental-disorder-definitions": {ACCUSED, COURT, DISPOSITION, HOSPITAL, REVIEW_BOARD, AG_REFERENCE},
    "cc-foundations-general": {ATTORNEY_GENERAL},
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


SOURCE_BOARD = "the Review Board of the province from which the accused is transferred"
RECEIVING_BOARD = "the Review Board of the province to which the accused is transferred"
BOTH_CONSENTS = "Each province gives consent through its Attorney General or through an officer authorized by that same Attorney General."
CONSENT_WORDING = (
    "The French text expresses officer designation as ‘le fonctionnaire que désigne l’un ou l’autre’. "
    "Cases turning on that formulation, including a claimed single-officer consent on both sides, are reserved."
)
STATUTORY_TRANSFER = "The accused was transferred under section 672.86."
OUTSIDE_TRANSFER = (
    "The accused, while detained in custody under a Review Board disposition, was transferred "
    "to another province otherwise than under section 672.86."
)
NONCUSTODIAL_ROUTE = "The accused is being transferred in accordance with subsection 672.86(2.1)."
WARRANT = "There is a warrant described in subsection 672.86(2)."
VALID_DISPOSITION = "An operative disposition under paragraph 672.54(c) governs the accused’s detention."
REVIEW_PROVISIONS = "sections 672.5 and 672.81 to 672.84"
AG_SCOPE = (ATTORNEY_GENERAL, AG_REFERENCE)

DATA = [
    rule(
        "672.86(1)", "permission", "the authority arranging the accused’s transfer",
        "The accused may be transferred to another place in Canada on the required recommendation and with consent from both provincial sides. " + CONSENT_WORDING,
        "may be transferred to any other place in Canada",
        conditions=(
            "The accused is detained in custody or directed to attend at a hospital pursuant to a disposition made by a court or Review Board under paragraph 672.54(c), or made by a court under section 672.58.",
            "The Review Board of the province where the accused is detained or directed to attend recommends transfer for reintegration into society, recovery, treatment or custody.",
            BOTH_CONSENTS,
        ),
        definitions=(ACCUSED, COURT, DISPOSITION, HOSPITAL, REVIEW_BOARD, *AG_SCOPE),
    ),
    rule(
        "672.86(2)", "duty", "an officer authorized by the Attorney General of the province where the accused is detained",
        "The authorized officer shall sign a warrant specifying the place in Canada to which the accused is to be transferred. The French text expressly makes the signed destination warrant necessary to carry out the custody transfer.",
        "shall sign a warrant specifying the place in Canada",
        conditions=("An accused who is detained in custody is to be transferred under the statutory transfer procedure.",),
        definitions=(ACCUSED, *AG_SCOPE),
    ),
    rule(
        "672.86(2.1)", "permission", "the authority arranging the accused’s transfer",
        ("An accused who is outside custody may be transferred to another place in Canada on the required recommendation "
         "and with consent from both provincial sides. The French text expressly adds custody as a purpose and uses "
         "‘en liberté’ for the accused’s status. Cases turning on custody as the sole purpose or on the status wording "
         "are reserved. " + CONSENT_WORDING),
        "An accused who is not detained in custody may be transferred to any other place in Canada",
        conditions=(
            "The accused is not detained in custody.",
            "The Review Board of the province from which the accused is to be transferred recommends transfer for reintegration into society, recovery or treatment.",
            BOTH_CONSENTS,
        ),
        definitions=(ACCUSED, REVIEW_BOARD, *AG_SCOPE),
    ),
    rule(
        "672.86(3)", "duty", SOURCE_BOARD,
        "Make an order directing either custody and transfer under the subsection (2) warrant route or attendance at a specified place in Canada with any conditions considered appropriate by either Board.",
        "the Review Board of the province from which the accused is being transferred shall, by order",
        conditions=(NONCUSTODIAL_ROUTE,),
        definitions=(ACCUSED, REVIEW_BOARD),
    ),
    rule(
        "672.86(3)(a)", "duty", SOURCE_BOARD,
        "In the custody branch, order that the accused be taken into custody and transferred under a subsection 672.86(2) warrant.",
        "direct that the accused be taken into custody and transferred pursuant to a warrant under subsection (2)",
        conditions=(NONCUSTODIAL_ROUTE, "The Board selects the custody-and-warrant route."),
        definitions=(ACCUSED, REVIEW_BOARD),
    ),
    rule(
        "672.86(3)(b)", "duty", SOURCE_BOARD,
        "In the attendance branch, order the accused to attend at a specified place in Canada subject to any conditions the receiving or sending Review Board considers appropriate.",
        "direct that the accused attend at a specified place in Canada",
        conditions=(NONCUSTODIAL_ROUTE, "The Board selects the attendance route."),
        definitions=(ACCUSED, REVIEW_BOARD),
    ),
    rule(
        "672.87(a)", "power", "the person responsible for custody of the accused",
        "The warrant authorizes that custodian to have the accused taken into custody and conveyed to the person in charge of the place specified in the warrant.",
        "to have the accused taken into custody and conveyed to the person in charge of the place specified in the warrant",
        conditions=(WARRANT, "The actor is responsible for custody of the accused."),
        definitions=(ACCUSED,),
    ),
    rule(
        "672.87(b)", "power", "the person specified in the warrant",
        "The warrant authorizes the specified person to detain the accused in accordance with the applicable paragraph 672.54(c) disposition.",
        "to detain the accused in accordance with any disposition",
        conditions=(WARRANT, VALID_DISPOSITION, "The actor is the person specified in the warrant."),
        definitions=(ACCUSED, DISPOSITION),
    ),
    rule(
        "672.88(1)", "applicationGate", RECEIVING_BOARD,
        f"The receiving Board has exclusive jurisdiction over the accused. For the specified powers and duties under {REVIEW_PROVISIONS}, treat the receiving Board as having made the disposition.",
        "has exclusive jurisdiction over the accused",
        suffix="-JURISDICTION",
        conditions=(STATUTORY_TRANSFER,),
        overrides=(edge("deeming", "the receiving Board’s treatment as the maker of the disposition for the specified powers and duties",
                        "as if that Review Board had made the disposition in respect of the accused"),),
        definitions=(ACCUSED, DISPOSITION, REVIEW_BOARD),
    ),
    rule(
        "672.88(1)", "power", RECEIVING_BOARD,
        f"The receiving Board may exercise the powers specified in {REVIEW_PROVISIONS} as if it had made the disposition.",
        "may exercise the powers",
        suffix="-POWERS",
        conditions=(STATUTORY_TRANSFER,),
        definitions=(ACCUSED, DISPOSITION, REVIEW_BOARD),
    ),
    rule(
        "672.88(1)", "duty", RECEIVING_BOARD,
        (f"The receiving Board shall perform the applicable duties specified in {REVIEW_PROVISIONS} as if it had made "
         "the disposition. The French text uses ‘peut exercer toutes les attributions’. Any dispute that turns on the "
         "modal wording is reserved."),
        "shall perform the duties mentioned in sections 672.5 and 672.81 to 672.84",
        suffix="-DUTIES",
        conditions=(STATUTORY_TRANSFER,),
        definitions=(ACCUSED, DISPOSITION, REVIEW_BOARD),
    ),
    rule(
        "672.88(2)", "power", "the Attorney General of the province to which the accused is transferred",
        f"The receiving Attorney General may make an agreement subject to the Criminal Code with the sending Attorney General that enables the sending Board to exercise the specified powers and perform the duties under {REVIEW_PROVISIONS}. The agreement governs the circumstances and terms of that authority.",
        "may enter into an agreement subject to this Act",
        conditions=(STATUTORY_TRANSFER,),
        overrides=(
            edge("notwithstanding", "672.88(1)", "Notwithstanding subsection (1)",
                 "The authorized scope of the sending Board’s functions is limited by the agreement."),
            edge("subjectTo", "the Criminal Code", "subject to this Act"),
        ),
        definitions=(ACCUSED, REVIEW_BOARD, *AG_SCOPE),
    ),
    rule(
        "672.89(1)", "applicationGate", SOURCE_BOARD,
        "The sending Board retains exclusive jurisdiction over the accused.",
        "has exclusive jurisdiction over the accused",
        suffix="-JURISDICTION",
        conditions=(OUTSIDE_TRANSFER,),
        definitions=(ACCUSED, DISPOSITION, REVIEW_BOARD),
    ),
    rule(
        "672.89(1)", "power", SOURCE_BOARD,
        f"The sending Board may continue to exercise the powers specified in {REVIEW_PROVISIONS}.",
        "may continue to exercise the powers",
        suffix="-POWERS",
        conditions=(OUTSIDE_TRANSFER,),
        definitions=(ACCUSED, DISPOSITION, REVIEW_BOARD),
    ),
    rule(
        "672.89(1)", "duty", SOURCE_BOARD,
        (f"The sending Board shall continue to perform the applicable duties specified in {REVIEW_PROVISIONS}. "
         "The French text uses ‘peut continuer à exercer les attributions’. Any dispute that turns on the modal "
         "wording is reserved."),
        "shall continue to perform the duties mentioned in sections 672.5 and 672.81 to 672.84",
        suffix="-DUTIES",
        conditions=(OUTSIDE_TRANSFER,),
        definitions=(ACCUSED, DISPOSITION, REVIEW_BOARD),
    ),
    rule(
        "672.89(2)", "power", "the Attorneys General of the sending and receiving provinces",
        f"After that transfer, the Attorneys General may make an agreement subject to the Criminal Code that enables the receiving Board to exercise the specified powers and perform the duties under {REVIEW_PROVISIONS}. The agreement governs the circumstances and terms of that authority.",
        "may, after the transfer is made, enter into an agreement subject to this Act",
        conditions=(OUTSIDE_TRANSFER,),
        overrides=(
            edge("notwithstanding", "672.89(1)", "Notwithstanding subsection (1)",
                 "The French version uses a saving formulation. Both permit the Code-subject agreement after transfer."),
            edge("subjectTo", "the Criminal Code", "subject to this Act"),
        ),
        definitions=(ACCUSED, DISPOSITION, REVIEW_BOARD, *AG_SCOPE),
    ),
]

COMBINATIONS = [
    ("CC-672.88-1-JURISDICTION", "the receiving Board’s treatment as the maker of the disposition for the specified powers and duties", "deeming"),
    ("CC-672.88-2", "672.88(1)", "notwithstanding"),
    ("CC-672.89-2", "672.89(1)", "notwithstanding"),
]
GOLDEN_KINDS = [
    ("initial_route", "CC-672.86-1", "permission"),
    ("sign_warrant", "CC-672.86-2", "duty"),
    ("noncustodial_route", "CC-672.86-2.1", "permission"),
    ("attendance_order", "CC-672.86-3-b", "duty"),
    ("delivery_power", "CC-672.87-a", "power"),
    ("detention_power", "CC-672.87-b", "power"),
    ("receiving_board", "CC-672.88-1-JURISDICTION", "applicationGate"),
    ("source_board", "CC-672.89-1-JURISDICTION", "applicationGate"),
]
GOLDEN_CONDITIONS = [
    ("bilateral_consent_initial", "CC-672.86-1", BOTH_CONSENTS),
    ("bilateral_consent_noncustodial", "CC-672.86-2.1", BOTH_CONSENTS),
    ("in_force_detention_disposition", "CC-672.87-b", VALID_DISPOSITION),
    ("under_section", "CC-672.88-1-JURISDICTION", STATUTORY_TRANSFER),
    ("outside_section", "CC-672.89-1-JURISDICTION", OUTSIDE_TRANSFER),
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
        "-- Claim #1424, parent stmt-1ef89170. Criminal Code ss. 672.86–672.89.",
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
