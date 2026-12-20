#!/usr/bin/env python3
"""Check and render Criminal Code ss. 742–742.2 for claim #1451."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-conditional-sentence-eligibility"
MODULE = "CcConditionalSentenceEligibility"
SCOPE = ("742", "742.1", "742.2")
LIMS = "{http://justice.gc.ca/lims}"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
COURT = "CC-716-COURT"
PERSON = "CC-2-PERSON"
AG = "CC-2-AG"
VICTIM = "CC-2-VICTIM"
INDICTMENT = "CC-2-IND"
MINIMUM = "CC-718.4-5"
OPTIONAL = "CC-742-OPTIONAL-CONDITIONS"
FORUM = "the sentencing court"
C14_START = "2026-07-15"
AFTER_C14 = "The offence was committed on or after July 15, 2026."
C14_GATE = (
    "The Bail and Sentencing Reform Act, S.C. 2026, c. 11, sections 43, 58(1) and 84(1), "
    "applies this amendment only to offences committed on or after July 15, 2026."
)
EXTERNAL = {
    "cc-appeals-supreme-court-rules.json": {
        PERSON: "CcAppealsSupremeCourt.rule_CC_2_PERSON.id",
    },
    "cc-foundations-general-rules.json": {
        AG: "FoundationsGeneral.rule_CC_2_AG.id",
        VICTIM: "FoundationsGeneral.rule_CC_2_VICTIM.id",
    },
    "cc-sentencing-procedure-commencement-rules.json": {
        COURT: "SentencingProcedureCommencement.rule_CC_716_COURT.id",
        MINIMUM: "SentencingProcedureCommencement.rule_CC_718_4_5.id",
    },
    "f6-rules.json": {INDICTMENT: '"CC-2-IND"'},
}
PROVIDERS = ("CcAppealsSupremeCourt", "FoundationsGeneral", "SentencingProcedureCommencement")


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


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


DATA = [
    rule(
        "742", "definition", "the Act",
        "For sections 742.1 to 742.7, change in relation to optional conditions includes deleting "
        "and adding conditions.",
        "in relation to optional conditions, includes deletions and additions",
        limb="CHANGE", conditions=("The change is in relation to optional conditions.",),
        definitions=(OPTIONAL,),
    ),
    rule(
        "742", "definition", "the Act",
        "For sections 742.1 to 742.7, optional conditions are the conditions referred to in subsection 742.3(2).",
        "the conditions referred to in subsection 742.3(2)",
        limb="OPTIONAL-CONDITIONS",
    ),
    rule(
        "742", "definition", "the Act",
        "For sections 742.1 to 742.7, a supervisor is a person the Attorney General designates by name "
        "or by title of office as a supervisor for those sections.",
        "a person designated by the Attorney General, either by name or by title of office",
        limb="SUPERVISOR", definitions=(AG, PERSON),
    ),
    rule(
        "742.1", "power", FORUM,
        "When a person has been convicted of an offence and the court sentences them to imprisonment for "
        "less than two years, the court may order the offender to serve that sentence in the community "
        "to supervise their behaviour there, subject to the conditions imposed under section 742.3 and "
        "the cumulative prerequisites in paragraphs (a) to (d) as applicable to the offence. Meeting "
        "the prerequisites leaves the court discretion. The new exclusions enacted by the Bail and "
        "Sentencing Reform Act, S.C. 2026, c. 11, section 43, apply only to offences committed on or after "
        "July 15, 2026 under sections 58(1) and 84(1). For earlier offences, the paired statutory "
        "comparison verifies the November 17, 2022 to July 14, 2026 version even if sentencing is later. "
        "An earlier, unknown or interval-spanning commission date needs separate applicability evidence. "
        "The Criminal Code section 2 "
        "definition of offender is an external closure gap.",
        "order that the offender serve the sentence in the community",
        conditions=("The person was convicted of an offence.",
                    "The court imposes a term of imprisonment of less than two years.",
                    "All statutory prerequisites in paragraphs (a) to (d) applicable to the offence are met."),
        overrides=(edge("subjectTo", "742.3", "subject to the conditions imposed under section 742.3",
                        "The outside provision governs conditions on the conditional sentence."),),
        definitions=(COURT, PERSON),
    ),
    rule(
        "742.1(a)", "applicationGate", FORUM,
        "The court's power under section 742.1 requires it to be satisfied both that serving the "
        "sentence in the community would not endanger community safety and that this service would "
        "be consistent with the fundamental purpose and principles of sentencing in sections 718 to 718.2.",
        "would not endanger the safety of the community and would be consistent with the fundamental purpose and principles of sentencing",
        conditions=("The court is satisfied that serving the sentence in the community would not endanger community safety.",
                    "The court is satisfied that serving the sentence in the community would be consistent with "
                    "the fundamental purpose and principles of sentencing in sections 718 to 718.2."),
        definitions=(COURT,),
    ),
    rule(
        "742.1(b)", "applicationGate", FORUM,
        "The offence must be one that is not punishable by a minimum term of imprisonment for the power "
        "under section 742.1 to be available. The statutory minimum is a question distinct from the "
        "actual duration of the sentence. Where subsection 718.4(1) applies and the court imposes a shorter "
        "term under it, subsection 718.4(5) treats that term as a minimum term of imprisonment for Part XXIII.",
        "the offence is not an offence punishable by a minimum term of imprisonment",
        conditions=("The offence is not punishable by a minimum term of imprisonment.",),
        definitions=(MINIMUM,),
    ),
    rule(
        "742.1(c)", "applicationGate", FORUM,
        "The court's power under section 742.1 requires that the offence fall outside each applicable "
        "branch in paragraph (c). Sections 269.1 and 318 and the specified paragraph 239(1)(b) sentencing "
        "branch are present in both compared versions. The July 2026 amendments add subparagraphs (ii.1) "
        "and (ii.2) only for the applicable offence dates.",
        "the offence is not an offence under any of the following provisions",
        conditions=("None of the subparagraphs of paragraph (c) applicable to the offence excludes it.",),
    ),
    rule(
        "742.1(c)(i)", "applicationGate", FORUM,
        "Subparagraph 742.1(c)(i) excludes a section 239 offence for which the sentence is imposed "
        "under paragraph 239(1)(b).",
        "section 239, for which a sentence is imposed under paragraph 239(1)(b)",
        conditions=("The offence is under section 239 and the sentence is imposed under paragraph 239(1)(b).",),
    ),
    rule(
        "742.1(c)(ii)", "applicationGate", FORUM,
        "Subparagraph 742.1(c)(ii) excludes an offence under section 269.1.",
        "section 269.1 (torture)",
        conditions=("The offence is under section 269.1.",),
    ),
    rule(
        "742.1(c)(ii.1)", "applicationGate", FORUM,
        "Subparagraph 742.1(c)(ii.1) excludes an offence under section 272. " + C14_GATE,
        "section 272 (sexual assault",
        conditions=(AFTER_C14, "The offence is under section 272."),
    ),
    rule(
        "742.1(c)(ii.2)", "applicationGate", FORUM,
        "Subparagraph 742.1(c)(ii.2) excludes an offence under section 273. " + C14_GATE,
        "section 273 (aggravated sexual assault)",
        conditions=(AFTER_C14, "The offence is under section 273."),
    ),
    rule(
        "742.1(c)(iii)", "applicationGate", FORUM,
        "Subparagraph 742.1(c)(iii) excludes an offence under section 318.",
        "section 318 (advocating genocide)",
        conditions=("The offence is under section 318.",),
    ),
    rule(
        "742.1(c.1)", "applicationGate", FORUM,
        "Paragraph 742.1(c.1) excludes an offence under section 153.1 or 271 when prosecuted by way "
        "of indictment. " + C14_GATE,
        "the offence is not an offence, prosecuted by way of indictment",
        conditions=(AFTER_C14, "The offence is prosecuted by way of indictment.",
                    "The offence is under section 153.1 or section 271."),
        definitions=(INDICTMENT,),
    ),
    rule(
        "742.1(c.2)", "applicationGate", FORUM,
        "Paragraph 742.1(c.2) excludes an offence prosecuted by way of indictment if it involves a victim "
        "younger than 18 and is either of a sexual nature or committed for a sexual purpose. " + C14_GATE,
        "that involves a victim under 18 years of age",
        conditions=(AFTER_C14, "The offence is prosecuted by way of indictment.",
                    "The offence is of a sexual nature or was committed for a sexual purpose.",
                    "The offence involves a victim younger than 18."),
        definitions=(INDICTMENT, VICTIM),
    ),
    rule(
        "742.1(d)", "applicationGate", FORUM,
        "Paragraph 742.1(d) excludes an offence that is a terrorism offence or a criminal organization "
        "offence, is prosecuted by way of indictment, and carries a maximum term of imprisonment of at "
        "least ten years. Both qualifications apply to either offence category, as the French wording "
        "makes explicit. The section 2 definitions of those two offence categories are external closure gaps.",
        "for which the maximum term of imprisonment is 10 years or more",
        conditions=("The offence is a terrorism offence or a criminal organization offence.",
                    "The offence is prosecuted by way of indictment.",
                    "The offence carries a maximum term of imprisonment of 10 years or more."),
        definitions=(INDICTMENT,),
    ),
    rule(
        "742.2(1)", "duty", FORUM,
        "Before imposing a conditional sentence under section 742.1, the court must consider whether "
        "section 109 or 110 is applicable. The French describes verifying applicability before granting "
        "the conditional sentence. An outcome turning on a difference in the degree of verification is reserved.",
        "the court shall consider whether section 109 or 110 is applicable",
        conditions=("The court is about to impose a conditional sentence under section 742.1.",),
        definitions=(COURT,),
    ),
    rule(
        "742.2(2)", "saving", FORUM,
        "Adding a condition referred to in paragraph 742.3(2)(b) to a conditional sentence order leaves "
        "the operation of sections 109 and 110 intact.",
        "does not affect the operation of section 109 or 110",
        conditions=("A paragraph 742.3(2)(b) condition is included in the conditional sentence order.",),
        overrides=(
            edge("exception", "109", "does not affect the operation of section 109 or 110",
                 "Express greater-certainty saving preserves both external prohibition-order provisions when the "
                 "named optional condition is included in the conditional sentence order."),
            edge("exception", "110", "does not affect the operation of section 109 or 110"),
        ),
    ),
]


AMENDED_RULES = ("CC-742.1-c-ii.1", "CC-742.1-c-ii.2", "CC-742.1-c.1", "CC-742.1-c.2")


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)


def lean_strings(values):
    return "[" + ", ".join(map(lean_str, values)) + "]"


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def provision_node(source, provision):
    section = provision.partition("(")[0]
    node = source[section]
    for subdivision in re.findall(r"\(([a-zA-Z0-9.]+)\)", provision[len(section):]):
        child = find_labelled(node, subdivision)
        if child is None:
            raise ValueError(f"Missing official designation {provision}")
        node = child
    return node


def load_body(path, *, french):
    root = ElementTree.parse(path).getroot()
    rows = {label: [section for section in root.findall("Body/Section") if section.findtext("Label") == label]
            for label in SCOPE}
    if any(len(nodes) != 1 for nodes in rows.values()):
        raise ValueError(f"Expected exactly one Body provision per scoped section in {path}")
    if any(section.findtext("Label") in SCOPE for section in root.findall(".//Schedule[@id='NifProvs']//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
    body = {label: nodes[0] for label, nodes in rows.items()}
    for designation in ("742.1(c)(ii.1)", "742.1(c)(ii.2)", "742.1(c.1)", "742.1(c.2)",
                        "742.1(c.1)(i)", "742.1(c.1)(ii)"):
        if provision_node(body, designation).get(LIMS + "inforce-start-date") != C14_START:
            raise ValueError(f"Unexpected amendment date for {designation} in {path}")
    for designation in ("742.1(e)", "742.1(f)"):
        expected = "[Abrogé" if french else "[Repealed"
        if expected not in text_of(provision_node(body, designation)):
            raise ValueError(f"Unexpected repeal marker for {designation} in {path}")
    return body


def check():
    sources = [load_body(SOURCE / source, french=french)
               for source, french in (("eng/acts/C-46.xml", False), ("fra/lois/C-46.xml", True))]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete conditional-sentence eligibility scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    available = {item["id"] for item in DATA if item["kind"] == "definition"}
    for export, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / export).read_text(encoding="utf-8"))
        if export == "f6-rules.json":
            records = records["C-46"]
        if not links.keys() <= {item["id"] for item in records if item["kind"] == "definition"}:
            raise ValueError(f"Missing linked definition in {export}")
        available.update(links)
    for item in DATA:
        english, french = [provision_node(source, item["provision"]) for source in sources]
        if not text_of(french):
            raise ValueError(f"Missing French text for {item['id']}")
        operative = text_of(english)
        if item["quote"] not in operative:
            raise ValueError(f"Quote missing from its active English provision: {item['id']}")
        for named in item["overrides"]:
            if named["words"] not in operative:
                raise ValueError(f"Override words missing from active English provision: {item['id']}")
            named["targetEncoded"] = named["target"] in provisions
        if set(item["defLinks"]) - available:
            raise ValueError(f"Unresolved definition link for {item['id']}")
        if (AFTER_C14 in item["conditions"]) != (item["id"] in AMENDED_RULES):
            raise ValueError(f"Offence-date gate misplaced on {item['id']}")


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code ss. 742–742.2. Claim #1451, statement hash stmt-eaea42af.",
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
            "    amounts := [],",
            f"    overrides := [{', '.join(edges)}],",
            f"    quote := {lean_str(item['quote'])},",
            f"    defLinks := {lean_strings(item['defLinks'])} }}",
            "",
        ])
    local_names = [lean_id(item["id"]) for item in DATA if item["kind"] == "definition"]
    imported_names = [name for refs in EXTERNAL.values() for name in refs.values()]
    names = ", ".join([*(f"{name}.id" for name in local_names), *imported_names])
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
    lines.extend([
        "theorem conviction_and_sub_two_year_term :",
        '  rule_CC_742_1.conditions.contains "The person was convicted of an offence." = true ∧',
        '  rule_CC_742_1.conditions.contains "The court imposes a term of imprisonment of less than two years." = true := by decide',
        "",
        "theorem four_new_exclusions_track_offence_date :",
        *(f"  {lean_id(rid)}.conditions.contains {lean_str(AFTER_C14)} = true" +
          (" ∧" if i < 3 else " := by decide") for i, rid in enumerate(AMENDED_RULES)),
        "",
        "theorem firearm_prohibitions_unchanged :",
        '  edgeExists rules "CC-742.2-2" "109" .exception = true ∧',
        '  edgeExists rules "CC-742.2-2" "110" .exception = true := by decide',
        "",
        "theorem distinction_between_sentence_and_minimum :",
        "  rule_CC_742_1_b.defLinks.contains SentencingProcedureCommencement.rule_CC_718_4_5.id = true := by decide",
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
          "zero typed formulas; four Lean golden checks")
    print("all bilingual designation, commencement, repeal, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
