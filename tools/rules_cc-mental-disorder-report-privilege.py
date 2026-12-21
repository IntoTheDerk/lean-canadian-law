#!/usr/bin/env python3
"""Check and render C-46 ss. 672.2 and 672.21 for claim #1410."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-report-privilege"
MODULE = "CcMentalDisorderReportPrivilege"
SCOPE = ("672.2", "672.21")
VERSION_START = {"672.2": "2005-06-30", "672.21": "2014-07-11"}
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
PROTECTED = "CC-672.21-1"
PROSECUTOR = "CC-2-PROSECUTOR"
UNFIT = "CC-2-UNFIT-TO-STAND-TRIAL"
MENTAL = "CC-2-MENTAL-DISORDER"
SUBJECT_TO = "Subject to subsection 672.51(3)"
NOTWITHSTANDING = "Notwithstanding subsection (2)"
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        PART + term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.replace("-", "_")
        for term in ("ACCUSED", "ASSESSMENT", "COURT", "DISPOSITION", "HIGH-RISK", "PLACEMENT", "REVIEW-BOARD")
    },
    "cc-appeals-supreme-court": {
        PROSECUTOR: "CcAppealsSupremeCourt.rule_CC_2_PROSECUTOR",
        UNFIT: "CcAppealsSupremeCourt.rule_CC_2_UNFIT_TO_STAND_TRIAL",
        MENTAL: "CcAppealsSupremeCourt.rule_CC_2_MENTAL_DISORDER",
    },
}
PROVIDERS = ("CcMentalDisorderDefinitions", "CcAppealsSupremeCourt")


def rule(provision, kind, actor, statement, quote, *, conditions=(), overrides=(), definitions=()):
    return {
        "id": f"CC-{provision.replace('(', '-').replace(')', '')}",
        "provision": provision,
        "section": provision.partition("(")[0],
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


def edge(kind, target, words, note):
    return {"kind": kind, "target": target, "words": words, "note": note}


PROTECTED_EVIDENCE = "The evidence is of a protected statement as defined in subsection (1)."
DECISION_MAKER = "the authority deciding whether the evidence is admissible"

DATA = [
    rule(
        "672.2(1)", "power", "the authority making the assessment order",
        "The assessment order may require the person who makes the assessment to submit a written "
        "report on the accused's mental condition. The French text describes a written report of "
        "the assessment results.",
        "An assessment order may require the person who makes the assessment to submit in writing",
        conditions=("The authority makes an assessment order in respect of the accused.",),
        definitions=(PART + "ASSESSMENT", PART + "ACCUSED"),
    ),
    rule(
        "672.2(2)", "duty", "the person responsible for filing the assessment report",
        "The assessment report must be filed with the court or Review Board that ordered it, within "
        "the period that ordering authority fixed.",
        "An assessment report shall be filed with the court or Review Board that ordered it",
        conditions=("The report is an ordered assessment report.",),
        definitions=(PART + "COURT", PART + "REVIEW-BOARD"),
    ),
    rule(
        "672.2(3)", "duty", "the court that received the filing",
        "The court must send the Review Board a copy without delay of any report filed with the court "
        "under subsection (2), to assist in determining the appropriate disposition for the accused.",
        "The court shall send to the Review Board without delay a copy of any report filed with it",
        conditions=("The report was filed with the court pursuant to subsection (2).",),
        definitions=(PART + "COURT", PART + "REVIEW-BOARD", PART + "DISPOSITION", PART + "ACCUSED"),
    ),
    rule(
        "672.2(4)", "duty", "the authority responsible for providing copies",
        "Copies of a report filed with a court or Review Board under subsection (2) must be provided "
        "without delay to the prosecutor, the accused and any counsel representing the accused, "
        "subject to withholding from the accused under external subsection 672.51(3). That restriction "
        "does not itself create withholding from the prosecutor or counsel. The provision does not "
        "designate a particular sender. The Criminal Code s. 2 counsel definition is a named external "
        "dependency without a reusable rule link in this slice.",
        "copies of any report filed with a court or Review Board under subsection (2)",
        conditions=("The report has been filed with the court or Review Board under subsection (2).",),
        overrides=(edge("subjectTo", "672.51(3)", SUBJECT_TO,
                        "The express priority applies to the external withholding rule; subsection 672.51(4) "
                        "separately addresses possible release in the interests of justice."),),
        definitions=(PART + "COURT", PART + "REVIEW-BOARD", PART + "ACCUSED", PROSECUTOR),
    ),
    rule(
        "672.21(1)", "definition", "the Act",
        "For this section, a protected statement is made by the accused during and for the purposes "
        "of an assessment or of treatment directed by a disposition, to the person specified in the "
        "assessment order or disposition, or to someone acting under that person's direction. The "
        "French wording uses the assessment or treatment setting and refers to a préposé of the "
        "specified person. The rule reserves a disputed case that turns on the distinct context "
        "wording or the scope of the recipient descriptions.",
        "protected statement means a statement made by the accused during the course and for the purposes",
        conditions=("The accused makes the statement during and for the purposes of an assessment "
                    "or treatment directed by a disposition.",
                    "The recipient is the person specified in the assessment order or disposition, "
                    "or someone acting under that person's direction.",
                    "A disputed case turning on the French dans le cadre or préposé wording is reserved."),
        definitions=(PART + "ACCUSED", PART + "ASSESSMENT", PART + "DISPOSITION"),
    ),
    rule(
        "672.21(2)", "prohibition", DECISION_MAKER,
        "Without the accused's consent, a protected statement or a reference to it is inadmissible "
        "in a proceeding before a court, tribunal, body or person with jurisdiction to compel "
        "production of evidence, subject to subsection (3). Consent removes this subsection's "
        "bar. Other admissibility rules remain applicable.",
        "No protected statement or reference to a protected statement made by an accused is admissible in evidence",
        conditions=("The accused made the protected statement, or the offered evidence refers to that statement.",
                    "The accused has not consented.",
                    "The proceeding is before a court, tribunal, body or person with jurisdiction to compel production of evidence."),
        definitions=(PROTECTED, PART + "ACCUSED", PART + "COURT"),
    ),
    rule(
        "672.21(3)", "permission", DECISION_MAKER,
        "Despite subsection (2), evidence of a protected statement is admissible for the seven "
        "specified statutory purposes in paragraphs (a) to (g). The applicable paragraph supplies "
        "its own purpose and predicates.",
        "evidence of a protected statement is admissible for the purpose of",
        conditions=(PROTECTED_EVIDENCE, "The evidence is used for one of the specified purposes in paragraphs (a) to (g)."),
        overrides=(edge("notwithstanding", "672.21(2)", NOTWITHSTANDING,
                        "Displaces the consent-based bar only for the purposes and predicates listed in subsection (3)."),),
        definitions=(PROTECTED,),
    ),
    rule(
        "672.21(3)(a)", "permission", DECISION_MAKER,
        "Under subsection (3), evidence of a protected statement is admissible for deciding "
        "whether the accused is unfit to stand trial.",
        "determining whether the accused is unfit to stand trial",
        conditions=(PROTECTED_EVIDENCE, "The purpose is determining the accused's fitness to stand trial."),
        definitions=(PROTECTED, PART + "ACCUSED", UNFIT),
    ),
    rule(
        "672.21(3)(b)", "permission", DECISION_MAKER,
        "Under subsection (3), evidence of a protected statement is admissible for making a "
        "disposition or placement decision concerning the accused.",
        "making a disposition or placement decision respecting the accused",
        conditions=(PROTECTED_EVIDENCE, "The purpose is making a disposition or placement decision concerning the accused."),
        definitions=(PROTECTED, PART + "ACCUSED", PART + "DISPOSITION", PART + "PLACEMENT"),
    ),
    rule(
        "672.21(3)(c)", "permission", DECISION_MAKER,
        "Under subsection (3), evidence of a protected statement is admissible for the section 672.84 "
        "purpose of the Review Board determining whether to refer a high-risk finding to the superior "
        "court of criminal jurisdiction for review, or of that court determining whether to revoke it.",
        "whether to refer to the court for review a finding that an accused is a high-risk accused or whether to revoke such a finding",
        conditions=(PROTECTED_EVIDENCE, "The purpose under section 672.84 is the Review Board's referral decision "
                    "or the superior court of criminal jurisdiction's revocation decision."),
        definitions=(PROTECTED, PART + "ACCUSED", PART + "COURT", PART + "HIGH-RISK"),
    ),
    rule(
        "672.21(3)(d)", "permission", DECISION_MAKER,
        "Under subsection (3), evidence of a protected statement is admissible to determine whether "
        "the balance of the accused's mind was disturbed at the time of the alleged offence, where "
        "the accused is a female person charged with an offence arising from the death of her newborn child.",
        "determining whether the balance of the mind of the accused was disturbed",
        conditions=(PROTECTED_EVIDENCE, "The accused is a female person charged with an offence arising out of the death of her newborn child.",
                    "The purpose is determining her mental balance at the time of the alleged offence."),
        definitions=(PROTECTED, PART + "ACCUSED"),
    ),
    rule(
        "672.21(3)(e)", "permission", DECISION_MAKER,
        "Under subsection (3), evidence of a protected statement is admissible to determine whether "
        "the accused, when the alleged offence occurred, was suffering from automatism or a mental "
        "disorder so as to be exempt from criminal responsibility under subsection 16(1), if the "
        "accused puts mental capacity for criminal intent in issue or the prosecutor raises the "
        "issue after verdict. The general-law meaning of automatism is outside this rule.",
        "if the accused puts his or her mental capacity for criminal intent into issue, or if the prosecutor raises the issue after verdict",
        conditions=(PROTECTED_EVIDENCE, "The purpose is deciding the accused's automatism or mental disorder at "
                    "the alleged offence time for the stated subsection 16(1) issue.",
                    "The accused puts mental capacity for criminal intent in issue, or the prosecutor raises the issue after verdict."),
        definitions=(PROTECTED, PART + "ACCUSED", PROSECUTOR, MENTAL),
    ),
    rule(
        "672.21(3)(f)", "permission", DECISION_MAKER,
        "Under subsection (3), evidence of a protected statement is admissible to challenge the "
        "accused's credibility in a proceeding if the accused's testimony is materially inconsistent "
        "with that earlier protected statement.",
        "the testimony of the accused is inconsistent in a material particular with a protected statement",
        conditions=(PROTECTED_EVIDENCE, "The accused testifies in the proceeding and that testimony conflicts "
                    "in a material particular with the accused's earlier protected statement.",
                    "The purpose is challenging the accused's credibility."),
        definitions=(PROTECTED, PART + "ACCUSED"),
    ),
    rule(
        "672.21(3)(g)", "permission", DECISION_MAKER,
        "Under subsection (3), evidence of a protected statement is admissible to establish perjury "
        "of an accused charged with perjury in respect of a statement made in a proceeding.",
        "charged with perjury in respect of a statement made in any proceeding",
        conditions=(PROTECTED_EVIDENCE, "The accused is charged with perjury in respect of a statement made in a proceeding.",
                    "The purpose is establishing that perjury."),
        definitions=(PROTECTED, PART + "ACCUSED"),
    ),
]

GOLDEN = {"CC-672.2-1": "power", "CC-672.2-2": "duty", "CC-672.2-3": "duty",
          "CC-672.2-4": "duty", PROTECTED: "definition", "CC-672.21-2": "prohibition"}
COMBINATIONS = (
    ("CC-672.2-4", "672.51(3)", "subjectTo"),
    ("CC-672.21-3", "672.21(2)", "notwithstanding"),
)


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)


def lean_strings(values):
    return "[" + ", ".join(map(lean_str, values)) + "]"


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def load_body(path):
    root = ElementTree.parse(path).getroot()
    all_sections = root.findall("Body/Section")
    rows = {label: [section for section in all_sections if section.findtext("Label") == label] for label in SCOPE}
    if any(len(matches) != 1 for matches in rows.values()):
        raise ValueError(f"Expected exactly one Body provision per scoped section in {path}")
    body = {label: matches[0] for label, matches in rows.items()}
    for label, section in body.items():
        if section.get("{http://justice.gc.ca/lims}inforce-start-date") != VERSION_START[label]:
            raise ValueError(f"Unexpected in-force start for Body section {label}")
    if any(section.findtext("Label") in SCOPE for section in root.findall(".//Schedule[@id='NifProvs']//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete two-section scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    local_ids = {item["id"] for item in DATA if item["kind"] == "definition"}
    external = set()
    for block, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        if not links.keys() <= {item["id"] for item in records if item["kind"] == "definition"}:
            raise ValueError(f"Missing linked definition in {block}")
        external.update(links)
    for item in DATA:
        label = item["section"]
        designations = re.findall(r"\((\w+)\)", item["provision"][len(label):])
        elements = []
        for source in sources:
            node = source[label]
            for designation in designations:
                node = find_labelled(node, designation)
                if node is None:
                    raise ValueError(f"Missing bilingual designation {item['provision']}")
            elements.append(node)
        operative = text_of(elements[0])
        if item["quote"] not in operative:
            raise ValueError(f"Quote missing from its active English provision: {item['id']}")
        for named in item["overrides"]:
            if named["words"] not in operative:
                raise ValueError(f"Override words missing from active English provision: {item['id']}")
            named["targetEncoded"] = named["target"] in provisions
        if set(item["defLinks"]) - (local_ids | external):
            raise ValueError(f"Unresolved definition link for {item['id']}")
    return local_ids


def render(local_ids):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code ss. 672.2 and 672.21. Claim #1410, statement hash stmt-1ef89170.",
        "import CaLaw.Rules",
        *(f"import CaLaw.Rules.{provider}" for provider in PROVIDERS),
        "",
        "set_option maxRecDepth 16384",
        "",
        f"namespace CaLaw.Rules.{MODULE}",
        "open CaLaw.Rules",
        "",
    ]
    for item in DATA:
        lines.extend([
            f"def {lean_id(item['id'])} : Rule :=",
            f"  {{ id := {lean_str(item['id'])},",
            f"    provision := {lean_str(item['provision'])},",
            f"    sectionLabel := {lean_str(item['section'])},",
            f"    kind := .{item['kind']},",
            f"    actor := {lean_str(item['actor'])},",
            f"    statement := {lean_str(item['statement'])},",
            f"    conditions := {lean_strings(item['conditions'])},",
        ])
        edges = [
            f"{{ kind := .{edge['kind']}, target := {lean_str(edge['target'])}, "
            f"targetEncoded := {str(edge['targetEncoded']).lower()}, words := {lean_str(edge['words'])}, "
            f"note := {lean_str(edge['note'])} }}"
            for edge in item["overrides"]
        ]
        lines.extend([
            f"    overrides := [{', '.join(edges)}],",
            f"    quote := {lean_str(item['quote'])},",
            f"    defLinks := {lean_strings(item['defLinks'])} }}",
            "",
        ])
    names = ", ".join(f"{name}.id" for references in EXTERNAL.values() for name in references.values())
    lines.extend([
        f"def sectionLabels : List String := {lean_strings(SCOPE)}",
        f"def definitionIds : List String := {lean_strings(sorted(local_ids))} ++ [{names}]",
        f"def rules : List Rule := [{', '.join(lean_id(item['id']) for item in DATA)}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])
    for index, (rid, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(f"theorem combo_{index} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide")
    for rid, kind in GOLDEN.items():
        name = lean_id(rid)
        lines.append(f"theorem golden_{name} : {name}.kind = .{kind} := by decide")
    purpose_ids = ", ".join(lean_id(f"CC-672.21-3-{letter}") for letter in "abcdefg")
    lines.extend([
        "",
        "theorem golden_purpose_branches :",
        f"  ([{purpose_ids}] : List Rule).all (fun rule => rule.kind == .permission) = true := by decide",
        "",
        f"end CaLaw.Rules.{MODULE}",
        "",
    ])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    render(check())
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [edge for item in DATA for edge in item["overrides"]]
    kinds = dict(sorted(Counter(item["kind"] for item in DATA).items()))
    print(f"C-46 {BLOCK}: {len(DATA)} rules {kinds}; {len(edges)} edges with "
          f"{sum(edge['targetEncoded'] for edge in edges)} internal; "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combination theorems, {len(GOLDEN)+1} Lean golden checks")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
