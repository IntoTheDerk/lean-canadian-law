#!/usr/bin/env python3
"""Check and render C-46 ss. 672.64–672.71 for claim #1447."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-high-risk-dual-status"
MODULE = "CcMentalDisorderHighRiskDualStatus"
SCOPE = ("672.64", "672.67", "672.68", "672.69", "672.7", "672.71")
VERSION_START = {
    "672.64": "2014-07-11", "672.67": "2006-01-02", "672.68": "2005-04-04",
    "672.69": "2006-01-02", "672.7": "2003-01-01", "672.71": "2003-01-01",
}
START_DATE = "{http://justice.gc.ca/lims}inforce-start-date"
THRESHOLD_WORDS = {
    18: (("18 years",), ("dix-huit ans",)),
    30: (("thirty days", "30 days"), ("trente jours", "30 jours")),
    60: (("sixty days", "60 days"), ("soixante jours", "60 jours")),
}
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
ACCUSED = PART + "ACCUSED"
BOARD = PART + "REVIEW-BOARD"
COURT = PART + "COURT"
DISPOSITION = PART + "DISPOSITION"
DUAL = PART + "DUAL-STATUS"
HOSPITAL = PART + "HOSPITAL"
NCR = PART + "NCR-VERDICT"
HIGH_RISK = PART + "HIGH-RISK"
PLACEMENT = PART + "PLACEMENT"
PERSON = "CC-2-PERSON"
PROSECUTOR = "CC-2-PROSECUTOR"
SERIOUS_INJURY = "CC-672.81-1.3"
MINISTER = "CC-672.68-1"
COURT_ACTOR = "the court"
BOARD_ACTOR = "the Review Board"
APPEALS = "sections 672.72 to 672.78"
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix(PART).replace("-", "_")
        for term in (ACCUSED, BOARD, COURT, DISPOSITION, DUAL, HIGH_RISK, HOSPITAL, NCR, PLACEMENT)
    },
    "cc-appeals-supreme-court": {
        term: "CcAppealsSupremeCourt.rule_" + term.replace("-", "_")
        for term in (PERSON, PROSECUTOR)
    },
    "cc-mental-disorder-disposition-reviews": {
        SERIOUS_INJURY: "CcMentalDisorderDispositionReviews.rule_CC_672_dot_81_1_dot_3",
    },
}
PROVIDERS = (
    "CcMentalDisorderDefinitions", "CcAppealsSupremeCourt",
    "CcMentalDisorderDispositionReviews", "CcMentalDisorderAppeals",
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
        "672.64(1)", "power", COURT_ACTOR,
        "The court may find the accused to be a high-risk accused at the conclusion of a hearing "
        "on a prosecutor's application made before any disposition discharging the accused absolutely. "
        "The accused must have an NCR verdict for a serious personal injury offence as defined in "
        "subsection 672.81(1.3), be at least 18 at the time of the offence, and meet paragraph (a) or (b).",
        "the court may, at the conclusion of a hearing, find the accused to be a high-risk accused",
        conditions=("The prosecutor applied before any disposition discharging the accused absolutely.",
                    "The accused was found not criminally responsible on account of mental disorder "
                    "for a serious personal injury offence as defined in subsection 672.81(1.3).",
                    "The accused was at least 18 when the offence was committed.",
                    "The court is at the conclusion of the hearing and paragraph (a) or (b) is met."),
        definitions=(ACCUSED, COURT, PROSECUTOR, DISPOSITION, NCR, SERIOUS_INJURY, HIGH_RISK),
        amounts=(("minimum age at time of commission, years", 18, 1),),
    ),
    rule(
        "672.64(1)(a)", "applicationGate", COURT_ACTOR,
        "Under subsection (1), the violence ground is satisfied where the court is satisfied that "
        "there is a substantial likelihood the accused will use violence that could endanger another "
        "person's life or safety.",
        "there is a substantial likelihood that the accused will use violence",
        conditions=("The court considers a finding under subsection (1).",
                    "The court is satisfied that there is a substantial likelihood the accused will "
                    "use violence that could endanger another person's life or safety."),
        definitions=(ACCUSED, COURT, PERSON),
    ),
    rule(
        "672.64(1)(b)", "applicationGate", COURT_ACTOR,
        "Under subsection (1), the brutality ground is satisfied where the court considers the "
        "acts constituting the offence so brutal as to indicate a risk of grave physical or "
        "psychological harm to another person.",
        "were of such a brutal nature as to indicate a risk",
        conditions=("The court considers a finding under subsection (1).",
                    "The court considers the acts constituting the offence so brutal as to "
                    "indicate a risk of grave physical or psychological harm to another person."),
        definitions=(COURT, PERSON),
    ),
    rule(
        "672.64(2)", "duty", COURT_ACTOR,
        "When deciding whether to make a high-risk finding, the court must consider all relevant "
        "evidence, including the offence's nature and circumstances, any repetitive behaviour pattern "
        "of which the offence forms part, the accused's current mental condition, their past and "
        "expected treatment course and willingness to follow treatment, and opinions of experts who "
        "examined the accused. The French refers to repetition of acts like the act behind the offence. "
        "Reserve disputes whose result turns on that formulation.",
        "the court shall consider all relevant evidence, including",
        conditions=("The court is deciding whether to make a high-risk finding under subsection (1).",),
        definitions=(ACCUSED, COURT, HIGH_RISK),
    ),
    rule(
        "672.64(3)", "duty", COURT_ACTOR,
        "If the court finds the accused to be a high-risk accused, it must make a disposition "
        "under paragraph 672.54(c), with the hospital-absence restrictions below.",
        "the court shall make a disposition under paragraph 672.54(c)",
        limb="DETENTION",
        conditions=("The court finds that the accused is a high-risk accused.",),
        definitions=(ACCUSED, COURT, DISPOSITION, HIGH_RISK),
    ),
    rule(
        "672.64(3)", "prohibition", COURT_ACTOR,
        "The detention conditions must not permit the high-risk accused to be absent from the "
        "hospital unless its person in charge considers the absence appropriate for medical reasons "
        "or for a purpose necessary for treatment, the accused is escorted by someone that person "
        "authorizes, a structured plan addresses any absence-related risk, and as a result there "
        "is no undue risk to the public. The French describes no unacceptable risk. Reserve any "
        "case that turns on that wording.",
        "the accused’s detention must not be subject to any condition",
        limb="ABSENCE",
        conditions=("The court sets conditions on detention of the accused under subsection (3).",),
        overrides=(edge("exception", "prohibition on detention conditions permitting hospital absence",
                        "would permit the accused to be absent from the hospital unless",
                        "The exception requires all medical or treatment, escort, risk plan and public-risk limits."),),
        definitions=(ACCUSED, COURT, HOSPITAL, PERSON, HIGH_RISK),
    ),
    rule(
        "672.64(4)", "definition", "the Act",
        "A decision against finding the accused to be a high-risk accused is deemed a disposition "
        "for sections 672.72 to 672.78. The French applies those appeal provisions directly.",
        "is deemed to be a disposition for the purpose of sections 672.72 to 672.78",
        conditions=("The court decides against finding the accused to be a high-risk accused.",),
        overrides=(edge("deeming", "decision not to find a high-risk accused as a disposition",
                        "is deemed to be a disposition",
                        "Deems the negative decision a disposition for sections 672.72 to 672.78."),),
        definitions=(ACCUSED, COURT, DISPOSITION, HIGH_RISK),
    ),
    rule(
        "672.64(5)", "definition", "the Act",
        "A finding that the accused is a high-risk accused is a disposition, and sections 672.72 "
        "to 672.78 apply to it.",
        "a finding that an accused is a high-risk accused is a disposition",
        conditions=("The court finds that the accused is a high-risk accused.",),
        overrides=(edge("forGreaterCertainty", APPEALS, "For greater certainty",
                        "Confirms that the positive finding is a disposition and attracts these appeal provisions."),),
        definitions=(ACCUSED, COURT, DISPOSITION, HIGH_RISK),
    ),
    rule(
        "672.67(1)", "applicationGate", "the Act",
        "A new court sentence of imprisonment imposed on an offender who is or thereby becomes "
        "a dual status offender prevails over a prior custodial disposition pending a placement "
        "decision by the Review Board. The French uses peine for the new sentence. Reserve a case "
        "turning on the unqualified French and specific English wording.",
        "that sentence takes precedence over any prior custodial disposition",
        conditions=("A court imposes a sentence of imprisonment on an offender who is or thereby "
                    "becomes a dual status offender.",
                    "A prior custodial disposition exists and the Review Board has yet to make a placement decision."),
        overrides=(edge("exception", "any prior custodial disposition", "takes precedence over any prior custodial disposition",
                        "Gives the new sentence interim priority until a Board placement decision."),),
        definitions=(COURT, DUAL, DISPOSITION, BOARD, PLACEMENT),
    ),
    rule(
        "672.67(2)", "applicationGate", "the Act",
        "A new court custodial disposition for an accused who is or thereby becomes a dual status "
        "offender prevails over a prior imprisonment sentence pending a Review Board placement decision.",
        "the disposition takes precedence over any prior sentence of imprisonment",
        conditions=("A court imposes a custodial disposition on an accused who is or thereby becomes "
                    "a dual status offender.",
                    "A prior imprisonment sentence exists and the Review Board has yet to make a placement decision."),
        overrides=(edge("exception", "any prior sentence of imprisonment",
                        "takes precedence over any prior sentence of imprisonment",
                        "Gives the new disposition interim priority until a Board placement decision."),),
        definitions=(ACCUSED, COURT, DUAL, DISPOSITION, BOARD, PLACEMENT),
    ),
    rule(
        "672.68(1)", "definition", "the Act",
        "In sections 672.68, 672.69 and 672.7, Minister means the Minister of Public Safety and "
        "Emergency Preparedness or the Minister responsible for correctional services of the province "
        "to which the dual status offender may be sent under an imprisonment sentence.",
        "Minister means the Minister of Public Safety and Emergency Preparedness",
        definitions=(DUAL,),
    ),
    rule(
        "672.68(2)", "duty", BOARD_ACTOR,
        "On the Minister's application or on its own motion, the Review Board must decide whether "
        "to place the dual status offender in custody in a hospital or prison, if it considers the "
        "court-ordered place of custody under the imprisonment sentence or custodial disposition "
        "inappropriate for the offender's mental health needs or for safeguarding others' well-being. "
        "The English requires reasonable notice to both the offender and Minister before decision. "
        "The French attaches notice more closely to the own-motion route and qualifies the Minister "
        "recipient with s’il y a lieu. Reserve results turning on that difference.",
        "after giving the offender and the Minister reasonable notice, decide",
        conditions=("The Minister applies or the Review Board acts on its own motion.",
                    "The Review Board considers the existing place of custody under a court sentence "
                    "or custodial disposition inappropriate for the offender's mental health needs or "
                    "for safeguarding others' well-being.",
                    "Reasonable notice is given to the offender and Minister, with the precise bilingual scope reserved."),
        definitions=(MINISTER, BOARD, DUAL, COURT, DISPOSITION, HOSPITAL, PLACEMENT),
    ),
    rule(
        "672.68(3)", "duty", BOARD_ACTOR,
        "In making the placement decision, the Review Board must consider public protection from "
        "dangerous persons, treatment needs and the availability of suitable resources, whether the offender would consent "
        "or is suitable for treatment, submissions by the offender or any other party and written "
        "assessment reports submitted to it, and any other relevant factor. The French links consent "
        "and potential response to treatment with a conjunction. Reserve disputes that turn on that "
        "difference in the required considerations.",
        "In making a placement decision, the Review Board shall take into consideration",
        conditions=("The Review Board is making a placement decision.",),
        definitions=(BOARD, DUAL, PLACEMENT),
    ),
    rule(
        "672.68(4)", "duty", BOARD_ACTOR,
        "The Review Board must make its placement decision as soon as practicable and within 30 days "
        "after receiving the Minister's application or giving subsection (2) notice to the Minister, "
        "unless they agree on a longer period of at most 60 days. The French refers to sending the "
        "subsection (2) notice. Reserve disputes turning on the precise recipient or notice trigger.",
        "unless the Review Board and the Minister agree to a longer period not exceeding sixty days",
        conditions=("The Review Board receives an application from the Minister or gives notice to "
                    "the Minister under subsection (2), subject to the bilingual trigger reservation.",),
        overrides=(edge("exception", "the ordinary 30-day placement-decision limit",
                        "unless the Review Board and the Minister agree to a longer period",
                        "The longer period requires both parties' agreement and may not exceed 60 days."),),
        definitions=(MINISTER, BOARD, PLACEMENT),
        amounts=(("maximum ordinary period, days", 30, 1),
                 ("maximum agreed period, days", 60, 1)),
    ),
    rule(
        "672.68(5)", "duty", "the Minister",
        "The Minister is responsible for supervising and controlling the offender where the offender "
        "is detained in prison under the Review Board's placement decision.",
        "the Minister is responsible for the supervision and control of the offender",
        conditions=("The offender is detained in a prison pursuant to the Board's placement decision.",),
        definitions=(MINISTER, BOARD, DUAL, PLACEMENT),
    ),
    rule(
        "672.69(1)", "permission", "the Minister and the Review Board",
        "The Minister and Review Board are entitled to access the dual status offender who is subject "
        "to a placement decision, for a review of the sentence or disposition imposed.",
        "The Minister and the Review Board are entitled to have access",
        conditions=("A placement decision has been made for the dual status offender.",
                    "The purpose is reviewing the sentence or disposition imposed."),
        definitions=(MINISTER, BOARD, DUAL, PLACEMENT, DISPOSITION),
    ),
    rule(
        "672.69(2)", "duty", BOARD_ACTOR,
        "On application by the Minister or affected dual status offender, the Review Board must "
        "hold a placement review hearing as soon as practicable if satisfied a significant change "
        "in circumstances requires it. The French states satisfaction that a significant change "
        "has occurred. Reserve cases turning on that difference.",
        "where the Review Board is satisfied that a significant change in circumstances requires it",
        conditions=("The Minister or affected dual status offender applies to review the placement decision.",
                    "The Board is satisfied a significant change in circumstances requires the review, "
                    "subject to the precise bilingual wording."),
        definitions=(MINISTER, BOARD, DUAL, PLACEMENT),
    ),
    rule(
        "672.69(3)", "power", BOARD_ACTOR,
        "The Review Board may hold a hearing on its own motion to review a placement decision "
        "after giving reasonable notice to the Minister and the affected dual status offender.",
        "may of its own motion hold a hearing to review a placement decision",
        conditions=("The Review Board acts on its own motion.",
                    "It has given reasonable notice to the Minister and the affected offender."),
        definitions=(MINISTER, BOARD, DUAL, PLACEMENT),
    ),
    rule(
        "672.69(4)", "duty", "the Minister",
        "The Minister must be a party to all proceedings relating to the placement of a dual status offender.",
        "The Minister shall be a party in any proceedings",
        conditions=("Proceedings relate to the placement of a dual status offender.",),
        definitions=(MINISTER, DUAL, PLACEMENT),
    ),
    rule(
        "672.7(1)", "duty", "the Minister or the Review Board intending discharge",
        "If the Minister or Review Board intends to discharge the dual status offender from custody, "
        "the intending authority must give the other written notice stating the time, place and "
        "conditions of discharge.",
        "shall give written notice to the other indicating the time, place and conditions",
        conditions=("The Minister or the Review Board intends to discharge a dual status offender from custody.",),
        definitions=(MINISTER, BOARD, DUAL),
    ),
    rule(
        "672.7(2)", "duty", BOARD_ACTOR,
        "A Review Board that makes a placement decision must issue a warrant of committal of the "
        "accused. The English permits Form 50 while the French directs issuing according to that "
        "form. Reserve the consequence of using a different or deviating form.",
        "shall issue a warrant of committal of the accused, which may be in Form 50",
        conditions=("The Review Board makes a placement decision.",),
        definitions=(ACCUSED, BOARD, PLACEMENT),
    ),
    rule(
        "672.71(1)", "definition", "the Act",
        "Each day of a dual status offender's detention under a placement decision or custodial "
        "disposition counts as a day of service of the imprisonment term. The French also treats "
        "the qualifying detention as service of the sentence.",
        "shall be treated as a day of service of the term of imprisonment",
        limb="SERVICE",
        conditions=("The dual status offender is detained pursuant to a placement decision or custodial disposition.",),
        overrides=(edge("deeming", "each day of qualifying detention as a day of service of the imprisonment term",
                        "shall be treated as a day of service of the term of imprisonment",
                        "Credits each qualifying detention day under the English formulation."),),
        definitions=(DUAL, PLACEMENT, DISPOSITION),
    ),
    rule(
        "672.71(1)", "definition", "the Act",
        "The accused is deemed lawfully confined in prison during qualifying detention of a dual "
        "status offender pursuant to a placement decision or custodial disposition. English adds "
        "for all purposes. Reserve disputes that turn on the precise scope of those words.",
        "shall be deemed, for all purposes, to be lawfully confined in a prison",
        limb="CONFINEMENT",
        conditions=("The dual status offender is detained pursuant to a placement decision or custodial disposition.",),
        overrides=(edge("deeming", "lawful confinement in a prison",
                        "shall be deemed, for all purposes, to be lawfully confined in a prison",
                        "The confinement deeming is separate from crediting days of service."),),
        definitions=(ACCUSED, DUAL, PLACEMENT, DISPOSITION),
    ),
    rule(
        "672.71(2)", "applicationGate", "the Act",
        "When a dual status offender is convicted of the offence or discharged on probation conditions "
        "under section 730, and receives no imprisonment sentence for that offence, the English text "
        "brings the custodial disposition into "
        "force and gives it priority over any probation order for the offence despite subsection "
        "732.2(1). The French gives that effect to the placement order. Reserve the operative outcome "
        "in a case that turns on which of these distinct instruments is in issue.",
        "notwithstanding subsection 732.2(1), takes precedence over any probation order",
        conditions=("The dual status offender is convicted or discharged on conditions in a probation order "
                    "under section 730 respecting an offence, without being sentenced to imprisonment.",
                    "The exact instrument gaining priority is subject to the stated bilingual reservation."),
        overrides=(edge("notwithstanding", "732.2(1)", "notwithstanding subsection 732.2(1)",
                        "The priority over offence-related probation is express, with the two texts' "
                        "identification of the activating instrument reserved."),),
        definitions=(ACCUSED, DUAL, DISPOSITION, PLACEMENT),
    ),
]

GOLDEN = {
    "CC-672.64-1": "power", "CC-672.64-3-DETENTION": "duty", "CC-672.64-3-ABSENCE": "prohibition",
    "CC-672.68-1": "definition", "CC-672.68-2": "duty", "CC-672.69-3": "power",
    "CC-672.7-2": "duty", "CC-672.71-1-SERVICE": "definition", "CC-672.71-2": "applicationGate",
}
COMBINATIONS = (
    ("CC-672.64-4", "decision not to find a high-risk accused as a disposition", "deeming"),
    ("CC-672.64-5", APPEALS, "forGreaterCertainty"),
    ("CC-672.67-1", "any prior custodial disposition", "exception"),
    ("CC-672.67-2", "any prior sentence of imprisonment", "exception"),
    ("CC-672.68-4", "the ordinary 30-day placement-decision limit", "exception"),
    ("CC-672.71-2", "732.2(1)", "notwithstanding"),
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
    missing = [section for section in all_sections if section.findtext("Label") in
               ("672.65 and 672.66", "672.65 et 672.66")]
    if (len(missing) != 1 or any(section.findtext("Label") in ("672.65", "672.66") for section in all_sections)
            or not any(marker in text_of(missing[0]) for marker in ("[No sections", "[Pas d’articles"))):
        raise ValueError(f"Unexpected 672.65–672.66 body coverage in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete high-risk and dual-status scope")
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
        for _, amount, denominator in item["amounts"]:
            if denominator != 1 or any(
                not any(word in text_of(element) for word in alternatives)
                for element, alternatives in zip(elements, THRESHOLD_WORDS[amount])
            ):
                raise ValueError(f"Threshold missing from its active bilingual provision: {item['id']}")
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
        "-- Criminal Code ss. 672.64–672.71. Claim #1447, statement hash stmt-1ef89170.",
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
        "theorem incorporates_serious_personal_injury_offence :",
        "  rule_CC_672_64_1.defLinks.contains CcMentalDisorderDispositionReviews.rule_CC_672_dot_81_1_dot_3.id = true := by decide",
        "",
        "theorem linked_appeal_range :",
        '  CcMentalDisorderAppeals.sectionLabels.contains "672.72" = true ∧',
        '  CcMentalDisorderAppeals.sectionLabels.contains "672.78" = true := by decide',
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
    print("all bilingual thresholds, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
