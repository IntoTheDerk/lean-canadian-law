#!/usr/bin/env python3
"""Check and render Part XX.1's interpretation section for split claim #1404."""

import json
import re
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-definitions"
MODULE = "CcMentalDisorderDefinitions"
SCOPE = ("672.1",)
SECTION = SCOPE[0]
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
EXTERNAL = {
    "cc-foundations-general": {
        "CC-2-AG": "FoundationsGeneral.rule_CC_2_AG",
    },
    "cc-appeals-supreme-court": {
        "CC-2-MENTAL-DISORDER": "CcAppealsSupremeCourt.rule_CC_2_MENTAL_DISORDER",
        "CC-2-PERSON": "CcAppealsSupremeCourt.rule_CC_2_PERSON",
        "CC-2-PROSECUTOR": "CcAppealsSupremeCourt.rule_CC_2_PROSECUTOR",
        "CC-673-1-A": "CcAppealsSupremeCourt.rule_CC_673_1_A",
    },
}
PROVIDERS = ("FoundationsGeneral", "CcAppealsSupremeCourt")
PREFIX = f"CC-{SECTION}-"
COMMON_AG = "The reference appears in subsection 672.5(3) or (5), 672.86(2) or (2.1), 672.88(2) or 672.89(2)."
AG_TERRITORY = "The provision is applied in respect of a territory, or the proceedings are commenced at the instance of the Government of Canada and conducted by it or on its behalf."
AG_REFERENCE = "a reference to the Attorney General of a province shall be read as a reference to the Attorney General of Canada"
AG_NOTE = (
    "The French text expressly includes a lawful deputy and refers to subsection 672.86(1) in full. "
    "The English text identifies paragraph 672.86(1)(b), whose consent reference is expressed without "
    "lettered paragraphs in French. Apply the separate context limits of the Code's section 2 Attorney "
    "General definition. The encoding reserves any issue dependent only on the difference in reference or deputy wording."
)
AG_TARGET = "references to the Attorney General of a province in the listed provisions"


def definition(term, suffix, statement, quote, *, conditions=(), links=(), paired=True):
    return {
        "term": term,
        "paired": paired,
        "rule": {
            "id": PREFIX + suffix,
            "provision": SECTION + "(1)",
            "section": SECTION,
            "kind": "definition",
            "actor": "the Act",
            "statement": statement,
            "conditions": list(conditions),
            "overrides": [],
            "quote": quote,
            "defLinks": list(links),
            "amounts": [],
            "formula": None,
        },
    }


DEFINITIONS = [
    definition(
        "accused", "ACCUSED",
        "In Part XX.1, accused includes a defendant in summary conviction proceedings and an accused "
        "in respect of whom a verdict of not criminally responsible on account of mental disorder has been rendered.",
        "accused includes a defendant in summary conviction proceedings",
        links=(PREFIX + "NCR-VERDICT",),
    ),
    definition(
        "assessment", "ASSESSMENT",
        "In Part XX.1, assessment is an assessment of the accused's mental condition under an assessment "
        "order made under section 672.11 or 672.121, by a medical practitioner or another person the "
        "Attorney General has designated as qualified to do it. Incidental observation and examination "
        "of the accused are included.",
        "under an assessment order made under section 672.11 or 672.121",
        conditions=("The underlying mental-condition assessment is pursuant to an order under section 672.11 or 672.121 "
                    "and is conducted by a medical practitioner or a person designated by the Attorney General as qualified.",
                    "For an incidental observation or examination of the accused, it relates to that underlying assessment."),
        links=(PREFIX + "ACCUSED", PREFIX + "MEDICAL-PRACTITIONER", "CC-2-AG", "CC-2-PERSON"),
    ),
    definition(
        "chairperson", "CHAIRPERSON",
        "In Part XX.1, chairperson includes an alternate designated by the Review Board's chairperson "
        "to act on their behalf.",
        "chairperson includes any alternate that the chairperson of a Review Board may designate",
        links=(PREFIX + "REVIEW-BOARD",),
    ),
    definition(
        "court", "COURT",
        "In Part XX.1, court includes a summary conviction court as defined in section 785, a judge, "
        "a justice, and a judge of the court of appeal as defined in section 673.",
        "court includes a summary conviction court as defined in section 785",
        links=("CC-673-1-A",),
    ),
    definition(
        "disposition", "DISPOSITION",
        "In Part XX.1, disposition is a court or Review Board order under section 672.54, a court "
        "order under section 672.58, or a court finding under subsection 672.64(1).",
        "disposition means an order made by a court or Review Board under section 672.54",
        links=(PREFIX + "COURT", PREFIX + "REVIEW-BOARD"),
    ),
    definition(
        "dual status offender", "DUAL-STATUS",
        "In Part XX.1, a dual status offender is an offender subject to a sentence of imprisonment "
        "for one offence and a custodial disposition under paragraph 672.54(c) for another offence. "
        "The general section 2 offender definition is an external dependency without a reusable link in this slice.",
        "dual status offender means an offender who is subject to a sentence of imprisonment in respect of one offence",
        conditions=("The offender has a sentence of imprisonment for one offence.",
                    "A custodial disposition under paragraph 672.54(c) relates to a different offence."),
        links=(PREFIX + "DISPOSITION",),
    ),
    definition(
        "high-risk accused", "HIGH-RISK",
        "In Part XX.1, a high-risk accused is an accused that a court has found to be a high-risk accused under subsection 672.64(1).",
        "high-risk accused means an accused who is found to be a high-risk accused by a court",
        conditions=("A court has made the finding under subsection 672.64(1).",),
        links=(PREFIX + "ACCUSED", PREFIX + "COURT"),
    ),
    definition(
        "hospital", "HOSPITAL",
        "In Part XX.1, hospital is a place in a province designated by that province's Minister of Health "
        "for custody, treatment or assessment of an accused in respect of whom an assessment order, "
        "disposition or placement decision is made.",
        "hospital means a place in a province that is designated by the Minister of Health for the province",
        conditions=("The province's Minister of Health designates the place for the stated purposes.",
                    "The accused is subject to an assessment order, a disposition or a placement decision."),
        links=(PREFIX + "ASSESSMENT", PREFIX + "ACCUSED", PREFIX + "DISPOSITION", PREFIX + "PLACEMENT"),
    ),
    definition(
        "medical practitioner", "MEDICAL-PRACTITIONER",
        "In Part XX.1, a medical practitioner is a person whom the laws of a province entitle to practise medicine.",
        "medical practitioner means a person who is entitled to practise medicine by the laws of a province",
        links=("CC-2-PERSON",),
    ),
    definition(
        "party", "PARTY",
        "For a court or Review Board proceeding to make or review a disposition, party means the "
        "accused, the person in charge of the hospital where the accused is detained or must attend "
        "pursuant to an assessment order or a disposition, an Attorney General designated under "
        "subsection 672.5(3), an interested person designated under subsection 672.5(4), or, "
        "when the court will make the disposition, the prosecutor of the charge against the accused.",
        "in relation to proceedings of a court or Review Board to make or review a disposition",
        conditions=("The proceeding is before a court or Review Board to make or review a disposition.",
                    "Alternative (a): the person is the accused.",
                    "Alternative (b): the person is in charge of the hospital where the accused is detained or "
                    "is to attend under an assessment order or disposition.",
                    "Alternative (c): the person is an Attorney General designated by the court or Review Board "
                    "under subsection 672.5(3).",
                    "Alternative (d): the person is an interested person designated by the court or Review Board "
                    "under subsection 672.5(4).",
                    "Alternative (e): the court is to make the disposition and the person is the prosecutor "
                    "of the charge against the accused."),
        links=(PREFIX + "COURT", PREFIX + "REVIEW-BOARD", PREFIX + "DISPOSITION", PREFIX + "ACCUSED",
               PREFIX + "HOSPITAL", "CC-2-AG", "CC-2-PERSON", "CC-2-PROSECUTOR"),
    ),
    definition(
        "placement decision", "PLACEMENT",
        "In Part XX.1, a placement decision is the Review Board's subsection 672.68(2) decision "
        "on the place of custody of a dual status offender.",
        "placement decision means a decision by a Review Board under subsection 672.68(2)",
        links=(PREFIX + "REVIEW-BOARD", PREFIX + "DUAL-STATUS"),
    ),
    definition(
        "prescribed", "PRESCRIBED",
        "In the English text of Part XX.1, prescribed means prescribed by regulations made by the "
        "Governor in Council under section 672.95. The official XML identifies this definition as English-only.",
        "prescribed means prescribed by regulations made by the Governor in Council under section 672.95",
        paired=False,
    ),
    definition(
        "Review Board", "REVIEW-BOARD",
        "In Part XX.1, a Review Board is the Review Board established or designated for a province "
        "under subsection 672.38(1).",
        "Review Board means the Review Board established or designated for a province",
    ),
    definition(
        "verdict of not criminally responsible on account of mental disorder", "NCR-VERDICT",
        "In Part XX.1, this verdict finds that the accused committed the act or made the omission "
        "forming the basis of the charged offence and is not criminally responsible on account of mental disorder.",
        "verdict of not criminally responsible on account of mental disorder means a verdict",
        conditions=("The accused committed the act or made the omission forming the basis of the charged offence.",
                    "The accused is not criminally responsible on account of mental disorder."),
        links=("CC-2-MENTAL-DISORDER",),
    ),
]
REFERENCE = {
    "id": PREFIX + "AG-REFERENCE",
    "provision": SECTION + "(2)",
    "section": SECTION,
    "kind": "definition",
    "actor": "the Act",
    "statement": (
        "In respect of a territory, or proceedings commenced at the instance of the Government of Canada and conducted by it or on "
        "its behalf, the listed references to a provincial Attorney General are read as references to the Attorney "
        "General of Canada. The common citations are subsections 672.5(3) and (5), 672.86(2) and (2.1), "
        "672.88(2) and 672.89(2). For the remaining consent reference, English names paragraph 672.86(1)(b) "
        "and French names subsection 672.86(1) and expressly includes the lawful deputy. The Code's section 2 "
        "Attorney General definition remains relevant with its own conditions. Cases turning solely on the "
        "difference in wider French designation or deputy wording remain outside this encoding."
    ),
    "conditions": [
        AG_TERRITORY,
        COMMON_AG + " The additional reference is paragraph 672.86(1)(b) in English and subsection 672.86(1) in French.",
    ],
    "overrides": [{
        "kind": "deeming", "target": AG_TARGET, "targetEncoded": False, "words": AG_REFERENCE,
        "note": AG_NOTE,
    }],
    "quote": AG_REFERENCE,
    "defLinks": ["CC-2-AG"],
    "amounts": [],
    "formula": None,
}
DATA = [item["rule"] for item in DEFINITIONS] + [REFERENCE]
GOLDEN_IDS = ("ACCUSED", "ASSESSMENT", "DUAL-STATUS", "PARTY", "PRESCRIBED", "NCR-VERDICT")


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)


def lean_strings(values):
    return "[" + ", ".join(map(lean_str, values)) + "]"


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def load_section(path):
    root = ElementTree.parse(path).getroot()
    matches = [s for s in root.findall("Body/Section") if s.findtext("Label") == SECTION]
    if len(matches) != 1:
        raise ValueError(f"Expected one operative section {SECTION} in {path}")
    section = matches[0]
    if section.get("{http://justice.gc.ca/lims}inforce-start-date") != "2014-07-11":
        raise ValueError(f"Unexpected operative version of {SECTION} in {path}")
    return section


def definition_terms(subsection):
    return {
        term.text: node
        for node in subsection.findall("Definition")
        for term in node.iter("DefinedTermEn")
    }


def check():
    english = load_section(SOURCE / "eng/acts/C-46.xml")
    french = load_section(SOURCE / "fra/lois/C-46.xml")
    en_terms = definition_terms(find_labelled(english, "1"))
    fr_terms = definition_terms(find_labelled(french, "1"))
    if {item["term"] for item in DEFINITIONS} != en_terms.keys():
        raise ValueError("Draft does not cover the complete English lexical scope")
    if {item["term"] for item in DEFINITIONS if item["paired"]} != fr_terms.keys():
        raise ValueError("Draft does not reflect the source's exact bilingual pairing")
    for item in DEFINITIONS:
        quote = item["rule"]["quote"]
        if quote not in text_of(en_terms[item["term"]]):
            raise ValueError(f"Quote missing from definition {item['term']}")
    en_ref = text_of(find_labelled(english, "2"))
    fr_ref = text_of(find_labelled(french, "2"))
    if AG_REFERENCE not in en_ref or "paragraphe 672.86(1)(b)" in fr_ref:
        raise ValueError("Unexpected Attorney General substitution anchor")
    if "paragraph 672.86(1)(b)" not in en_ref or "672.86(1), (2) et (2.1)" not in fr_ref:
        raise ValueError("Unexpected scope of the bilingual transfer citation")
    if "du Canada ou de son substitut légitime" not in fr_ref:
        raise ValueError("Missing expected French deputy wording")
    if len({lean_id(r["id"]) for r in DATA}) != len(DATA):
        raise ValueError("Duplicate rule or Lean identifier")
    local_ids = {item["rule"]["id"] for item in DEFINITIONS}
    external_ids = set()
    for block, links in EXTERNAL.items():
        output = ROOT / "results" / f"{block}-rules.json"
        records = json.loads(output.read_text(encoding="utf-8"))
        available = {r["id"] for r in records if r["kind"] == "definition"}
        if not links.keys() <= available:
            raise ValueError(f"Missing external definitions in {block}")
        external_ids.update(links)
    for item in DATA:
        if set(item["defLinks"]) - (local_ids | external_ids):
            raise ValueError(f"Unresolved definition link in {item['id']}")
    return local_ids


def render(local_ids):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code s. 672.1. Retained split claim #1404, stmt-1ef89170.",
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
    external = ", ".join(f"{name}.id" for provider in EXTERNAL.values() for name in provider.values())
    lines.extend([
        f"def sectionLabels : List String := {lean_strings(SCOPE)}",
        f"def definitionIds : List String := {lean_strings(sorted(local_ids))} ++ [{external}]",
        f"def rules : List Rule := [{', '.join(lean_id(item['id']) for item in DATA)}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
        f"theorem combo_1 : edgeExists rules {lean_str(REFERENCE['id'])} {lean_str(AG_TARGET)} .deeming = true := by decide",
    ])
    for suffix in GOLDEN_IDS:
        name = lean_id(PREFIX + suffix)
        lines.append(f"theorem golden_{name} : {name}.kind = .definition := by decide")
    lines.extend([
        "",
        "theorem golden_attorney_general_scope :",
        f"  List.contains {lean_id(REFERENCE['id'])}.conditions {lean_str(AG_TERRITORY)} = true := by decide",
        "",
        f"end CaLaw.Rules.{MODULE}",
        "",
    ])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    render(check())
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"C-46 {BLOCK}: {len(DATA)} rules; {len(DEFINITIONS)} statutory terms; "
          "1 external deeming edge; "
          f"{sum(len(r['defLinks']) for r in DATA)} definition links; "
          f"{sum(len(r['conditions']) for r in DATA)} prose conditions; "
          f"1 combination theorem; {len(GOLDEN_IDS) + 1} Lean golden checks")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
