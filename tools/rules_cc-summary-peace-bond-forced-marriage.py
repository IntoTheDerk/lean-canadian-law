#!/usr/bin/env python3
"""Generate the Part XXVII forced-marriage peace-bond rules under claim #1754."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-summary-peace-bond-forced-marriage"
MODULE = "CcSummaryPeaceBondForcedMarriage"
SCOPE = ("810.02",)
LIMS = "{http://justice.gc.ca/lims}"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
PINS = (
    ("eng/acts/C-46.xml", "acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518"),
    ("fra/lois/C-46.xml", "b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"),
)
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"

def rule(provision, kind, actor, statement, quote, *, limb=None, conditions=(), definitions=(), overrides=(), amounts=()):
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


INFO = "CC-785-INFORMATION"
INFORMANT = "CC-785-INFORMANT"
ORDER = "CC-785-ORDER"
PERSON = "CC-2-PERSON"
JUDGE = "CC-2-PROVINCIAL-COURT-JUDGE"
PROVIDERS = ("CcSummaryConvictionCommencement", "CcAppealsSupremeCourt")
EXTERNAL = {
    "cc-summary-conviction-commencement-rules.json": {
        link: f"CcSummaryConvictionCommencement.rule_{link.replace('-', '_')}.id"
        for link in (INFO, INFORMANT, ORDER)
    },
    "cc-appeals-supreme-court-rules.json": {
        link: f"CcAppealsSupremeCourt.rule_{link.replace('-', '_')}.id"
        for link in (PERSON, JUDGE)
    },
}
REFERENCED_RULES = {
    "cc-sexual-offences-rules.json": {"CC-273.3-1-D"},
    "cc-conjugal-marriage-rules.json": {"CC-293.1", "CC-293.2"},
    "cc-summary-conviction-commencement-rules.json": {"CC-786-1", "CC-788-1", "CC-790-1"},
    "cc-summary-recognizance-administration-rules.json": {"CC-811"},
}
BENCH = "the provincial court judge"
HEARING = "The parties appear before the provincial court judge under section 810.02."
FEAR = "The hearing judge is satisfied by the evidence adduced that the informant has reasonable grounds for the fear referred to in subsection 810.02(1)."
PRIOR = "The same judge is also satisfied that the defendant was previously convicted of an offence under paragraph 273.3(1)(d) or section 293.1 or 293.2."
FRAMING = "The judge is deciding what conditions to include in a recognizance under section 810.02."
STANDARD = "The proposed condition is reasonable and the judge considers it desirable to secure the defendant’s good conduct."
TRAVEL_DOCUMENT_CONTROL = "The passport or other travel document is in the defendant’s possession or control."
NON_ENTRY = "The defendant fails or refuses to enter into the ordered recognizance."
NON_ENTRY_ROUTE = (
    "External YCJA subsection 14(2): this Code committal route applies where the statutory young-person sanctions "
    "route does not govern the defendant."
)
YOUTH_FORUM = (
    "External applicability: YCJA subsection 14(2) gives the youth justice court exclusive jurisdiction for an "
    "order against a young person and applies that Act with necessary modifications. Sections 2 and 13 supply "
    "the applicable meaning and court designation. That forum is recorded in prose."
)
POSSESSION_LIST = (
    "firearms, cross-bows, prohibited weapons, restricted weapons, prohibited devices, firearm parts, "
    "ammunition, prohibited ammunition and explosive substances"
)
FIREARM_FINDING = "The judge finds the listed possession prohibition desirable for the safety of the defendant or another person."
FIREARM_CONDITION = "The judge adds a condition described in subsection 810.02(7) to the recognizance."
NARROW_CONDITION = "except in accordance with any specified conditions that the judge considers necessary"
WRITTEN_PERMISSION = "unless written permission to leave that area is obtained from the provincial court judge"
VARIATION = "The informant or defendant makes an application to vary a condition fixed in the section 810.02 recognizance."


def exception(target, words, note=""):
    return {"kind": "exception", "target": target, "words": words, "note": note}


def optional(paragraph, action, quote, *, limb=None, conditions=(), definitions=(JUDGE, ORDER), overrides=()):
    return rule(f"810.02(6)({paragraph})", "power", BENCH, action, quote, limb=limb,
                conditions=(FRAMING, STANDARD, *conditions), definitions=definitions, overrides=overrides)


DATA = [
    rule("810.02(1)", "permission", "a person who fears the referred offence",
         "A person who reasonably fears that another person will commit the offence referred to in paragraph "
         "273.3(1)(d), involving removal from Canada for a referred marriage offence, may lay an information "
         "before a provincial court judge.",
         "paragraph 273.3(1)(d) or section 293.1 or 293.2",
         limb="REMOVAL", conditions=("The person fears on reasonable grounds that another person will commit the offence under paragraph 273.3(1)(d).",),
         definitions=(PERSON, INFO, JUDGE)),
    rule("810.02(1)", "permission", "a person who fears the referred offence",
         "A person who reasonably fears that another person will commit the forced-marriage offence under section "
         "293.1 may lay an information before a provincial court judge.",
         "or section 293.1 or 293.2 may lay an information",
         limb="FORCED", conditions=("The person fears on reasonable grounds that another person will commit the offence under section 293.1.",),
         definitions=(PERSON, INFO, JUDGE)),
    rule("810.02(1)", "permission", "a person who fears the referred offence",
         "A person who reasonably fears that another person will commit the marriage-under-16 offence under section "
         "293.2 may lay an information before a provincial court judge.",
         "section 293.1 or 293.2 may lay an information before a provincial court judge",
         limb="UNDER16", conditions=("The person fears on reasonable grounds that another person will commit the offence under section 293.2.",),
         definitions=(PERSON, INFO, JUDGE)),
    rule("810.02(2)", "power", "the judge who receives the information",
         "The judge receiving the information may cause the parties to appear before a provincial court judge. "
         "The reach of particular compulsory process, arrest or pre-hearing release remains outside this record.",
         "may cause the parties to appear before a provincial court judge",
         conditions=("The judge receives the information laid under subsection 810.02(1).",),
         definitions=(INFO, JUDGE)),
    rule("810.02(3)", "power", BENCH,
         "On the required evidentiary finding, the provincial court judge hearing the parties may order the "
         "defendant to enter into a recognizance to keep the peace and be of good behaviour for at most twelve months. "
         f"{YOUTH_FORUM}",
         "to keep the peace and be of good behaviour for a period of not more than 12 months",
         conditions=(HEARING, FEAR), definitions=(INFORMANT, JUDGE, ORDER),
         amounts=(("ordinary recognizance maximum months", 12, 1),)),
    rule("810.02(4)", "power", BENCH,
         "With the same evidentiary finding and the additional finding of a prior conviction for any of the "
         "three referred offences, the judge may order a recognizance for at most two years. "
         f"{YOUTH_FORUM}",
         "for a period of not more than two years",
         conditions=(HEARING, FEAR, PRIOR), definitions=(INFORMANT, JUDGE, ORDER),
         amounts=(("extended recognizance maximum years", 2, 1),),
         overrides=(exception("810.02(3)", "However, if the provincial court judge is also satisfied",
                              "The additional listed prior conviction finding permits the two-year ceiling."),)),
    rule("810.02(5)", "power", BENCH,
         "Under subsection 810.02(5), the judge may commit the defendant to prison for up to twelve months when "
         "the defendant fails or refuses to enter the ordered recognizance. External applicability: for a defendant "
         "who is a young person under the YCJA, subsection 14(2) directs the youth justice court to the sanctions "
         "in subsection 42(2), with a thirty-day maximum for a paragraph 42(2)(n) custody and supervision order. "
         "That separate regime is recorded in prose. The Code section 811 breach offence concerns a later stage "
         "after entry into a recognizance.",
         "may commit the defendant to prison for a term not exceeding 12 months",
         conditions=("The judge orders the defendant to enter the section 810.02 recognizance.", NON_ENTRY, NON_ENTRY_ROUTE),
         definitions=(JUDGE, ORDER), amounts=(("adult non-entry committal maximum months", 12, 1),)),
    rule("810.02(6)", "power", BENCH,
         "The judge may add any reasonable conditions the judge considers desirable to secure the defendant’s "
         "good conduct to the section 810.02 recognizance. The listed conditions are examples.",
         "may add any reasonable conditions to the recognizance that the judge considers desirable to secure the good conduct of the defendant",
         conditions=(FRAMING, STANDARD), definitions=(JUDGE, ORDER)),
    optional("a", "The judge may prohibit the defendant from making agreements or arrangements for the marriage "
             "of the person in respect of whom the offence is feared, whether the marriage is in Canada or outside it.",
             "making agreements or arrangements for the marriage, whether in or outside Canada",
             definitions=(JUDGE, ORDER, PERSON)),
    optional("b", "The judge may prohibit the defendant from taking steps to cause the person in respect of whom "
             "the offence is feared to leave the court’s jurisdiction.",
             "to leave the jurisdiction of the court", definitions=(JUDGE, ORDER, PERSON)),
    optional("c", "The judge may require the defendant to deposit in the specified manner any passport or other "
             "travel document in the defendant’s possession or control. The English reads whether or not it is in "
             "the defendant’s name or another specified person’s name. The French describes a document issued in the "
             "defendant’s name or the name of another person identified in the recognizance. The application to "
             "documents in the name of an unnamed third person is reserved.",
             "whether or not such passport or document is in their name or in the name of any other specified person",
             conditions=(TRAVEL_DOCUMENT_CONTROL,), definitions=(JUDGE, ORDER, PERSON)),
    optional("d", "The judge may prohibit the defendant from communicating directly or indirectly with a person "
             "specified in the recognizance, subject to any specified conditions the judge considers necessary.",
             "prohibit the defendant from communicating, directly or indirectly, with any specified person",
             limb="CONTACT", definitions=(JUDGE, ORDER, PERSON),
             overrides=(exception("the communication restriction in the recognizance", NARROW_CONDITION,
                                  "The exception qualifies the operation of a condition once imposed."),)),
    optional("d", "The judge may require the defendant to refrain from going to a place specified in the "
             "recognizance, subject to any specified conditions the judge considers necessary.",
             "refrain from going to any specified place", limb="PLACE",
             overrides=(exception("the place restriction in the recognizance", NARROW_CONDITION,
                                  "The exception qualifies the operation of a condition once imposed."),)),
    optional("e", "The judge may require the defendant to participate in a treatment program, including a family "
             "violence counselling program.",
             "participate in a treatment program, including a family violence counselling program"),
    optional("f", "The judge may require the defendant to remain in a specified geographic area. A defendant "
             "subject to that condition may leave it with the written permission of the provincial court judge.",
             "remain within a specified geographic area",
             overrides=(exception("the geographic-area restriction in the recognizance", WRITTEN_PERMISSION,
                                  "Written permission qualifies a restriction once imposed."),)),
    optional("g", "The judge may require the defendant to return to and remain at their residence at specified times.",
             "return to and remain at their place of residence at specified times"),
    rule("810.02(7)", "duty", BENCH,
         f"When framing the recognizance, the judge must address whether the safety of the defendant or someone "
         f"else makes it desirable to prohibit possession of any one or more of these classes, including all of "
         f"them: {POSSESSION_LIST}. English says the judge shall consider whether it is desirable. French says the "
         "judge must decide whether it is desirable. This assessment precedes the conditional duty to add the "
         "prohibition and specify its period. This list applies from September 1, 2024. The earlier version did not list "
         "firearm parts separately. Code section 2 defines firearm and explosive substance. Section 2.1 adopts the "
         "subsection 84(1) meanings for the other seven listed terms across the Code. Those external definitions "
         "and the classification of particular things remain unencoded here.",
         "shall consider whether it is desirable, in the interests of the defendant’s safety or that of any other person",
         limb="CONSIDER", conditions=(FRAMING,), definitions=(JUDGE, ORDER, PERSON)),
    rule("810.02(7)", "duty", BENCH,
         "When the judge finds the subsection 810.02(7) safety-based possession prohibition desirable, the judge "
         "must add that condition to the recognizance and specify its period.",
         "shall add that condition to the recognizance and specify the period during which the condition applies",
         limb="ADD", conditions=(FRAMING, FIREARM_FINDING), definitions=(JUDGE, ORDER)),
    rule("810.02(8)", "duty", BENCH,
         "After adding a subsection 810.02(7) condition, the judge must specify in the recognizance how the "
         "things referred to in subsection (7) and in the defendant’s possession are to be surrendered, disposed "
         "of, detained, stored or dealt with. The French directs the recognizance to set out the manner of "
         "surrender, detention, storage or disposal in that same judicial setting. The English adds an express "
         "general handling alternative. Outcomes depending on that difference are reserved. The referenced "
         "object definitions come from section 2 and sections 2.1 and 84(1) as identified under subsection (7).",
         "that are in the defendant’s possession are to be surrendered, disposed of, detained, stored or dealt with",
         limb="THINGS", conditions=(FIREARM_CONDITION,), definitions=(JUDGE, ORDER)),
    rule("810.02(8)", "duty", BENCH,
         "After adding a subsection 810.02(7) condition, the judge must specify in the recognizance how the "
         "authorizations, licences and registration certificates held by the defendant are to be surrendered. "
         "The French directs the recognizance to set out how to surrender those instruments for which the "
         "defendant is the holder. The same subsection (7) judicial setting applies. Where used in relation to "
         "the terms listed in section 2.1, these instruments take their subsection 84(1) meaning and are issued "
         "under the Firearms Act. Those external definitions are unencoded here.",
         "how the authorizations, licences and registration certificates that are held by the defendant are to be surrendered",
         limb="DOCUMENTS", conditions=(FIREARM_CONDITION,), definitions=(JUDGE, ORDER)),
    rule("810.02(9)", "power", "a provincial court judge",
         "A provincial court judge may vary a fixed condition of the recognizance on application by the informant "
         "or defendant. The subsection does not require the original judge to hear the application.",
         "on application of the informant or the defendant, vary the conditions fixed in the recognizance",
         conditions=(VARIATION,), definitions=(INFORMANT, JUDGE, ORDER)),
]

COMBINATIONS = (
    ("CC-810.02-4", "810.02(3)", "exception"),
    ("CC-810.02-6-f", "the geographic-area restriction in the recognizance", "exception"),
)
GOLDEN_KINDS = {
    "CC-810.02-1-REMOVAL": "permission",
    "CC-810.02-1-FORCED": "permission",
    "CC-810.02-1-UNDER16": "permission",
    "CC-810.02-5": "power",
    "CC-810.02-7-CONSIDER": "duty",
}
GOLDEN_CONDITIONS = (
    ("merits_evidence", "CC-810.02-3", FEAR),
    ("extension_retains_evidence", "CC-810.02-4", FEAR),
    ("extension_needs_prior", "CC-810.02-4", PRIOR),
    ("non_entry_gate", "CC-810.02-5", NON_ENTRY),
    ("non_entry_external_route", "CC-810.02-5", NON_ENTRY_ROUTE),
    ("passport_scope", "CC-810.02-6-c", FRAMING),
    ("passport_possession_or_control", "CC-810.02-6-c", TRAVEL_DOCUMENT_CONTROL),
    ("geographic_standard", "CC-810.02-6-f", STANDARD),
    ("weapons_positive_decision", "CC-810.02-7-ADD", FIREARM_FINDING),
    ("things_disposition_gate", "CC-810.02-8-THINGS", FIREARM_CONDITION),
    ("documents_surrender_gate", "CC-810.02-8-DOCUMENTS", FIREARM_CONDITION),
    ("variation_requires_application", "CC-810.02-9", VARIATION),
)


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)


def lean_strings(values):
    return "[" + ", ".join(map(lean_str, values)) + "]"


def operative(element):
    """Return normalized provision text, omitting marginal and editorial material."""
    if element.tag in {"Label", "MarginalNote", "HistoricalNote"}:
        return ""
    text = [element.text or ""]
    for child in element:
        text.extend((operative(child), child.tail or ""))
    return "".join(text)


def text_of(element):
    return " ".join(operative(element).split())


def provision_node(source, provision):
    section = provision.partition("(")[0]
    node = source[section]
    for subdivision in re.findall(r"\(([a-zA-Z0-9.]+)\)", provision[len(section):]):
        child = find_labelled(node, subdivision)
        if child is None:
            raise ValueError(f"Missing official designation {provision}")
        node = child
    return node


def load_body(relative, digest):
    raw = (SOURCE / relative).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"Unexpected bilingual source digest for {relative}")
    root = ElementTree.fromstring(raw)
    if (root.get(LIMS + "pit-date"), root.get(LIMS + "current-date")) != ("2026-07-18", "2026-07-21"):
        raise ValueError(f"Unexpected source dates for {relative}")
    body = {node.findtext("Label"): node for node in root.findall("Body/Section")
            if node.findtext("Label") in SCOPE}
    if set(body) != set(SCOPE):
        raise ValueError(f"Incomplete active Part XXVII scope in {relative}")
    return body


def designations(body):
    labels = set()
    for section, node in body.items():
        for subsection in node.findall("Subsection"):
            name = section + subsection.findtext("Label")
            if subsection.find(".//Repealed") is not None:
                raise ValueError(f"Unexpected repeal in {name}")
            labels.add(name)
            for paragraph in subsection.findall("Paragraph"):
                labels.add(f"{name}({paragraph.findtext('Label').strip('().')})")
    return labels


def check():
    english, french = [load_body(*pin) for pin in PINS]
    bilingual_inventory = designations(english)
    if len(bilingual_inventory) != 16:
        raise ValueError("Expected nine subsections and seven lettered conditions")
    if designations(french) != bilingual_inventory or {item["provision"] for item in DATA} != bilingual_inventory:
        raise ValueError("The draft must cover every paired English and French designation")
    for source in (english, french):
        for designation in sorted(bilingual_inventory):
            expected_date = "2024-09-01" if designation == "810.02(7)" else "2015-07-17"
            node = provision_node(source, designation)
            if node.get(LIMS + "inforce-start-date") != expected_date:
                raise ValueError(f"Unexpected commencement date in {designation}")
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete operative scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    available = {item["id"] for item in DATA if item["kind"] == "definition"}
    for export, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / export).read_text(encoding="utf-8"))
        if not links.keys() <= {item["id"] for item in records if item["kind"] == "definition"}:
            raise ValueError(f"Missing linked definition in {export}")
        available.update(links)
    for export, referenced in REFERENCED_RULES.items():
        records = json.loads((ROOT / "results" / export).read_text(encoding="utf-8"))
        if not referenced <= {item["id"] for item in records}:
            raise ValueError(f"Missing referenced rules in {export}")
    for item in DATA:
        en_node = provision_node(english, item["provision"])
        if not text_of(provision_node(french, item["provision"])):
            raise ValueError(f"Missing French text for {item['id']}")
        operative = text_of(en_node)
        if item["quote"] not in operative:
            raise ValueError(f"Quote missing from its active English provision: {item['id']}")
        for override in item["overrides"]:
            if override["words"] not in operative:
                raise ValueError(f"Override words missing from active English provision: {item['id']}")
            override["targetEncoded"] = override["kind"] != "deeming" and override["target"] in provisions
        if set(item["defLinks"]) - available:
            raise ValueError(f"Unresolved definition link for {item['id']}")


LIFTED = {
    "CC-810.02-1-REMOVAL": ".layInformation .removalFromCanada",
    "CC-810.02-1-FORCED": ".layInformation .forcedMarriage",
    "CC-810.02-1-UNDER16": ".layInformation .marriageUnderSixteen",
    "CC-810.02-2": ".causeAppearance",
    "CC-810.02-3": ".recognizance",
    "CC-810.02-4": ".extendedRecognizance",
    "CC-810.02-5": ".committal",
    "CC-810.02-6": ".optionalCondition",
    "CC-810.02-6-a": ".optionalCondition",
    "CC-810.02-6-b": ".optionalCondition",
    "CC-810.02-6-c": ".travelDocumentDeposit",
    "CC-810.02-6-d-CONTACT": ".optionalCondition",
    "CC-810.02-6-d-PLACE": ".optionalCondition",
    "CC-810.02-6-e": ".optionalCondition",
    "CC-810.02-6-f": ".optionalCondition",
    "CC-810.02-6-g": ".optionalCondition",
    "CC-810.02-7-CONSIDER": ".considerPossessionProhibition",
    "CC-810.02-7-ADD": ".addPossessionProhibition",
    "CC-810.02-8-THINGS": ".specifySurrender",
    "CC-810.02-8-DOCUMENTS": ".specifySurrender",
    "CC-810.02-9": ".varyCondition",
}

HEARING = "partiesAppearedForHearing := true, hearingJudgeSatisfiedOfReasonableGrounds := true"
SETTING = "settingRecognizanceConditions := true"
OPTIONAL = f"{SETTING}, proposedConditionReasonable := true, desirableForGoodConduct := true"
REFUSAL = "recognizanceOrdered := true, recognizanceEntry := some .refusedToEnter"
CODE_COMMITTAL = f"{REFUSAL}, youngPersonSanctionsRouteDoesNotGovern := true"

WITNESSES = {
    "layInformation .removalFromCanada": ("reasonablyFearedOffences := [.removalFromCanada]", "reasonablyFearedOffences := [.forcedMarriage]"),
    "layInformation .forcedMarriage": ("reasonablyFearedOffences := [.forcedMarriage]", "reasonablyFearedOffences := [.marriageUnderSixteen]"),
    "layInformation .marriageUnderSixteen": ("reasonablyFearedOffences := [.marriageUnderSixteen]", "reasonablyFearedOffences := [.removalFromCanada]"),
    "causeAppearance": ("informationUnder81002Received := true", ""),
    "recognizance": (HEARING, "partiesAppearedForHearing := true"),
    "extendedRecognizance": (f"{HEARING}, priorConvictionFound := some .forcedMarriage", HEARING),
    "committal": (CODE_COMMITTAL, REFUSAL),
    "optionalCondition": (OPTIONAL, f"{SETTING}, desirableForGoodConduct := true"),
    "travelDocumentDeposit": (f"{OPTIONAL}, travelDocumentInPossessionOrControl := true", OPTIONAL),
    "considerPossessionProhibition": (SETTING, "prohibitionDesirableForSafety := true"),
    "addPossessionProhibition": (f"{SETTING}, prohibitionDesirableForSafety := true", SETTING),
    "specifySurrender": ("possessionProhibitionAddedUnder81002 := true", f"{SETTING}, prohibitionDesirableForSafety := true"),
    "varyCondition": ("applicationToVaryFixedCondition := true, variationApplicant := some .informant",
                      "applicationToVaryFixedCondition := true, variationApplicant := some .other"),
}


def lift_witnesses():
    lines = ["", "theorem all_conditional_rules_lifted :",
             "    rules.all (fun r => r.forcedMarriageBondCond.isSome == !r.conditions.isEmpty) = true := by decide"]
    for gate, (positive, negative) in WITNESSES.items():
        name = gate.replace(" .", "_")
        for suffix, facts, expected in (("applies", positive, "true"), ("blocked", negative, "false")):
            lines.extend([
                "",
                f"theorem lift_{name}_{suffix} :",
                f"    ForcedMarriageBondCond.eval {{ {facts} }} (.{gate}) = {expected} := by decide",
            ])
    lines.extend([
        "",
        "theorem lift_recognizance_duration_ceiling :",
        f"    ForcedMarriageBondCase.recognizanceMaximumMonths {{ {HEARING} }} = some 12 ∧",
        "    ForcedMarriageBondCase.recognizanceMaximumMonths",
        f"      {{ {HEARING},",
        "        priorConvictionFound := some .marriageUnderSixteen } = some 24 ∧",
        "    ForcedMarriageBondCase.recognizanceMaximumMonths",
        "      { priorConvictionFound := some .forcedMarriage } = none := by decide",
        "",
        "theorem lift_committal_duration_ceiling :",
        f"    ForcedMarriageBondCase.committalMaximumMonths {{ {CODE_COMMITTAL} }} = some 12 ∧",
        f"    ForcedMarriageBondCase.committalMaximumMonths {{ {REFUSAL} }} = none ∧",
        "    ForcedMarriageBondCase.committalMaximumMonths",
        "      { recognizanceOrdered := true,",
        "        recognizanceEntry := some .entered, youngPersonSanctionsRouteDoesNotGovern := true } = none := by decide",
        "",
        "theorem lift_alternative_committal_and_variation :",
        "    ForcedMarriageBondCond.committal.eval",
        "      { recognizanceOrdered := true,",
        "        recognizanceEntry := some .failedToEnter, youngPersonSanctionsRouteDoesNotGovern := true } = true ∧",
        "    ForcedMarriageBondCond.varyCondition.eval",
        "      { applicationToVaryFixedCondition := true, variationApplicant := some .defendant } = true := by decide",
        "",
        "theorem lift_common_travel_document_scope :",
        "    ForcedMarriageBondCase.travelDocumentInCommonScope",
        f"      {{ {OPTIONAL},",
        "        travelDocumentInPossessionOrControl := true,",
        "        travelDocumentNamesDefendantOrPersonSpecifiedInRecognizance := true } = true ∧",
        "    ForcedMarriageBondCase.travelDocumentInCommonScope",
        f"      {{ {OPTIONAL},",
        "        travelDocumentInPossessionOrControl := true } = false := by decide",
    ])
    return lines


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code Part XXVII, s. 810.02. Retained claim #1754, statement hash stmt-34039b28.",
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
        if gate := item.get("forcedMarriageBondCond"):
            lines.append(f"    forcedMarriageBondCond := some ({gate}),")
        edges = [
            f"{{ kind := .{edge['kind']}, target := {lean_str(edge['target'])}, "
            f"targetEncoded := {str(edge['targetEncoded']).lower()}, words := {lean_str(edge['words'])}, "
            f"note := {lean_str(edge['note'])} }}"
            for edge in item["overrides"]
        ]
        amounts = ", ".join(
            f"({lean_str(label)}, ⟨{numerator}, {denominator}⟩)"
            for label, numerator, denominator in item["amounts"]
        )
        lines.extend([
            f"    amounts := [{amounts}],",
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

    for index, (rid, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(f"theorem combo_{index} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide")
    for rid, kind in GOLDEN_KINDS.items():
        name = lean_id(rid)
        lines.append(f"theorem golden_{name} : {name}.kind = .{kind} := by decide")

    for label, rid, condition in GOLDEN_CONDITIONS:
        lines.append(
            f"theorem golden_{label} : {lean_str(condition)} ∈ {lean_id(rid)}.conditions := by decide"
        )

    lines.extend(lift_witnesses())
    lines.extend([
        "",
        f"end CaLaw.Rules.{MODULE}",
        "",
    ])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    check()
    if set(LIFTED) != {r["id"] for r in DATA if r["conditions"]}:
        raise ValueError("Typed applicability coverage does not match the conditional rules")
    for r in DATA:
        r["forcedMarriageBondCond"] = LIFTED[r["id"]]
    render()
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [override for item in DATA for override in item["overrides"]]
    kinds = dict(sorted(Counter(item["kind"] for item in DATA).items()))
    print(f"C-46 {BLOCK}: {len(DATA)} rules {kinds}; {len(edges)} edges with "
          f"{sum(override['targetEncoded'] for override in edges)} internal; "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combination and {len(GOLDEN_KINDS) + len(GOLDEN_CONDITIONS)} Lean golden checks")
    print("all bilingual designation, commencement, repeal, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
