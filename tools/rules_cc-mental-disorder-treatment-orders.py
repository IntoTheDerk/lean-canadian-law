#!/usr/bin/env python3
"""Check and render C-46 ss. 672.58–672.63 for claim #1436."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-treatment-orders"
MODULE = "CcMentalDisorderTreatmentOrders"
SCOPE = ("672.58", "672.59", "672.6", "672.61", "672.62", "672.63")
VERSION_START = {label: "2006-01-02" if label == "672.63" else "2003-01-01" for label in SCOPE}
START_DATE = "{http://justice.gc.ca/lims}inforce-start-date"
DAY_WORDS = {60: (("sixty days", "60 days"), ("soixante jours", "60 jours"))}
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
ACCUSED = PART + "ACCUSED"
ASSESSMENT = PART + "ASSESSMENT"
BOARD = PART + "REVIEW-BOARD"
COURT = PART + "COURT"
DISPOSITION = PART + "DISPOSITION"
HOSPITAL = PART + "HOSPITAL"
MEDICAL = PART + "MEDICAL-PRACTITIONER"
PRESCRIBED = PART + "PRESCRIBED"
PERSON = "CC-2-PERSON"
PROSECUTOR = "CC-2-PROSECUTOR"
UNFIT = "CC-2-UNFIT-TO-STAND-TRIAL"
ECT = "CC-672.61-2-ECT"
PSYCHOSURGERY = "CC-672.61-2-PSYCHOSURGERY"
COURT_ACTOR = "the court"
TESTIMONY_ACTOR = "the proponent of the medical practitioner's testimony"
TESTIMONY = "The medical practitioner's testimony is offered to satisfy the disposition gate in subsection 672.59(1)."
PROPOSED_TREATMENT = "The court is considering a disposition under section 672.58."
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix(PART).replace("-", "_")
        for term in (ACCUSED, ASSESSMENT, BOARD, COURT, DISPOSITION, HOSPITAL, MEDICAL, PRESCRIBED)
    },
    "cc-appeals-supreme-court": {
        term: "CcAppealsSupremeCourt.rule_" + term.replace("-", "_")
        for term in (PERSON, PROSECUTOR, UNFIT)
    },
}
PROVIDERS = ("CcMentalDisorderDefinitions", "CcAppealsSupremeCourt")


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
        "672.58", "power", COURT_ACTOR,
        "After a verdict of unfit to stand trial, if the court has made no disposition concerning "
        "the accused under section 672.54, it may on the prosecutor's application order a "
        "specified period of treatment of at most 60 days, on conditions it considers appropriate. "
        "The treatment disposition remains subject to the distinct statutory safeguards in "
        "sections 672.59 to 672.62.",
        "by order, direct that treatment of the accused be carried out for a specified period not exceeding sixty days",
        limb="TREATMENT",
        conditions=("A verdict of unfit to stand trial has been rendered respecting the accused.",
                    "The court has made no disposition under section 672.54 respecting the accused.",
                    "The prosecutor applies."),
        definitions=(ACCUSED, COURT, DISPOSITION, PROSECUTOR, UNFIT),
        amounts=(("maximum specified treatment duration, days", 60, 1),),
    ),
    rule(
        "672.58", "power", COURT_ACTOR,
        "In the section 672.58 treatment order, the court may direct an accused not detained in "
        "custody to submit to the treatment by the specified person or at the specified hospital. "
        "The French describes submission and attendance at the named person or hospital.",
        "where the accused is not detained in custody, direct that the accused submit to that treatment",
        limb="NONCUSTODIAL",
        conditions=("The court makes the treatment order under section 672.58.",
                    "The accused is not detained in custody."),
        definitions=(ACCUSED, COURT, DISPOSITION, PERSON, HOSPITAL),
    ),
    rule(
        "672.59(1)", "applicationGate", COURT_ACTOR,
        "The court may make a section 672.58 disposition only if the testimony of a medical "
        "practitioner satisfies it that a specific treatment should be administered to make "
        "the accused fit to stand trial.",
        "No disposition may be made under section 672.58 unless the court is satisfied",
        conditions=(PROPOSED_TREATMENT,
                    "The testimony of a medical practitioner satisfies the court that a specific "
                    "treatment should be administered for the purpose of making the accused fit to stand trial."),
        overrides=(edge("exception", "672.58", "No disposition may be made under section 672.58 unless",
                        "Limits the disposition power by requiring the stated finding on the practitioner's testimony."),),
        definitions=(ACCUSED, COURT, DISPOSITION, MEDICAL, UNFIT),
    ),
    rule(
        "672.59(2)", "duty", TESTIMONY_ACTOR,
        "To satisfy subsection (1), the offered testimony must state that the medical practitioner "
        "assessed the accused and give the practitioner's opinions, with specified grounds, "
        "on each matter in paragraphs (a) to (d).",
        "shall include a statement that the medical practitioner has made an assessment of the accused",
        conditions=(TESTIMONY,),
        definitions=(ACCUSED, ASSESSMENT, COURT, MEDICAL),
    ),
    rule(
        "672.59(2)(a)", "duty", TESTIMONY_ACTOR,
        "To satisfy subsection (1), the testimony must include the medical practitioner's "
        "reasoned opinion that the accused was unfit to stand trial at the time of the assessment.",
        "the accused, at the time of the assessment, was unfit to stand trial",
        conditions=(TESTIMONY,),
        definitions=(ACCUSED, ASSESSMENT, MEDICAL, UNFIT),
    ),
    rule(
        "672.59(2)(b)", "duty", TESTIMONY_ACTOR,
        "To satisfy subsection (1), the testimony must include the medical practitioner's "
        "reasoned opinion that the specified psychiatric treatment and any specified related "
        "medical treatment will likely make "
        "the accused fit to stand trial within 60 days, and that without that treatment the "
        "accused is likely to remain unfit.",
        "will likely make the accused fit to stand trial within a period not exceeding sixty days",
        conditions=(TESTIMONY,),
        definitions=(ACCUSED, MEDICAL, UNFIT),
        amounts=(("maximum expected time to restored fitness, days", 60, 1),),
    ),
    rule(
        "672.59(2)(c)", "duty", TESTIMONY_ACTOR,
        "To satisfy subsection (1), the testimony must include the medical practitioner's "
        "reasoned opinion that the risk of harm to the accused from the specified psychiatric "
        "and related medical treatment is not "
        "disproportionate to its anticipated benefit.",
        "is not disproportionate to the benefit anticipated to be derived from it",
        conditions=(TESTIMONY,),
        definitions=(ACCUSED, MEDICAL),
    ),
    rule(
        "672.59(2)(d)", "duty", TESTIMONY_ACTOR,
        "To satisfy subsection (1), the testimony must include the medical practitioner's "
        "reasoned opinion that the specified psychiatric and related medical treatment is the "
        "least restrictive and least intrusive "
        "available in the circumstances to restore fitness, considering the opinions in "
        "paragraphs (b) and (c). The French expresses the criterion in terms of severity and "
        "deprivation of liberty. Reserve disputes that depend on the wording difference.",
        "the least restrictive and least intrusive treatment that could, in the circumstances, be specified",
        conditions=(TESTIMONY,),
        definitions=(MEDICAL, UNFIT),
    ),
    rule(
        "672.6(1)", "applicationGate", COURT_ACTOR,
        "The court must refrain from making a section 672.58 disposition unless the prosecutor "
        "notifies the accused in writing of the application as soon as practicable.",
        "unless the prosecutor notifies the accused, in writing and as soon as practicable, of the application",
        conditions=(PROPOSED_TREATMENT,
                    "The prosecutor has notified the accused of the application in writing as soon as practicable."),
        overrides=(edge("exception", "672.58", "shall not make a disposition under section 672.58 unless",
                        "The order depends on written prosecutor notice to the accused as soon as practicable."),),
        definitions=(ACCUSED, COURT, DISPOSITION, PROSECUTOR),
    ),
    rule(
        "672.6(2)", "permission", "the accused",
        "On receiving the subsection (1) notice, the accused may challenge the application and "
        "adduce evidence for that purpose. The French refers to the accused who is the subject "
        "of the application in subsection (1). Reserve disputes that turn on when the right can be exercised.",
        "the accused may challenge the application and adduce evidence for that purpose",
        conditions=("The accused has received the subsection (1) notice, with the precise bilingual timing reserved.",),
        definitions=(ACCUSED,),
    ),
    rule(
        "672.61(1)", "prohibition", COURT_ACTOR,
        "The court must not direct, and a section 672.58 disposition must not include or be read "
        "as authorizing, psychosurgery, electro-convulsive therapy or another prohibited treatment "
        "prescribed by regulation under section 672.95.",
        "The court shall not direct, and no disposition made under section 672.58 shall include",
        conditions=("The proposed treatment is psychosurgery, electro-convulsive therapy or another "
                    "treatment prohibited by an applicable prescription under section 672.95.",),
        overrides=(edge("exception", "672.58", "no disposition made under section 672.58 shall include",
                        "Excludes the named treatments and any additional prescribed prohibited treatment from the disposition."),),
        definitions=(COURT, DISPOSITION, ECT, PSYCHOSURGERY, PRESCRIBED),
    ),
    rule(
        "672.61(2)", "definition", "the Act",
        "For section 672.61, electro-convulsive therapy is a procedure for treating certain "
        "mental disorders in which electrical stimulation of the brain induces a series of "
        "generalized convulsions. The French describes the treatment of mental disorders "
        "without the express qualification certain. Reserve any classification that turns on "
        "the disorder scope in either text.",
        "electro-convulsive therapy means a procedure for the treatment of certain mental disorders",
        limb="ECT",
    ),
    rule(
        "672.61(2)", "definition", "the Act",
        "For section 672.61, psychosurgery has the statutory meaning concerning procedures "
        "with direct or indirect brain access that remove, destroy or interrupt histologically "
        "normal brain tissue or implant indwelling electrodes for pulsed electrical stimulation "
        "for behavioural alteration or psychiatric treatment. It excludes neurological "
        "procedures to diagnose or treat intractable physical pain, organic brain conditions "
        "or epilepsy where the relevant condition is clearly demonstrable. The French describes "
        "the condition as actually existing (existe réellement). It also describes removal or "
        "destruction of brain cells, interruption of histologically "
        "normal tissue, and stimulation to modify behaviour or treat psychiatric illness. "
        "Reserve cases that turn on the different wording of these classifications.",
        "psychosurgery means any procedure that by direct or indirect access to the brain",
        limb="PSYCHOSURGERY",
    ),
    rule(
        "672.62(1)", "applicationGate", COURT_ACTOR,
        "The court may make a section 672.58 disposition only with consent of the person in "
        "charge of the hospital where the accused is to be treated or of the person to whom "
        "the court assigns treatment responsibility. The consent concerns the disposition "
        "and its terms, including timing, as explained in R. v. Conception.",
        "No court shall make a disposition under section 672.58 without the consent of",
        conditions=(PROPOSED_TREATMENT,
                    "The person in charge of the treating hospital, or the person the court assigns "
                    "responsibility for treating the accused, consents to the disposition."),
        overrides=(edge("exception", "672.58", "No court shall make a disposition under section 672.58 without the consent of",
                        "The treatment disposition depends on the appropriate provider's consent."),),
        definitions=(ACCUSED, COURT, DISPOSITION, HOSPITAL, PERSON),
    ),
    rule(
        "672.62(2)", "permission", COURT_ACTOR,
        "The court may direct treatment under a disposition made pursuant to section 672.58 "
        "without the consent of the accused or of a person authorized to consent for the accused "
        "under the law of the province where the disposition is made. The subsection (1) "
        "provider-consent requirement remains applicable.",
        "without the consent of the accused or a person who",
        conditions=("The treatment is carried out pursuant to a disposition under section 672.58.",),
        definitions=(ACCUSED, COURT, DISPOSITION, PERSON),
    ),
    rule(
        "672.63", "applicationGate", "the Act",
        "A disposition comes into force on the day it is made unless the court or Review Board "
        "specifies a later day in it. If it does, the disposition comes into force on that later day.",
        "A disposition shall come into force on the day on which it is made or on any later day",
        limb="START",
        conditions=("A court or Review Board has made a disposition.",),
        definitions=(BOARD, COURT, DISPOSITION),
    ),
    rule(
        "672.63", "saving", "the Act",
        "A disposition remains in force until the Review Board holds a hearing to review it and "
        "makes another disposition. This general rule does not enlarge the specified treatment "
        "duration under section 672.58.",
        "shall remain in force until the Review Board holds a hearing to review the disposition and makes another disposition",
        limb="DURATION",
        conditions=("A disposition is in force.",),
        overrides=(edge("exception", "the disposition's continuing force",
                        "shall remain in force until",
                        "Preserves the disposition until both Board review hearing and replacement disposition."),),
        definitions=(BOARD, DISPOSITION),
    ),
]

GOLDEN = {
    "CC-672.58-TREATMENT": "power",
    "CC-672.58-NONCUSTODIAL": "power",
    "CC-672.59-1": "applicationGate",
    "CC-672.59-2-d": "duty",
    "CC-672.6-2": "permission",
    "CC-672.61-1": "prohibition",
    "CC-672.61-2-ECT": "definition",
    "CC-672.61-2-PSYCHOSURGERY": "definition",
    "CC-672.63-DURATION": "saving",
}
COMBINATIONS = (
    ("CC-672.59-1", "672.58", "exception"),
    ("CC-672.6-1", "672.58", "exception"),
    ("CC-672.61-1", "672.58", "exception"),
    ("CC-672.62-1", "672.58", "exception"),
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
        if any(subsection.get(START_DATE) != VERSION_START[label] for subsection in section.findall("Subsection")):
            raise ValueError(f"Unexpected subsection version for {label} in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete treatment-order scope")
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
        designations = re.findall(r"\((\w+)\)", item["provision"][len(label):])
        elements = []
        for source in sources:
            node = source[label]
            for designation in designations:
                node = find_labelled(node, designation)
                if node is None:
                    raise ValueError(f"Missing bilingual designation {item['provision']}")
            elements.append(node)
        for _, days, denominator in item["amounts"]:
            if denominator != 1 or any(
                not any(word in text_of(element) for word in alternatives)
                for element, alternatives in zip(elements, DAY_WORDS[days])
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
        "-- Criminal Code ss. 672.58–672.63. Claim #1436, statement hash stmt-1ef89170.",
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
        "theorem separate_sixty_day_limits :",
        '  rule_CC_672_58_TREATMENT.amounts = [("maximum specified treatment duration, days", ⟨60, 1⟩)] ∧',
        '  rule_CC_672_59_2_b.amounts = [("maximum expected time to restored fitness, days", ⟨60, 1⟩)] := by decide',
        "",
        "theorem separate_consent_roles :",
        "  rule_CC_672_62_1.kind = .applicationGate ∧ rule_CC_672_62_2.kind = .permission := by decide",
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
          f"{len(COMBINATIONS)} combination theorems, {len(GOLDEN) + 2} Lean golden checks")
    print("all bilingual deadlines, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
