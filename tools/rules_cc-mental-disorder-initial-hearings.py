#!/usr/bin/env python3
"""Check and render C-46 ss. 672.45–672.49 for claim #1431."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-initial-hearings"
MODULE = "CcMentalDisorderInitialHearings"
SCOPE = ("672.45", "672.46", "672.47", "672.48", "672.49")
VERSION_START = {
    "672.45": "2006-01-02",
    "672.46": "2019-12-18",
    "672.47": "2014-07-11",
    "672.48": "2006-01-02",
    "672.49": "2003-01-01",
}
START_DATE = "{http://justice.gc.ca/lims}inforce-start-date"
DAY_WORDS = {
    45: (("forty-five days", "45 days"), ("quarante-cinq jours", "45 jours")),
    90: (("ninety days", "90 days"), ("quatre-vingt-dix jours", "90 jours")),
}
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
ACCUSED = PART + "ACCUSED"
BOARD = PART + "REVIEW-BOARD"
CHAIR = PART + "CHAIRPERSON"
COURT = PART + "COURT"
DISPOSITION = PART + "DISPOSITION"
HOSPITAL = PART + "HOSPITAL"
NCR = PART + "NCR-VERDICT"
AG = "CC-2-AG"
PROSECUTOR = "CC-2-PROSECUTOR"
UNFIT = "CC-2-UNFIT-TO-STAND-TRIAL"
COURT_ACTOR = "the court"
BOARD_ACTOR = "the Review Board"
BOARD_OR_CHAIR = "the Review Board or its chairperson"
VERDICT = "A verdict of not criminally responsible on account of mental disorder or unfit to stand trial is rendered."
EXCEPTIONAL = "The court is satisfied exceptional circumstances warrant an extension."
INSTRUMENTS = "the detention order, release order, appearance notice, summons or undertaking"
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix(PART).replace("-", "_")
        for term in (ACCUSED, BOARD, CHAIR, COURT, DISPOSITION, HOSPITAL, NCR)
    },
    "cc-appeals-supreme-court": {
        term: "CcAppealsSupremeCourt.rule_" + term.replace("-", "_")
        for term in (PROSECUTOR, UNFIT)
    },
    "cc-foundations-general": {AG: "FoundationsGeneral.rule_CC_2_AG"},
}
PROVIDERS = (
    "CcMentalDisorderDefinitions", "CcAppealsSupremeCourt", "FoundationsGeneral",
    "CcMentalDisorderHearingRecords",
)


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
        "672.45(1)", "power", COURT_ACTOR,
        "After an accused is found not criminally responsible on account of mental disorder or "
        "unfit to stand trial, the court may hold a disposition hearing on its own motion.",
        "the court may of its own motion",
        limb="OWN-MOTION",
        conditions=(VERDICT,),
        definitions=(ACCUSED, COURT, NCR, UNFIT, DISPOSITION),
    ),
    rule(
        "672.45(1)", "duty", COURT_ACTOR,
        "After an accused is found not criminally responsible on account of mental disorder or "
        "unfit to stand trial, the court must hold a disposition hearing on application by "
        "the accused or the prosecutor.",
        "shall on application by the accused or the prosecutor, hold a disposition hearing",
        limb="APPLICATION",
        conditions=(VERDICT, "The accused or prosecutor applies for the disposition hearing."),
        definitions=(ACCUSED, COURT, NCR, UNFIT, DISPOSITION, PROSECUTOR),
    ),
    rule(
        "672.45(1.1)", "duty", COURT_ACTOR,
        "If the court holds no subsection (1) hearing, it must send the competent Review Board "
        "without delay after the verdict each item in its possession from these categories: a "
        "transcript of the proceedings in respect of the accused, other related documents or "
        "information, and all exhibits filed with the court. It may send originals or copies. "
        "The French refers to the procès-verbal and other related information or exhibits in "
        "possession. Reserve cases that turn on the precise scope of the named material.",
        "If the court does not hold a hearing under subsection (1), it shall send without delay",
        conditions=("The court does not hold a hearing under subsection (1).",
                    "The court possesses an item within the statutory categories."),
        definitions=(ACCUSED, COURT, BOARD),
    ),
    rule(
        "672.45(2)", "duty", COURT_ACTOR,
        "At a disposition hearing, the court must make a disposition respecting the accused if "
        "it is satisfied it can readily make one and a disposition should be made without delay.",
        "the court shall make a disposition in respect of the accused",
        conditions=("The court holds a disposition hearing.",
                    "The court is satisfied it can readily make a disposition and one should be made without delay."),
        definitions=(ACCUSED, COURT, DISPOSITION),
    ),
    rule(
        "672.46(1)", "saving", "the Act",
        "When the court makes no disposition for the accused at a disposition hearing, any "
        "detention order, release order, appearance notice, summons or undertaking respecting "
        "the accused that was in force at the time of the not-criminally-responsible or unfit "
        "verdict continues according to its terms until the Board makes a disposition. "
        "The applicable deeming provisions for specified legacy instruments are in sections "
        "354 to 358 of S.C. 2019, c. 25.",
        "continues in force, subject to its terms, until the Review Board makes a disposition",
        conditions=("At a disposition hearing the court makes no disposition respecting the accused.",
                    "The covered instrument respecting the accused was in force when the qualifying verdict was rendered."),
        overrides=(edge("exception", "detention order, release order, appearance notice, summons or undertaking in force at verdict",
                        "continues in force, subject to its terms",
                        "Saves the existing instrument according to its terms until the Board makes a disposition."),),
        definitions=(ACCUSED, COURT, DISPOSITION, NCR, UNFIT, BOARD),
    ),
    rule(
        "672.46(2)", "power", COURT_ACTOR,
        "Despite subsection (1), before the Board makes a disposition, the court may on cause "
        "shown vacate the covered detention order, release order, appearance notice, summons or "
        "undertaking and make an appropriate detention or release order, including detention in "
        "a hospital. The French describes a necessity shown to the court and a covered "
        "instrument still in force. Reserve cases that turn on that wording.",
        "Despite subsection (1), a court may, pending a disposition by the Review Board",
        conditions=("The Review Board has not made its disposition in respect of the accused.",
                    f"The court acts in respect of {INSTRUMENTS} referred to in subsection (1).",
                    "Cause is shown to the court, subject to the precise bilingual wording."),
        overrides=(edge("notwithstanding", "672.46(1)", "Despite subsection (1)",
                        "The court can replace a continued order or instrument before the Board makes a disposition."),),
        definitions=(ACCUSED, COURT, DISPOSITION, HOSPITAL, BOARD),
    ),
    rule(
        "672.47(1)", "duty", BOARD_ACTOR,
        "After an accused is found not criminally responsible on account of mental disorder or "
        "unfit to stand trial and the court makes no disposition, the Review Board must hold "
        "a hearing and make a disposition as soon as practicable and no later than 45 days "
        "after the verdict. Subsection (2) provides the distinct exceptional hearing extension.",
        "as soon as is practicable but not later than forty-five days after the verdict was rendered",
        conditions=(VERDICT, "The court makes no disposition in respect of the accused."),
        amounts=(("deadline after verdict, days", 45, 1),),
        definitions=(ACCUSED, BOARD, COURT, DISPOSITION, NCR, UNFIT),
    ),
    rule(
        "672.47(2)", "power", COURT_ACTOR,
        "If satisfied that exceptional circumstances warrant it, the court may extend the "
        "time to hold the subsection (1) hearing up to a maximum of 90 days after the verdict.",
        "may extend the time for holding a hearing under subsection (1)",
        conditions=("The extension concerns the hearing under subsection (1).", EXCEPTIONAL),
        overrides=(edge("exception", "672.47(1)", "may extend the time for holding a hearing under subsection (1)",
                        "The express power enlarges the time to hold the hearing within the verdict-based maximum."),),
        amounts=(("maximum hearing deadline after verdict, days", 90, 1),),
        definitions=(COURT,),
    ),
    rule(
        "672.47(3)", "duty", BOARD_ACTOR,
        "Where the court makes a disposition respecting the accused under section 672.54 other than "
        "an absolute discharge, the Review Board must hold a hearing and make a disposition "
        "respecting the accused no later than 90 days after the court disposition.",
        "not later than ninety days after the disposition was made",
        conditions=("The court makes a disposition under section 672.54 other than an absolute discharge.",),
        amounts=(("deadline after court disposition, days", 90, 1),),
        definitions=(ACCUSED, BOARD, COURT, DISPOSITION),
    ),
    rule(
        "672.47(4)", "duty", BOARD_ACTOR,
        "Despite subsections (1) to (3), if the court makes a disposition under subsection 672.64(3), "
        "the Review Board must hold a hearing and make a disposition under paragraph 672.54(c) "
        "within 45 days after the day of the court disposition, subject to the restrictions of "
        "subsection 672.64(3). Subsection (5) addresses an exceptional extension of hearing time.",
        "not later than 45 days after the day on which the disposition is made",
        conditions=("The court makes a disposition under subsection 672.64(3).",),
        overrides=(
            edge("notwithstanding", "672.47(1)", "Despite subsections (1) to (3)",
                 "The special duty displaces the three preceding branches for a subsection 672.64(3) disposition."),
            edge("notwithstanding", "672.47(2)", "Despite subsections (1) to (3)", ""),
            edge("notwithstanding", "672.47(3)", "Despite subsections (1) to (3)", ""),
            edge("subjectTo", "672.64(3)", "subject to the restrictions set out in that subsection",
                 "The Board's disposition under paragraph 672.54(c) remains subject to the high-risk detention restrictions."),
        ),
        amounts=(("deadline after court disposition, days", 45, 1),),
        definitions=(BOARD, COURT, DISPOSITION),
    ),
    rule(
        "672.47(5)", "power", COURT_ACTOR,
        "If satisfied that exceptional circumstances warrant it, the court may extend the "
        "time to hold the subsection (4) hearing up to a maximum of 90 days after the day the "
        "court made the disposition.",
        "may extend the time for holding a hearing under subsection (4)",
        conditions=("The extension concerns the hearing under subsection (4).", EXCEPTIONAL),
        overrides=(edge("exception", "672.47(4)", "may extend the time for holding a hearing under subsection (4)",
                        "The express power enlarges the time to hold the hearing within the disposition-based maximum."),),
        amounts=(("maximum hearing deadline after court disposition, days", 90, 1),),
        definitions=(COURT, DISPOSITION),
    ),
    rule(
        "672.48(1)", "duty", BOARD_ACTOR,
        "At a hearing to make or review a disposition for an accused previously found unfit, "
        "the Review Board must determine whether, in its opinion, the accused is fit at the "
        "time of that hearing.",
        "it shall determine whether in its opinion the accused is fit to stand trial at the time of the hearing",
        conditions=("The accused has been found unfit to stand trial.",
                    "The Review Board holds a hearing to make or review a disposition for the accused."),
        definitions=(ACCUSED, BOARD, DISPOSITION, UNFIT),
    ),
    rule(
        "672.48(2)", "duty", BOARD_ACTOR,
        "If the Review Board determines under subsection (1) that the accused is fit to stand "
        "trial at that hearing, it must order the accused returned to court so the court can "
        "determine fitness. Subsection (3) provides a separate chairperson referral power.",
        "it shall order that the accused be sent back to court",
        limb="BOARD-REFERRAL",
        conditions=("Under subsection (1), the Review Board determines that the accused is fit to stand trial "
                    "at the time of the hearing.",),
        definitions=(ACCUSED, BOARD, COURT, UNFIT),
    ),
    rule(
        "672.48(2)", "duty", COURT_ACTOR,
        "After the Review Board sends the accused back following its subsection (1) fitness "
        "determination, the court must try the issue of fitness to stand trial and render a "
        "verdict. The French describes the court deciding fitness. Reserve cases that turn "
        "on a formal procedure difference between those expressions.",
        "the court shall try the issue and render a verdict",
        limb="COURT-VERDICT",
        conditions=("The accused is returned to court on the Review Board's order after it determines "
                    "the accused is fit to stand trial.",),
        definitions=(ACCUSED, BOARD, COURT, UNFIT),
    ),
    rule(
        "672.48(3)", "power", "the chairperson of the Review Board",
        "The chairperson may order the accused returned to court to determine fitness if the "
        "accused and the person in charge of the hospital in which the accused is detained both "
        "consent, the chairperson considers the accused fit, and the chairperson considers that "
        "the Board will not hold a make-or-review disposition hearing for the accused within a "
        "reasonable period.",
        "with the consent of the accused and the person in charge of the hospital",
        conditions=("The accused is detained in a hospital.",
                    "The accused and the person in charge of that hospital consent.",
                    "The chairperson is of the opinion that the accused is fit.",
                    "The chairperson is of the opinion that the Board will not hold a hearing "
                    "to make or review a disposition for the accused within a reasonable period."),
        definitions=(ACCUSED, CHAIR, BOARD, COURT, DISPOSITION, HOSPITAL, UNFIT),
    ),
    rule(
        "672.49(1)", "power", BOARD_OR_CHAIR,
        "In a disposition made under section 672.47, the Review Board or its chairperson may "
        "require the accused to remain detained in a hospital until the court determines "
        "fitness to stand trial if there are reasonable grounds to believe the accused "
        "would become unfit if released.",
        "may require the accused to continue to be detained in a hospital",
        conditions=("There is a disposition under section 672.47.",
                    "The accused is already detained in a hospital.",
                    "The Review Board or chairperson has reasonable grounds to believe the accused would become unfit if released."),
        definitions=(ACCUSED, BOARD, CHAIR, COURT, DISPOSITION, HOSPITAL, UNFIT),
    ),
    rule(
        "672.49(2)", "duty", BOARD_OR_CHAIR,
        "The Review Board or chairperson must promptly send a copy to the court with jurisdiction "
        "over the accused and the Attorney General of the province of trial. The English identifies "
        "a disposition under section 672.47, while the French identifies a referral order under "
        "that same section. Reserve disputes whose outcome turns on the scope of that difference.",
        "shall send a copy of a disposition made pursuant to section 672.47 without delay",
        conditions=("The Review Board or chairperson makes a disposition under section 672.47, "
                    "with the bilingual scope reserved as stated.",),
        definitions=(ACCUSED, AG, BOARD, CHAIR, COURT, DISPOSITION),
    ),
]

GOLDEN = {
    "CC-672.45-1-OWN-MOTION": "power",
    "CC-672.45-1-APPLICATION": "duty",
    "CC-672.45-1.1": "duty",
    "CC-672.46-1": "saving",
    "CC-672.47-3": "duty",
    "CC-672.47-4": "duty",
    "CC-672.48-2-BOARD-REFERRAL": "duty",
    "CC-672.48-2-COURT-VERDICT": "duty",
    "CC-672.49-2": "duty",
}
COMBINATIONS = (
    ("CC-672.46-2", "672.46(1)", "notwithstanding"),
    ("CC-672.47-2", "672.47(1)", "exception"),
    ("CC-672.47-4", "672.47(1)", "notwithstanding"),
    ("CC-672.47-4", "672.47(2)", "notwithstanding"),
    ("CC-672.47-4", "672.47(3)", "notwithstanding"),
    ("CC-672.47-4", "672.64(3)", "subjectTo"),
    ("CC-672.47-5", "672.47(4)", "exception"),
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
        raise ValueError("Incomplete initial-hearings scope")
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
        if set(item["defLinks"]) - external:
            raise ValueError(f"Unresolved definition link for {item['id']}")


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code ss. 672.45–672.49. Claim #1431, statement hash stmt-1ef89170.",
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
        "theorem distinct_transmission_provisions :",
        "  rule_CC_672_45_1_1.provision = \"672.45(1.1)\" ∧",
        "  CcMentalDisorderHearingRecords.rule_CC_672_52_2.provision = \"672.52(2)\" := by decide",
        "",
        "theorem hearing_extension_deadline_bases :",
        '  rule_CC_672_47_2.amounts = [("maximum hearing deadline after verdict, days", ⟨90, 1⟩)] ∧',
        '  rule_CC_672_47_5.amounts = [("maximum hearing deadline after court disposition, days", ⟨90, 1⟩)] := by decide',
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
    print("all bilingual deadlines, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
