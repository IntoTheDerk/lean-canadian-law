#!/usr/bin/env python3
"""Check and render C-46 ss. 672.51–672.53 for claim #1416."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-hearing-records"
MODULE = "CcMentalDisorderHearingRecords"
SCOPE = ("672.51", "672.52", "672.53")
VERSION_START = {"672.51": "2014-07-11", "672.52": "2006-01-02", "672.53": "2003-01-01"}
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
INFO = "CC-672.51-1"
ACCUSED = PART + "ACCUSED"
ASSESSMENT = PART + "ASSESSMENT"
COURT = PART + "COURT"
DISPOSITION = PART + "DISPOSITION"
MEDICAL = PART + "MEDICAL-PRACTITIONER"
PARTY = PART + "PARTY"
BOARD = PART + "REVIEW-BOARD"
AG = "CC-2-AG"
FORUM = "the court or Review Board"
HANDLER = "the person responsible for providing or disclosing the material"
ON_REQUEST = "A request is made for disposition information or a copy."
RECORD_PART = "The part of the record corresponds to an exclusion under subparagraph 672.5(10)(b)(ii) or (iii)."
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix(PART).replace("-", "_")
        for term in (ACCUSED, ASSESSMENT, COURT, DISPOSITION, MEDICAL, PARTY, BOARD)
    },
    "cc-foundations-general": {AG: "FoundationsGeneral.rule_CC_2_AG"},
}
PROVIDERS = ("CcMentalDisorderDefinitions", "FoundationsGeneral", "CcMentalDisorderReportPrivilege")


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


DATA = [
    rule(
        "672.51(1)", "definition", "the Act",
        "For this section, disposition information consists of all or part of an assessment report "
        "submitted to the court or Review Board and any other written information before that forum "
        "about the accused that is relevant to making or reviewing a disposition. The French describes the "
        "other material as a written document. Reserve disputes turning on that distinction.",
        "disposition information means all or part of an assessment report submitted to the court or Review Board",
        conditions=("The item is an assessment report or part of one submitted to the court or Review Board, "
                    "or other written information before that forum about the accused and relevant to making "
                    "or reviewing a disposition.",),
        definitions=(ASSESSMENT, COURT, BOARD, ACCUSED, DISPOSITION),
    ),
    rule(
        "672.51(2)", "duty", FORUM,
        "Subject to section 672.51, all disposition information must be available for inspection by "
        "each party and any counsel representing the accused, and the court or Review Board must provide "
        "a copy to each of those recipients. "
        "The French names the other parties and the lawyer representing the accused. Reserve cases that "
        "turn on that wording difference. The section 2 counsel definition remains external.",
        "Subject to this section, all disposition information shall be made available for inspection by",
        conditions=("There is disposition information.",
                    "The recipient qualifies as a party or as counsel representing the accused, subject to the "
                    "English and French recipient wording and the rest of this section."),
        overrides=(edge("subjectTo", "672.51", "Subject to this section",
                        "The whole-section reference gives priority to the express restrictions and authorizations in "
                        "this section, including the recipient-specific withholding rules."),),
        definitions=(INFO, COURT, BOARD, PARTY, ACCUSED),
    ),
    rule(
        "672.51(3)", "duty", FORUM,
        "The court or Review Board must withhold some or all disposition information from the accused if "
        "satisfied from that information and the evidence or report of the medical practitioner responsible "
        "for the accused's assessment or treatment that disclosure would likely endanger another person's life "
        "or safety, or would seriously impair the accused's treatment or recovery. Subsection (4) can permit release.",
        "shall withhold some or all of the disposition information from an accused",
        conditions=("The court or Review Board is satisfied, on the basis of the disposition information and "
                    "the evidence or report of the medical practitioner responsible for the accused's "
                    "assessment or treatment, that disclosure would likely endanger another person's life "
                    "or safety or would seriously impair the accused's treatment or recovery.",),
        definitions=(INFO, COURT, BOARD, ACCUSED, MEDICAL, ASSESSMENT),
    ),
    rule(
        "672.51(4)", "permission", FORUM,
        "Despite subsection (3), the court or Review Board may release some or all disposition information "
        "to the accused if it considers disclosure essential in the interests of justice.",
        "Notwithstanding subsection (3), the court or Review Board may release some or all",
        conditions=("The court or Review Board considers disclosure to the accused essential in the interests of justice.",),
        overrides=(edge("notwithstanding", "672.51(3)", "Notwithstanding subsection (3)",
                        "The interests-of-justice authority can permit release despite the applicable withholding duty."),),
        definitions=(INFO, COURT, BOARD, ACCUSED),
    ),
    rule(
        "672.51(5)", "duty", FORUM,
        "The court or Review Board must withhold disposition information from a party other than the "
        "accused or an Attorney General if it considers disclosure to that party unnecessary to the proceeding "
        "and potentially prejudicial to the accused.",
        "a party other than the accused or an Attorney General",
        conditions=("The recipient is a party other than the accused or an Attorney General.",
                    "In the court or Review Board's opinion, disclosure to that party is unnecessary to the "
                    "proceeding and may prejudice the accused."),
        definitions=(INFO, COURT, BOARD, PARTY, ACCUSED, AG),
    ),
    rule(
        "672.51(6)(a)", "duty", FORUM,
        "A court or Review Board withholding disposition information from the accused or another party "
        "under subsection (3) or (5) must exclude that person from the hearing during oral presentation of "
        "that information.",
        "the oral presentation of that disposition information",
        conditions=("The court or Review Board withholds the information from the accused or another party under "
                    "subsection (3) or (5).", "The information is being presented orally."),
        definitions=(INFO, COURT, BOARD, ACCUSED, PARTY),
    ),
    rule(
        "672.51(6)(b)", "duty", FORUM,
        "A court or Review Board withholding disposition information from the accused or another party "
        "under subsection (3) or (5) must exclude that person from the hearing during the forum's questioning "
        "or the cross-examination of any person about that information.",
        "the questioning by the court or Review Board or the cross-examination of any person",
        conditions=("The court or Review Board withholds the information from the accused or another party under "
                    "subsection (3) or (5).", "The forum is questioning, or a person is being cross-examined, "
                    "about that information."),
        definitions=(INFO, COURT, BOARD, ACCUSED, PARTY),
    ),
    rule(
        "672.51(7)(a)", "prohibition", HANDLER,
        "Subject to subsection (9), disposition information withheld from the accused or another party "
        "under subsection (3) or (5) must not be available for inspection by or disclosed to a nonparty.",
        "where the disposition information has been withheld from the accused or any other party",
        conditions=("The proposed recipient is not a party to the proceeding.",
                    "The disposition information has been withheld from the accused or another party "
                    "under subsection (3) or (5)."),
        definitions=(INFO, ACCUSED, PARTY),
    ),
    rule(
        "672.51(7)(b)", "prohibition", HANDLER,
        "Subject to subsection (9), disposition information must not be available for inspection by or "
        "disclosed to a nonparty if the court or Review Board considers disclosure seriously prejudicial "
        "to the accused and the accused's protection to take precedence, in the circumstances, over the "
        "public interest in disclosure. The French expresses that balance as prejudice outweighing the "
        "public interest in disclosure of the whole record.",
        "disclosure of the disposition information would be seriously prejudicial to the accused",
        conditions=("The proposed recipient is not a party to the proceeding.",
                    "The court or Review Board considers disclosure a serious prejudice to the accused "
                    "and the accused's protection to take precedence over the public interest in disclosure "
                    "in the circumstances, subject to the exact bilingual wording of the balance."),
        definitions=(INFO, COURT, BOARD, ACCUSED, PARTY),
    ),
    rule(
        "672.51(8)", "prohibition", HANDLER,
        "Subject to subsection (9), the record segment corresponding to exclusion of the accused under "
        "subparagraph 672.5(10)(b)(ii) or (iii) must not be available for inspection by the accused or a "
        "nonparty. The French also describes provision of the segment and communication of its contents "
        "to those recipients. Reserve cases turning on the mode of access described.",
        "No part of the record of the proceedings in respect of which the accused was excluded",
        conditions=(RECORD_PART, "The proposed recipient is the accused or a nonparty."),
        definitions=(ACCUSED, PARTY),
    ),
    rule(
        "672.51(9)", "permission", FORUM,
        "Despite subsections (7) and (8), the court or Review Board may make disposition information or "
        "a copy available on request to a person or member of a class of persons under one of paragraphs "
        "(a) to (c). Paragraph (c) concerns inspection by the eligible person. The statutory subject "
        "of the power is disposition information or a copy of it. Exclusion alone does not bring the "
        "whole record segment within that subject.",
        "the court or Review Board may make any disposition information, or a copy of it, available on request",
        conditions=(ON_REQUEST, "A person or member of a class of persons qualifies under paragraph (a), (b) or (c)."),
        overrides=(
            edge("notwithstanding", "672.51(7)(a)", "Notwithstanding subsections (7) and (8)",
                 "Both nonparty branches and the specified record restriction yield within subsection (9). "
                 "The power covers disposition information or a copy only. Paragraph (c) permits inspection by "
                 "the eligible person, subject to its separate findings."),
            edge("notwithstanding", "672.51(7)(b)", "Notwithstanding subsections (7) and (8)", ""),
            edge("notwithstanding", "672.51(8)", "Notwithstanding subsections (7) and (8)", ""),
        ),
        definitions=(INFO, COURT, BOARD),
    ),
    rule(
        "672.51(9)(a)", "permission", FORUM,
        "On request under subsection (9), the court or Review Board may make disposition information or a "
        "copy available to a person or member of a class with a valid research or statistical interest if "
        "the forum is satisfied that disclosure serves the public interest.",
        "that has a valid interest in the information for research or statistical purposes",
        conditions=(ON_REQUEST, "The requester has a valid interest in the information for research or statistical purposes.",
                    "The court or Review Board is satisfied that disclosure is in the public interest."),
        definitions=(INFO, COURT, BOARD),
    ),
    rule(
        "672.51(9)(b)", "permission", FORUM,
        "On request under subsection (9), the court or Review Board may make disposition information or "
        "a copy available to a person or member of a class with a valid interest for the proper administration "
        "of justice.",
        "that has a valid interest in the information for the purposes of the proper administration of justice",
        conditions=(ON_REQUEST, "The requester has a valid interest in the information for the proper administration of justice."),
        definitions=(INFO, COURT, BOARD),
    ),
    rule(
        "672.51(9)(c)", "permission", FORUM,
        "On request under subsection (9), the court or Review Board may make disposition information or a "
        "copy available for inspection by a person the accused requests or authorizes in writing. The "
        "forum must be satisfied that the person will neither disclose nor give a copy to the accused of "
        "information withheld under subsection (3) or the record part referred to in subsection (8), or "
        "that the reasons for withholding from the accused no longer exist. The French expressly attaches "
        "writing to authorization. Reserve disputed cases about the form of the request.",
        "that the accused requests or authorizes in writing to inspect it",
        conditions=(ON_REQUEST, "The accused requests the inspection by the person or authorizes it in writing, "
                    "with disputed writing requirements for a request reserved.",
                    "The court or Review Board is satisfied that the recipient will neither disclose nor give "
                    "the accused a copy of the protected material under subsection (3) or (8), or that the "
                    "reasons for withholding from the accused have ended."),
        definitions=(INFO, COURT, BOARD, ACCUSED),
    ),
    rule(
        "672.51(10)", "permission", "the recipient under paragraph 672.51(9)(a)",
        "A recipient given disposition information under paragraph (9)(a) may disclose it for research "
        "or statistical purposes only in a form and manner that could not reasonably be expected to "
        "identify a person to whom it relates.",
        "may disclose it for research or statistical purposes",
        conditions=("The court or Review Board made the information available to the recipient under paragraph (9)(a).",
                    "Disclosure is for research or statistical purposes.",
                    "Its form and manner could not reasonably be expected to identify any person to whom it relates."),
        definitions=(INFO, COURT, BOARD),
    ),
    rule(
        "672.51(11)(a)", "prohibition", "any person",
        "No person may publish in a document, broadcast or otherwise transmit disposition information "
        "that is prohibited from disclosure under subsection (7).",
        "any disposition information that is prohibited from being disclosed pursuant to subsection (7)",
        conditions=("The material for publication, broadcast or transmission is disposition information "
                    "prohibited from disclosure under subsection (7).",),
        definitions=(INFO,),
    ),
    rule(
        "672.51(11)(b)", "prohibition", "any person",
        "No person may publish in a document, broadcast or otherwise transmit a record segment corresponding "
        "to the accused's exclusion under subparagraph 672.5(10)(b)(ii) or (iii).",
        "any part of the record of the proceedings in respect of which the accused was excluded",
        conditions=(RECORD_PART,),
        definitions=(ACCUSED,),
    ),
    rule(
        "672.51(12)", "saving", "the court",
        "The section preserves powers a court may exercise independently of it, except where section "
        "672.51 provides otherwise.",
        "Except as otherwise provided in this section",
        conditions=(),
        overrides=(edge("exception", "powers a court may exercise apart from section 672.51",
                        "Except as otherwise provided in this section",
                        "Preserves powers the court can exercise independently, subject to contrary provisions "
                        "of this section. The French uses Sous réserve."),),
        definitions=(COURT,),
    ),
    rule(
        "672.52(1)", "duty", FORUM,
        "The court or Review Board must ensure that a record of its disposition hearings is kept and "
        "include every assessment report submitted.",
        "shall cause a record of the proceedings of its disposition hearings to be kept",
        conditions=("The court or Review Board holds a disposition hearing.",),
        definitions=(COURT, BOARD, DISPOSITION, ASSESSMENT),
    ),
    rule(
        "672.52(2)", "duty", "the court holding the disposition hearing",
        "After a hearing under subsection 672.45(1), the court must send the jurisdictional Review Board "
        "without delay each item it possesses from the following categories: the hearing transcript, "
        "other related documents or information and all filed exhibits. It may send the originals or copies "
        "and must send each available item whether or not it makes a disposition. The French names the procès-verbal of the hearing and related information "
        "or exhibits in possession. Reserve disputes that depend on the precise record or material described.",
        "If a court holds a disposition hearing under subsection 672.45(1), whether or not it makes a disposition",
        conditions=("A court holds a disposition hearing under subsection 672.45(1).",
                    "The court possesses the relevant transcript, document, information or exhibit, "
                    "subject to the precise bilingual scope of the material named."),
        definitions=(COURT, BOARD, DISPOSITION),
    ),
    rule(
        "672.52(3)", "duty", FORUM,
        "The court or Review Board must state its reasons for making a disposition in the proceedings "
        "record and give each party a copy of the disposition and those reasons.",
        "shall state its reasons for making a disposition in the record of the proceedings",
        conditions=("The court or Review Board makes a disposition.",),
        definitions=(COURT, BOARD, DISPOSITION, PARTY),
    ),
    rule(
        "672.53", "saving", "the Act",
        "An irregularity connected with a disposition hearing does not affect its validity unless the "
        "irregularity causes substantial prejudice to the accused. In that event this protection no "
        "longer resolves validity. The French refers to the validity of proceedings. Reserve cases "
        "that turn on a broader reach of that wording.",
        "does not affect the validity of the hearing unless it causes the accused substantial prejudice",
        conditions=("There is a procedural irregularity connected with a disposition hearing.",),
        overrides=(edge("exception", "validity of the disposition hearing",
                        "unless it causes the accused substantial prejudice",
                        "Preserves validity in the face of a procedural irregularity unless that irregularity "
                        "causes the accused substantial prejudice."),),
        definitions=(DISPOSITION, ACCUSED),
    ),
]

GOLDEN = {"CC-672.51-1": "definition", "CC-672.51-3": "duty", "CC-672.51-4": "permission",
          "CC-672.51-8": "prohibition", "CC-672.51-9-a": "permission", "CC-672.51-11-b": "prohibition",
          "CC-672.52-2": "duty", "CC-672.53": "saving"}
COMBINATIONS = (
    ("CC-672.51-2", "672.51", "subjectTo"),
    ("CC-672.51-4", "672.51(3)", "notwithstanding"),
    ("CC-672.51-9", "672.51(7)(a)", "notwithstanding"),
    ("CC-672.51-9", "672.51(7)(b)", "notwithstanding"),
    ("CC-672.51-9", "672.51(8)", "notwithstanding"),
    ("CC-672.51-12", "powers a court may exercise apart from section 672.51", "exception"),
    ("CC-672.53", "validity of the disposition hearing", "exception"),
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
        raise ValueError("Incomplete hearing-records scope")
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
        "-- Criminal Code ss. 672.51–672.53. Claim #1416, statement hash stmt-1ef89170.",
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
    lines.extend([
        "",
        "theorem incoming_assessment_report_priority :",
        '  edgeExists CcMentalDisorderReportPrivilege.rules "CC-672.2-4" rule_CC_672_51_3.provision .subjectTo = true := by decide',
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
          f"{len(COMBINATIONS) + 1} combination theorems, {len(GOLDEN)} Lean golden checks")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
