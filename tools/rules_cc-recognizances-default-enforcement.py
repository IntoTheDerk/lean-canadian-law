#!/usr/bin/env python3
"""Check and render Criminal Code ss. 770–773 (claim #1409)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-recognizances-default-enforcement"
MODULE = "RecognizancesDefaultEnforcement"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("770", "771", "772", "773")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"


def rule(provision, kind, actor, statement, quote, *, suffix="", conditions=(),
         overrides=(), definitions=()):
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


ENDORSED = "An undertaking, release order or recognizance has been endorsed with the default certificate."
RECEIVED = "The clerk of the court has received the endorsed instrument."
FILED = "An order under subsection 771(2) has been filed with the clerk of the superior court."
DEPOSIT = "The person against whom the forfeiture order was made has made a deposit."
PART_WRIT = "A writ of fieri facias has been issued under Part XXV."
HEARING = "The judge is holding the hearing fixed under subsection 773(1)."
AG = "CC-773-5"

DATA = [
    rule(
        "770(1)", "duty", "the court, provincial court judge or justice with knowledge of the facts",
        "Endorse or cause to be endorsed a Form 33 certificate on the defaulted undertaking, release order or recognizance, setting out the nature of the default, its reason if known, whether it defeated or delayed the ends of justice, and the names and addresses of the principal and sureties.",
        "a certificate in Form 33 setting out",
        conditions=(
            "The proceedings are ones to which the Criminal Code applies.",
            "A person subject to an undertaking, release order or recognizance has failed to comply with a condition of it.",
            "The court, provincial court judge or justice has knowledge of the facts.",
        ),
    ),
    rule(
        "770(2)", "duty", "the person responsible for sending the endorsed instrument",
        "Send the endorsed undertaking, release order or recognizance to the clerk of the court.",
        "Once endorsed, the undertaking, release order or recognizance must be sent to the clerk of the court",
        suffix="-SEND",
        conditions=(ENDORSED,),
    ),
    rule(
        "770(2)", "duty", "the clerk of the court",
        "Keep the endorsed undertaking, release order or recognizance with the court's records.",
        "shall be kept by them with the records of the court",
        suffix="-KEEP",
        conditions=(ENDORSED, RECEIVED),
    ),
    rule(
        "770(3)", "definition", "the Act",
        "An endorsed certificate has evidentiary effect for the default it identifies.",
        "is evidence of the default to which it relates",
        conditions=(ENDORSED,),
    ),
    rule(
        "770(4)", "duty", "the person responsible for transmitting the deposit",
        "Send the security money with the defaulted undertaking, release order or recognizance to the clerk of the court for handling under Part XXV.",
        "that money must be sent to the clerk of the court",
        conditions=(
            "The proceedings are governed by section 770.",
            "The principal or a surety deposited money as security for performance of a condition of the defaulted instrument.",
        ),
    ),
    rule(
        "771(1)(a)", "duty", "a judge of the court",
        "On a qualifying request, fix the time and place of the application hearing for forfeiture of the amount set out in the instrument. English refers to counsel acting on the Attorney General’s or counsel’s behalf; French refers to counsel acting on the Attorney General’s behalf. A request turning solely on the additional English wording is reserved.",
        "fix a time and place for the hearing of an application for the forfeiture",
        conditions=(
            ENDORSED,
            RECEIVED,
            "The court clerk, Attorney General or counsel acting on the Attorney General's behalf requests the hearing. The additional English counsel’s-behalf wording is reserved.",
        ),
        definitions=(AG,),
    ),
    rule(
        "771(1)(b)", "duty", "the clerk of the court",
        "Not less than 10 days before the time fixed for the hearing, send by registered mail or have served, as the court directs or court rules prescribe, a notice to each principal and surety at the certificate address. The notice requires appearance at the judge's fixed time and place to show cause why the amount should not be forfeited.",
        "not less than 10 days before the time fixed",
        conditions=(ENDORSED, RECEIVED,
                    "The judge has fixed the hearing under subsection 771(1)(a)."),
    ),
    rule(
        "771(2)", "power", "the judge hearing the forfeiture application",
        "The judge may grant or refuse the application and make any order about forfeiture of the amount the judge considers proper.",
        "grant or refuse the application and make any order",
        conditions=("The requirements of subsection 771(1) have been complied with.",
                    "The judge has given the parties an opportunity to be heard."),
    ),
    rule(
        "771(3)", "definition", "the Act",
        "Forfeiture makes the principal and their sureties judgment debtors of the Crown, each for the amount the judge orders that person to pay.",
        "the principal and their sureties become judgment debtors of the Crown",
        conditions=("The judge ordered forfeiture of the amount set out in the undertaking, release order or recognizance.",),
    ),
    rule(
        "771(3.1)", "permission", "a person entitled to file the order",
        "The order made under subsection 771(2) may be filed with the clerk of the superior court.",
        "An order made under subsection (2) may be filed with the clerk of the superior court",
        suffix="-FILE",
        conditions=("An order was made under subsection 771(2).",),
    ),
    rule(
        "771(3.1)", "duty", "the clerk of the superior court",
        "On filing, issue a writ of fieri facias in Form 34, subject to the deposit bar in subsection 771(4).",
        "the clerk shall issue a writ of fieri facias in Form 34",
        suffix="-ISSUE",
        conditions=(FILED, "The proposed writ is not barred by subsection 771(4) for the person who deposited money."),
    ),
    rule(
        "771(3.1)", "duty", "the clerk of the superior court",
        "Deliver the issued Form 34 writ to the sheriff in each territorial division where the principal or any surety resides, carries on business or has property.",
        "deliver it to the sheriff of each of the territorial divisions",
        suffix="-DELIVER",
        conditions=(FILED,
                    "The writ has been issued under subsection 771(3.1).",
                    "The principal or any surety resides, carries on business or has property in the territorial division."),
    ),
    rule(
        "771(4)", "prohibition", "the clerk who would issue the writ",
        "A writ of fieri facias may not be issued against the forfeiture debtor who made the deposit.",
        "no writ of fieri facias may be issued",
        suffix="-NO-WRIT",
        conditions=(DEPOSIT,),
        overrides=({
            "kind": "exception",
            "target": "771(3.1)",
            "words": "no writ of fieri facias may be issued",
            "note": "Bars the conflicting issuance obligation in CC-771-3.1-ISSUE for the depositor.",
        },),
    ),
    rule(
        "771(4)", "duty", "the person holding the deposit",
        "Transfer the deposit amount to the person legally entitled to receive it.",
        "the amount of the deposit must be transferred by the person who has custody of it",
        suffix="-TRANSFER",
        conditions=(DEPOSIT,),
    ),
    rule(
        "772(1)", "duty", "the sheriff to whom the writ is delivered",
        "Execute the writ and deal with its proceeds in the same manner as the sheriff is authorized to execute and deal with proceeds of civil writs of fieri facias issued out of the province's superior courts.",
        "the sheriff to whom it is delivered shall execute the writ and deal with the proceeds",
        conditions=("A writ of fieri facias issued under section 771 was delivered to the sheriff.",),
    ),
    rule(
        "772(2)", "permission", "the Crown",
        "The Crown is entitled to execution costs and incidental-proceeding costs fixed by an applicable Superior Court civil tariff in Quebec or an applicable civil tariff of the province's superior court elsewhere, as the judge may direct.",
        "the Crown is entitled to the costs of execution and of proceedings incidental thereto",
        conditions=("Section 772 applies.",
                    "The costs are for execution or incidental proceedings and are fixed under the applicable civil tariff as the judge may direct."),
    ),
    rule(
        "773(1)", "power", "a judge of the court",
        "The judge may fix the time and place for the sureties to show cause why a warrant of committal should not issue.",
        "fix a time and place for the sureties to show cause",
        conditions=(
            PART_WRIT,
            "The sheriff's return includes a certificate showing that sufficient goods and chattels, lands and tenements cannot be found to satisfy the writ, or that execution proceeds are insufficient.",
            "The Attorney General or counsel acting on the Attorney General's behalf applied.",
        ),
        definitions=(AG,),
    ),
    rule(
        "773(2)", "duty", "the person responsible for giving notice to the sureties",
        "Give the sureties at least seven clear days’ notice of the time and place fixed under subsection 773(1).",
        "Seven clear days notice",
        conditions=("The hearing was fixed under subsection 773(1).",),
    ),
    rule(
        "773(3)", "duty", "the judge at the show-cause hearing",
        "Inquire into the circumstances of the case.",
        "inquire into the circumstances of the case",
        conditions=(HEARING,),
    ),
    rule(
        "773(3)(a)", "power", "the judge at the show-cause hearing",
        "The judge may in their discretion discharge the amount for which the surety is liable.",
        "order the discharge of the amount for which the surety is liable",
        conditions=(HEARING,),
    ),
    rule(
        "773(3)(b)", "power", "the judge at the show-cause hearing",
        "The judge may in their discretion make the order that they consider proper in the circumstances with respect to the surety and the surety's imprisonment and issue a warrant of committal in Form 27.",
        "issue a warrant of committal in Form 27",
        conditions=(HEARING, "The judge considers the order proper in the circumstances."),
    ),
    rule(
        "773(4)", "power", "the sheriff",
        "The warrant authorizes the sheriff to take the named person into custody and confine them in a prison in the territorial division where the writ was issued or in the prison nearest the court. Confinement under the warrant ends at the earlier of satisfaction and expiry of the imprisonment period fixed by the judge.",
        "until satisfaction is made or until the period of imprisonment fixed by the judge has expired",
        conditions=("A warrant of committal issued under section 773 in respect of that person.",),
    ),
    rule(
        "773(5)", "definition", "the Act",
        "In sections 771 and 773, Attorney General means the Attorney General of Canada where subsection 734.4(2) applies.",
        "Attorney General means, where subsection 734.4(2) applies, the Attorney General of Canada",
        conditions=("Subsection 734.4(2) applies. The definition is limited to sections 771 and 773.",),
    ),
]

COMBINATIONS = [("CC-771-4-NO-WRIT", "771(3.1)", "exception")]

GOLDEN_KINDS = [
    ("endorsement", "CC-770-1", "duty"),
    ("judge_discretion", "CC-771-2", "power"),
    ("deposit_bar", "CC-771-4-NO-WRIT", "prohibition"),
    ("deposit_transfer", "CC-771-4-TRANSFER", "duty"),
    ("sheriff_execution", "CC-772-1", "duty"),
    ("show_cause_inquiry", "CC-773-3", "duty"),
    ("federal_ag", AG, "definition"),
]

GOLDEN_STATEMENTS = [
    ("ten_days", "CC-771-1-b",
     "Not less than 10 days before the time fixed for the hearing, send by registered mail or have served, as the court directs or court rules prescribe, a notice to each principal and surety at the certificate address. The notice requires appearance at the judge's fixed time and place to show cause why the amount should not be forfeited."),
    ("seven_clear_days", "CC-773-2",
     "Give the sureties at least seven clear days’ notice of the time and place fixed under subsection 773(1)."),
    ("earlier_warrant_end", "CC-773-4",
     "The warrant authorizes the sheriff to take the named person into custody and confine them in a prison in the territorial division where the writ was issued or in the prison nearest the court. Confinement under the warrant ends at the earlier of satisfaction and expiry of the imprisonment period fixed by the judge."),
]


def load_operating_sections(xml_path):
    body = ET.parse(xml_path).getroot().find("Body")
    if body is None:
        raise ValueError(f"Missing operative Criminal Code Body in {xml_path}")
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
        "-- Claim #1409, parent stmt-18be3d27. Criminal Code ss. 770–773.",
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
    for label, rule_id, expected in GOLDEN_STATEMENTS:
        lines.append(
            f"theorem golden_{label} : {lean_name(rule_id)}.statement = {lean_str(expected)} := by decide"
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
    for name, rid, expected in GOLDEN_STATEMENTS:
        if rules[rid]["statement"] != expected:
            raise ValueError(f"Missing golden statement text: {name}")
    render(DATA, definitions)
    RULE_JSON.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [o for item in DATA for o in item["overrides"]]
    resolved = sum(o["targetEncoded"] for o in edges)
    kinds = Counter(item["kind"] for item in DATA)
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(kinds.items()))}; "
          f"{len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combinations; {len(GOLDEN_KINDS) + len(GOLDEN_STATEMENTS)} golden theorems")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
