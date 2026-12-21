#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 428–430 (retained claim #1450)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]


BLOCK = "cc-mischief-general"
MODULE = "CcMischiefGeneral"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("428", "429", "430")
SOURCE_DATES = ("2003-01-01", "2018-12-13", "2017-12-12")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"

PROPERTY = "CC-428"
PROTECTED_PROPERTY = "CC-430-4.101"
DATA_MEANING = "CC-430-8"
PERSON = "CC-2-PERSON"
IDENTIFIABLE_GROUP = "CC-318-4"
IMPORTED_DATA = "CC-342.1-2-CDATA"
EXTERNAL_DEFINITIONS = {
    "cc-appeals-supreme-court": {PERSON},
    "cc-hate-conversion-therapy": {IDENTIFIABLE_GROUP},
    "cc-theft-devices-misappropriation": {IMPORTED_DATA},
}


def rule(provision, kind, actor, statement, quote, *, suffix="", conditions=(), overrides=(), definitions=()):
    return {
        "id": "CC-" + provision.replace("(", "-").replace(")", "") + suffix,
        "provision": provision,
        "section": provision.split("(")[0],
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


COURT = "the court determining guilt or imposing punishment"
GUILT_COURT = "the court determining guilt"
PERSON_ACTOR = "every person"
WILFUL = "The person acts wilfully."
PART_XI = "The issue arises under Part XI of the Criminal Code."
DAMAGING_OFFENCE = "The provision in issue makes it an offence to destroy or damage something."
CAUSES_DAMAGE = "The person caused the destruction or damage."
HIGH_VALUE = "The mischief concerns a testamentary instrument or property worth more than $5,000."
OTHER_PROPERTY = "The mischief concerns property that is not a testamentary instrument and is worth $5,000 or less."
INDICTMENT = "The offence is prosecuted by indictment."
SUMMARY = "The offence is prosecuted by summary conviction."
MEMORIAL = (
    "The mischief concerns a building or structure, or part of it, primarily serving as a monument "
    "to people who died because of a war, including a war memorial or cenotaph, an associated "
    "commemorative object in or on the grounds of that building or structure, or a cemetery."
)
HATE_MOTIVE = (
    "The mischief is motivated by bias, prejudice or hate based on colour, race, religion, national "
    "or ethnic origin, age, sex, sexual orientation, gender identity or expression, or mental or physical disability."
)
PROTECTED = "The mischief concerns property described in one of paragraphs 430(4.101)(a) to (d)."
CULTURAL = "The mischief concerns cultural property as defined by Article 1 of the 1954 Hague Convention in the schedule to the Cultural Property Export and Import Act."
COMPUTER_MISCHIEF = "The mischief concerns computer data within subsection 430(8)."
LIKELY = (
    "The person wilfully acts or wilfully omits an act they have a duty to perform, and the act or omission "
    "is likely to constitute mischief causing actual danger to life, or mischief in relation to property or computer data."
)
GUILT_BAR = "The person acted with legal justification, legal excuse or colour of right."


DATA = [
    rule(
        "428", "definition", "the Act",
        "For Part XI, property means corporeal real or personal property.",
        "property means real or personal corporeal property",
        conditions=(PART_XI,),
    ),
    rule(
        "429(1)", "definition", "the Act",
        "For Part XI, deem the person to have wilfully caused the event when the person causes it by acting, or by omitting an act they have a duty to perform, knowing that the act or omission will probably cause it and being reckless whether it occurs.",
        "shall be deemed, for the purposes of this Part, wilfully to have caused the occurrence of the event",
        conditions=(
            PART_XI,
            "The person causes the event by an act or by omitting an act they have a duty to perform.",
            "The person knows the act or omission will probably cause the event and is reckless whether it occurs.",
        ),
        overrides=(
            edge("deeming", "wilfully causing the occurrence of the event for Part XI", "shall be deemed, for the purposes of this Part, wilfully to have caused the occurrence of the event"),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "429(2)", "prohibition", GUILT_COURT,
        "Do not convict a person of an offence under sections 430 to 446 if they acted with legal justification, legal excuse or colour of right. Sections 447 and 447.1 lie outside that statutory range.",
        "A person shall not be convicted of an offence under sections 430 to 446",
        conditions=("The alleged offence is under sections 430 to 446.", GUILT_BAR),
        overrides=(
            edge("exception", "offences under sections 430 to 446", "A person shall not be convicted of an offence under sections 430 to 446 if they act with legal justification or excuse or colour of right"),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "429(3)(a)", "applicationGate", GUILT_COURT,
        "A partial interest in something destroyed or damaged does not prevent guilt of an offence of destruction or damage if the person caused that destruction or damage. The underlying offence supplies the remaining elements.",
        "the fact that a person has a partial interest in what is destroyed or damaged does not prevent",
        conditions=(DAMAGING_OFFENCE, CAUSES_DAMAGE, "The person has a partial interest in the thing."),
        definitions=(PERSON,),
    ),
    rule(
        "429(3)(b)", "applicationGate", GUILT_COURT,
        "A total interest in something destroyed or damaged does not prevent guilt of an offence of destruction or damage if the person caused it with intent to defraud. The underlying offence supplies the remaining elements.",
        "the fact that a person has a total interest in what is destroyed or damaged does not prevent",
        conditions=(DAMAGING_OFFENCE, CAUSES_DAMAGE, "The person has a total interest in the thing and acted with intent to defraud."),
        definitions=(PERSON,),
    ),
    rule(
        "430(1)(a)", "prohibition", PERSON_ACTOR,
        "Wilfully destroying or damaging property constitutes mischief.",
        "destroys or damages property",
        conditions=(WILFUL, "The person destroys or damages property."),
        definitions=(PERSON, PROPERTY),
    ),
    rule(
        "430(1)(b)", "prohibition", PERSON_ACTOR,
        "Wilfully rendering property dangerous, useless, inoperative or ineffective constitutes mischief.",
        "renders property dangerous, useless, inoperative or ineffective",
        conditions=(WILFUL, "The person renders property dangerous, useless, inoperative or ineffective."),
        definitions=(PERSON, PROPERTY),
    ),
    rule(
        "430(1)(c)", "prohibition", PERSON_ACTOR,
        "Wilfully obstructing, interrupting or interfering with the lawful use, enjoyment or operation of property constitutes mischief.",
        "obstructs, interrupts or interferes with the lawful use, enjoyment or operation of property",
        conditions=(WILFUL, "The person obstructs, interrupts or interferes with a lawful use, enjoyment or operation of property."),
        definitions=(PERSON, PROPERTY),
    ),
    rule(
        "430(1)(d)", "prohibition", PERSON_ACTOR,
        "Wilfully obstructing, interrupting or interfering with someone in their lawful use, enjoyment or operation of property constitutes mischief.",
        "obstructs, interrupts or interferes with any person in the lawful use, enjoyment or operation of property",
        conditions=(WILFUL, "The actor obstructs, interrupts or interferes with a person in that person’s lawful use, enjoyment or operation of the property."),
        definitions=(PERSON, PROPERTY),
    ),
    rule(
        "430(1.1)(a)", "prohibition", PERSON_ACTOR,
        "Wilful destruction or alteration of computer data constitutes mischief in relation to computer data.",
        "destroys or alters computer data",
        conditions=(WILFUL, "The person destroys or alters computer data."),
        definitions=(PERSON, DATA_MEANING),
    ),
    rule(
        "430(1.1)(b)", "prohibition", PERSON_ACTOR,
        "Wilfully rendering computer data meaningless, useless or ineffective constitutes mischief in relation to computer data.",
        "renders computer data meaningless, useless or ineffective",
        conditions=(WILFUL, "The person renders computer data meaningless, useless or ineffective."),
        definitions=(PERSON, DATA_MEANING),
    ),
    rule(
        "430(1.1)(c)", "prohibition", PERSON_ACTOR,
        "Wilfully obstructing, interrupting or interfering with lawful use of computer data constitutes mischief in relation to computer data.",
        "obstructs, interrupts or interferes with the lawful use of computer data",
        conditions=(WILFUL, "The actor obstructs, interrupts or interferes with a lawful use of the computer data."),
        definitions=(PERSON, DATA_MEANING),
    ),
    rule(
        "430(1.1)(d)", "prohibition", PERSON_ACTOR,
        "It is mischief in relation to computer data to wilfully obstruct, interrupt or interfere with a person’s lawful use of computer data or to wilfully deny access to data to a person entitled to that access.",
        "denies access to computer data to a person who is entitled to access to it",
        conditions=(
            WILFUL,
            "The actor obstructs, interrupts or interferes with the affected person’s lawful data use, or denies access to computer data that the affected person is entitled to access.",
        ),
        definitions=(PERSON, DATA_MEANING),
    ),
    rule(
        "430(2)", "penalty", COURT,
        "Mischief causing actual danger to life is an indictable offence punishable by imprisonment up to life.",
        "causes actual danger to life is guilty of an indictable offence and liable to imprisonment for life",
        conditions=("The person commits mischief that causes actual danger to life.",),
        definitions=(PERSON,),
    ),
    rule(
        "430(3)(a)", "penalty", COURT,
        "Mischief concerning a testamentary instrument or property worth more than $5,000 is punishable on indictment by imprisonment up to ten years.",
        "is guilty of an indictable offence and liable to imprisonment for a term not exceeding ten years",
        conditions=(HIGH_VALUE, INDICTMENT),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(3)(b)", "penalty", COURT,
        "Mischief concerning a testamentary instrument or property worth more than $5,000 may be prosecuted as a summary conviction offence.",
        "is guilty of an offence punishable on summary conviction",
        conditions=(HIGH_VALUE, SUMMARY),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4)(a)", "penalty", COURT,
        "Mischief concerning property outside subsection (3) is punishable on indictment by imprisonment up to two years.",
        "is guilty of an indictable offence and liable to imprisonment for a term not exceeding two years",
        conditions=(OTHER_PROPERTY, INDICTMENT),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4)(b)", "penalty", COURT,
        "Mischief concerning property outside subsection (3) may be prosecuted as a summary conviction offence.",
        "is guilty of an offence punishable on summary conviction",
        conditions=(OTHER_PROPERTY, SUMMARY),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4.1)(a)", "penalty", COURT,
        "Mischief motivated by a listed form of bias, prejudice or hate and concerning property defined in subsection (4.101) is punishable on indictment by imprisonment up to ten years. English lists bias, prejudice or hate, while French lists préjugés ou haine. Cases turning on that wording difference are reserved.",
        "is guilty of an indictable offence and liable to imprisonment for a term not exceeding ten years",
        conditions=(PROTECTED, HATE_MOTIVE, INDICTMENT),
        definitions=(PROTECTED_PROPERTY,),
    ),
    rule(
        "430(4.1)(b)", "penalty", COURT,
        "Mischief motivated by a listed form of bias, prejudice or hate and concerning property defined in subsection (4.101) may be prosecuted as a summary conviction offence. English lists bias, prejudice or hate, while French lists préjugés ou haine. Cases turning on that wording difference are reserved.",
        "is guilty of an offence punishable on summary conviction",
        conditions=(PROTECTED, HATE_MOTIVE, SUMMARY),
        definitions=(PROTECTED_PROPERTY,),
    ),
    rule(
        "430(4.101)", "definition", "the Act",
        "Property for subsection (4.1) means a category listed in paragraphs (a) to (d), which separately define religious worship and cemetery property, educational property, activity or event property and seniors’ residences.",
        "For the purposes of subsection (4.1), property means",
        conditions=("The property definition is being applied to subsection 430(4.1).",),
    ),
    rule(
        "430(4.101)(a)", "definition", "the Act",
        "The subsection (4.1) definition includes a building, structure or part primarily used for religious worship, an object associated with that worship located in or on the grounds of such a building or structure, or a cemetery.",
        "primarily used for religious worship",
        conditions=("The property definition is being applied to subsection 430(4.1).",),
    ),
    rule(
        "430(4.101)(b)", "definition", "the Act",
        "The subsection (4.1) definition includes a building, structure or part primarily used by an identifiable group under subsection 318(4) as an educational institution, or an associated object located in that building or structure or on its grounds.",
        "as an educational institution",
        conditions=("The property definition is being applied to subsection 430(4.1).",),
        definitions=(IDENTIFIABLE_GROUP,),
    ),
    rule(
        "430(4.101)(c)", "definition", "the Act",
        "The subsection (4.1) definition includes a building, structure or part primarily used by an identifiable group under subsection 318(4) for administrative, social, cultural or sports activities or events, or an associated object located in or on the grounds of that building or structure. French frames the activity or event as held by the group. Cases turning on that wording difference are reserved.",
        "for administrative, social, cultural or sports activities or events",
        conditions=("The property definition is being applied to subsection 430(4.1).",),
        definitions=(IDENTIFIABLE_GROUP,),
    ),
    rule(
        "430(4.101)(d)", "definition", "the Act",
        "The subsection (4.1) definition includes a building, structure or part primarily used by an identifiable group under subsection 318(4) as a residence for seniors or an associated object located in that building or structure or on its grounds.",
        "as a residence for seniors",
        conditions=("The property definition is being applied to subsection 430(4.1).",),
        definitions=(IDENTIFIABLE_GROUP,),
    ),
    rule(
        "430(4.11)", "applicationGate", COURT,
        "The specific monument-mischief sentencing rule applies to a building or structure, or part of it, primarily serving as a monument to people who died as a consequence of war, to an associated object in or on the premises, or to a cemetery. The rule supplies both indictment and summary conviction routes.",
        "primarily serves as a monument to honour persons who were killed or died as a consequence of a war",
        conditions=(MEMORIAL,),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4.11)(a)(i)", "penalty", COURT,
        "On indictment or summary conviction, the enacted minimum for a first offence under subsection (4.11) is a $1,000 fine.",
        "for a first offence, to a fine of not less than $1,000",
        conditions=(MEMORIAL, "This is a first offence under subsection (4.11)."),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4.11)(a)(ii)", "penalty", COURT,
        "On indictment or summary conviction, the enacted minimum for a second offence under subsection (4.11) is fourteen days of imprisonment.",
        "for a second offence, to imprisonment for not less than 14 days",
        conditions=(MEMORIAL, "This is a second offence under subsection (4.11)."),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4.11)(a)(iii)", "penalty", COURT,
        "On indictment or summary conviction, the enacted minimum for each subsequent offence under subsection (4.11) is thirty days of imprisonment.",
        "for each subsequent offence, to imprisonment for not less than 30 days",
        conditions=(MEMORIAL, "This is a third or subsequent offence under subsection (4.11)."),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4.11)(b)", "penalty", COURT,
        "The indictable maximum under subsection (4.11) is ten years of imprisonment.",
        "if the offence is prosecuted by indictment, to imprisonment for a term not exceeding 10 years",
        conditions=(MEMORIAL, INDICTMENT),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4.11)(c)", "penalty", COURT,
        "The summary conviction maximum under subsection (4.11) is two years less a day of imprisonment.",
        "to imprisonment for a term of not more than two years less a day",
        conditions=(MEMORIAL, SUMMARY),
        definitions=(PROPERTY,),
    ),
    rule(
        "430(4.2)(a)", "penalty", COURT,
        "Mischief relating to cultural property as defined by Article 1 of the 1954 Hague Convention is punishable on indictment by imprisonment up to ten years.",
        "is guilty of an indictable offence and liable to imprisonment for a term not exceeding ten years",
        conditions=(CULTURAL, INDICTMENT),
    ),
    rule(
        "430(4.2)(b)", "penalty", COURT,
        "Mischief relating to cultural property as defined by Article 1 of the 1954 Hague Convention may be prosecuted as a summary conviction offence.",
        "is guilty of an offence punishable on summary conviction",
        conditions=(CULTURAL, SUMMARY),
    ),
    rule(
        "430(5)(a)", "penalty", COURT,
        "Mischief in relation to computer data is punishable on indictment by imprisonment up to ten years.",
        "is guilty of an indictable offence and liable to imprisonment for a term not exceeding ten years",
        conditions=(COMPUTER_MISCHIEF, INDICTMENT),
        definitions=(DATA_MEANING,),
    ),
    rule(
        "430(5)(b)", "penalty", COURT,
        "Mischief in relation to computer data may be prosecuted as a summary conviction offence.",
        "is guilty of an offence punishable on summary conviction",
        conditions=(COMPUTER_MISCHIEF, SUMMARY),
        definitions=(DATA_MEANING,),
    ),
    rule(
        "430(5.1)", "prohibition", PERSON_ACTOR,
        "It is an offence to wilfully do an act or wilfully omit a required act when it is likely to constitute mischief causing actual danger to life, or mischief in relation to property or computer data. English uses ‘likely’ and French uses ‘susceptible de’. Cases turning on a difference in degree of likelihood are reserved.",
        "if that act or omission is likely to constitute mischief causing actual danger to life",
        conditions=(LIKELY,),
        definitions=(PERSON, PROPERTY, DATA_MEANING),
    ),
    rule(
        "430(5.1)(a)", "penalty", COURT,
        "The offence based on the likelihood of mischief under subsection (5.1) is punishable on indictment by imprisonment up to five years.",
        "is guilty of an indictable offence and liable to imprisonment for a term not exceeding five years",
        conditions=(LIKELY, INDICTMENT),
        definitions=(PROPERTY, DATA_MEANING),
    ),
    rule(
        "430(5.1)(b)", "penalty", COURT,
        "The offence based on the likelihood of mischief under subsection (5.1) may be prosecuted as a summary conviction offence.",
        "is guilty of an offence punishable on summary conviction",
        conditions=(LIKELY, SUMMARY),
        definitions=(PROPERTY, DATA_MEANING),
    ),
    rule(
        "430(6)", "saving", GUILT_COURT,
        "The occurrence of a work stoppage within any one of paragraphs (a) to (c) does not by itself constitute mischief under section 430.",
        "No person commits mischief within the meaning of this section by reason only that",
        conditions=("The sole basis asserted for mischief is a work stoppage within one of paragraphs (a) to (c).",),
        overrides=(
            edge("exception", "protection from a mischief finding based solely on a listed work stoppage", "No person commits mischief within the meaning of this section by reason only that", "Preserves the specified work stoppages against a finding of mischief based on that conduct alone."),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "430(6)(a)", "applicationGate", COURT,
        "A work stoppage resulting from the worker and employer failing to agree on a matter relating to the worker’s employment comes within the exclusion when it is the sole basis asserted for mischief.",
        "stops work as a result of the failure of his employer and himself to agree",
        conditions=("The sole basis is stopping work because the worker and employer could not agree on a matter relating to the worker’s employment.",),
        definitions=(PERSON,),
    ),
    rule(
        "430(6)(b)", "applicationGate", COURT,
        "A work stoppage resulting from the employer and the bargaining agent acting for the worker failing to agree on a matter relating to the worker’s employment comes within the exclusion when it is the sole basis asserted for mischief.",
        "the failure of his employer and a bargaining agent acting on his behalf to agree",
        conditions=("The sole basis is stopping work because the employer and the bargaining agent acting for the worker could not agree on a matter relating to the worker’s employment.",),
        definitions=(PERSON,),
    ),
    rule(
        "430(6)(c)", "applicationGate", COURT,
        "A work stoppage resulting from the worker’s participation in a combination of workers or employees for their reasonable protection as workers or employees comes within the exclusion when it is the sole basis asserted for mischief.",
        "for their own reasonable protection as workmen or employees",
        conditions=("The sole basis is stopping work as a result of participation in the named collective action for the reasonable protection of those workers or employees.",),
        definitions=(PERSON,),
    ),
    rule(
        "430(7)", "saving", GUILT_COURT,
        "Being at or near or approaching a dwelling-house or other place solely to obtain or communicate information does not itself constitute mischief under section 430. Dwelling-house takes its meaning from section 2. English says ‘attends at’ and French says ‘se trouve’. Cases turning on that difference are reserved.",
        "No person commits mischief within the meaning of this section by reason only",
        conditions=("The sole asserted basis is being at, near or approaching a dwelling-house or other place solely to obtain or communicate information.",),
        overrides=(
            edge("exception", "protection from a mischief finding based solely on the specified information-related presence", "No person commits mischief within the meaning of this section by reason only", "Preserves protection where that presence or approach for the stated purpose is the sole asserted basis."),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "430(8)", "definition", "the Act",
        "For section 430, computer data takes the meaning assigned in subsection 342.1(2).",
        "computer data has the same meaning as in subsection 342.1(2)",
        conditions=("The definition is used for section 430.",),
        definitions=(IMPORTED_DATA,),
    ),
]

COMBINATIONS = [
    ("CC-429-1", "wilfully causing the occurrence of the event for Part XI", "deeming"),
    ("CC-429-2", "offences under sections 430 to 446", "exception"),
    ("CC-430-6", "protection from a mischief finding based solely on a listed work stoppage", "exception"),
    ("CC-430-7", "protection from a mischief finding based solely on the specified information-related presence", "exception"),
]

GOLDEN_KINDS = [
    ("part_xi_property", "CC-428", "definition"),
    ("conviction_bar", "CC-429-2", "prohibition"),
    ("data_definition", "CC-430-8", "definition"),
    ("actual_danger_penalty", "CC-430-2", "penalty"),
    ("motive_property_definition", "CC-430-4.101", "definition"),
    ("likely_offence", "CC-430-5.1", "prohibition"),
    ("work_exclusion", "CC-430-6", "saving"),
    ("information_exclusion", "CC-430-7", "saving"),
]

GOLDEN_CONDITIONS = [
    ("justification_gate", "CC-429-2", GUILT_BAR),
    ("intent_ownership_gate", "CC-429-3-b", "The person has a total interest in the thing and acted with intent to defraud."),
    ("more_than_cutoff", "CC-430-3-a", HIGH_VALUE),
    ("residual_cutoff", "CC-430-4-a", OTHER_PROPERTY),
    ("biased_motive", "CC-430-4.1-a", HATE_MOTIVE),
    ("memorial_summary", "CC-430-4.11-c", SUMMARY),
    ("data_penalty", "CC-430-5-a", COMPUTER_MISCHIEF),
    ("likely_mischief", "CC-430-5.1", LIKELY),
]

def load_operating_sections(xml_path):
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    if body is None or root.get("{http://justice.gc.ca/lims}pit-date") != "2026-07-18":
        raise ValueError(f"Missing operative Criminal Code Body or wrong source pin in {xml_path}")
    sections = {}
    for section in body.iter("Section"):
        label = section.findtext("Label")
        if label not in SCOPE:
            continue
        if label in sections or section.get("in-force") == "no":
            raise ValueError(f"Duplicate or inactive Body section {label} in {xml_path}")
        sections[label] = section
    if set(sections) != set(SCOPE):
        raise ValueError(f"Incomplete operative scope in {xml_path}: {list(sections)}")
    dates = dict(zip(SCOPE, SOURCE_DATES, strict=True))
    for label, date in dates.items():
        if sections[label].get("{http://justice.gc.ca/lims}inforce-start-date") != date:
            raise ValueError(f"Incorrect source version for section {label} in {xml_path}")
    for subsection in ("4.1", "4.11"):
        paragraph = find_labelled(
            find_labelled(sections["430"], subsection), {"4.1": "b", "4.11": "c"}[subsection],
        )
        if paragraph is None or paragraph.get("{http://justice.gc.ca/lims}inforce-start-date") != "2019-09-19":
            raise ValueError(f"Incorrect 2019 amendment date in section 430 in {xml_path}")
    parents = {child: parent for parent in body.iter() for child in parent}
    return sections, parents


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_name(rule_id):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", rule_id.replace(".", "_dot_"))


def words(value):
    return " ".join(value.split())


def render(rules, definitions):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Claim Retained claim #1450, stmt-671411fd. Criminal Code ss. 428–430.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "",
        f"namespace CaLaw.Rules.{MODULE}",
        "open CaLaw.Rules",
        "",
        f"def definitionIds : List String := [{', '.join(map(lean_str, sorted(definitions)))}]",
        "",
    ]
    for item in rules:
        lines.append(f"def {lean_name(item['id'])} : Rule :=")
        lines.append(f"  {{ id := {lean_str(item['id'])},")
        lines.append(f"    provision := {lean_str(item['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(item['section'])},")
        lines.append(f"    kind := .{item['kind']},")
        for field in ("actor", "statement"):
            lines.append(f"    {field} := {lean_str(item[field])},")
        conditions = ", ".join(map(lean_str, item["conditions"]))
        lines.append(f"    conditions := [{conditions}],")
        edges = []
        for override in item["overrides"]:
            encoded = str(override["targetEncoded"]).lower()
            edges.append(
                f"{{ kind := .{override['kind']}, target := {lean_str(override['target'])}, "
                f"targetEncoded := {encoded}, words := {lean_str(override['words'])}, "
                f"note := {lean_str(override['note'])} }}"
            )
        lines.append(f"    overrides := [{', '.join(edges)}],")
        lines.append(f"    quote := {lean_str(item['quote'])},")
        links = ", ".join(map(lean_str, item["defLinks"]))
        lines.extend([f"    defLinks := [{links}] }}", ""])
    names = ", ".join(lean_name(item["id"]) for item in rules)
    lines.extend([
        f"def sectionLabels : List String := [{', '.join(map(lean_str, SCOPE))}]",
        f"def rules : List Rule := [{names}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])
    for i, (rule_id, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(
            f"theorem combo_{i} : edgeExists rules {lean_str(rule_id)} "
            f"{lean_str(target)} .{kind} = true := by decide"
        )
    for label, rule_id, kind in GOLDEN_KINDS:
        lines.append(f"theorem golden_{label} : {lean_name(rule_id)}.kind = .{kind} := by decide")
    for label, rule_id, condition in GOLDEN_CONDITIONS:
        lines.append(
            f"theorem golden_{label} : {lean_str(condition)} ∈ {lean_name(rule_id)}.conditions := by decide"
        )
    lines.extend(["", f"end CaLaw.Rules.{MODULE}", ""])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    sources = {
        lang: load_operating_sections(SOURCE / folder / "C-46.xml")
        for lang, folder in (("en", "eng/acts"), ("fr", "fra/lois"))
    }
    rules = {item["id"]: item for item in DATA}
    if len(rules) != len(DATA) or len({lean_name(rid) for rid in rules}) != len(DATA):
        raise ValueError("Duplicate rule or Lean name")
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Rules do not cover the approved section labels")
    definitions = {item["id"] for item in DATA if item["kind"] == "definition"}
    for block, links in EXTERNAL_DEFINITIONS.items():
        export = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        existing = {entry["id"] for entry in export if entry["kind"] == "definition"}
        if not links <= existing:
            raise ValueError(f"Missing external definitions in {block}: {sorted(links - existing)}")
        definitions.update(links)
    for item in DATA:
        section = item["section"]
        subsections = re.findall(r"\(([\w.]+)\)", item["provision"][len(section):])
        for sections, _ in sources.values():
            element = sections[section]
            for component in subsections:
                element = find_labelled(element, component)
                if element is None:
                    raise ValueError(f"Missing bilingual provision: {item['provision']}")
        sections, parents = sources["en"]
        packet = packet_element(sections[section], parents, item)
        if packet is None:
            raise ValueError(f"No provision text for {item['id']}")
        text = words(" ".join(packet.itertext()))
        if words(item["quote"]) not in text:
            raise ValueError(f"Quote missing from {item['id']}: {item['quote']}")
        for override in item["overrides"]:
            if words(override["words"]) not in text:
                raise ValueError(f"Override words missing from {item['id']}: {override['words']}")
            override["targetEncoded"] = (
                override["kind"] != "deeming"
                and any(other is not item and other["provision"] == override["target"] for other in DATA)
            )
        if set(item["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link: {item['id']}")
    for rid, target, kind in COMBINATIONS:
        if not any(o["target"] == target and o["kind"] == kind for o in rules[rid]["overrides"]):
            raise ValueError(f"Missing golden edge: {rid} -> {target}")
    for name, rid, kind in GOLDEN_KINDS:
        if rules[rid]["kind"] != kind:
            raise ValueError(f"Wrong golden kind: {name}")
    for name, rid, condition in GOLDEN_CONDITIONS:
        if condition not in rules[rid]["conditions"]:
            raise ValueError(f"Missing golden condition: {name}")
    render(DATA, definitions)
    RULE_JSON.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [o for item in DATA for o in item["overrides"]]
    resolved = sum(o["targetEncoded"] for o in edges)
    kinds = Counter(item["kind"] for item in DATA)
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(kinds.items()))}; "
          f"{len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combinations; {len(GOLDEN_KINDS) + len(GOLDEN_CONDITIONS)} golden theorems")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
