#!/usr/bin/env python3
"""Check and render Criminal Code ss. 746–751.1 for claim #1462."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-custody-administration"
MODULE = "CcCustodyAdministration"
SCOPE = ("746", "746.1", "747", "748", "748.1", "749", "750", "751", "751.1")
LIMS = "{http://justice.gc.ca/lims}"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
COURT = "CC-716-COURT"
FINE = "CC-716-FINE"
PERSON = "CC-2-PERSON"
INDICTMENT = "CC-2-IND"
DEFAMATORY_LIBEL = "CC-298-1"
EXTERNAL = {
    "cc-appeals-supreme-court-rules.json": {
        PERSON: "CcAppealsSupremeCourt.rule_CC_2_PERSON.id",
    },
    "cc-sentencing-procedure-commencement-rules.json": {
        COURT: "SentencingProcedureCommencement.rule_CC_716_COURT.id",
        FINE: "SentencingProcedureCommencement.rule_CC_716_FINE.id",
    },
    "cc-defamatory-libel-rules.json": {DEFAMATORY_LIBEL: "DefamatoryLibel.rule_CC_298_1.id"},
    "f6-rules.json": {INDICTMENT: '"CC-2-IND"'},
}
PROVIDERS = ("CcAppealsSupremeCourt", "SentencingProcedureCommencement", "DefamatoryLibel")
CALCULATOR = "the authority calculating the period of imprisonment served"
PAROLE = "the authority considering parole or releasing the person on a parole grant"
WINDOW = "the authority granting day parole or authorizing a temporary absence"
DAY_PAROLE = "the authority granting day parole"
UNESCORTED = "the authority authorizing an unescorted absence"
ESCORTED = "the authority authorizing an escorted absence"
COUNCIL = "the Governor in Council"
SOVEREIGN = "the Sovereign"
LIFE = "The person was sentenced under the Criminal Code to life imprisonment with a specified period of parole ineligibility."
YOUTH = "The person was convicted of first-degree or second-degree murder and was under 18 when the offence was committed."
GENERAL = "The subsection 746.1(3) rule does not apply."
FIRST_PERIOD = "The person is still before the last three years of the specified period of parole ineligibility."
YOUTH_PERIOD = "The person is still before the final one fifth of the specified period of parole ineligibility."
ESCORT_LIMIT = ("The proposed escorted absence is neither for medical reasons nor for attending judicial proceedings "
                "or a coroner’s inquest, and the Parole Board of Canada has not approved it.")
DISABILITY = "The person is within the scope of subsection 750(1)."
CROWN_DEBARRED = "The person is subject to the capacities restriction in subsection 750(3)."
UNPAID = "Costs fixed by court order under section 751 have not been paid forthwith."


def rule(provision, kind, actor, statement, quote, *, limb=None, conditions=(), overrides=(),
         definitions=(), amounts=()):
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


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


DATA = [
    rule(
        "746", "duty", CALCULATOR,
        "In calculating imprisonment served for section 745, 745.1, 745.4, 745.5, 745.52 or 745.6, "
        "include the time actually spent in custody in the applicable paragraph (a) or (b) interval. "
        "The July 17, 2026 chapeau under S.C. 2026, c. 12, section 14 added section 745.52. "
        "The earlier chapeau did not include that purpose; section 18(21) of chapter 12 repealed "
        "the rival S.C. 2026, c. 19, section 75 change before it could operate. Each referenced "
        "sentencing and parole provision retains its own applicability.",
        "there shall be included any time spent in custody",
        conditions=("The calculation is for section 745, 745.1, 745.4, 745.5, 745.52 or 745.6 "
                    "under the applicable version of section 746.",),
    ),
    rule(
        "746(a)", "applicationGate", CALCULATOR,
        "For a sentence of life imprisonment after July 25, 1976, include time actually in custody "
        "from arrest and taking into custody for the offence that drew the life sentence to the day "
        "the sentence was imposed.",
        "in the case of a sentence of imprisonment for life after July 25, 1976",
        conditions=("The life sentence was imposed after July 25, 1976.",
                    "The person was arrested and taken into custody for the offence that drew the life sentence."),
        definitions=(PERSON,),
    ),
    rule(
        "746(b)", "applicationGate", CALCULATOR,
        "For a death sentence actually or deemed commuted to life imprisonment, include actual custody "
        "from arrest and taking into custody for the relevant offence to the day of actual or deemed "
        "commutation. English names the offence for which death was imposed. French uses the offence "
        "of conviction in the chapeau and life imprisonment resulting from commutation. Reserve outcomes "
        "that depend on different offence identification in those texts.",
        "a sentence of death that has been or is deemed to have been commuted to a sentence of imprisonment for life",
        conditions=("The death sentence was commuted or is deemed to have been commuted to life imprisonment.",
                    "The person was arrested and taken into custody for the relevant offence."),
        definitions=(PERSON,),
    ),
    rule(
        "746.1(1)", "prohibition", PAROLE,
        "A person sentenced under the Criminal Code to life imprisonment with a specified period of parole "
        "ineligibility may neither be considered for parole nor released "
        "on a grant of parole under the Corrections and Conditional Release Act or any other federal Act "
        "before the specified imprisonment period expires or terminates, unless an Act of Parliament "
        "expressly referring to section 746.1 provides otherwise. The express routes in the Corrections "
        "and Conditional Release Act have their own conditions, including the exceptional section 121 route.",
        "shall not be considered for parole or released pursuant to a grant of parole",
        conditions=(LIFE, "The specified period of imprisonment has not expired or terminated."),
        overrides=(
            edge("exception", "the prohibition on considering parole or releasing on a grant of parole",
                 "Unless Parliament otherwise provides by an enactment making express reference to this section",
                 "An Act of Parliament expressly referring to section 746.1 may displace this prohibition; "
                 "the external enactment supplies the extent and conditions of displacement."),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "746.1(2)", "applicationGate", WINDOW,
        "For the qualifying life sentence, the paragraph (a) to (c) restrictions apply before the last "
        "three years of the specified imprisonment period, subject to the separate rule in subsection (3). "
        "The expiry of these restrictions does not authorize the particular form of release.",
        "until the expiration of all but three years of the specified number of years of imprisonment",
        conditions=(LIFE, GENERAL, FIRST_PERIOD),
        overrides=(
            edge("subjectTo", "746.1(3)", "Subject to subsection (3)",
                 "The special under-18 murder rule applies instead within its scope."),
        ),
        definitions=(PERSON,), amounts=(("years remaining at the general window boundary", 3, 1),),
    ),
    rule(
        "746.1(2)(a)", "prohibition", DAY_PAROLE,
        "Under subsection (2), day parole may not be granted under the Corrections and Conditional "
        "Release Act before the last three years of the qualifying life sentence's specified period "
        "of ineligibility. Any express outside displacement must be separately established.",
        "no day parole may be granted",
        conditions=(LIFE, GENERAL, FIRST_PERIOD),
    ),
    rule(
        "746.1(2)(b)", "prohibition", UNESCORTED,
        "Under subsection (2), an unescorted absence may not be authorized under the Corrections and "
        "Conditional Release Act or the Prisons and Reformatories Act before the last three years "
        "of the qualifying life sentence's specified period of ineligibility.",
        "no absence without escort may be authorized",
        conditions=(LIFE, GENERAL, FIRST_PERIOD),
    ),
    rule(
        "746.1(2)(c)", "prohibition", ESCORTED,
        "Under subsection (2), before the last three years of the qualifying life sentence's specified "
        "period, neither governing absence Act may be used to authorize an escorted absence other than "
        "for medical reasons or to attend judicial proceedings or a coroner’s inquest without Parole Board of Canada "
        "approval. The excluded purposes or approval only remove this restriction.",
        "no absence with escort otherwise than for medical reasons",
        conditions=(LIFE, GENERAL, FIRST_PERIOD, ESCORT_LIMIT),
        overrides=(
            edge("exception", "the bar on authorizing covered escorted absences without Board approval",
                 "except with the approval of the Parole Board of Canada",
                 "This is an approval exception for the covered escorted absences; medical reasons "
                 "and attendance of judicial proceedings or a coroner’s inquest are outside this bar."),
        ),
    ),
    rule(
        "746.1(3)", "applicationGate", WINDOW,
        "For a person convicted of first- or second-degree murder committed before age 18 and sentenced "
        "under the Criminal Code to life imprisonment with a specified ineligibility period, the (a) to (c) "
        "restrictions apply before the final fifth of that period instead of the general three-year window. "
        "French speaks of being eligible, while English describes grants or authorizations for the three "
        "branches. Reserve outcomes turning on a distinction between those stages.",
        "until the expiration of all but one fifth of the period of imprisonment the person is to serve without eligibility for parole",
        conditions=(LIFE, YOUTH, YOUTH_PERIOD),
        definitions=(PERSON,),
        amounts=(("age in years below which the special branch applies", 18, 1),
                 ("fraction remaining at the special window boundary", 1, 5)),
    ),
    rule(
        "746.1(3)(a)", "prohibition", DAY_PAROLE,
        "Under the special under-18 murder branch, day parole may not be granted under the Corrections "
        "and Conditional Release Act before the final fifth of the specified ineligibility period.",
        "no day parole may be granted",
        conditions=(LIFE, YOUTH, YOUTH_PERIOD),
    ),
    rule(
        "746.1(3)(b)", "prohibition", UNESCORTED,
        "Under the special under-18 murder branch, an unescorted absence may not be authorized under "
        "the Corrections and Conditional Release Act or the Prisons and Reformatories Act before the "
        "final fifth of the specified ineligibility period.",
        "no absence without escort may be authorized",
        conditions=(LIFE, YOUTH, YOUTH_PERIOD),
    ),
    rule(
        "746.1(3)(c)", "prohibition", ESCORTED,
        "Under the special under-18 murder branch and before the final fifth of the specified period, "
        "neither governing absence Act may be used to authorize an escorted absence other than for medical "
        "reasons or to attend judicial proceedings or a coroner’s inquest without Parole Board of Canada approval. "
        "The excluded purposes or approval only remove this restriction.",
        "no absence with escort otherwise than for medical reasons",
        conditions=(LIFE, YOUTH, YOUTH_PERIOD, ESCORT_LIMIT),
        overrides=(
            edge("exception", "the bar on authorizing covered escorted absences without Board approval",
                 "except with the approval of the Parole Board of Canada",
                 "The special time branch otherwise preserves the same limits and excluded purposes as "
                 "paragraph 746.1(2)(c)."),
        ),
    ),
    rule(
        "748(1)", "power", SOVEREIGN,
        "The Sovereign may extend royal mercy to a person sentenced to imprisonment under federal "
        "legislation, including a person imprisoned for failing to pay money to another person. "
        "Interpretation Act section 35 supplies the statutory Sovereign meaning.",
        "Her Majesty may extend the royal mercy to a person who is sentenced to imprisonment",
        conditions=("The person is sentenced to imprisonment under the authority of an Act of Parliament.",),
        definitions=(PERSON,),
    ),
    rule(
        "748(2)", "power", COUNCIL,
        "The Governor in Council may grant a free pardon or a conditional pardon to a person convicted "
        "of an offence. Interpretation Act section 35 supplies the Governor in Council meaning.",
        "may grant a free pardon or a conditional pardon",
        conditions=("The person was convicted of an offence.",),
        definitions=(PERSON,),
    ),
    rule(
        "748(3)", "definition", "the Act",
        "From a Governor in Council free pardon onward, the person is deemed never to have committed "
        "the offence for which it was granted. The deeming applies to this kind of pardon and its offence.",
        "that person shall be deemed thereafter never to have committed the offence",
        conditions=("The Governor in Council granted the person a free pardon for that offence.",),
        overrides=(
            edge("deeming", "commission of the offence covered by the free pardon",
                 "shall be deemed thereafter never to have committed the offence"),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "748(4)", "saving", "the sentencing authority",
        "A free or conditional pardon leaves intact otherwise lawful punishment on a later conviction "
        "for a different offence.",
        "No free pardon or conditional pardon prevents or mitigates the punishment",
        conditions=("The person received a free or conditional pardon.",
                    "There is a later conviction for a different offence than the one covered by the pardon."),
        overrides=(
            edge("exception", "otherwise lawful punishment on a subsequent conviction for another offence",
                 "No free pardon or conditional pardon prevents or mitigates the punishment"),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "748.1(1)", "power", COUNCIL,
        "The Governor in Council may remit all or part of a fine or forfeiture imposed under an Act "
        "of Parliament, irrespective of the payee or means of recovery.",
        "may order the remission, in whole or in part, of a fine or forfeiture",
        conditions=("The fine or forfeiture was imposed under an Act of Parliament.",),
        definitions=(FINE, PERSON),
    ),
    rule(
        "748.1(2)", "power", COUNCIL,
        "An order under subsection (1) may remit costs incurred in the proceedings, except costs to "
        "which a private prosecutor is entitled. The statutory term private prosecutor is outside the slice.",
        "may include the remission of costs incurred in the proceedings",
        limb="PROCEEDING-COSTS", conditions=("A remission order under subsection (1) is made.",),
    ),
    rule(
        "748.1(2)", "prohibition", COUNCIL,
        "In a remission order under subsection (1), the Governor in Council may not remit costs to "
        "which a private prosecutor is entitled.",
        "no costs to which a private prosecutor is entitled shall be remitted",
        limb="PRIVATE-COSTS", conditions=("The costs are ones to which a private prosecutor is entitled.",
                                         "A remission order under subsection (1) is made."),
        overrides=(
            edge("exception", "the power to remit costs incurred in the proceedings",
                 "but no costs to which a private prosecutor is entitled shall be remitted",
                 "The prohibition is an exception to the subsection's power to remit proceeding costs."),
        ),
    ),
    rule(
        "749", "saving", "the Act",
        "The Criminal Code leaves the Sovereign's royal prerogative of mercy intact. The scope of "
        "the prerogative remains external to this slice.",
        "Nothing in this Act in any manner limits or affects Her Majesty’s royal prerogative of mercy",
        overrides=(
            edge("exception", "Her Majesty’s royal prerogative of mercy",
                 "Nothing in this Act in any manner limits or affects Her Majesty’s royal prerogative of mercy"),
        ),
    ),
    rule(
        "750(1)", "definition", "the Act",
        "Crown office or other public employment held at conviction becomes vacant immediately if "
        "its holder is convicted of an indictable offence and sentenced for it to imprisonment for "
        "two years or longer.",
        "the office or employment forthwith becomes vacant",
        conditions=("The person holds a Crown office or other public employment at conviction.",
                    "The person is convicted of an indictable offence and sentenced for it to imprisonment "
                    "for at least two years."),
        definitions=(PERSON,), amounts=(("minimum sentence in years for vacancy", 2, 1),),
    ),
    rule(
        "750(2)", "prohibition", "the person subject to the statutory disability",
        "The provision states that a person within subsection (1) is incapable of occupying Crown office "
        "or other public employment, being elected or sitting or voting as a legislator, or exercising "
        "suffrage until the person undergoes the sentence or a punishment substituted by competent authority "
        "or receives a free pardon from the Sovereign. Subsection (6) separately removes a disability if "
        "the conviction is set aside. Electoral and legislative consequences remain reserved under the "
        "Charter, electoral statutes and applicable case law.",
        "until undergoing the punishment imposed on the person or the punishment substituted therefor by competent authority",
        conditions=(DISABILITY, "The person has not undergone the imposed or lawfully substituted punishment "
                    "and has not received a free pardon from the Sovereign; subsection (6) independently applies "
                    "where a competent authority sets aside the conviction."),
        definitions=(PERSON,),
    ),
    rule(
        "750(3)", "prohibition", "the person convicted of a listed offence",
        "After conviction of an offence listed in paragraphs (a) to (c), the person cannot contract with "
        "the Sovereign, receive any benefit under a contract between the Sovereign and anyone else, or "
        "hold office under the Sovereign. No sentence-length threshold applies to this subsection. See "
        "subsections (4) to (6) for restoration and removal.",
        "capacity to contract with Her Majesty or to receive any benefit",
        conditions=("The person was convicted of an offence listed in paragraph (a), (b) or (c).",),
        definitions=(PERSON,),
    ),
    rule(
        "750(3)(a)", "applicationGate", "the authority determining statutory capacity",
        "Conviction of an offence under Criminal Code section 121, 124 or 418 triggers the subsection (3) "
        "capacity restriction.",
        "an offence under section 121, 124 or 418",
        conditions=("There is a conviction for an offence under section 121, 124 or 418.",),
    ),
    rule(
        "750(3)(b)", "applicationGate", "the authority determining statutory capacity",
        "Conviction of a section 380 offence against the Sovereign triggers the subsection (3) capacity restriction.",
        "an offence under section 380 committed against Her Majesty",
        conditions=("There is a conviction for an offence under section 380 committed against the Sovereign.",),
    ),
    rule(
        "750(3)(c)", "applicationGate", "the authority determining statutory capacity",
        "Conviction of an offence under Financial Administration Act paragraph 80(1)(d), subsection 80(2) "
        "or section 154.01 triggers the subsection (3) capacity restriction.",
        "an offence under paragraph 80(1)(d), subsection 80(2) or section 154.01",
        conditions=("There is a conviction for an offence under Financial Administration Act paragraph "
                    "80(1)(d), subsection 80(2) or section 154.01.",),
    ),
    rule(
        "750(4)", "permission", "the person subject to subsection 750(3)",
        "Before a record suspension applied for under the Criminal Records Act is ordered, the person "
        "may apply to the Governor in Council to restore one or more capacities lost under subsection (3). "
        "S.C. 2012, c. 1, section 163(a) also treats a pardon application still pending on its commencement "
        "day, March 13, 2012, as within the record-suspension application reference. Reserve application "
        "in cases where no record-suspension application or qualifying pending pardon application was made.",
        "before a record suspension for which he or she has applied is ordered",
        conditions=(CROWN_DEBARRED, "The application falls before the order of the record suspension applied for, "
                    "read with the statutory transition for qualifying pending pardon applications."),
        definitions=(PERSON,),
    ),
    rule(
        "750(5)", "power", COUNCIL,
        "On application under subsection (4), the Governor in Council may restore the applicant's "
        "subsection (3) capacities in whole or in part and attach conditions considered desirable in "
        "the public interest.",
        "be restored to that applicant in whole or in part",
        conditions=("An application under subsection (4) is made.",),
    ),
    rule(
        "750(6)", "definition", "the Act",
        "If competent authority sets aside the conviction, all disabilities imposed by section 750 "
        "because of it are removed. The text removes statutory disability; it does not specify "
        "automatic reinstatement to a previously vacated office.",
        "any disability imposed by this section is removed",
        conditions=("Competent authority has set aside the conviction.",),
    ),
    rule(
        "751", "permission", "the person in whose favour judgment was given",
        "A person who prevails in proceedings by indictment for defamatory libel is entitled to "
        "recover reasonable costs from the opposing party. The court fixes the amount by order.",
        "is entitled to recover from the opposite party costs in a reasonable amount to be fixed by order of the court",
        conditions=("Judgment is given in the person's favour in proceedings by indictment for defamatory libel.",),
        definitions=(PERSON, INDICTMENT, COURT, DEFAMATORY_LIBEL),
    ),
    rule(
        "751.1", "permission", "the party in whose favour judgment was given",
        "If costs under section 751 are not paid forthwith, the successful party may enter judgment "
        "for that amount by filing the order in a civil court of the province of trial with jurisdiction "
        "to enter a judgment for that amount. The French text names filing the judgment in the competent "
        "civil court. Reserve outcomes turning on filing instrument or forum wording.",
        "may enter judgment for the amount of the costs by filing the order",
        limb="ENTRY", conditions=(UNPAID,),
    ),
    rule(
        "751.1", "definition", "the Act",
        "A judgment entered under section 751.1 is enforceable against the opposite party in the same "
        "way as a judgment rendered against that party by that court in civil proceedings.",
        "in the same manner as if it were a judgment rendered against that opposite party",
        limb="ENFORCEMENT", conditions=("Judgment has been entered under section 751.1.",),
        overrides=(
            edge("deeming", "enforcement as a judgment rendered against the opposite party in that court",
                 "in the same manner as if it were a judgment rendered against that opposite party"),
        ),
    ),
]



THRESHOLDS = {
    "746.1(2)": ("three years", "trois années"),
    "746.1(3)": ("one fifth", "dernier cinquième"),
    "750(1)": ("two years or more", "deux ans ou plus"),
}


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
    if body["746"].get(LIMS + "lastAmendedDate") != "2026-07-17":
        raise ValueError(f"Unexpected section 746 chapeau version in {path}")
    if body["746.1"].get(LIMS + "inforce-start-date") != "2013-02-28":
        raise ValueError(f"Unexpected section 746.1 version in {path}")
    for label in ("748", "748.1"):
        if body[label].get(LIMS + "lastAmendedDate") != "2003-01-01":
            raise ValueError(f"Unexpected pinned metadata for section {label} in {path}")
    if provision_node(body, "750(4)").get(LIMS + "inforce-start-date") != "2012-03-13":
        raise ValueError(f"Unexpected section 750(4) version in {path}")
    expected = "[Abrogé" if french else "[Repealed"
    if expected not in text_of(body["747"]):
        raise ValueError(f"Unexpected section 747 repeal marker in {path}")
    for provision, evidence in THRESHOLDS.items():
        if evidence[french] not in text_of(provision_node(body, provision)):
            raise ValueError(f"Missing threshold in {path}, {provision}")
    age = "dix-huit ans" if french else "age of eighteen"
    if age not in text_of(provision_node(body, "746.1(3)")):
        raise ValueError(f"Missing age threshold in {path}")
    return body


def check():
    sources = [load_body(SOURCE / source, french=french)
               for source, french in (("eng/acts/C-46.xml", False), ("fra/lois/C-46.xml", True))]
    if {item["section"] for item in DATA} != set(SCOPE) - {"747"}:
        raise ValueError("Incomplete operative custody administration scope")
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


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code ss. 746–751.1. Claim #1462, statement hash stmt-eaea42af.",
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
        "theorem parole_release_distinct_branches :",
        '  edgeExists rules "CC-746.1-2" "746.1(3)" .subjectTo = true ∧',
        '  edgeExists rules "CC-746.1-1" "the prohibition on considering parole or releasing on a grant of parole" .exception = true := by decide',
        "",
        "theorem final_three_years_and_final_fifth :",
        '  rule_CC_746_1_2.amounts = [("years remaining at the general window boundary", ⟨3, 1⟩)] ∧',
        '  rule_CC_746_1_3.amounts = [("age in years below which the special branch applies", ⟨18, 1⟩),',
        '    ("fraction remaining at the special window boundary", ⟨1, 5⟩)] := by decide',
        "",
        "theorem pardon_and_remission_effects :",
        '  edgeExists rules "CC-748-3" "commission of the offence covered by the free pardon" .deeming = true ∧',
        '  edgeExists rules "CC-748.1-2-PRIVATE-COSTS" "the power to remit costs incurred in the proceedings" .exception = true := by decide',
        "",
        "theorem conviction_capacity_rules :",
        '  rule_CC_750_1.amounts = [("minimum sentence in years for vacancy", ⟨2, 1⟩)] ∧',
        "  rule_CC_750_3.amounts = [] ∧ rule_CC_750_5.kind = .power := by decide",
        "",
        "theorem costs_judgment_enforcement :",
        "  rule_CC_751_1_ENTRY.kind = .permission ∧",
        '  edgeExists rules "CC-751.1-ENFORCEMENT" "enforcement as a judgment rendered against the opposite party in that court" .deeming = true := by decide',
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
          "zero typed formulas; five Lean golden checks")
    print("all bilingual designation, threshold, commencement, repeal, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
