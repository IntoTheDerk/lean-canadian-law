#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 696.1–696.6 (claim #1392)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-appeals-miscarriages"
MODULE = "MiscarriagesOfJustice"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("696.1", "696.2", "696.3", "696.4", "696.5", "696.6")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"


def rule(provision, kind, actor, statement, quote, *, suffix="", conditions=(),
         overrides=(), definitions=()):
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


MINISTER = "the Minister of Justice"
GOVERNOR = "the Governor in Council"
COURT = "the court of appeal for the province where the person was tried"
LOCAL_COURT = "CC-696.3-1"
APPLICATION = "The Minister is dealing with an application under Part XXI.1."
LIKELY = "The Minister is satisfied that there is a reasonable basis to conclude that a miscarriage of justice likely occurred."
DELEGATION_OVERRIDE = "Despite subsection 11(3) of the Inquiries Act"
EXHAUSTION = "The person has exhausted all available rights of judicial review or appeal regarding the conviction or finding."
ADVICE = "The Minister refers a question under subsection 696.3(2) for the court's opinion."
REPORT_DEADLINE = "Submit the report within six months after the end of each financial year."

DATA = [
    rule(
        "696.1(1)", "permission", "a qualifying person or someone acting on their behalf",
        "A person who qualifies, or someone acting on that person's behalf, may apply to the Minister of Justice for review on the grounds of miscarriage of justice.",
        "on the grounds of miscarriage of justice may be made to the Minister of Justice by or on behalf of a person",
        conditions=(
            "The person was convicted of an offence under an Act of Parliament or a regulation made under such an Act, or was found under Part XXIV to be a dangerous offender or long-term offender.",
            EXHAUSTION,
        ),
    ),
    rule(
        "696.1(2)", "duty", "the person making the application",
        "The application must use the prescribed form, contain the prescribed information and be accompanied by any prescribed documents.",
        "must be in the form, contain the information and be accompanied by any documents prescribed by the regulations",
        conditions=("The application is made under Part XXI.1. SOR/2002-416 supplies the applicable form, information and documents.",),
    ),
    rule(
        "696.2(1)", "duty", MINISTER,
        "On receiving a Part XXI.1 application, the Minister must review it in accordance with the regulations.",
        "On receipt of an application under this Part",
        conditions=("The Minister has received an application under Part XXI.1. SOR/2002-416 supplies the applicable review process.",),
    ),
    rule(
        "696.2(2)", "power", MINISTER,
        "For the investigation, the Minister has and may exercise the powers of a commissioner under Part I of the Inquiries Act, and the powers that may be conferred on a commissioner under section 11 of that Act.",
        "has and may exercise the powers of a commissioner under Part I of the Inquiries Act",
        conditions=("An investigation relates to an application under Part XXI.1.",),
    ),
    rule(
        "696.2(3)", "power", MINISTER,
        "The Minister may delegate the power to take evidence, issue subpoenas, enforce witness attendance, compel testimony and otherwise conduct the subsection (2) investigation, by written delegation to a qualified individual.",
        "the Minister of Justice may delegate in writing",
        conditions=(
            "The delegation is written and is limited to the Minister's subsection 696.2(2) investigation powers.",
            "The delegate is a member in good standing of a provincial bar, a retired judge, or another individual who in the Minister's opinion has similar background or experience.",
        ),
        overrides=(edge("notwithstanding", "Inquiries Act s. 11(3)", DELEGATION_OVERRIDE,
                        "The Criminal Code's written delegation power applies despite the external provision."),),
    ),
    rule(
        "696.3(1)", "definition", "the Act",
        "For section 696.3, court of appeal means the court of appeal within the meaning of section 2 for the province in which the person to whom the Part XXI.1 application relates was tried.",
        "for the province in which the person to whom an application under this Part relates was tried",
    ),
    rule(
        "696.3(2)", "power", MINISTER,
        "The Minister may at any time refer a question relating to the application to the court of appeal for its opinion.",
        "refer to the court of appeal, for its opinion, any question in relation to an application under this Part",
        suffix="-REFER",
        conditions=(APPLICATION, "The Minister wants that court's assistance on the question."),
        definitions=(LOCAL_COURT,),
    ),
    rule(
        "696.3(2)", "duty", COURT,
        "The court of appeal must give its opinion on the question referred by the Minister.",
        "the court shall furnish its opinion accordingly",
        suffix="-OPINION",
        conditions=(ADVICE,),
        definitions=(LOCAL_COURT,),
    ),
    rule(
        "696.3(3)(a)(i)", "power", MINISTER,
        "The Minister may direct by written order a new trial before any court the Minister considers proper, or, for a person found under Part XXIV to be a dangerous offender or long-term offender, a new hearing under that Part.",
        "direct, by order in writing, a new trial before any court that the Minister thinks proper",
        conditions=(APPLICATION, LIKELY,
                    "A Part XXIV dangerous offender or long-term offender finding is required only for a direction ordering a new hearing under that Part."),
    ),
    rule(
        "696.3(3)(a)(ii)", "power", MINISTER,
        "At any time, the Minister may refer the matter to the court of appeal to hear and determine as if it were an appeal by the convicted person or the person found under Part XXIV to be a dangerous offender or long-term offender.",
        "refer the matter at any time to the court of appeal for hearing and determination by that court",
        conditions=(APPLICATION, LIKELY),
        overrides=(edge("deeming", "appeal by the person concerned", "as if it were an appeal",
                        "On referral, the court hears and determines the matter under the statutory as-if treatment."),),
        definitions=(LOCAL_COURT,),
    ),
    rule(
        "696.3(3)(b)", "power", MINISTER,
        "The Minister may dismiss the Part XXI.1 application.",
        "dismiss the application",
        conditions=(APPLICATION,),
    ),
    rule(
        "696.3(4)", "prohibition", "a person seeking to appeal the Minister's decision",
        "A Ministerial decision under subsection 696.3(3) is final and cannot be appealed. This record leaves judicial review outside its scope.",
        "is final and is not subject to appeal",
        conditions=("The decision was made under subsection 696.3(3).",),
    ),
    rule(
        "696.4", "duty", MINISTER,
        "In deciding the application under subsection 696.3(3), the Minister must consider all matters the Minister considers relevant, including new significant matters, the relevance and reliability of the information, and the extraordinary character and purpose of the review.",
        "shall take into account all matters that the Minister considers relevant",
        conditions=(
            "When making a subsection 696.3(3) decision, consider whether new matters of significance support the application and were not considered by the courts or previously considered by the Minister on an application concerning the same conviction or Part XXIV finding.",
            "Consider the relevance and reliability of information presented in connection with the application.",
            "Consider that the application does not serve as a further appeal and the available remedy is extraordinary.",
        ),
    ),
    rule(
        "696.5", "duty", MINISTER,
        "The Minister must submit to Parliament an annual report concerning Part XXI.1 applications within six months after the end of each financial year.",
        "within six months after the end of each financial year submit an annual report to Parliament",
        conditions=(REPORT_DEADLINE,),
    ),
    rule(
        "696.6(a)", "power", GOVERNOR,
        "The Governor in Council may prescribe by regulation the form, information and any accompanying documents for a Part XXI.1 application.",
        "prescribing the form of, the information required to be contained in and any documents that must accompany an application under this Part",
    ),
    rule(
        "696.6(b)", "power", GOVERNOR,
        "The Governor in Council may prescribe by regulation the review process for Part XXI.1 applications. The text lists preliminary assessment, investigation, reporting on the investigation and decision without exhausting the potential stages. English uses permissive wording for inclusion and French uses wording that introduces an illustrative list. Whether a named stage may be omitted is reserved.",
        "prescribing the process of review in relation to applications under this Part",
    ),
    rule(
        "696.6(c)", "power", GOVERNOR,
        "The Governor in Council may make regulations respecting the form and content of the Minister's annual report under section 696.5.",
        "respecting the form and content of the annual report under section 696.5",
    ),
]

COMBINATIONS = [
    ("CC-696.2-3", "Inquiries Act s. 11(3)", "notwithstanding"),
    ("CC-696.3-3-a-ii", "appeal by the person concerned", "deeming"),
]

GOLDEN_KINDS = [
    ("application", "CC-696.1-1", "permission"),
    ("written_delegation", "CC-696.2-3", "power"),
    ("court_opinion", "CC-696.3-2-OPINION", "duty"),
    ("decision_factors", "CC-696.4", "duty"),
    ("annual_report", "CC-696.5", "duty"),
    ("report_regulation", "CC-696.6-c", "power"),
]

GOLDEN_CONDITIONS = [
    ("exhausted_rights", "CC-696.1-1",
     "The person has exhausted all available rights of judicial review or appeal regarding the conviction or finding."),
    ("likely_miscarriage", "CC-696.3-3-a-i",
     "The Minister is satisfied that there is a reasonable basis to conclude that a miscarriage of justice likely occurred."),
    ("six_month_report", "CC-696.5",
     "Submit the report within six months after the end of each financial year."),
]


def load_operating_sections(xml_path):
    """Select live Body sections, excluding every same-label future provision."""
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    if body is None:
        raise ValueError(f"Missing operative Criminal Code Body in {xml_path}")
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


LIFTED = {
    "CC-696.1-1": "apply",
    "CC-696.1-2": "prescribedApplication",
    "CC-696.2-1": "review",
    "CC-696.2-2": "investigate",
    "CC-696.2-3": "delegate",
    "CC-696.3-2-REFER": "referQuestion",
    "CC-696.3-2-OPINION": "furnishOpinion",
    "CC-696.3-3-a-i": "directTrialOrHearing",
    "CC-696.3-3-a-ii": "appealReferral",
    "CC-696.3-3-b": "dismiss",
    "CC-696.3-4": "finalDecision",
    "CC-696.4": "considerFactors",
    "CC-696.5": "annualReportTimely",
}


def render(rules, definitions):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Claim #1392, stmt-e0f39e28. Operative Criminal Code ss. 696.1–696.6.",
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
        if gate := item.get("miscarriageReviewCond"):
            lines.append(f"    miscarriageReviewCond := some .{gate},")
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
    lines.extend([
        "",
        "theorem all_conditional_rules_lifted :",
        "    rules.all (fun r => r.miscarriageReviewCond.isSome == !r.conditions.isEmpty) = true := by decide",
        "",
        "theorem lift_application_exhaustion :",
        "    MiscarriageReviewCond.eval { qualifyingFinding := some .federalConviction } .apply = false ∧",
        "    MiscarriageReviewCond.eval",
        "      { qualifyingFinding := some .federalConviction, reviewAndAppealRightsExhausted := true }",
        "      .apply = true := by decide",
        "",
        "theorem lift_report_deadline_boundary :",
        "    MiscarriageReviewCond.eval { annualReportDates := some ⟨100, 281, 281⟩ } .annualReportTimely = true ∧",
        "    MiscarriageReviewCond.eval { annualReportDates := some ⟨100, 281, 282⟩ } .annualReportTimely = false ∧",
        "    MiscarriageReviewCond.eval {} .annualReportTimely = false := by decide",
    ])
    lines.extend(["", f"end CaLaw.Rules.{MODULE}", ""])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    if LIFTED.keys() != {item["id"] for item in DATA if item["conditions"]}:
        raise ValueError("Typed gate inventory does not match accepted conditional records")
    for item in DATA:
        if gate := LIFTED.get(item["id"]):
            item["miscarriageReviewCond"] = gate
    sources = {
        lang: load_operating_sections(SOURCE / folder / "C-46.xml")
        for lang, folder in (("en", "eng/acts"), ("fr", "fra/lois"))
    }
    rules = {item["id"]: item for item in DATA}
    if len(rules) != len(DATA) or len({lean_name(rid) for rid in rules}) != len(DATA):
        raise ValueError("Duplicate rule or Lean name")
    definitions = {item["id"] for item in DATA if item["kind"] == "definition"}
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
