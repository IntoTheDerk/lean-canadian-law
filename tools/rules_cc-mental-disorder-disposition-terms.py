#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 672.54–672.57 (claim #1446)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]


BLOCK = "cc-mental-disorder-disposition-terms"
MODULE = "CcMentalDisorderDispositionTerms"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("672.54", "672.5401", "672.541", "672.542", "672.55", "672.56", "672.57")
SOURCE_DATES = (
    "2014-07-11", "2014-07-11", "2014-07-11", "2014-07-11", "2006-01-02",
    "2014-07-11", "2003-01-01",
)
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"

ACCUSED = "CC-672.1-ACCUSED"
COURT = "CC-672.1-COURT"
DISPOSITION = "CC-672.1-DISPOSITION"
HIGH_RISK = "CC-672.1-HIGH-RISK"
HOSPITAL = "CC-672.1-HOSPITAL"
NCR = "CC-672.1-NCR-VERDICT"
BOARD = "CC-672.1-REVIEW-BOARD"
PERSON = "CC-2-PERSON"
VICTIM = "CC-2-VICTIM"
SIGNIFICANT_THREAT = "CC-672.5401"

EXTERNAL_DEFINITIONS = {
    "cc-mental-disorder-definitions": {
        ACCUSED, COURT, DISPOSITION, HIGH_RISK, HOSPITAL, NCR, BOARD,
    },
    "cc-appeals-supreme-court": {PERSON},
    "cc-foundations-general": {VICTIM},
}

FRENCH_INLINE_672_56 = {
    "672.56(2)(a)": "est tenue de porter cette décision au dossier de l’accusé",
    "672.56(2)(b)": "d’en aviser l’accusé et, si le resserrement des privations demeure en vigueur",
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


ISSUER = "the court or Review Board"
BOARD_ACTOR = "the Review Board"
HOSPITAL_DELEGATE = "the person in charge of the hospital acting under the Review Board’s delegation"
TERMS_ACTOR = "the court or Review Board holding a hearing referred to in section 672.5"
HOSPITAL_DISPOSITION = "The court or Review Board makes a disposition under paragraph 672.54(c)."
DISPOSITION_TRIGGER = "The court or Review Board makes a disposition under subsection 672.45(2), section 672.47, subsection 672.64(3), section 672.83 or section 672.84."
NCR_VERDICT = "An NCR verdict has been rendered in respect of the accused."
STATEMENT_FILED = "A victim filed the statement in accordance with subsection 672.5(14)."
HEARING_672_5 = "The court or Review Board holds a hearing referred to in section 672.5."
CONSENT = "The accused consents to the condition regarding the psychiatric or other treatment."
NECESSARY_TREATMENT = "The court or Review Board considers the condition reasonable and necessary in the interests of the accused."
DELEGATION = "The Review Board delegates authority under subsection 672.56(1) within the disposition’s limits and conditions."
SIGNIFICANT_INCREASE = "Acting under the Review Board’s delegated authority, the person significantly increases the restrictions on the accused’s liberty in the common covered case."
MORE_THAN_SEVEN_DAYS = "The increased restrictions remain in force for more than seven days."


DATA = [
    rule(
        "672.54", "duty", ISSUER,
        "Make one of the listed dispositions that is necessary and appropriate in the circumstances. Consider public safety as the paramount consideration and also consider the accused’s mental condition, reintegration into society and other needs. For the cross-reference to subsection 672.64(3), that subsection requires a paragraph (c) hospital disposition after a high-risk finding.",
        "make one of the following dispositions that is necessary and appropriate in the circumstances",
        conditions=(DISPOSITION_TRIGGER,),
        definitions=(COURT, BOARD, DISPOSITION, ACCUSED),
    ),
    rule(
        "672.54(a)", "duty", ISSUER,
        "By order, absolutely discharge the accused who has received an NCR verdict where the court or Board is of the opinion that the accused is not a significant threat to public safety within section 672.5401.",
        "by order, direct that the accused be discharged absolutely",
        conditions=(
            DISPOSITION_TRIGGER, NCR_VERDICT,
            "The court or Review Board is of the opinion that the accused is not a significant threat to public safety.",
        ),
        definitions=(COURT, BOARD, DISPOSITION, ACCUSED, NCR, SIGNIFICANT_THREAT),
    ),
    rule(
        "672.54(b)", "power", ISSUER,
        "By order, discharge the accused subject to the conditions the court or Review Board considers appropriate, as a disposition governed by section 672.54’s selection duty.",
        "direct that the accused be discharged subject to such conditions",
        conditions=(DISPOSITION_TRIGGER, "A conditional discharge is the necessary and appropriate disposition in the circumstances under section 672.54."),
        definitions=(COURT, BOARD, DISPOSITION, ACCUSED),
    ),
    rule(
        "672.54(c)", "power", ISSUER,
        "By order, detain the accused in custody in a hospital subject to the conditions the court or Review Board considers appropriate, as a disposition governed by section 672.54’s selection duty. Subsection 672.64(3) prescribes this route and limits the terms in its high-risk circumstances.",
        "direct that the accused be detained in custody in a hospital",
        conditions=(DISPOSITION_TRIGGER, "Custody in hospital is the necessary and appropriate disposition in the circumstances under section 672.54."),
        definitions=(COURT, BOARD, DISPOSITION, ACCUSED, HOSPITAL),
    ),
    rule(
        "672.5401", "definition", "the Act",
        "For section 672.54, a significant threat to public safety is a risk of serious physical or psychological harm to members of the public arising from conduct criminal in nature, whether or not violent. Members of the public include offence victims and witnesses and persons under eighteen.",
        "a significant threat to the safety of the public means a risk of serious physical or psychological harm",
        conditions=("The definition is used for section 672.54.",),
        definitions=(PERSON, VICTIM),
    ),
    rule(
        "672.541(a)", "duty", ISSUER,
        "When determining the appropriate disposition or conditions under section 672.54, take into consideration every victim statement filed under subsection 672.5(14) to the extent relevant to the section 672.54 criteria.",
        "take into consideration any statement filed by a victim",
        conditions=(
            NCR_VERDICT, STATEMENT_FILED,
            "The hearing is held under section 672.45, 672.47, 672.64, 672.81 or 672.82, or subsection 672.84(5).",
            "Consider the statement only to the extent relevant to the section 672.54 criteria.",
        ),
        definitions=(COURT, BOARD, ACCUSED, NCR, DISPOSITION, VICTIM),
    ),
    rule(
        "672.541(b)", "duty", "the court deciding whether to make or revoke a high-risk finding",
        "In deciding whether to find the accused high-risk or revoke that finding, take into consideration each victim statement filed under subsection 672.5(14) to the extent relevant to the corresponding criteria in subsection 672.64(1) or 672.84(3).",
        "in deciding whether to find that the accused is a high-risk accused, or to revoke such a finding",
        conditions=(
            NCR_VERDICT, STATEMENT_FILED,
            "The hearing is under section 672.64 for the designation or subsection 672.84(3) for revocation.",
            "Consider the statement only to the extent relevant to the applicable designation or revocation criteria.",
        ),
        definitions=(COURT, ACCUSED, NCR, HIGH_RISK, VICTIM),
    ),
    rule(
        "672.541(c)", "duty", "the Review Board deciding whether to refer the high-risk finding to the court",
        "When determining whether to refer the finding that the accused is high-risk to the court for review, take into consideration each victim statement filed under subsection 672.5(14) to the extent relevant to subsection 672.84(1)’s criteria.",
        "in determining whether to refer to the court for review the finding that the accused is a high-risk accused",
        conditions=(
            NCR_VERDICT, STATEMENT_FILED,
            "The hearing is under section 672.81 or 672.82 and concerns a high-risk accused.",
            "Consider the statement only to the extent relevant to the subsection 672.84(1) criteria.",
        ),
        definitions=(COURT, BOARD, ACCUSED, NCR, HIGH_RISK, VICTIM),
    ),
    rule(
        "672.542", "duty", TERMS_ACTOR,
        "Consider whether it is desirable for anyone’s safety and security to include a condition described in paragraphs (a) or (b) in the disposition. Give particular consideration to victims or witnesses of the offence and justice system participants, whose meaning comes from section 2. French expressly refers to including all or part of the listed obligations. English presents the alternatives with ‘or’. A case turning on the permissible combination is reserved.",
        "shall consider whether it is desirable, in the interests of the safety and security of any person",
        conditions=(HEARING_672_5,),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION, PERSON, VICTIM),
    ),
    rule(
        "672.542(a)", "duty", TERMS_ACTOR,
        "Consider whether a desirable protective condition would require the accused to refrain from communicating directly or indirectly with a victim, witness or other person identified in the disposition.",
        "abstain from communicating, directly or indirectly, with any victim, witness or other person identified in the disposition",
        suffix="-CONTACT",
        conditions=(HEARING_672_5,),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION, PERSON, VICTIM),
    ),
    rule(
        "672.542(a)", "duty", TERMS_ACTOR,
        "Consider whether a desirable protective condition would require the accused to stay away from a place specified in the disposition.",
        "refrain from going to any place specified in the disposition",
        suffix="-PLACE",
        conditions=(HEARING_672_5,),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION),
    ),
    rule(
        "672.542(b)", "duty", TERMS_ACTOR,
        "Consider whether it is desirable to require the accused to comply with any other condition specified in the disposition that the court or Board considers necessary to ensure the safety and security of the persons described in section 672.542.",
        "comply with any other condition specified in the disposition",
        conditions=(HEARING_672_5, "For this category, the court or Review Board considers the other condition necessary to ensure the relevant persons’ safety and security."),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION, PERSON),
    ),
    rule(
        "672.55(1)", "prohibition", ISSUER,
        "A section 672.54 disposition must not direct that psychiatric or other treatment be carried out or that the accused submit to it. The exception permits a condition regarding treatment within the limits separately stated in this subsection.",
        "No disposition made under section 672.54 shall direct that any psychiatric or other treatment of the accused be carried out",
        suffix="-DIRECTION",
        conditions=("The court or Review Board makes a disposition under section 672.54.",),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION),
    ),
    rule(
        "672.55(1)", "permission", ISSUER,
        "Include a condition concerning psychiatric or other treatment in a section 672.54 disposition if the accused consents to the condition and the court or Review Board considers it both reasonable and necessary in the accused’s interests.",
        "the disposition may include a condition regarding psychiatric or other treatment",
        suffix="-CONDITION",
        conditions=("The court or Review Board makes a disposition under section 672.54.", CONSENT, NECESSARY_TREATMENT),
        overrides=(
            edge("exception", "prohibition on directing treatment or submission to treatment in a section 672.54 disposition", "except that the disposition may include a condition regarding psychiatric or other treatment", "This permits only the specified consented treatment condition, within the stated requirements. It gives no authority to direct treatment or submission."),
        ),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION),
    ),
    rule(
        "672.56(1)", "power", BOARD_ACTOR,
        "Delegate to the person in charge of the hospital authority to increase or decrease the accused’s restrictions on liberty within any limits and subject to any conditions specified in the disposition.",
        "may delegate to the person in charge of the hospital authority",
        suffix="-DELEGATION",
        conditions=("The Review Board makes a disposition in respect of the accused under paragraph 672.54(b) or (c).",),
        overrides=(
            edge("subjectTo", "conditions in the Review Board’s disposition", "subject to any conditions set out in that disposition"),
        ),
        definitions=(BOARD, ACCUSED, DISPOSITION, HOSPITAL, PERSON),
    ),
    rule(
        "672.56(1)", "definition", "the Act",
        "For purposes of the Criminal Code, a direction properly made under this delegation is deemed to be a Review Board disposition.",
        "any direction so made is deemed for the purposes of this Act to be a disposition made by the Review Board",
        suffix="-DEEMING",
        conditions=(DELEGATION, "The hospital official in charge makes a direction under the delegated authority, within the disposition’s limits and conditions."),
        overrides=(
            edge("deeming", "a disposition made by the Review Board", "is deemed for the purposes of this Act to be a disposition made by the Review Board"),
        ),
        definitions=(BOARD, ACCUSED, DISPOSITION, HOSPITAL),
    ),
    rule(
        "672.56(1.1)", "applicationGate", HOSPITAL_DELEGATE,
        "A delegated direction concerning a high-risk accused is subject to subsection 672.64(3) within the shared scope. English makes ‘any direction’ subject to those restrictions. French specifically refers to the power to relax restrictions. A case that turns on applying this subsection to an increase-only direction is reserved.",
        "any direction is subject to the restrictions set out in subsection 672.64(3)",
        conditions=(DELEGATION, "The accused is a high-risk accused.", "The proposed direction relaxes restrictions in the clear shared case."),
        overrides=(
            edge("subjectTo", "672.64(3)", "subject to the restrictions set out in subsection 672.64(3)"),
        ),
        definitions=(BOARD, ACCUSED, HIGH_RISK, HOSPITAL, DISPOSITION),
    ),
    rule(
        "672.56(2)(a)", "duty", HOSPITAL_DELEGATE,
        "Make a record of the significant increase in liberty restrictions on the accused’s file. English describes a person who increases the restrictions, and French describes the person’s decision to increase them and requires that decision to be recorded. A case turning on the interval between decision and implementation is reserved.",
        "make a record of the increased restrictions on the file of the accused",
        conditions=(SIGNIFICANT_INCREASE,),
        definitions=(BOARD, ACCUSED, HOSPITAL, PERSON),
    ),
    rule(
        "672.56(2)(b)", "duty", HOSPITAL_DELEGATE,
        "Give the accused notice of the significant increase as soon as practicable. French attaches notice to the decision to increase and English describes giving notice of the increase. A notice-timing case turning on decision before implementation is reserved.",
        "give notice of the increase as soon as is practicable to the accused",
        suffix="-ACCUSED",
        conditions=(SIGNIFICANT_INCREASE,),
        definitions=(BOARD, ACCUSED, HOSPITAL, PERSON),
    ),
    rule(
        "672.56(2)(b)", "duty", HOSPITAL_DELEGATE,
        "Give the Review Board notice of the significant increase as soon as practicable when the increased restrictions remain in force for more than seven days. The decision-versus-implementation wording is reserved where it matters.",
        "if the increased restrictions remain in force for a period exceeding seven days, to the Review Board",
        suffix="-BOARD",
        conditions=(SIGNIFICANT_INCREASE, MORE_THAN_SEVEN_DAYS),
        definitions=(BOARD, ACCUSED, HOSPITAL, PERSON),
    ),
    rule(
        "672.57", "duty", ISSUER,
        "Issue a warrant of committal of the accused on a paragraph 672.54(c) disposition. French frames the duty as causing a warrant to issue. The separate form rule records the difference concerning Form 49.",
        "shall issue a warrant of committal of the accused",
        suffix="-WARRANT",
        conditions=(HOSPITAL_DISPOSITION,),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION),
    ),
    rule(
        "672.57", "permission", ISSUER,
        "Form 49 is valid for the required warrant. English says the warrant may be in Form 49. French says to cause it to issue according to that form. A case concerning use of a different form is reserved.",
        "which may be in Form 49",
        suffix="-FORM",
        conditions=(HOSPITAL_DISPOSITION,),
        definitions=(COURT, BOARD, ACCUSED, DISPOSITION),
    ),
]

COMBINATIONS = [
    ("CC-672.55-1-CONDITION", "prohibition on directing treatment or submission to treatment in a section 672.54 disposition", "exception"),
    ("CC-672.56-1-DELEGATION", "conditions in the Review Board’s disposition", "subjectTo"),
    ("CC-672.56-1-DEEMING", "a disposition made by the Review Board", "deeming"),
    ("CC-672.56-1.1", "672.64(3)", "subjectTo"),
]

GOLDEN_KINDS = [
    ("selection_duty", "CC-672.54", "duty"),
    ("absolute_discharge_duty", "CC-672.54-a", "duty"),
    ("threat_definition", "CC-672.5401", "definition"),
    ("victim_consideration", "CC-672.541-c", "duty"),
    ("protective_consideration", "CC-672.542", "duty"),
    ("treatment_directions", "CC-672.55-1-DIRECTION", "prohibition"),
    ("delegate_deeming", "CC-672.56-1-DEEMING", "definition"),
    ("committal_warrant", "CC-672.57-WARRANT", "duty"),
    ("form_permission", "CC-672.57-FORM", "permission"),
]

GOLDEN_CONDITIONS = [
    ("absolute_discharge_ncr", "CC-672.54-a", NCR_VERDICT),
    ("victim_file_source", "CC-672.541-a", STATEMENT_FILED),
    ("protective_hearing", "CC-672.542", HEARING_672_5),
    ("treatment_consent", "CC-672.55-1-CONDITION", CONSENT),
    ("treatment_necessity", "CC-672.55-1-CONDITION", NECESSARY_TREATMENT),
    ("accused_notice", "CC-672.56-2-b-ACCUSED", SIGNIFICANT_INCREASE),
    ("board_notice_duration", "CC-672.56-2-b-BOARD", MORE_THAN_SEVEN_DAYS),
    ("committal_custody_trigger", "CC-672.57-WARRANT", HOSPITAL_DISPOSITION),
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
    repealed = find_labelled(sections["672.55"], "2")
    if repealed is None or repealed.find("./Text/Repealed") is None:
        raise ValueError(f"Expected repealed subsection 672.55(2) in {xml_path}")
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
        "-- Claim #1446, parent stmt-1ef89170. Criminal Code ss. 672.54–672.57.",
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
        for lang, (sections, _) in sources.items():
            element = sections[section]
            components = subsections
            if lang == "fr" and item["provision"] in FRENCH_INLINE_672_56:
                components = subsections[:1]
            for component in components:
                element = find_labelled(element, component)
                if element is None or element.find("./Text/Repealed") is not None:
                    raise ValueError(f"Missing operative bilingual provision: {item['provision']}")
            if lang == "fr" and item["provision"] in FRENCH_INLINE_672_56:
                text = words("".join(element.find("Text").itertext()))
                if FRENCH_INLINE_672_56[item["provision"]] not in text:
                    raise ValueError(f"Missing inline French duty: {item['provision']}")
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
