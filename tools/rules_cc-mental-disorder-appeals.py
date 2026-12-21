#!/usr/bin/env python3
"""Check and render C-46 ss. 672.72–672.78 for claim #1441."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-appeals"
MODULE = "CcMentalDisorderAppeals"
SCOPE = ("672.72", "672.73", "672.74", "672.75", "672.76", "672.77", "672.78")
REPEALED = ("672.79", "672.8")
VERSION_START = dict.fromkeys(SCOPE + REPEALED, "2003-01-01")
VERSION_START.update(dict.fromkeys(("672.74", *REPEALED), "2006-01-02"))
VERSION_START.update(dict.fromkeys(("672.75", "672.76"), "2014-07-11"))
START_DATE = "{http://justice.gc.ca/lims}inforce-start-date"
DAY_WORDS = {15: (("fifteen days",), ("quinze jours",))}
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
ACCUSED = PART + "ACCUSED"
BOARD = PART + "REVIEW-BOARD"
COURT = PART + "COURT"
DISPOSITION = PART + "DISPOSITION"
PARTY = PART + "PARTY"
PLACEMENT = PART + "PLACEMENT"
PRESCRIBED = PART + "PRESCRIBED"
APPEAL = "CC-2-COURT-OF-APPEAL"
APPEAL_COURT = "the court of appeal"
JUDGE = "a judge of the court of appeal"
CLERK = "the clerk of the court of appeal"
ORIGINATOR = "the court or Review Board"
APPEAL_CONTEXT = (APPEAL, DISPOSITION, PLACEMENT)
BOARD_CONTEXT = (COURT, BOARD, DISPOSITION, PLACEMENT)
JUDGE_CONTEXT = (ACCUSED, APPEAL, DISPOSITION, PLACEMENT)
JUDGE_GATE = (
    "The judge receives an application made under subsection 672.76(1).",
    "The judge is satisfied that the mental condition of the accused justifies the step.",
)
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix(PART).replace("-", "_")
        for term in (ACCUSED, BOARD, COURT, DISPOSITION, PARTY, PLACEMENT, PRESCRIBED)
    },
    "cc-appeals-supreme-court": {APPEAL: "CcAppealsSupremeCourt.rule_CC_2_COURT_OF_APPEAL"},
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
        "672.72(1)", "permission", "a party",
        "A party may appeal a court or Review Board disposition, or a Review Board placement "
        "decision, to the court of appeal of the province in which it was made. A ground may "
        "raise law alone, fact alone, or mixed law and fact.",
        "on any ground of appeal that raises a question of law or fact alone or of mixed law and fact",
        definitions=(PARTY, *APPEAL_CONTEXT, COURT, BOARD),
    ),
    rule(
        "672.72(2)", "duty", "the appellant",
        "Give notice in the manner directed by the applicable rules of court within 15 days "
        "after the day on which the appellant receives a copy of the disposition or placement "
        "decision and the reasons for it, or within any further time directed by the court of "
        "appeal or a judge of that court.",
        "within fifteen days after the day on which the appellant receives a copy",
        limb="NOTICE",
        conditions=("The appellant is appealing a disposition or placement decision. "
                    "The French text expressly identifies the rules of the court of appeal.",),
        definitions=APPEAL_CONTEXT,
        amounts=(("notice of appeal period, days", 15, 1),),
    ),
    rule(
        "672.72(2)", "power", "the court of appeal or a judge of that court",
        "Direct a further time for giving the appellant's notice under subsection 672.72(2).",
        "or within any further time that the court of appeal, or a judge of that court, may direct",
        limb="EXTEND",
        conditions=("The time concerns notice of an appeal against a disposition or placement decision.",),
        definitions=APPEAL_CONTEXT,
    ),
    rule(
        "672.72(3)", "duty", APPEAL_COURT,
        "Hear the appeal in or out of the court's regular sessions as soon as practicable "
        "after the day notice is given, within any period fixed by the court, a judge of that court, "
        "or its rules.",
        "as soon as practicable after the day on which the notice of appeal is given",
        conditions=("Notice of appeal against the disposition or placement decision has been given.",),
        definitions=APPEAL_CONTEXT,
    ),
    rule(
        "672.73(1)", "duty", APPEAL_COURT,
        "Base the appeal on the transcript of the proceedings and any other evidence whose "
        "admission the court finds necessary in the interests of justice. The French text "
        "expressly describes a transcript filed with the court of appeal.",
        "shall be based on a transcript of the proceedings",
        conditions=("The appeal concerns a court or Review Board disposition or a Review Board placement decision.",),
        definitions=(*APPEAL_CONTEXT, COURT, BOARD),
    ),
    rule(
        "672.73(2)", "applicationGate", APPEAL_COURT,
        "Apply subsections 683(1) and (2), with the modifications the circumstances require, "
        "when applying the procedure for admitting additional evidence under section 672.73. "
        "The French text frames incorporation for application of the section as a whole. "
        "Reserve cases that turn on scope beyond the admission of additional evidence.",
        "subsections 683(1) and (2) apply, with such modifications as the circumstances require",
        conditions=("The procedure for admitting additional evidence under section 672.73 is in issue.",),
        definitions=(APPEAL,),
    ),
    rule(
        "672.74(1)", "duty", CLERK,
        "On receiving the notice, inform the originating court or Review Board. Both texts "
        "identify notice about appeals against dispositions or placement decisions. French "
        "expressly identifies the maker of either appealed decision as the recipient. The "
        "English recipient clause identifies the maker of the disposition. Reserve cases turning "
        "on that difference in a placement-only appeal.",
        "shall notify the court or Review Board that made the disposition",
        conditions=("The clerk receives notice of an appeal against a disposition or placement decision.",),
        definitions=(*BOARD_CONTEXT, APPEAL),
    ),
    rule(
        "672.74(2)", "duty", ORIGINATOR,
        "Transmit to the court of appeal the disposition or placement decision copy, all filed "
        "exhibits or copies, and all other hearing material in the sender's possession. Send it "
        "before the appeal is to be heard or within the time the court of appeal or one of its "
        "judges directs. French describes an additional period. Reserve cases that turn on "
        "whether the direction can shorten the default period.",
        "before the time that the appeal is to be heard or within any time",
        limb="TRANSMIT",
        conditions=("The court or Review Board receives notification under subsection 672.74(1).",),
        definitions=(*BOARD_CONTEXT, APPEAL),
    ),
    rule(
        "672.74(2)", "power", "the court of appeal or a judge of that court",
        "Direct the time for transmitting the required appeal record under subsection 672.74(2). "
        "English describes any time directed and French describes an additional period.",
        "within any time that the court of appeal or a judge of that court may direct",
        limb="TIME",
        conditions=("The direction concerns the transmission required under subsection 672.74(2).",),
        definitions=(*BOARD_CONTEXT, APPEAL),
    ),
    rule(
        "672.74(3)", "duty", CLERK,
        "Keep the material referred to in subsection 672.74(2) with the court of appeal records.",
        "shall keep the material referred to in subsection (2) with the records of the court of appeal",
        conditions=("Material is transmitted under subsection 672.74(2).",),
        definitions=(APPEAL,),
    ),
    rule(
        "672.74(4)", "duty", "the appellant",
        "Give both the court of appeal and the respondent a transcript of evidence taken before "
        "the court or Review Board by stenographer or sound recording, certified by the "
        "stenographer or under subsection 540(6), as applicable.",
        "shall provide the court of appeal and the respondent with a transcript",
        conditions=("A stenographer or sound recording apparatus recorded evidence before a court or Review Board.",
                    "Providing the transcript is consistent with court of appeal orders and applicable rules of court."),
        overrides=(edge("exception", "the appellant's transcript duty under subsection 672.74(4)",
                        "Unless it is contrary to an order of the court of appeal or any applicable rules of court",
                        "A contrary order or applicable court rule displaces the appellant's transcript duty."),),
        definitions=(APPEAL, COURT, BOARD),
    ),
    rule(
        "672.74(5)", "saving", APPEAL_COURT,
        "Keep an appeal from being dismissed solely because a person other than the appellant "
        "did not comply with a requirement of section 672.74.",
        "by reason only that a person other than the appellant failed to comply with this section",
        conditions=("The sole ground considered is section 672.74 noncompliance by someone other than the appellant.",),
        overrides=(edge("exception", "the appeal's continuation despite someone else's noncompliance",
                        "shall not be dismissed by the court of appeal by reason only",
                        "Preserves the appeal against dismissal solely for that person's default."),),
        definitions=(APPEAL,),
    ),
    rule(
        "672.75", "definition", "the Act",
        "Filing notice of an appeal against a disposition under section 672.58 suspends the "
        "application of that disposition until the appeal is determined.",
        "The filing of a notice of appeal against a disposition made under section 672.58 suspends",
        conditions=("A notice of appeal against a disposition made under section 672.58 is filed.",
                    "The appeal remains pending."),
        definitions=(DISPOSITION,),
    ),
    rule(
        "672.76(1)", "permission", "a party",
        "Apply to a judge of the court of appeal for an order under section 672.76 about a "
        "disposition or placement decision under appeal.",
        "may apply to a judge of the court of appeal for an order under this section",
        conditions=("The party gives notice to every other party within the prescribed time and in the prescribed manner.",
                    "The disposition or placement decision is under appeal."),
        definitions=(*APPEAL_CONTEXT, PARTY, PRESCRIBED),
    ),
    rule(
        "672.76(2)(a)", "power", JUDGE,
        "By order, direct that the section 672.58 treatment disposition be carried out "
        "while the appeal is pending despite the automatic suspension under section 672.75.",
        "direct that a disposition made under section 672.58 be carried out",
        conditions=(*JUDGE_GATE, "The disposition under section 672.58 is under appeal."),
        overrides=(edge("notwithstanding", "672.75", "despite section 672.75",
                        "The judge's carry-out order displaces the automatic suspension."),),
        definitions=(ACCUSED, APPEAL, DISPOSITION),
    ),
    rule(
        "672.76(2)(a.1)", "power", JUDGE,
        "By order, suspend a paragraph 672.54(a) disposition pending determination of the appeal.",
        "direct that a disposition made under paragraph 672.54(a) be suspended",
        conditions=(*JUDGE_GATE, "The disposition under paragraph 672.54(a) is under appeal."),
        definitions=(ACCUSED, APPEAL, DISPOSITION),
    ),
    rule(
        "672.76(2)(b)", "power", JUDGE,
        "By order, suspend application of an appealed placement decision or paragraph 672.54(b) "
        "or (c) disposition pending determination of the appeal. English expressly gives that "
        "endpoint here. The French paragraph identifies the appealed decision without restating the endpoint.",
        "the application of a placement decision or a disposition made under paragraph 672.54(b) or (c) be suspended",
        conditions=(*JUDGE_GATE, "A placement decision or paragraph 672.54(b) or (c) disposition is under appeal."),
        definitions=JUDGE_CONTEXT,
    ),
    rule(
        "672.76(2)(c)", "power", JUDGE,
        "Make an appropriate substitute disposition for the accused while the appeal is pending, "
        "excluding paragraph 672.54(a) and section 672.58 dispositions.",
        "other than a disposition under paragraph 672.54(a) or section 672.58",
        conditions=(*JUDGE_GATE, "A disposition is suspended under section 672.75 or paragraph 672.76(2)(b)."),
        overrides=(
            edge("exception", "672.54(a)", "other than a disposition under paragraph 672.54(a) or section 672.58",
                 "Neither an absolute discharge nor a treatment disposition is available as a substitute."),
            edge("exception", "672.58", "other than a disposition under paragraph 672.54(a) or section 672.58", ""),
        ),
        definitions=(ACCUSED, APPEAL, DISPOSITION),
    ),
    rule(
        "672.76(2)(d)", "power", JUDGE,
        "Make an appropriate substitute placement decision pending determination of the appeal.",
        "make any other placement decision that is appropriate in the circumstances",
        conditions=(*JUDGE_GATE, "A paragraph 672.76(2)(b) order suspends application of a placement decision."),
        definitions=(ACCUSED, APPEAL, PLACEMENT),
    ),
    rule(
        "672.76(2)(e)", "power", JUDGE,
        "Give any directions the judge considers necessary for expediting the appeal. "
        "The French describes directions necessary for the appeal to be heard.",
        "give any directions that the judge considers necessary for expediting the appeal",
        conditions=JUDGE_GATE,
        definitions=JUDGE_CONTEXT,
    ),
    rule(
        "672.76(3)", "duty", JUDGE,
        "Send a copy of the order to each party without delay.",
        "shall send a copy of the order to each of the parties without delay",
        conditions=("The judge makes an order under section 672.76.",),
        definitions=(APPEAL, PARTY),
    ),
    rule(
        "672.77", "saving", "the Act",
        "During the appeal, maintain the disposition in force immediately before the appealed "
        "disposition or placement decision took effect. If there was no disposition, maintain "
        "any interim release or detention order for the accused that was in force at that point. "
        "Both effects are subject to a disposition under paragraph 672.76(2)(c).",
        "shall be in force pending the determination of the appeal",
        conditions=("Application of the appealed disposition or placement decision is suspended.",),
        overrides=(
            edge("exception", "the immediately prior disposition or interim release or detention order",
                 "shall be in force pending the determination of the appeal",
                 "Preserves the applicable immediately preceding instrument during the appeal."),
            edge("subjectTo", "672.76(2)(c)", "subject to any disposition made under paragraph 672.76(2)(c)",
                 "An operative substitute disposition takes priority over continuation under section 672.77."),
        ),
        definitions=(ACCUSED, DISPOSITION, PLACEMENT),
    ),
    rule(
        "672.78(1)", "power", APPEAL_COURT,
        "Allow the appeal against the disposition or placement decision and set aside an "
        "order made by the court or Review Board if the appeal court considers the decision "
        "unreasonable or unsupported by evidence, based on a wrong decision on law, or marked "
        "by a miscarriage of justice. French describes the legal basis as an error of law.",
        "may allow an appeal against a disposition or placement decision and set aside an order",
        conditions=("The court of appeal is of the stated opinion on at least one of the grounds in paragraphs (a) to (c).",),
        definitions=(*APPEAL_CONTEXT, COURT, BOARD),
    ),
    rule(
        "672.78(2)(a)", "power", APPEAL_COURT,
        "Dismiss the appeal against a disposition or placement decision if the court "
        "considers none of the three grounds in subsection (1) to apply.",
        "that paragraphs (1)(a), (b) and (c) do not apply",
        conditions=("The court is of the opinion that paragraphs 672.78(1)(a), (b) and (c) do not apply.",),
        definitions=APPEAL_CONTEXT,
    ),
    rule(
        "672.78(2)(b)", "power", APPEAL_COURT,
        "Dismiss the appeal where the legal-error ground in paragraph 672.78(1)(b) may "
        "apply but the court finds no substantial wrong or miscarriage of justice.",
        "no substantial wrong or miscarriage of justice has occurred",
        conditions=("Paragraph 672.78(1)(b) may apply.",
                    "The court finds that no substantial wrong or miscarriage of justice has occurred."),
        definitions=APPEAL_CONTEXT,
    ),
    rule(
        "672.78(3)(a)", "power", APPEAL_COURT,
        "After allowing the appeal, make any disposition under section 672.54 or any placement "
        "decision the Review Board could have made.",
        "make any disposition under section 672.54 or any placement decision that the Review Board could have made",
        conditions=("The court of appeal allows the appeal against a disposition or placement decision.",),
        definitions=(*APPEAL_CONTEXT, BOARD),
    ),
    rule(
        "672.78(3)(b)", "power", APPEAL_COURT,
        "After allowing the appeal, refer the matter to the originating court or Review Board "
        "for a whole or partial rehearing under any directions the court of appeal considers appropriate.",
        "refer the matter back to the court or Review Board for re-hearing, in whole or in part",
        conditions=("The court of appeal allows the appeal against a disposition or placement decision.",),
        definitions=(*APPEAL_CONTEXT, COURT, BOARD),
    ),
    rule(
        "672.78(3)(c)", "power", APPEAL_COURT,
        "After allowing the appeal, make any other order that justice requires.",
        "make any other order that justice requires",
        conditions=("The court of appeal allows the appeal against a disposition or placement decision.",),
        definitions=APPEAL_CONTEXT,
    ),
]

COMBINATIONS = (
    ("CC-672.76-2-a", "672.75", "notwithstanding"),
    ("CC-672.77", "672.76(2)(c)", "subjectTo"),
    ("CC-672.76-2-c", "672.54(a)", "exception"),
    ("CC-672.76-2-c", "672.58", "exception"),
)

GOLDEN = {
    "CC-672.72-1": "permission",
    "CC-672.72-2-EXTEND": "power",
    "CC-672.73-2": "applicationGate",
    "CC-672.74-5": "saving",
    "CC-672.75": "definition",
    "CC-672.76-2-a.1": "power",
    "CC-672.76-2-d": "power",
    "CC-672.77": "saving",
    "CC-672.78-2-b": "power",
    "CC-672.78-3-b": "power",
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
    rows = {label: [section for section in all_sections if section.findtext("Label") == label] for label in SCOPE + REPEALED}
    if any(len(matches) != 1 for matches in rows.values()):
        raise ValueError(f"Expected exactly one Body provision per scoped section in {path}")
    body = {label: matches[0] for label, matches in rows.items()}
    for label, section in body.items():
        if section.get(START_DATE) != VERSION_START[label]:
            raise ValueError(f"Unexpected in-force start for Body section {label}")
        if any(subsection.get(START_DATE) != VERSION_START[label] for subsection in section.findall("Subsection")):
            raise ValueError(f"Unexpected subsection version for {label} in {path}")
    for label in REPEALED:
        if not text_of(body[label]).endswith(("s. 26]", "art. 26]")):
            raise ValueError(f"Expected a bilingual repeal notice for {label}")
    if any(section.findtext("Label") in SCOPE + REPEALED
           for section in root.findall(".//Schedule[@id='NifProvs']//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete mental disorder appeal scope")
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
        "-- Criminal Code ss. 672.72–672.78. Claim #1441, statement hash stmt-1ef89170.",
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
        "theorem notice_limit :",
        '  rule_CC_672_72_2_NOTICE.amounts = [("notice of appeal period, days", ⟨15, 1⟩)] := by decide',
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
