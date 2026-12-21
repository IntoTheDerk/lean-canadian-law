#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 672.34–672.44 (claim #1437)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-verdicts-boards"
MODULE = "CcMentalDisorderVerdictsBoards"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("672.34", "672.35", "672.36", "672.37", "672.38", "672.39", "672.4", "672.41", "672.42", "672.43", "672.44")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
ACCUSED = "CC-672.1-ACCUSED"
CHAIR = "CC-672.1-CHAIRPERSON"
COURT = "CC-672.1-COURT"
DISPOSITION = "CC-672.1-DISPOSITION"
NCR = "CC-672.1-NCR-VERDICT"
REVIEW_BOARD = "CC-672.1-REVIEW-BOARD"
MENTAL_DISORDER = "CC-2-MENTAL-DISORDER"
PROVINCIAL_COURT_JUDGE = "CC-2-PROVINCIAL-COURT-JUDGE"
UNFIT = "CC-2-UNFIT-TO-STAND-TRIAL"
PERSON = "CC-2-PERSON"
FEDERAL_EMPLOYMENT = "CC-672.37-1"
EXTERNAL_DEFINITIONS = {
    "cc-mental-disorder-definitions": {ACCUSED, CHAIR, COURT, DISPOSITION, NCR, REVIEW_BOARD},
    "cc-appeals-supreme-court": {MENTAL_DISORDER, PROVINCIAL_COURT_JUDGE, UNFIT, PERSON},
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


VERDICT = "A verdict of not criminally responsible on account of mental disorder was rendered with respect to the offence."
BOARD = "the Review Board"
LEGACY_CHAIR = "The chairperson does not have a qualification listed in subsection 672.4(1)."
RULES_MADE = "The Board made the rules under subsection 672.44(1)."

DATA = [
    rule(
        "672.34", "duty", "the jury, or, where there is no jury, the judge or provincial court judge",
        "Render a verdict that the accused committed the act or made the omission forming the basis of the charge but is not criminally responsible on account of mental disorder.",
        "shall render a verdict that the accused committed the act or made the omission",
        conditions=(
            "The trier of fact finds that the accused committed the act or made the omission forming the basis of the charged offence.",
            "The trier of fact finds that, at the time of the act or omission, the accused suffered from a mental disorder making them exempt from criminal responsibility by virtue of subsection 16(1).",
        ),
        definitions=(ACCUSED, NCR, MENTAL_DISORDER, PROVINCIAL_COURT_JUDGE),
    ),
    rule(
        "672.35", "prohibition", "the decision-maker determining guilt for the offence",
        "Do not find the accused guilty or convict them of the offence for which the NCR verdict was rendered.",
        "the accused shall not be found guilty or convicted of the offence",
        conditions=(VERDICT,),
        definitions=(ACCUSED, NCR),
    ),
    rule(
        "672.35(a)", "permission", "the accused",
        "Plead autrefois acquit in response to a subsequent charge relating to that offence.",
        "may plead autrefois acquit in respect of any subsequent charge relating to that offence",
        conditions=(VERDICT, "The subsequent charge relates to the offence for which the verdict was rendered."),
        definitions=(ACCUSED, NCR),
    ),
    rule(
        "672.35(b)", "power", "the court dealing with interim release, a disposition or a sentence",
        ("A court may consider the NCR verdict on an application for judicial interim release or in deciding "
         "what disposition or sentence to impose for another offence. Both texts place the other-offence words "
         "after the disposition or sentence branch. A release application for another offence is within the shared "
         "scope. A case that turns on the reach of those words into the release branch is reserved."),
        "any court may take the verdict into account",
        conditions=(VERDICT, "The court is considering an application for judicial interim release or is considering the disposition or sentence for another offence."),
        definitions=(COURT, NCR, DISPOSITION),
    ),
    rule(
        "672.35(c)", "power", "the Parole Board of Canada or a provincial parole board",
        "Take the NCR verdict into account when considering the accused’s application for parole or for a record suspension under the Criminal Records Act, in respect of another offence.",
        "the Parole Board of Canada or any provincial parole board may take the verdict into account",
        conditions=(VERDICT, "The accused applies for parole or for a Criminal Records Act record suspension in respect of another offence."),
        definitions=(ACCUSED, NCR),
    ),
    rule(
        "672.36", "definition", "the Act",
        "For a federal offence carrying greater punishment by reason of a previous conviction, an NCR verdict does not count as a previous conviction.",
        "is not a previous conviction for the purposes of any offence under any Act of Parliament",
        conditions=("The federal offence provides for greater punishment by reason of previous convictions.",),
        definitions=(NCR,),
    ),
    rule(
        "672.37(1)", "definition", "the Act",
        ("For this section, an application for federal employment is an application form relating to employment "
         "in a department as defined by section 2 of the Financial Administration Act, employment by a Crown "
         "corporation as defined by subsection 83(1) of that Act, enrolment in the Canadian Forces, or employment "
         "connected with the operation of a work, undertaking or business within Parliament’s legislative authority."),
        "application for federal employment means an application form relating to",
    ),
    rule(
        "672.37(2)", "prohibition", "the person responsible for the contents of the federal employment application form",
        ("A covered form shall contain no question requiring disclosure of a charge that resulted in an NCR verdict "
         "or of the qualifying NCR-related finding or verdict. The English text describes a finding that the "
         "applicant committed an offence resulting in an NCR finding or verdict, and French expressly names "
         "the NCR verdict or the charge resulting in it. Cases turning on the wording difference are reserved."),
        "No application for federal employment shall contain any question",
        conditions=(
            "The form is an application for federal employment under subsection 672.37(1).",
            "The applicant was absolutely discharged or is no longer subject to any disposition concerning that offence.",
        ),
        definitions=(FEDERAL_EMPLOYMENT, NCR, DISPOSITION),
    ),
    rule(
        "672.37(3)", "penalty", "any person who uses or authorizes the use of the noncompliant form",
        "Using or authorizing use of a federal employment application form that contravenes subsection 672.37(2) is an offence punishable on summary conviction.",
        "is guilty of an offence punishable on summary conviction",
        conditions=(
            "The federal employment application form contravenes subsection 672.37(2).",
            "The person uses the form or authorizes its use.",
        ),
        definitions=(FEDERAL_EMPLOYMENT, PERSON),
    ),
    rule(
        "672.38(1)", "duty", "the authority responsible for establishing or designating the Board for the province",
        "Establish or designate a Review Board for each province to make or review dispositions concerning accused persons with an NCR verdict or a finding of unfitness to stand trial.",
        "A Review Board shall be established or designated for each province",
        suffix="-ESTABLISH",
        definitions=(ACCUSED, REVIEW_BOARD, DISPOSITION, NCR, UNFIT),
    ),
    rule(
        "672.38(1)", "duty", "the provincial lieutenant governor in council as appointing authority",
        "The Review Board must comprise at least five members appointed by the province’s lieutenant governor in council.",
        "shall consist of not fewer than five members appointed by the lieutenant governor in council of the province",
        suffix="-MEMBERS",
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.38(2)", "definition", "the Act",
        "Treat a Review Board as having been established under the laws of its province.",
        "A Review Board shall be treated as having been established under the laws of the province",
        overrides=(edge("deeming", "the Review Board’s establishment under the laws of the province",
                        "shall be treated as having been established under the laws of the province"),),
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.38(3)", "exemption", "the Review Board member whose personal liability is at issue",
        "No personal liability attaches to the Board member for an act done in good faith or a default or neglect occurring in good faith within their Board role.",
        "No member of a Review Board is personally liable for any act done in good faith",
        conditions=(
            "The case concerns an act or a default or neglect in the exercise of the member’s powers or performance of their duties and functions.",
            "The act was done in good faith or the default or neglect occurred in good faith.",
        ),
        overrides=(edge("exception", "the Board member’s protected status regarding personal liability for good-faith acts, defaults or neglect in Board functions",
                        "No member of a Review Board is personally liable",
                        "The protection concerns the member acting in the exercise of their powers or performance of their duties and functions."),),
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.39", "duty", BOARD,
        "Include at least one member who is authorized under the laws of a province to practise psychiatry.",
        "must have at least one member who is entitled under the laws of a province to practise psychiatry",
        suffix="-PSYCHIATRIST",
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.39", "duty", BOARD,
        "Include at least one other member who has both training and experience in mental health and is entitled under a province’s laws to practise medicine or psychology.",
        "at least one other member must have training and experience in the field of mental health",
        suffix="-OTHER",
        conditions=("Only one Board member is entitled under the laws of a province to practise psychiatry.",),
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.4(1)", "duty", "the authority responsible for appointing or selecting the Review Board chairperson",
        "The chairperson must be a serving judge of the Federal Court or a superior, district or county court of a province, a person qualified for appointment to such an office, or a judge retired from such an office.",
        "the chairperson of a Review Board shall be a judge of the Federal Court",
        overrides=(edge("subjectTo", "672.4(2)", "Subject to subsection (2)"),),
        definitions=(REVIEW_BOARD, CHAIR),
    ),
    rule(
        "672.4(2)", "saving", "the qualifying legacy chairperson",
        ("The otherwise unqualified legacy chairperson may continue to act until the expiry of their term. "
         "English requires at least one other member with the listed qualification; French says at least one "
         "member. Reserve cases in which the chairperson alone meets the provincial bar-membership criterion."),
        "the chairperson may continue to act until the expiration of his or her term of office",
        conditions=(
            "The Board was established before subsection 672.4(1) came into force.",
            LEGACY_CHAIR,
            "At least one other Board member meets subsection 672.4(1)’s judicial qualifications or is a member of that province’s bar.",
        ),
        overrides=(edge("exception", "the legacy chairperson’s continued service until the end of their term",
                        "the chairperson may continue to act until the expiration of his or her term of office"),),
        definitions=(REVIEW_BOARD, CHAIR),
    ),
    rule(
        "672.41(1)", "definition", "the Act",
        "A Review Board quorum comprises the chairperson, a member entitled under provincial law to practise psychiatry, and any other member.",
        "the quorum of a Review Board is constituted by the chairperson",
        overrides=(edge("subjectTo", "672.41(2)", "Subject to subsection (2)"),),
        definitions=(REVIEW_BOARD, CHAIR),
    ),
    rule(
        "672.41(2)", "definition", "the Act",
        "The legacy Review Board quorum comprises the chairperson, a member entitled under provincial law to practise psychiatry, and a third member who meets subsection 672.4(1)’s judicial qualifications or is a member of that province’s bar.",
        "the quorum of the Review Board is constituted by the chairperson",
        conditions=("The Board was established before section 672.41 came into force.", LEGACY_CHAIR),
        definitions=(REVIEW_BOARD, CHAIR),
    ),
    rule(
        "672.42", "definition", "the Act",
        "A decision of a majority of the members present and voting is the decision of the Review Board.",
        "A decision of a majority of the members present and voting is the decision of a Review Board",
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.43", "power", "the Review Board chairperson",
        ("At a Board hearing to make or review a disposition concerning the accused, the chairperson has the "
         "powers conferred by sections 4 and 5 of the Inquiries Act on commissioners appointed under Part I "
         "of that Act. The French text refers to a Board hearing generally. Questions turning on that broader "
         "hearing wording are reserved."),
        "the chairperson has all the powers that are conferred by sections 4 and 5 of the Inquiries Act",
        conditions=("The Board holds a hearing to make or review a disposition concerning the accused.",),
        definitions=(REVIEW_BOARD, CHAIR, ACCUSED, DISPOSITION),
    ),
    rule(
        "672.44(1)", "power", BOARD,
        "Make rules of the Board’s practice and procedure subject to the approval of the province’s lieutenant governor in council.",
        "may, subject to the approval of the lieutenant governor in council of the province, make rules",
        conditions=("The province’s lieutenant governor in council approves the Board rules.",),
        overrides=(edge("subjectTo", "approval of the lieutenant governor in council of the province",
                        "subject to the approval of the lieutenant governor in council of the province"),),
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.44(2)", "applicationGate", "the Act",
        "Apply the Board rules to any proceeding within the Board’s jurisdiction.",
        "apply to any proceeding within its jurisdiction",
        suffix="-APPLICATION",
        conditions=(RULES_MADE, "The proceeding falls within the jurisdiction of the Board that made the rules."),
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.44(2)", "duty", "the authority responsible for publication of the Board rules",
        "Publish the Board rules in the Canada Gazette.",
        "shall be published in the Canada Gazette",
        suffix="-PUBLICATION",
        conditions=(RULES_MADE,),
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.44(3)", "power", "the Governor in Council",
        "Make regulations for Review Board practice and procedure, including to make Board rules uniform.",
        "the Governor in Council may make regulations to provide for the practice and procedure before Review Boards",
        suffix="-REGULATE",
        overrides=(edge("notwithstanding", "anything in this section", "Notwithstanding anything in this section",
                        "The federal regulation-making power has its own statutory basis."),),
        definitions=(REVIEW_BOARD,),
    ),
    rule(
        "672.44(3)", "applicationGate", "the Act",
        "A regulation made under subsection 672.44(3) prevails over a rule made by a Board under subsection (1).",
        "all regulations made under this subsection prevail over any rules made under subsection (1)",
        suffix="-PRIORITY",
        conditions=("A regulation made under subsection 672.44(3) and a rule made under subsection (1) apply to the same matter.",),
        overrides=(edge("notwithstanding", "672.44(1)", "prevail over any rules made under subsection (1)",
                        "This edge concerns rules made under subsection (1)."),),
        definitions=(REVIEW_BOARD,),
    ),
]

COMBINATIONS = [
    ("CC-672.38-2", "the Review Board’s establishment under the laws of the province", "deeming"),
    ("CC-672.4-1", "672.4(2)", "subjectTo"),
    ("CC-672.41-1", "672.41(2)", "subjectTo"),
    ("CC-672.44-3-PRIORITY", "672.44(1)", "notwithstanding"),
]
GOLDEN_KINDS = [
    ("mandatory_verdict", "CC-672.34", "duty"),
    ("no_conviction", "CC-672.35", "prohibition"),
    ("subsequent_plea", "CC-672.35-a", "permission"),
    ("past_conviction_scope", "CC-672.36", "definition"),
    ("form_offence", "CC-672.37-3", "penalty"),
    ("personal_immunity", "CC-672.38-3", "exemption"),
    ("legacy_continuation", "CC-672.4-2", "saving"),
    ("incorporated_powers", "CC-672.43", "power"),
    ("rule_publication", "CC-672.44-2-PUBLICATION", "duty"),
]
GOLDEN_CONDITIONS = [
    ("employment_gate", "CC-672.37-2", "The applicant was absolutely discharged or is no longer subject to any disposition concerning that offence."),
    ("other_medical_member", "CC-672.39-OTHER", "Only one Board member is entitled under the laws of a province to practise psychiatry."),
    ("legacy_quorum", "CC-672.41-2", LEGACY_CHAIR),
    ("approval_gate", "CC-672.44-1", "The province’s lieutenant governor in council approves the Board rules."),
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
    dates = {"672.35": "2013-02-28", "672.43": "2006-01-02"}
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
        "-- Claim #1437, parent stmt-1ef89170. Criminal Code ss. 672.34–672.44.",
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
