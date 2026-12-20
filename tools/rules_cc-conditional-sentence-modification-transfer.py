#!/usr/bin/env python3
"""Check and render C-46 ss. 742.4–742.5 for claim #1455."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-conditional-sentence-modification-transfer"
MODULE = "CcConditionalSentenceModificationTransfer"
SCOPE = ("742.4", "742.5")
START_DATE = "{http://justice.gc.ca/lims}inforce-start-date"
VERSION_START = "2003-01-01"
DAY_WORDS = {7: ("seven days", "sept jours"), 14: ("fourteen days", "quatorze jours"), 30: ("thirty days", "trente jours")}
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
CHANGE = "CC-742-CHANGE"
OPTIONAL = "CC-742-OPTIONAL-CONDITIONS"
SUPERVISOR = "CC-742-SUPERVISOR"
PROSECUTOR = "CC-2-PROSECUTOR"
AG = "CC-2-AG"
SENTENCING_COURT = "CC-716-COURT"
COURT = "the court"
CONDITION_DEFS = (CHANGE, OPTIONAL)
EXTERNAL = {
    "cc-conditional-sentence-eligibility": {
        term: "CcConditionalSentenceEligibility.rule_" + term.replace("-", "_")
        for term in (CHANGE, OPTIONAL, SUPERVISOR)
    },
    "cc-appeals-supreme-court": {PROSECUTOR: "CcAppealsSupremeCourt.rule_CC_2_PROSECUTOR"},
    "cc-foundations-general": {AG: "FoundationsGeneral.rule_CC_2_AG"},
    "cc-sentencing-procedure-commencement": {SENTENCING_COURT: "SentencingProcedureCommencement.rule_CC_716_COURT"},
}
PROVIDERS = ("CcConditionalSentenceEligibility", "CcAppealsSupremeCourt", "FoundationsGeneral",
             "SentencingProcedureCommencement")

# The French counterparts of these English labels are inline clauses.
FRENCH_INLINE = {
    "742.4(2)(a)": "le délinquant ou le poursuivant peuvent demander",
    "742.4(2)(b)": "le tribunal peut d’office ordonner",
    "742.4(3)(a)": "le tribunal rejette ou approuve",
    "742.4(3)(b)": "peut apporter aux conditions facultatives toute autre modification",
}


def rule(provision, kind, actor, statement, quote, *, limb=None, conditions=(), overrides=(), definitions=(), amounts=()):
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
        "amounts": list(amounts),
        "formula": None,
    }


def edge(kind, target, words, note):
    return {"kind": kind, "target": target, "words": words, "note": note}


DATA = [
    rule(
        "742.4(1)", "duty", "the offender's supervisor",
        "Give the offender, prosecutor and court written notice of the proposed change to optional conditions and the reasons for it.",
        "shall give written notification of the proposed change, and the reasons for it",
        conditions=("The supervisor considers that a change in circumstances makes a change to optional conditions desirable. French describes a change that the supervisor considers justified by changed circumstances. "
                    "Reserve cases turning on that wording difference.",),
        definitions=(SENTENCING_COURT, *CONDITION_DEFS, SUPERVISOR, PROSECUTOR),
    ),
    rule(
        "742.4(2)(a)", "permission", "the offender or the prosecutor",
        "Request a court hearing on the proposed change within seven days after receiving the subsection (1) notice.",
        "the offender or the prosecutor may request the court to hold a hearing",
        conditions=("The requesting party receives the subsection 742.4(1) notification.",),
        definitions=(SENTENCING_COURT, *CONDITION_DEFS, PROSECUTOR),
        amounts=(("request after receipt, days", 7, 1),),
    ),
    rule(
        "742.4(2)(b)", "power", COURT,
        "Order a hearing on the proposed change on the court's own initiative within seven days after receiving the subsection (1) notice.",
        "the court may, of its own initiative, order that a hearing be held",
        conditions=("The court receives the subsection 742.4(1) notification.",),
        definitions=(*CONDITION_DEFS, SENTENCING_COURT),
        amounts=(("court order after receipt, days", 7, 1),),
    ),
    rule(
        "742.4(2)", "duty", COURT,
        "Hold a hearing requested or ordered under subsection (2) within 30 days after the court receives the subsection (1) notice.",
        "a hearing so requested or ordered shall be held within thirty days",
        limb="HEAR",
        conditions=("A hearing is requested or ordered under subsection 742.4(2).",),
        definitions=(*CONDITION_DEFS, SENTENCING_COURT),
        amounts=(("hearing after court receipt, days", 30, 1),),
    ),
    rule(
        "742.4(3)(a)", "duty", COURT,
        "Approve or refuse to approve the proposed change at the subsection (2) hearing or as adapted under subsection (5).",
        "shall approve or refuse to approve the proposed change",
        conditions=("A hearing is held under subsection 742.4(2), or this decision rule applies with the necessary adaptations under subsection 742.4(5).",),
        definitions=(*CONDITION_DEFS, SENTENCING_COURT),
    ),
    rule(
        "742.4(3)(b)", "power", COURT,
        "Make any other change to the optional conditions the court considers appropriate at the subsection (2) hearing or as adapted under subsection (5).",
        "may make any other change to the optional conditions that the court deems appropriate",
        conditions=("A hearing is held under subsection 742.4(2), or this decision rule applies with the necessary adaptations under subsection 742.4(5).",),
        definitions=(*CONDITION_DEFS, SENTENCING_COURT),
    ),
    rule(
        "742.4(4)", "definition", "the Act",
        "The proposed change takes effect 14 days after the court receives the subsection (1) notice under the English text. "
        "French uses a within-14-days formulation and expressly names the absence of a request. Reserve a case that turns on "
        "an earlier effective date or a timely court order made without a request.",
        "the proposed change takes effect fourteen days after the receipt by the court",
        limb="EFFECT",
        conditions=("No request or order for a hearing was made within the subsection 742.4(2) period under the English text.",),
        definitions=(*CONDITION_DEFS, SENTENCING_COURT),
        amounts=(("default change after court receipt, days", 14, 1),),
    ),
    rule(
        "742.4(4)", "duty", "the offender's supervisor",
        "Notify the offender of the change taking effect under subsection (4) and file proof of notification with the court.",
        "the supervisor shall so notify the offender and file proof of that notification with the court",
        limb="NOTICE",
        conditions=("The proposed change takes effect under subsection 742.4(4).",),
        definitions=(SENTENCING_COURT, *CONDITION_DEFS, SUPERVISOR),
    ),
    rule(
        "742.4(5)", "applicationGate", "the Act",
        "Apply subsections (1) and (3), with any modifications the circumstances require, to a proposal by the offender or prosecutor to change optional conditions.",
        "Subsections (1) and (3) apply, with such modifications as the circumstances require",
        limb="APPLY",
        conditions=("The offender or prosecutor proposes a change to optional conditions.",),
        definitions=(*CONDITION_DEFS, PROSECUTOR),
    ),
    rule(
        "742.4(5)", "duty", COURT,
        "Hold a hearing in every offender or prosecutor proposal to change optional conditions, within 30 days after the court receives the subsection (1) notice as adapted.",
        "in all such cases a hearing must be held",
        limb="HEAR",
        conditions=("The offender or prosecutor proposes a change to optional conditions.",),
        definitions=(SENTENCING_COURT, *CONDITION_DEFS, PROSECUTOR),
        amounts=(("mandatory hearing after court receipt, days", 30, 1),),
    ),
    rule(
        "742.4(6)", "permission", COURT,
        "Exercise any court function under section 742.4 in chambers. French expressly describes exercise by the judge in chambers.",
        "All the functions of the court under this section may be exercised in chambers",
        conditions=("The court is exercising a function under section 742.4.",),
        definitions=(SENTENCING_COURT,),
    ),
    rule(
        "742.5(1)", "power", "the court that made the order",
        "On a supervisor's application, transfer the order to a court in the offender's new territorial division, subject to subsection (1.1). "
        "The receiving court must have had jurisdiction to make the order if the offender had been tried and convicted of the same offence there, given the mode of trial.",
        "may, subject to subsection (1.1), transfer the order to a court in that other territorial division",
        limb="TRANSFER",
        conditions=("The offender is bound by a conditional sentence order and becomes a resident of a territorial division other than the one where the order was made.",
                    "A supervisor applies for transfer.",
                    "The receiving court meets the statutory hypothetical jurisdiction test."),
        overrides=(edge("subjectTo", "742.5(1.1)", "subject to subsection (1.1)",
                        "The transfer power depends on the applicable statutory consent."),),
        definitions=(SUPERVISOR, SENTENCING_COURT),
    ),
    rule(
        "742.5(1)", "power", "the court to which the order was transferred",
        "Deal with and enforce the transferred order in all respects as if the receiving court had made the order.",
        "in all respects as if that court had made the order",
        limb="ENFORCE",
        conditions=("The order was transferred to the court under subsection 742.5(1).",),
        overrides=(edge("deeming", "the transferred order as an order made by the receiving court",
                        "as if that court had made the order", "Assimilates the order for dealing with it and enforcement."),),
        definitions=(SENTENCING_COURT,),
    ),
    rule(
        "742.5(1.1)", "applicationGate", "the court that made the order",
        "Grant transfer only with the consent required by the applicable paragraph. English joins the provincial and federal routes with an alternative, "
        "while French expresses each conditional consent requirement separately. Each single-trigger route is preserved. Reserve cases in which both descriptions apply.",
        "The transfer may be granted only with",
        conditions=("The original court is considering transfer under subsection 742.5(1).",),
        overrides=(edge("exception", "the original court’s transfer power under subsection 742.5(1)", "The transfer may be granted only with",
                        "Limits the transfer power by the consent set out in paragraphs (a) and (b)."),),
        definitions=(AG,),
    ),
    rule(
        "742.5(1.1)(a)", "applicationGate", "the court that made the order",
        "The provincial route requires consent from the Attorney General of the province where the order was made when the territorial divisions are in different provinces.",
        "the consent of the Attorney General of the province in which the conditional sentence order was made",
        conditions=("The two territorial divisions are not in the same province.",),
        definitions=(AG,),
    ),
    rule(
        "742.5(1.1)(b)", "applicationGate", "the court that made the order",
        "The federal route requires consent from the Attorney General of Canada when the proceedings leading to the order were instituted by or on behalf of that Attorney General.",
        "the consent of the Attorney General of Canada",
        conditions=("The proceedings leading to the order were instituted by or on behalf of the Attorney General of Canada.",),
        definitions=(AG,),
    ),
    rule(
        "742.5(2)", "power", "another court of equivalent jurisdiction in the same province",
        "Exercise the powers of the issuing or transferee court in relation to the conditional sentence order when that court is unable to act for any reason.",
        "may be exercised by any other court that has equivalent jurisdiction in the same province",
        conditions=("The court made the order or received it by transfer under subsection 742.5(1).",
                    "That court is unable to act for any reason.",
                    "The other court has equivalent jurisdiction and is in the same province as the unable issuing or transferee court."),
        definitions=(SENTENCING_COURT,),
    ),
]

COMBINATIONS = (
    ("CC-742.5-1-TRANSFER", "742.5(1.1)", "subjectTo"),
    ("CC-742.5-1.1", "the original court’s transfer power under subsection 742.5(1)", "exception"),
    ("CC-742.5-1-ENFORCE", "the transferred order as an order made by the receiving court", "deeming"),
)

GOLDEN = {
    "CC-742.4-1": "duty",
    "CC-742.4-2-b": "power",
    "CC-742.4-3-a": "duty",
    "CC-742.4-4-EFFECT": "definition",
    "CC-742.4-5-HEAR": "duty",
    "CC-742.5-1-TRANSFER": "power",
    "CC-742.5-1.1-a": "applicationGate",
    "CC-742.5-2": "power",
}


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
        if section.get(START_DATE) != VERSION_START:
            raise ValueError(f"Unexpected in-force start for Body section {label}")
        if any(subsection.get(START_DATE) != VERSION_START for subsection in section.findall("Subsection")):
            raise ValueError(f"Unexpected subsection version for {label} in {path}")
    if any(section.findtext("Label") in SCOPE
           for section in root.findall(".//Schedule[@id='NifProvs']//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete conditional sentence modification and transfer scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    available_definitions = {item["id"] for item in DATA if item["kind"] == "definition"}
    for block, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        if not links.keys() <= {item["id"] for item in records if item["kind"] == "definition"}:
            raise ValueError(f"Missing linked definition in {block}")
        available_definitions.update(links)
    for item in DATA:
        label = item["section"]
        designations = re.findall(r"\(([a-zA-Z0-9.]+)\)", item["provision"][len(label):])
        elements = []
        amount_anchors = []
        for language, source in zip(("en", "fr"), sources):
            subsection = find_labelled(source[label], designations[0])
            if subsection is None:
                raise ValueError(f"Missing {language} subsection for {item['provision']}")
            node = subsection
            if len(designations) == 2:
                wording = FRENCH_INLINE.get(item["provision"]) if language == "fr" else None
                if wording:
                    if wording not in text_of(subsection):
                        raise ValueError(f"Missing French inline limb for {item['provision']}")
                else:
                    node = find_labelled(subsection, designations[1])
                    if node is None:
                        raise ValueError(f"Missing {language} paragraph for {item['provision']}")
            elements.append(node)
            amount_anchors.append(subsection)
        for _, days, denominator in item["amounts"]:
            if denominator != 1 or any(
                words not in text_of(anchor)
                for words, anchor in zip(DAY_WORDS[days], amount_anchors)
            ):
                raise ValueError(f"Deadline missing from its active bilingual provision: {item['id']}")
        operative = text_of(elements[0])
        if item["quote"] not in operative:
            raise ValueError(f"Quote missing from its active English provision: {item['id']}")
        for named in item["overrides"]:
            if named["words"] not in operative:
                raise ValueError(f"Override words missing from active English provision: {item['id']}")
            named["targetEncoded"] = named["target"] in provisions
        if set(item["defLinks"]) - available_definitions:
            raise ValueError(f"Unresolved definition link for {item['id']}")


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code ss. 742.4–742.5. Claim #1455, statement hash stmt-eaea42af.",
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
        amounts = ", ".join(f"({lean_str(label)}, ⟨{num}, {den}⟩)" for label, num, den in item["amounts"])
        lines.extend([
            f"    amounts := [{amounts}],",
            f"    overrides := [{', '.join(edges)}],",
            f"    quote := {lean_str(item['quote'])},",
            f"    defLinks := {lean_strings(item['defLinks'])} }}",
            "",
        ])
    local_names = [lean_id(item["id"]) for item in DATA if item["kind"] == "definition"]
    imported_names = [name for refs in EXTERNAL.values() for name in refs.values()]
    names = ", ".join(f"{name}.id" for name in local_names + imported_names)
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
        "theorem separate_notice_and_hearing_limits :",
        '  rule_CC_742_4_2_a.amounts = [("request after receipt, days", ⟨7, 1⟩)] ∧',
        '  rule_CC_742_4_2_HEAR.amounts = [("hearing after court receipt, days", ⟨30, 1⟩)] ∧',
        '  rule_CC_742_4_4_EFFECT.amounts = [("default change after court receipt, days", ⟨14, 1⟩)] := by decide',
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
    print("all bilingual deadlines, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
