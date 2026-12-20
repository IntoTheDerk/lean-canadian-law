#!/usr/bin/env python3
"""Check and render C-46 ss. 672.851 and 672.852 for claim #1421."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-stays"
MODULE = "CcMentalDisorderStays"
SCOPE = ("672.851", "672.852")
VERSION_START = "2005-06-30"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
ACCUSED = PART + "ACCUSED"
ASSESSMENT = PART + "ASSESSMENT"
COURT = PART + "COURT"
DISPOSITION = PART + "DISPOSITION"
PARTY = PART + "PARTY"
BOARD = PART + "REVIEW-BOARD"
APPEAL = "CC-2-COURT-OF-APPEAL"
PROSECUTOR = "CC-2-PROSECUTOR"
UNFIT = "CC-2-UNFIT-TO-STAND-TRIAL"
INFO = "CC-672.51-1"
TRIAL_COURT = "the court with jurisdiction over the charged offence"
APPEAL_COURT = "the Court of Appeal"
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix(PART).replace("-", "_")
        for term in (ACCUSED, ASSESSMENT, COURT, DISPOSITION, PARTY, BOARD)
    },
    "cc-appeals-supreme-court": {
        term: "CcAppealsSupremeCourt.rule_" + term.replace("-", "_")
        for term in (APPEAL, PROSECUTOR, UNFIT)
    },
    "cc-mental-disorder-hearing-records": {INFO: "CcMentalDisorderHearingRecords.rule_CC_672_51_1"},
}
PROVIDERS = ("CcMentalDisorderDefinitions", "CcAppealsSupremeCourt", "CcMentalDisorderHearingRecords")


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
        "672.851(1)", "power", "the Review Board",
        "The Review Board may, on its own motion, recommend a stay inquiry to the court with "
        "jurisdiction over the offence charged against the accused found unfit to stand trial. "
        "It must have held a hearing for that accused under section 672.81 or 672.82 and consider "
        "that the accused remains unfit, is unlikely ever to become fit, and poses no significant "
        "threat to public safety. Its opinion is based on any relevant information, including "
        "disposition information within subsection 672.51(1) and an assessment report from an "
        "assessment ordered under paragraph 672.121(a).",
        "The Review Board may, of its own motion, make a recommendation",
        conditions=("The accused has been found unfit to stand trial.",
                    "The Review Board has held a hearing under section 672.81 or 672.82 in respect of the accused.",
                    "On the basis of any relevant information, in the Board's opinion the accused remains "
                    "unfit, is not likely ever to become fit, and poses no significant threat to public safety."),
        definitions=(BOARD, COURT, ACCUSED, UNFIT, INFO, ASSESSMENT),
    ),
    rule(
        "672.851(2)", "duty", "the Review Board",
        "If it recommends that the court hold an inquiry, the Review Board must notify the accused, "
        "the prosecutor and any other party it considers to have a substantial interest in protecting "
        "the interests of the accused. The French describes that party as having an intérêt réel in "
        "protecting the accused's interests. Reserve disputed party eligibility that turns on the distinction.",
        "the Review Board shall provide notice to the accused, the prosecutor and any party",
        conditions=("The Review Board recommends that the court hold an inquiry under subsection (1).",),
        definitions=(BOARD, COURT, ACCUSED, PROSECUTOR, PARTY),
    ),
    rule(
        "672.851(3)", "power", TRIAL_COURT,
        "As soon as practicable after receiving the Review Board recommendation under subsection (1), "
        "the court may hold an inquiry to determine whether to order a stay.",
        "As soon as practicable after receiving the recommendation referred to in subsection (1)",
        conditions=("The court receives the recommendation under subsection (1).",),
        definitions=(COURT, BOARD),
    ),
    rule(
        "672.851(4)", "power", "the court",
        "On its own motion, the court may hold an inquiry to determine whether to order a stay if it "
        "considers, based on relevant information, that the accused remains unfit, is unlikely ever "
        "to become fit, and poses no significant threat to public safety.",
        "A court may, of its own motion, conduct an inquiry",
        conditions=("On the basis of relevant information, the court considers that the accused remains "
                    "unfit, is not likely ever to become fit, and poses no significant threat to public safety.",),
        definitions=(COURT, ACCUSED, UNFIT),
    ),
    rule(
        "672.851(5)", "duty", "the court",
        "The court must order an assessment of the accused when it holds an inquiry under subsection (3) or (4).",
        "If the court holds an inquiry under subsection (3) or (4), it shall order an assessment of the accused",
        conditions=("The court holds an inquiry under subsection (3) or (4).",),
        definitions=(COURT, ASSESSMENT, ACCUSED),
    ),
    rule(
        "672.851(6)", "applicationGate", "the Act",
        "Section 672.51 applies to a court inquiry under section 672.851, whether the inquiry follows "
        "a Review Board recommendation or proceeds on the court's own motion.",
        "Section 672.51 applies to an inquiry of the court under this section",
        conditions=("The court holds an inquiry under section 672.851.",),
        overrides=(edge("exception", "672.51", "applies to an inquiry of the court under this section",
                        "Extends the entire disposition-information section to either inquiry route."),),
        definitions=(COURT,),
    ),
    rule(
        "672.851(7)", "power", "the court",
        "On completing the inquiry, the court may order a stay if it is satisfied of all three "
        "requirements. On clear information it must be satisfied the accused remains unfit and is "
        "not likely ever to become fit. It must also be satisfied the accused poses no significant "
        "threat to public safety and that a stay serves the proper administration of justice. "
        "The French uses renseignements concluants for the information about unfitness. "
        "Reserve cases that turn on the precise difference between those expressions.",
        "The court may, on completion of an inquiry under this section, order a stay of proceedings",
        conditions=("The court completes an inquiry under this section.",
                    "On the basis of clear information, the court is satisfied the accused remains "
                    "unfit and is unlikely ever to become fit.",
                    "The court is satisfied the accused poses no significant threat to public safety.",
                    "The court is satisfied a stay serves the proper administration of justice."),
        definitions=(COURT, ACCUSED, UNFIT),
    ),
    rule(
        "672.851(8)", "duty", "the court",
        "To decide whether a stay serves the proper administration of justice, the court must consider "
        "any submissions of the prosecutor, the accused and all other parties. It must also consider "
        "the nature and seriousness of the alleged offence, both beneficial and adverse effects of "
        "a stay including effects on public confidence in justice, elapsed time since the alleged "
        "offence and whether a section 672.33 evidence-sufficiency inquiry has taken place, and any "
        "other factor it considers relevant.",
        "the court shall consider any submissions of the prosecutor, the accused and all other parties",
        conditions=("The court is deciding whether a stay serves the proper administration of justice.",),
        definitions=(COURT, PROSECUTOR, ACCUSED, PARTY),
    ),
    rule(
        "672.851(9)", "applicationGate", "the Act",
        "If the court orders a stay, any disposition made in respect of the accused ceases to have effect.",
        "If a stay of proceedings is ordered by the court, any disposition made in respect of the accused ceases to have effect",
        limb="GRANTED",
        conditions=("The court orders a stay under this section.",),
        overrides=(edge("exception", "any disposition made in respect of the accused", "ceases to have effect",
                        "A court-ordered stay ends the effect of any prior disposition respecting that accused."),),
        definitions=(COURT, DISPOSITION, ACCUSED),
    ),
    rule(
        "672.851(9)", "saving", "the Act",
        "If the court does not order a stay, the unfitness finding and any disposition respecting "
        "the accused remain in force until the Review Board holds a disposition hearing and makes "
        "a disposition respecting the accused under section 672.83.",
        "the finding of unfit to stand trial and any disposition made in respect of the accused remain in force",
        limb="REFUSED",
        conditions=("The court determines the inquiry without ordering a stay.",),
        overrides=(edge("exception", "the finding of unfit to stand trial and any disposition made in respect of the accused",
                        "remain in force, until",
                        "Saves the finding and any disposition until the Board holds the hearing and "
                        "makes its disposition under section 672.83."),),
        definitions=(COURT, ACCUSED, UNFIT, DISPOSITION, BOARD),
    ),
    rule(
        "672.852(1)", "power", APPEAL_COURT,
        "The Court of Appeal may allow an appeal against an order granting a stay under subsection "
        "672.851(7) if it considers the order unreasonable or unsupported by the evidence.",
        "if the Court of Appeal is of the opinion that the order is unreasonable or cannot be supported by the evidence",
        conditions=("The appeal is against a stay granted under subsection 672.851(7).",
                    "In the Court of Appeal's opinion the order is unreasonable or cannot be supported by the evidence."),
        definitions=(APPEAL,),
    ),
    rule(
        "672.852(2)", "power", APPEAL_COURT,
        "After allowing the appeal, the Court of Appeal may set aside the stay order and restore the "
        "unfitness finding and the disposition made respecting the accused in the English text. The "
        "French joins those two restored items with ou. Reserve a remedy that restores just one item "
        "or otherwise turns on that difference.",
        "it may set aside the order for a stay of proceedings and restore the finding",
        conditions=("The Court of Appeal allows the appeal against the stay under subsection (1).",),
        definitions=(APPEAL, UNFIT, ACCUSED, DISPOSITION),
    ),
]

GOLDEN = {
    "CC-672.851-1": "power",
    "CC-672.851-2": "duty",
    "CC-672.851-3": "power",
    "CC-672.851-4": "power",
    "CC-672.851-5": "duty",
    "CC-672.851-6": "applicationGate",
    "CC-672.851-7": "power",
    "CC-672.851-8": "duty",
    "CC-672.851-9-REFUSED": "saving",
    "CC-672.852-1": "power",
    "CC-672.852-2": "power",
}
COMBINATIONS = (
    ("CC-672.851-6", "672.51", "exception"),
    ("CC-672.851-9-GRANTED", "any disposition made in respect of the accused", "exception"),
    ("CC-672.851-9-REFUSED", "the finding of unfit to stand trial and any disposition made in respect of the accused", "exception"),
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
        if section.get("{http://justice.gc.ca/lims}inforce-start-date") != VERSION_START:
            raise ValueError(f"Unexpected in-force start for Body section {label}")
    if any(section.findtext("Label") in SCOPE for section in root.findall(".//Schedule[@id='NifProvs']//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete stay scope")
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
        "-- Criminal Code ss. 672.851 and 672.852. Claim #1421, statement hash stmt-1ef89170.",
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
        "theorem imported_disposition_information :",
        "  rule_CC_672_851_1.defLinks.contains CcMentalDisorderHearingRecords.rule_CC_672_51_1.id = true := by decide",
        "",
        "theorem distinct_stay_outcomes :",
        "  rule_CC_672_851_9_GRANTED.id ≠ rule_CC_672_851_9_REFUSED.id ∧",
        "  rule_CC_672_851_9_GRANTED.provision = rule_CC_672_851_9_REFUSED.provision := by decide",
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
          f"{len(COMBINATIONS) + 1} combination theorems, {len(GOLDEN) + 1} Lean golden checks")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
