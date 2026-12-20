#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 672.81–672.85 (claim #1430)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-disposition-reviews"
MODULE = "CcMentalDisorderDispositionReviews"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("672.81", "672.82", "672.83", "672.84", "672.85")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
ACCUSED = "CC-672.1-ACCUSED"
DISPOSITION = "CC-672.1-DISPOSITION"
HIGH_RISK = "CC-672.1-HIGH-RISK"
HOSPITAL = "CC-672.1-HOSPITAL"
PARTY = "CC-672.1-PARTY"
BOARD_DEFINITION = "CC-672.1-REVIEW-BOARD"
CHAIRPERSON = "CC-672.1-CHAIRPERSON"
ASSESSMENT = "CC-672.1-ASSESSMENT"
NCR_VERDICT = "CC-672.1-NCR-VERDICT"
DISPOSITION_INFORMATION = "CC-672.51-1"
ATTORNEY_GENERAL = "CC-2-AG"
PROSECUTOR = "CC-2-PROSECUTOR"
SERIOUS_INJURY_OFFENCE = "CC-672.81-1.3"
EXTERNAL_DEFINITIONS = {
    "cc-mental-disorder-definitions": {
        ACCUSED, DISPOSITION, HIGH_RISK, HOSPITAL, PARTY, BOARD_DEFINITION,
        CHAIRPERSON, ASSESSMENT, NCR_VERDICT,
    },
    "cc-mental-disorder-hearing-records": {DISPOSITION_INFORMATION},
    "cc-foundations-general": {ATTORNEY_GENERAL},
    "cc-appeals-supreme-court": {PROSECUTOR},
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


BOARD = "the Review Board"
REVIEW_HEARING = "The Review Board holds a hearing under section 672.81 or 672.82."
REPRESENTED = "The accused is represented by counsel."
BOTH_CONSENT = "The accused and the Attorney General both consent to the extension."
HIGH_RISK_STATUS = "The accused is a high-risk accused."
EXTENSION_FINDINGS = (
    "The Board is satisfied, on the basis of relevant information including disposition information under "
    "subsection 672.51(1) and a report from an assessment ordered under paragraph {assessment}, "
    "that the accused’s condition is unlikely to improve and that detention remains necessary throughout "
    "the proposed extension."
)
EVIDENCE_EXTENSION = "The Board extended the time for a hearing under subsection 672.81(1.2) or (1.32)."
ATTENDANCE_HEARING = "A hearing concerning the accused is to be held before the Review Board."
FINDING_BASIS = (
    "on the basis of relevant information including disposition information under subsection 672.51(1) "
    "and a report from an assessment ordered under paragraph 672.121(c)"
)
LIKELIHOOD = "there is no substantial likelihood the accused will use violence that could endanger another person’s life or safety"
BOARD_THRESHOLD = f"The Board is satisfied, {FINDING_BASIS}, that {LIKELIHOOD}."
BOARD_THRESHOLD_NOT_MET = f"The Board is not satisfied, {FINDING_BASIS}, that {LIKELIHOOD}."
COURT_REFERRAL = "The Board referred the high-risk finding to the superior court of criminal jurisdiction under subsection 672.84(1)."
COURT_REVOKED = "The superior court revoked the high-risk finding under subsection 672.84(3)."
COURT_DECLINED = "The superior court decided under the referral procedure to leave the high-risk finding in place."
REVIEW_TERMS = "Review the conditions of detention imposed under paragraph 672.54(c), subject to the restrictions in subsection 672.64(3)."
APPEAL_SECTIONS = "sections 672.72 to 672.78"
HIGH_RISK_PRIORITY = tuple(
    edge("notwithstanding", provision, "Despite subsections (1) to (1.2)")
    for provision in ("672.81(1)", "672.81(1.1)", "672.81(1.2)")
)

DATA = [
    rule(
        "672.81(1)", "duty", BOARD,
        "Hold a hearing to review the Board’s own disposition no later than 12 months after it was made and during each subsequent 12-month period while it remains in force. An absolute discharge under paragraph 672.54(a) is outside this duty.",
        "not later than twelve months after making a disposition and every twelve months thereafter",
        conditions=("The Board made a disposition concerning the accused that remains in force.", "The disposition is other than an absolute discharge under paragraph 672.54(a)."),
        overrides=(edge("exception", "absolute discharge under paragraph 672.54(a)",
                        "other than an absolute discharge under paragraph 672.54(a)"),),
        definitions=(ACCUSED, BOARD_DEFINITION, DISPOSITION),
    ),
    rule(
        "672.81(1.1)", "power", BOARD,
        "Extend the time for a hearing to a maximum of 24 months after the disposition is made or reviewed.",
        "to a maximum of twenty-four months after the making or reviewing of a disposition",
        conditions=(REPRESENTED, BOTH_CONSENT),
        overrides=(edge("notwithstanding", "672.81(1)", "Despite subsection (1)"),),
        definitions=(ACCUSED, BOARD_DEFINITION, DISPOSITION, ATTORNEY_GENERAL),
    ),
    rule(
        "672.81(1.2)", "power", BOARD,
        "At the conclusion of a hearing under section 672.81, after making the disposition, extend the time for a subsequent hearing under that section to a maximum of 24 months if the statutory findings are made.",
        "extend the time for holding a subsequent hearing under this section to a maximum of twenty-four months",
        conditions=(
            "A hearing under section 672.81 has concluded and the Board has made a disposition at that hearing.",
            "The accused was found not criminally responsible on account of mental disorder for a serious personal injury offence as defined in subsection 672.81(1.3).",
            "The accused is subject to a disposition under paragraph 672.54(c).",
            EXTENSION_FINDINGS.format(assessment="672.121(a)"),
        ),
        overrides=(edge("notwithstanding", "672.81(1)", "Despite subsection (1)"),),
        definitions=(ACCUSED, BOARD_DEFINITION, DISPOSITION, NCR_VERDICT, DISPOSITION_INFORMATION, ASSESSMENT, SERIOUS_INJURY_OFFENCE),
    ),
    rule(
        "672.81(1.3)", "definition", "the Act",
        ("For subsection 672.81(1.2), serious personal injury offence has two branches. The conduct branch covers "
         "an indictable offence involving use or attempted use of violence against another person, or conduct that "
         "endangers or is likely to endanger that person’s life or safety or that inflicts or is likely to inflict "
         "severe psychological damage on them. Another person includes the accused’s intimate partner and "
         "members of the intimate partner’s or accused’s family. The listed branch covers an indictable offence "
         "referred to in section 151, 152, 153, 153.1, 155, 160, 170, 171, 172, 271, 272 or 273, "
         "or an attempt to commit such an offence."),
        "For the purposes of subsection (1.2), serious personal injury offence means",
    ),
    rule(
        "672.81(1.31)", "power", BOARD,
        "Extend the time for a hearing concerning a high-risk accused to a maximum of 36 months after the disposition is made or reviewed.",
        "to a maximum of 36 months after making or reviewing a disposition",
        conditions=(HIGH_RISK_STATUS, REPRESENTED, BOTH_CONSENT),
        overrides=HIGH_RISK_PRIORITY,
        definitions=(ACCUSED, HIGH_RISK, BOARD_DEFINITION, DISPOSITION, ATTORNEY_GENERAL),
    ),
    rule(
        "672.81(1.32)", "power", BOARD,
        "At the conclusion of the qualifying hearing, after making a disposition, extend the time for a subsequent hearing under section 672.81 to a maximum of 36 months if the statutory findings are made.",
        "extend the time for holding a subsequent hearing under this section to a maximum of 36 months",
        conditions=(
            HIGH_RISK_STATUS,
            "A hearing under subsection 672.47(4) or section 672.81 has concluded and the Board has made a disposition at that hearing.",
            EXTENSION_FINDINGS.format(assessment="672.121(c)"),
        ),
        overrides=HIGH_RISK_PRIORITY,
        definitions=(ACCUSED, HIGH_RISK, BOARD_DEFINITION, DISPOSITION, DISPOSITION_INFORMATION, ASSESSMENT),
    ),
    rule(
        "672.81(1.4)", "duty", BOARD,
        "Give notice of the extension to the accused, the prosecutor and the person in charge of the hospital where the accused is detained.",
        "shall provide notice of the extension to the accused, the prosecutor and the person in charge of the hospital",
        conditions=(EVIDENCE_EXTENSION,),
        definitions=(ACCUSED, PROSECUTOR, HOSPITAL, BOARD_DEFINITION),
    ),
    rule(
        "672.81(1.5)", "definition", "the Act",
        f"Treat the Board’s decision to extend the time as a disposition for {APPEAL_SECTIONS}. The French text applies those appeal provisions directly.",
        "is deemed to be a disposition for the purpose of sections 672.72 to 672.78",
        conditions=(EVIDENCE_EXTENSION,),
        overrides=(edge("deeming", "the extension decision as a disposition for sections 672.72 to 672.78",
                        "is deemed to be a disposition for the purpose of sections 672.72 to 672.78"),),
        definitions=(BOARD_DEFINITION, DISPOSITION),
    ),
    rule(
        "672.81(2)", "duty", BOARD,
        "Hold a hearing to review the disposition as soon as practicable after the Board receives notice of the designated person’s request.",
        "as soon as practicable after receiving notice",
        conditions=(
            "A disposition was made under paragraph 672.54(b) or (c).",
            "The Board receives notice that the person in charge of the place where the accused is held or directed to attend requests review.",
        ),
        definitions=(ACCUSED, BOARD_DEFINITION, DISPOSITION),
    ),
    rule(
        "672.81(2.1)", "duty", BOARD,
        "Hold a hearing to review the decision to significantly increase restrictions on the accused’s liberty as soon as practicable after receipt of the subsection 672.56(2) notice.",
        "as soon as practicable after receiving the notice referred to in subsection 672.56(2)",
        conditions=("There is a decision to significantly increase restrictions on the accused’s liberty and the Board receives the notice referred to in subsection 672.56(2).",),
        definitions=(ACCUSED, BOARD_DEFINITION),
    ),
    rule(
        "672.81(3)", "duty", BOARD,
        "Hold a hearing to review the disposition as soon as practicable after receipt of notice of the later sentence.",
        "as soon as is practicable after receiving notice of that sentence",
        conditions=(
            "The accused is detained under a disposition made under paragraph 672.54(c).",
            "A sentence of imprisonment is subsequently imposed for another offence and the Board receives notice of it.",
        ),
        definitions=(ACCUSED, BOARD_DEFINITION, DISPOSITION),
    ),
    rule(
        "672.82(1)", "power", BOARD,
        "Hold a hearing at any time to review a disposition the Board itself made, on its own motion or at the request of the accused or any other party.",
        "may hold a hearing to review any of its dispositions at any time",
        definitions=(ACCUSED, BOARD_DEFINITION, DISPOSITION, PARTY),
    ),
    rule(
        "672.82(1.1)", "duty", BOARD,
        "Give notice of the hearing to the prosecutor, the accused and any other party.",
        "it shall provide notice to the prosecutor, the accused and any other party",
        conditions=("The Board holds a subsection 672.82(1) hearing on its own motion.",),
        definitions=(ACCUSED, BOARD_DEFINITION, PARTY, PROSECUTOR),
    ),
    rule(
        "672.82(2)", "definition", "the Act",
        "Treat the requesting party’s appeal of the same disposition under section 672.72 as abandoned. English connects the effect to the request, while French connects it to the start of the review at that party’s request. Reserve cases turning on the interval between those events.",
        "the party is deemed to abandon any appeal against the disposition taken under section 672.72",
        conditions=(
            "A party that took a section 672.72 appeal of the disposition requests its review under section 672.82.",
            "The review of that disposition at the appellant’s request has begun, the point covered by both texts.",
        ),
        overrides=(edge("deeming", "abandonment of the requesting party’s section 672.72 appeal of the same disposition",
                        "the party is deemed to abandon any appeal against the disposition taken under section 672.72"),),
        definitions=(DISPOSITION, PARTY),
    ),
    rule(
        "672.83(1)", "duty", BOARD,
        "Review the existing disposition and make any other disposition the Board considers appropriate in the circumstances, except where a determination under subsection 672.48(1) finds the accused fit to stand trial.",
        "review the disposition made in respect of the accused and make any other disposition",
        conditions=(REVIEW_HEARING, "No subsection 672.48(1) determination has found the accused fit to stand trial."),
        overrides=(edge("exception", "the Board’s duty to review and make a disposition at the hearing",
                        "except where a determination is made under subsection 672.48(1) that the accused is fit to stand trial",
                        "An applicable determination that the accused is fit to stand trial triggers the exception."),),
        definitions=(ACCUSED, BOARD_DEFINITION, DISPOSITION),
    ),
    rule(
        "672.84(1)", "duty", BOARD,
        (f"Refer the high-risk finding for review to the superior court of criminal jurisdiction if the Board is satisfied, "
         f"{FINDING_BASIS}, that {LIKELIHOOD}. The referral rule covers findings under either paragraph "
         "672.64(1)(a) or (b)."),
        "refer the finding for review to the superior court of criminal jurisdiction",
        conditions=(REVIEW_HEARING, HIGH_RISK_STATUS, BOARD_THRESHOLD),
        definitions=(ACCUSED, BOARD_DEFINITION, HIGH_RISK, ASSESSMENT, DISPOSITION_INFORMATION),
    ),
    rule(
        "672.84(2)", "duty", BOARD,
        REVIEW_TERMS,
        "it shall review the conditions of detention imposed under paragraph 672.54(c)",
        conditions=(REVIEW_HEARING, HIGH_RISK_STATUS, BOARD_THRESHOLD_NOT_MET),
        overrides=(edge("subjectTo", "restrictions in subsection 672.64(3)",
                        "subject to the restrictions set out in subsection 672.64(3)"),),
        definitions=(ACCUSED, BOARD_DEFINITION, HIGH_RISK, DISPOSITION, ASSESSMENT, DISPOSITION_INFORMATION),
    ),
    rule(
        "672.84(3)", "duty", "the superior court of criminal jurisdiction",
        "At the conclusion of its hearing, revoke the high-risk finding if satisfied there is no substantial likelihood the accused will use violence that could endanger another person’s life or safety.",
        "the court shall, at the conclusion of a hearing, revoke the finding",
        suffix="-REVOKE",
        conditions=(COURT_REFERRAL, "The court is satisfied that there is no substantial likelihood the accused will use violence that could endanger another person’s life or safety."),
        definitions=(ACCUSED, BOARD_DEFINITION, HIGH_RISK),
    ),
    rule(
        "672.84(3)", "duty", "the superior court of criminal jurisdiction or the Review Board",
        "Make a disposition under one of paragraphs 672.54(a) to (c) after revocation of the high-risk finding.",
        "the court or the Review Board shall make a disposition under any of paragraphs 672.54(a) to (c)",
        suffix="-DISPOSITION",
        conditions=(COURT_REVOKED,),
        definitions=(BOARD_DEFINITION, HIGH_RISK, DISPOSITION),
    ),
    rule(
        "672.84(4)", "applicationGate", "the Act",
        "Apply sections 672.45 to 672.47 to the disposition referred to in subsection 672.84(3) as if the revocation were a verdict.",
        "is subject to sections 672.45 to 672.47 as if the revocation is a verdict",
        conditions=("A disposition is referred to in subsection 672.84(3).",),
        overrides=(
            edge("subjectTo", "sections 672.45 to 672.47", "subject to sections 672.45 to 672.47"),
            edge("deeming", "the revocation as a verdict for the disposition under subsection 672.84(3)",
                 "as if the revocation is a verdict"),
        ),
        definitions=(DISPOSITION, HIGH_RISK),
    ),
    rule(
        "672.84(5)", "duty", "the superior court of criminal jurisdiction",
        ("Immediately send the Board, in original or copy, each of the following items in the court’s possession: "
         "the hearing record, any other related document or information, and all exhibits filed with the court. "
         "English specifies the hearing transcript and French the ‘procès-verbal’. Cases turning on that "
         "record-format wording are reserved."),
        "it shall immediately send to the Review Board, in original or copied form",
        suffix="-SEND",
        conditions=(COURT_DECLINED,),
        definitions=(BOARD_DEFINITION, HIGH_RISK),
    ),
    rule(
        "672.84(5)", "duty", BOARD,
        "Hold a hearing as soon as practicable and no later than 45 days after the court decides not to revoke the finding. " + REVIEW_TERMS,
        "as soon as practicable but not later than 45 days after the day on which the court decides not to revoke the finding",
        suffix="-REVIEW",
        conditions=(COURT_DECLINED,),
        overrides=(edge("subjectTo", "restrictions in subsection 672.64(3)",
                        "subject to the restrictions set out in subsection 672.64(3)"),),
        definitions=(BOARD_DEFINITION, DISPOSITION, HIGH_RISK),
    ),
    rule(
        "672.84(6)", "definition", "the Act",
        f"Treat the subsection 672.84(1) decision about referral and the subsection (3) decision about revocation as dispositions for {APPEAL_SECTIONS}. The French text applies those appeal provisions directly.",
        "are deemed to be dispositions for the purpose of sections 672.72 to 672.78",
        conditions=("The decision concerns referral under subsection 672.84(1) or revocation under subsection 672.84(3).",),
        overrides=(
            edge("deeming", "the referral decision as a disposition for sections 672.72 to 672.78",
                 "are deemed to be dispositions for the purpose of sections 672.72 to 672.78"),
            edge("deeming", "the revocation decision as a disposition for sections 672.72 to 672.78",
                 "are deemed to be dispositions for the purpose of sections 672.72 to 672.78"),
        ),
        definitions=(DISPOSITION, HIGH_RISK),
    ),
    rule(
        "672.85(a)", "duty", "the Review Board chairperson",
        "Direct the person who has custody of the accused to bring them to the Board hearing at the fixed time and place, with the date also expressly stated in the French text. This includes cases in which the accused missed a previous hearing in breach of a summons or warrant.",
        "shall order the person having custody of the accused to bring the accused to the hearing",
        conditions=(ATTENDANCE_HEARING, "The accused is in custody."),
        definitions=(ACCUSED, CHAIRPERSON, BOARD_DEFINITION),
    ),
    rule(
        "672.85(b)", "power", "the Review Board chairperson",
        "Issue a summons or warrant to compel the accused to attend the Board hearing at the fixed time and place, with the date also expressly stated in the French text. This includes cases in which the accused missed a previous hearing in breach of a summons or warrant.",
        "may, if the accused is not in custody, issue a summons or warrant",
        conditions=(ATTENDANCE_HEARING, "The accused is not in custody."),
        definitions=(ACCUSED, CHAIRPERSON, BOARD_DEFINITION),
    ),
]

COMBINATIONS = [
    ("CC-672.81-1.1", "672.81(1)", "notwithstanding"),
    ("CC-672.81-1.31", "672.81(1.2)", "notwithstanding"),
    ("CC-672.81-1.32", "672.81(1.1)", "notwithstanding"),
    ("CC-672.81-1.5", "the extension decision as a disposition for sections 672.72 to 672.78", "deeming"),
    ("CC-672.82-2", "abandonment of the requesting party’s section 672.72 appeal of the same disposition", "deeming"),
    ("CC-672.84-4", "sections 672.45 to 672.47", "subjectTo"),
    ("CC-672.84-4", "the revocation as a verdict for the disposition under subsection 672.84(3)", "deeming"),
]
GOLDEN_KINDS = [
    ("regular_review", "CC-672.81-1", "duty"),
    ("consent_extension", "CC-672.81-1.1", "power"),
    ("serious_injury_extension", "CC-672.81-1.2", "power"),
    ("high_risk_extension", "CC-672.81-1.32", "power"),
    ("abandonment", "CC-672.82-2", "definition"),
    ("following_declined_revocation", "CC-672.84-5-REVIEW", "duty"),
    ("custodial_attendance", "CC-672.85-a", "duty"),
    ("noncustodial_attendance", "CC-672.85-b", "power"),
]
GOLDEN_CONDITIONS = [
    ("represented_for_consent", "CC-672.81-1.1", REPRESENTED),
    ("both_consents", "CC-672.81-1.31", BOTH_CONSENT),
    ("evidence_extension_notice", "CC-672.81-1.4", EVIDENCE_EXTENSION),
    ("whether_to_refer", "CC-672.84-1", BOARD_THRESHOLD),
    ("send_after_declined_revocation", "CC-672.84-5-SEND", COURT_DECLINED),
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
    definition = find_labelled(sections["672.81"], "1.3")
    conduct = find_labelled(definition, "a") if definition is not None else None
    if conduct is None or conduct.get("{http://justice.gc.ca/lims}inforce-start-date") != "2026-07-18":
        raise ValueError(f"Missing the July 18, 2026 replacement in {xml_path}")
    repeal = find_labelled(sections["672.83"], "2")
    if repeal is None or not any(mark in words(" ".join(repeal.itertext())) for mark in ("[Repealed", "[Abrogé")):
        raise ValueError(f"Expected subsection 672.83(2) repeal marker in {xml_path}")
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
        "-- Claim #1430, parent stmt-1ef89170. Criminal Code ss. 672.81–672.85.",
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
