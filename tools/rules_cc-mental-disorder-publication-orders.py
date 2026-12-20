#!/usr/bin/env python3
"""Check and render C-46 ss. 672.501 and 672.5011 for claim #1425."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-publication-orders"
MODULE = "CcMentalDisorderPublicationOrders"
SCOPE = ("672.501", "672.5011")
VERSION_START = {"672.501": "2006-01-02", "672.5011": "2026-07-18"}
MATERIAL_VERSION_START = "2025-10-10"
START_DATE = "{http://justice.gc.ca/lims}inforce-start-date"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
ACCUSED = PART + "ACCUSED"
BOARD = PART + "REVIEW-BOARD"
NCR = PART + "NCR-VERDICT"
PERSON = "CC-2-PERSON"
PROSECUTOR = "CC-2-PROSECUTOR"
UNFIT = "CC-2-UNFIT-TO-STAND-TRIAL"
VICTIM = "CC-2-VICTIM"
FORUM = "the Review Board"
BOARD_HEARING = ("The Review Board holds a hearing referred to in section 672.5 in respect of "
                 "an accused found not criminally responsible on account of mental disorder or unfit to stand trial.")
RESIDUAL_APPLICATION = "The person applies for an order under subsection 672.501(3)."
NO_REFUSAL = "The Review Board has not refused to make the order under subsection 672.501(3)."
MODIFICATION_APPLICATION = "There is a qualifying variation or revocation application under subsection 672.5011(1)."
AFFECTS_PRIVACY = ("The Review Board is of the opinion that variation or revocation may affect the privacy "
                   "interests of a person protected by any qualifying identity-publication order.")
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        ACCUSED: "CcMentalDisorderDefinitions.rule_CC_672_1_ACCUSED",
        BOARD: "CcMentalDisorderDefinitions.rule_CC_672_1_REVIEW_BOARD",
        NCR: "CcMentalDisorderDefinitions.rule_CC_672_1_NCR_VERDICT",
    },
    "cc-appeals-supreme-court": {
        term: "CcAppealsSupremeCourt.rule_" + term.replace("-", "_")
        for term in (PERSON, PROSECUTOR, UNFIT)
    },
    "cc-foundations-general": {VICTIM: "FoundationsGeneral.rule_CC_2_VICTIM"},
}
PROVIDERS = ("CcMentalDisorderDefinitions", "CcAppealsSupremeCourt", "FoundationsGeneral")


def rule(provision, kind, actor, statement, quote, *, limb=None, conditions=(), overrides=(), definitions=()):
    designation = provision.replace("(", "-").replace(")", "")
    identifier = f"CC-{designation}-{limb}" if limb else f"CC-{designation}"
    return {
        "id": identifier,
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
        "672.501(1)", "duty", FORUM,
        "At a hearing referred to in section 672.5 for an accused declared not criminally responsible "
        "on account of mental disorder or unfit to stand trial for an offence referred to in subsection "
        "486.4(1), the Review Board must order that information that could identify a victim or a "
        "witness under 18 may not be published in a document, broadcast or transmitted in any way.",
        "any information that could identify a victim, or a witness who is under the age of eighteen years",
        conditions=(BOARD_HEARING, "The offence is referred to in subsection 486.4(1)."),
        definitions=(BOARD, ACCUSED, NCR, UNFIT, VICTIM),
    ),
    rule(
        "672.501(2)", "duty", FORUM,
        "At a hearing referred to in section 672.5 for an accused declared not criminally responsible "
        "on account of mental disorder or unfit to stand trial for an offence referred to in section "
        "163.1, the Review Board must make an order prohibiting publication in a document, broadcasting "
        "or transmission in any way of information that could identify a witness under 18 or anyone "
        "who is the subject of a representation, written material or recording that constitutes child "
        "sexual abuse and exploitation material within the meaning of section 163.1. The pinned "
        "subsection 486.4(1) also lists section 163.1, so both mandatory branches can apply.",
        "any information that could identify a witness who is under the age of eighteen years",
        conditions=(BOARD_HEARING, "The offence is referred to in section 163.1."),
        definitions=(BOARD, ACCUSED, NCR, UNFIT, PERSON),
    ),
    rule(
        "672.501(3)", "power", FORUM,
        "At a hearing referred to in section 672.5 for an accused declared not criminally responsible "
        "on account of mental disorder or unfit to stand trial for an offence outside subsections (1) "
        "and (2), the Review Board may order that information that could identify the victim or witness "
        "may not be published in a document, broadcast or transmitted in any way. The prosecutor, a "
        "victim or a witness must apply, and the Board must be satisfied that the order is necessary "
        "for the proper administration of justice.",
        "on application of the prosecutor, a victim or a witness",
        conditions=(BOARD_HEARING, "The offence is outside subsections (1) and (2).",
                    "The prosecutor, a victim or a witness applies.",
                    "The Review Board is satisfied the order is necessary for the proper administration of justice."),
        definitions=(BOARD, ACCUSED, NCR, UNFIT, PROSECUTOR, VICTIM),
    ),
    rule(
        "672.501(4)", "exemption", "the Act",
        "An order under subsection (1), (2) or (3) does not apply to disclosure of information in "
        "the administration of justice when the disclosure is not intended to make that information "
        "known in the community.",
        "does not apply in respect of the disclosure of information in the course of the administration of justice",
        conditions=("The information is disclosed in the course of the administration of justice.",
                    "The disclosure does not have the purpose of making the information known in the community."),
        overrides=(
            edge("exception", "672.501(1)", "does not apply in respect of the disclosure",
                 "Applies to the three issuance-order branches, within the stated disclosure and purpose limits."),
            edge("exception", "672.501(2)", "does not apply in respect of the disclosure", ""),
            edge("exception", "672.501(3)", "does not apply in respect of the disclosure", ""),
        ),
    ),
    rule(
        "672.501(5)(a)", "duty", "the applicant",
        "An applicant for a subsection (3) order must apply to the Review Board in writing.",
        "apply in writing to the Review Board",
        conditions=(RESIDUAL_APPLICATION,),
        definitions=(BOARD,),
    ),
    rule(
        "672.501(5)(b)", "duty", "the applicant",
        "An applicant for a subsection (3) order must give notice to the prosecutor, the accused and "
        "any other person affected by the order whom the Review Board specifies.",
        "provide notice of the application to the prosecutor, the accused and any other person affected by the order",
        conditions=(RESIDUAL_APPLICATION,),
        definitions=(PROSECUTOR, ACCUSED, PERSON, BOARD),
    ),
    rule(
        "672.501(6)", "duty", "the applicant",
        "An applicant for a subsection (3) order must state in the application the grounds relied on "
        "to establish that the order is necessary for the proper administration of justice. The French "
        "describes the grounds showing the order would serve the proper administration of justice. "
        "Reserve disputes that turn on the difference.",
        "shall set out the grounds on which the applicant relies",
        conditions=(RESIDUAL_APPLICATION,),
    ),
    rule(
        "672.501(7)", "power", FORUM,
        "The Review Board may hold a hearing to decide whether it should make a subsection (3) order "
        "and may hold that hearing in private.",
        "the hearing may be in private",
        conditions=("The Review Board is determining whether to make a subsection (3) order.",),
        definitions=(BOARD,),
    ),
    rule(
        "672.501(8)", "duty", FORUM,
        "When deciding whether to make a subsection (3) order, the Review Board must consider the "
        "right to a fair and public hearing, whether disclosure of identity poses a real and substantial "
        "risk of significant harm to the victim or witness, whether they need the order for security "
        "or protection from intimidation or retaliation, society's interest in reporting and "
        "participation by victims and witnesses, any effective identity-protection alternatives, "
        "beneficial and adverse effects, effects on freedom of expression of people affected, and "
        "any other relevant factor. The French risk and harm wording is risque sérieux de préjudice "
        "grave. Reserve cases that turn on differences in the wording of that factor.",
        "In determining whether to make an order under subsection (3), the Review Board shall consider",
        conditions=("The Review Board is determining whether to make a subsection (3) order.",),
        definitions=(BOARD, VICTIM),
    ),
    rule(
        "672.501(9)", "power", FORUM,
        "The Review Board may attach any conditions it thinks fit to a subsection (3) order.",
        "may be subject to any conditions that the Review Board thinks fit",
        conditions=("The Review Board makes an order under subsection (3).",),
        definitions=(BOARD,),
    ),
    rule(
        "672.501(10)", "applicationGate", "the Act",
        "The publication restriction in paragraphs (a) to (c) applies unless the Review Board refuses "
        "to make the subsection (3) order. The exception is confined to the publication restriction "
        "in this subsection.",
        "Unless the Review Board refuses to make an order under subsection (3)",
        conditions=(NO_REFUSAL,),
        overrides=(
            edge("exception", "672.501(10)(a)", "Unless the Review Board refuses to make an order under subsection (3)",
                 "Refusal ends the bar under all three paragraphs. Other publication restrictions remain applicable."),
            edge("exception", "672.501(10)(b)", "Unless the Review Board refuses to make an order under subsection (3)", ""),
            edge("exception", "672.501(10)(c)", "Unless the Review Board refuses to make an order under subsection (3)", ""),
        ),
        definitions=(BOARD,),
    ),
    rule(
        "672.501(10)(a)", "prohibition", "any person",
        "Unless the Review Board refuses to make the subsection (3) order, no person may publish in "
        "a document, broadcast or transmit in any way the contents of the application.",
        "the contents of an application",
        conditions=(NO_REFUSAL, "The material is the contents of the subsection (3) application."),
        definitions=(PERSON, BOARD),
    ),
    rule(
        "672.501(10)(b)", "prohibition", "any person",
        "Unless the Review Board refuses to make the subsection (3) order, no person may publish in "
        "a document, broadcast or transmit in any way evidence taken, information given or submissions "
        "made at a hearing under subsection (7).",
        "any evidence taken, information given or submissions made at a hearing under subsection (7)",
        conditions=(NO_REFUSAL, "The material is evidence, information or submissions from the subsection (7) hearing."),
        definitions=(PERSON, BOARD),
    ),
    rule(
        "672.501(10)(c)", "prohibition", "any person",
        "Unless the Review Board refuses to make the subsection (3) order, no person may publish in "
        "a document, broadcast or transmit in any way other information that could identify the person "
        "to whom the application relates as a victim or witness in the proceedings. The French "
        "refers to identifying the victim or witness without the separate wording about the person "
        "to whom the application relates. Reserve cases that turn on that difference.",
        "any other information that could identify the person to whom the application relates",
        conditions=(NO_REFUSAL, "The other information could identify the person to whom the application "
                    "relates as a victim or witness in the proceedings."),
        definitions=(PERSON, BOARD, VICTIM),
    ),
    rule(
        "672.501(11)", "penalty", "any person subject to the order",
        "Failure to comply with an order made under subsection (1), (2) or (3) is an offence "
        "punishable on summary conviction. The default summary-conviction penalty in subsection "
        "787(1) is an external provision.",
        "is guilty of an offence punishable on summary conviction",
        conditions=("A person fails to comply with an order made under subsection (1), (2) or (3).",),
        definitions=(PERSON,),
    ),
    rule(
        "672.501(12)", "prohibition", "any person",
        "In proceedings taken against a person who fails to comply with an order referred to in "
        "subsection (11), that order also prohibits publishing in a document, broadcasting or "
        "transmitting in any way information that could identify a victim or witness protected by it.",
        "For greater certainty, an order referred to in subsection (11) also prohibits",
        conditions=("Proceedings are taken against a person who fails to comply with the order referred "
                    "to in subsection (11).",
                    "The information could identify a victim or witness protected by that order."),
        overrides=(
            edge("forGreaterCertainty", "672.501(1)", "For greater certainty",
                 "Clarifies the reach of an order under (1), (2) or (3) in proceedings concerning its breach. "
                 "Subsection (11) identifies the covered orders."),
            edge("forGreaterCertainty", "672.501(2)", "For greater certainty", ""),
            edge("forGreaterCertainty", "672.501(3)", "For greater certainty", ""),
        ),
        definitions=(PERSON, VICTIM),
    ),
    rule(
        "672.5011(1)", "duty", FORUM,
        "On application by the subject of a section 672.501 order or another person acting on their "
        "behalf, including a prosecutor, the Review Board must vary or revoke the order without a "
        "hearing unless the Board considers that doing so may affect the privacy interests of any "
        "person protected by any order barring publication in a document, broadcast or transmission "
        "in any way of identifying information. The French refers to potential harm to the right "
        "to privacy. Reserve cases that turn on that difference. From July 18, 2026 the procedure "
        "also reaches earlier section 672.501 orders "
        "under section 110 of S.C. 2026, c. 19.",
        "and without holding a hearing — vary or revoke the order",
        conditions=("The application concerns an order made under section 672.501 and is made by the "
                    "order subject or another person, including a prosecutor, acting on their behalf.",
                    "The Review Board is not of the opinion that variation or revocation may affect "
                    "the privacy interests of a person protected by any qualifying identity-publication order."),
        overrides=(edge("exception", "duty to vary or revoke the order without holding a hearing",
                        "unless the Review Board is of the opinion",
                        "The stated privacy opinion displaces this no-hearing duty. Subsection (3) "
                        "requires a hearing in that case."),),
        definitions=(BOARD, PERSON, PROSECUTOR),
    ),
    rule(
        "672.5011(2)", "duty", "the prosecutor",
        "If the subject asks a prosecutor to have their order varied or revoked, the prosecutor must "
        "apply on their behalf as soon as feasible.",
        "the prosecutor shall, as soon as feasible, make an application on their behalf",
        conditions=("The person who is the subject of a section 672.501 order requests that a prosecutor "
                    "have it varied or revoked.",),
        definitions=(PERSON, PROSECUTOR),
    ),
    rule(
        "672.5011(3)", "duty", FORUM,
        "On an application under subsection (1), if the Review Board thinks varying or revoking the "
        "order may affect the privacy interests of a person protected by any order barring publication "
        "in a document, broadcast or transmission in any way of identifying information, it must hold "
        "a hearing to determine whether to vary or revoke the order. The French refers to potential "
        "harm to the right to privacy. Reserve cases that turn on that difference.",
        "the Review Board shall hold a hearing to determine whether the order should be varied or revoked",
        conditions=(MODIFICATION_APPLICATION, AFFECTS_PRIVACY),
        definitions=(BOARD, PERSON),
    ),
    rule(
        "672.5011(4)", "duty", FORUM,
        "When deciding whether to vary the order on an application under subsection (1), the Review "
        "Board must consider whether it can do so in a way that protects the privacy interests of "
        "any other person protected by any "
        "order barring publication in a document, broadcast or transmission in any way of "
        "identifying information. The French describes that protection as the right to privacy.",
        "the Review Board shall consider whether it is possible to do so",
        conditions=(MODIFICATION_APPLICATION, "The Review Board is deciding whether the order should be varied."),
        definitions=(BOARD, PERSON),
    ),
    rule(
        "672.5011(5)", "exemption", "the applicant",
        "The applicant does not have to notify the accused of the application to vary or revoke the order.",
        "The applicant is not required to provide notice of the application to the accused",
        conditions=("The applicant has made a variation or revocation application under this section.",),
        overrides=(edge("exception", "notice of the application to the accused", "not required to provide notice",
                        "Relieves the applicant of notice of the application. The separate post-change prosecutor "
                        "notice is governed by subsection (7)."),),
        definitions=(ACCUSED,),
    ),
    rule(
        "672.5011(6)", "prohibition", "the accused",
        "The accused may not make submissions in relation to the application to vary or revoke the order.",
        "The accused shall not be permitted to make submissions in relation to the application",
        conditions=("There is a variation or revocation application under this section.",),
        definitions=(ACCUSED,),
    ),
    rule(
        "672.5011(7)", "duty", "the prosecutor",
        "If the section 672.501 order is varied or revoked under this procedure, the prosecutor "
        "must notify the accused.",
        "If the order is varied or revoked, the prosecutor shall notify the accused",
        conditions=("The section 672.501 order is varied or revoked under this procedure.",),
        definitions=(PROSECUTOR, ACCUSED),
    ),
]

GOLDEN = {
    "CC-672.501-1": "duty",
    "CC-672.501-2": "duty",
    "CC-672.501-3": "power",
    "CC-672.501-10-a": "prohibition",
    "CC-672.5011-1": "duty",
    "CC-672.5011-3": "duty",
    "CC-672.5011-6": "prohibition",
}
COMBINATIONS = (
    ("CC-672.501-4", "672.501(1)", "exception"),
    ("CC-672.501-4", "672.501(2)", "exception"),
    ("CC-672.501-4", "672.501(3)", "exception"),
    ("CC-672.501-10", "672.501(10)(a)", "exception"),
    ("CC-672.501-10", "672.501(10)(b)", "exception"),
    ("CC-672.501-10", "672.501(10)(c)", "exception"),
    ("CC-672.501-12", "672.501(1)", "forGreaterCertainty"),
    ("CC-672.501-12", "672.501(2)", "forGreaterCertainty"),
    ("CC-672.501-12", "672.501(3)", "forGreaterCertainty"),
    ("CC-672.5011-1", "duty to vary or revoke the order without holding a hearing", "exception"),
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
        if section.get(START_DATE) != VERSION_START[label]:
            raise ValueError(f"Unexpected in-force start for Body section {label}")
    if any(section.findtext("Label") in SCOPE for section in root.findall(".//Schedule[@id='NifProvs']//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
        for subsection in section.findall("Subsection"):
            start = MATERIAL_VERSION_START if label == "672.501" and subsection.findtext("Label") == "(2)" else VERSION_START[label]
            if subsection.get(START_DATE) != start:
                raise ValueError(f"Unexpected version date for {label}{subsection.findtext('Label')} in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete publication-orders scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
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
        if set(item["defLinks"]) - external:
            raise ValueError(f"Unresolved definition link for {item['id']}")


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code ss. 672.501 and 672.5011. Claim #1425, statement hash stmt-1ef89170.",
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
        f"def definitionIds : List String := [{names}]",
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
        "theorem separate_notice_requirements :",
        "  rule_CC_672_501_5_b.kind = .duty ∧",
        "  rule_CC_672_5011_5.kind = .exemption ∧",
        "  rule_CC_672_5011_7.kind = .duty := by decide",
        "",
        f"end CaLaw.Rules.{MODULE}",
        "",
    ])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    check()
    render()
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [edge for item in DATA for edge in item["overrides"]]
    kinds = dict(sorted(Counter(item["kind"] for item in DATA).items()))
    print(f"C-46 {BLOCK}: {len(DATA)} rules {kinds}; {len(edges)} edges with "
          f"{sum(edge['targetEncoded'] for edge in edges)} internal; "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combination theorems, {len(GOLDEN) + 1} Lean golden checks")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
