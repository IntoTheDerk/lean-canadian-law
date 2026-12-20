#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 762–769 and the Part XXV schedule (claim #1420)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-undertakings-continuity"
MODULE = "UndertakingsContinuity"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
BODY_SCOPE = ("762", "763", "764", "765", "766", "767", "767.1", "768", "769")
SCHEDULE = "Sch. [to Part XXV]"
SCOPE = (*BODY_SCOPE, SCHEDULE)
LIMS = "{http://justice.gc.ca/lims}"
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
COURT_OF_APPEAL = "CC-2-COURT-OF-APPEAL"
PROVINCIAL_COURT_JUDGE = "CC-2-PROVINCIAL-COURT-JUDGE"
EXTERNAL_DEFINITIONS = {"cc-appeals-supreme-court": {COURT_OF_APPEAL, PROVINCIAL_COURT_JUDGE}}
PART_XXV_SCHEDULE = "CC-762-2-SCHEDULE"
CLERK_OF_COURT = "CC-762-2-CLERK"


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


RELEASE_TRIAL = "The accused is bound by an undertaking or a release order to appear for trial."
UNTIL_CASE_END = "until the accused is discharged or sentenced, as the case may be"
PLACEMENT = "The person is subject to a release order or recognizance and the applicant is their surety."
WRITTEN_APPLICATION = "The surety applies in writing to the court, provincial court judge or justice under subsection 766(1)."
COMMITTAL_ORDER = "A court, provincial court judge or justice made a committal order under subsection 766(1)."
INSTRUMENT = "The person is subject to a release order or recognizance."
SURETY_RELATION = "The actor is the person’s surety under that release order or recognizance."
RENDERED = "The surety has rendered the person into custody."
COMMITTED = "The person has been committed to prison following that render."
REPLACEMENT_SIGNED = "The substituted surety under subsection 767.1(1) signs the release order or recognizance."

OPERATIVE_RULES = [
    rule(
        "762(1)", "applicationGate", "the person applying for forfeiture",
        "Apply in the court designated in column II of the Part XXV schedule for the corresponding jurisdiction in column I, according to the applicable row.",
        "must be made to the courts designated in column II of the schedule",
        conditions=("The application seeks forfeiture of an amount set out in an undertaking, release order or recognizance.",),
        definitions=(PART_XXV_SCHEDULE,),
    ),
    rule(
        "762(2)", "definition", "the Act",
        "For Part XXV, clerk of the court is the officer in column III of the schedule for the court shown in column II of the same row.",
        "means the officer designated in column III of the schedule",
        suffix="-CLERK",
        definitions=(PART_XXV_SCHEDULE,),
    ),
    rule(
        "762(2)", "definition", "the Act",
        "For Part XXV, schedule means the schedule to that Part.",
        "means the schedule to this Part",
        suffix="-SCHEDULE",
    ),
    rule(
        "763(1)", "duty", "the person bound to appear and their sureties",
        "Continue to be bound by the undertaking, release order or recognizance as if it had been entered into or issued for the resumed proceedings or the trial at the date, time and place ordered for the resumption or trial.",
        "continue to be bound by the undertaking, release order or recognizance",
        conditions=(
            "The person is bound by one of those instruments to appear for any purpose before a court, provincial court judge or justice.",
            "The court's session or sittings, or the proceedings, are adjourned, or an order changes the place of trial.",
        ),
        definitions=(PROVINCIAL_COURT_JUDGE,),
        overrides=(edge("deeming", "the instrument’s application to the resumed proceedings or trial",
                        "as if it had been entered into or issued with respect to the resumed proceedings or the trial"),),
    ),
    rule(
        "763(2)", "duty", "the person responsible for preparing the instrument",
        "Include a summary of section 763 in any undertaking, release order or recognizance.",
        "A summary of section 763 must be set out in any undertaking, release order or recognizance",
    ),
    rule(
        "764(1)", "saving", "the accused and their sureties",
        f"Arraignment or conviction does not cancel the undertaking or release order. It continues to bind the accused and their sureties for the accused’s appearance {UNTIL_CASE_END}.",
        "their arraignment or conviction does not cancel the undertaking or release order",
        conditions=(RELEASE_TRIAL, "The accused is arraigned or convicted."),
        overrides=(edge("exception", "continuing binding effect of the undertaking or release order for appearance",
                        "their arraignment or conviction does not cancel the undertaking or release order",
                        "Arraignment or conviction does not cancel the instrument before discharge or sentence."),),
    ),
    rule(
        "764(2)", "power", "the court, provincial court judge or justice",
        f"Despite subsection 764(1), the decision-maker may commit the accused to prison or require new or additional sureties for their appearance {UNTIL_CASE_END}.",
        "may commit an accused to prison or may require them to furnish new or additional sureties",
        conditions=(RELEASE_TRIAL,),
        definitions=(PROVINCIAL_COURT_JUDGE,),
        overrides=(edge("notwithstanding", "764(1)", "Despite subsection (1)"),),
    ),
    rule(
        "764(3)", "exemption", "the accused’s sureties",
        "The sureties of an accused bound by a release order to appear for trial are discharged on committal of the accused under subsection 764(2).",
        "are discharged if the accused is committed to prison under subsection (2)",
        conditions=(
            "The accused is bound by a release order to appear for trial.",
            "The accused is committed to prison under subsection 764(2).",
        ),
    ),
    rule(
        "764(4)", "duty", "the person responsible for preparing the instrument",
        "Include a summary of subsections 764(1) to (3) in any undertaking or release order.",
        "A summary of subsections (1) to (3) must be set out in any undertaking or release order",
    ),
    rule(
        "765", "saving", "the accused and their sureties",
        f"Arrest on another charge does not cancel the original undertaking or release order. It continues to bind the accused and their sureties for the accused’s appearance {UNTIL_CASE_END}, for the offence to which that instrument relates.",
        "their arrest on another charge does not cancel the undertaking or release order",
        conditions=(RELEASE_TRIAL, "The accused is arrested on another charge."),
        overrides=(edge("exception", "continuing binding effect of the instrument for appearance on the original offence",
                        "their arrest on another charge does not cancel the undertaking or release order",
                        "Arrest on another charge leaves the original instrument in effect."),),
    ),
    rule(
        "766(1)", "permission", "the surety",
        "Apply in writing to a court, provincial court judge or justice to be relieved of the obligation under the release order or recognizance.",
        "may, by an application in writing to a court, provincial court judge or justice",
        suffix="-APPLICATION",
        conditions=(PLACEMENT,),
        definitions=(PROVINCIAL_COURT_JUDGE,),
    ),
    rule(
        "766(1)", "duty", "the court, provincial court judge or justice",
        "Make a written order committing the person named in the application to the prison specified in the order.",
        "shall then make an order in writing for committal",
        suffix="-ORDER",
        conditions=(PLACEMENT, WRITTEN_APPLICATION),
        definitions=(PROVINCIAL_COURT_JUDGE,),
    ),
    rule(
        "766(2)", "duty", "the person responsible for giving the issued order",
        "Give the committal order to the surety.",
        "must be given to the surety",
        suffix="-DELIVERY",
        conditions=(COMMITTAL_ORDER,),
    ),
    rule(
        "766(2)", "power", "the surety or any peace officer",
        "Arrest the person named in the order and deliver them with the order to the keeper of the designated prison.",
        "the surety or any peace officer may arrest the person named in the order",
        suffix="-ARREST",
        conditions=(COMMITTAL_ORDER, "The surety has received the order."),
    ),
    rule(
        "766(2)", "duty", "the keeper of the prison named in the order",
        "Receive the person and imprison them until they are discharged according to law.",
        "the keeper shall receive and imprison that person",
        suffix="-KEEPER",
        conditions=(
            COMMITTAL_ORDER,
            "The named person is delivered with the order to the keeper of the prison named in it.",
        ),
    ),
    rule(
        "766(3)", "duty", "the court, provincial court judge or justice that issued the order",
        "Order that the committal be endorsed on the applicable release order or recognizance.",
        "shall order an entry of the committal to be endorsed",
        conditions=(
            COMMITTAL_ORDER,
            "The issuing court, provincial court judge or justice receives the sheriff’s certificate that the person named in the order was committed to prison under subsection 766(2).",
        ),
        definitions=(PROVINCIAL_COURT_JUDGE,),
    ),
    rule(
        "766(4)", "exemption", "the sureties bound under the instrument endorsed",
        "An endorsement under subsection 766(3) cancels the release order or recognizance and discharges its sureties.",
        "cancels the release order or recognizance",
        conditions=("The committal has been endorsed under subsection 766(3) on the relevant instrument.",),
    ),
    rule(
        "767", "permission", "the surety",
        "Bring the person before the court where they are required to appear or where they entered into the recognizance. The surety may discharge their obligation under the release order or recognizance by giving the person into that court’s custody.",
        "may discharge their obligation under the release order or recognizance by giving that person into the custody of the court",
        suffix="-RENDER",
        conditions=(INSTRUMENT, SURETY_RELATION, "The court is sitting and the person’s trial has not begun."),
    ),
    rule(
        "767", "duty", "the court receiving the person into custody",
        "Commit the person to prison until they are discharged according to law.",
        "shall then commit that person to prison until the person is discharged according to law",
        suffix="-COMMIT",
        conditions=("The surety has given the person into the court’s custody under section 767.",),
    ),
    rule(
        "767.1(1)", "power", "the court, justice or provincial court judge, as the case may be",
        "Instead of committing the person to prison or issuing a committal order, substitute another surety under the same release order or recognizance. The English text expressly requires a suitable person; the French text refers to another surety. Cases turning on the wording difference are reserved.",
        "may, instead of committing or issuing an order for the committal of the person to prison",
        conditions=(
            INSTRUMENT,
            "The original surety is the person’s surety under that release order or recognizance.",
            "Either the surety has given the person into a court’s custody under section 767, or the surety has applied for relief under subsection 766(1).",
        ),
        definitions=(PROVINCIAL_COURT_JUDGE,),
        overrides=(
            edge("exception", "766(1)", "instead of committing or issuing an order for the committal",
                 "Substitution qualifies the written committal order under subsection 766(1) and the committal duty following render under section 767. The application and render routes remain available."),
            edge("exception", "767", "instead of committing or issuing an order for the committal"),
        ),
    ),
    rule(
        "767.1(2)", "exemption", "the original surety",
        "Discharge the original surety upon the signature of the substituted surety.",
        "the original surety is discharged",
        suffix="-DISCHARGE",
        conditions=(REPLACEMENT_SIGNED,),
    ),
    rule(
        "767.1(2)", "saving", "the Act",
        "The release order or recognizance remains otherwise unaffected by the substitution and signature.",
        "the release order or recognizance is not otherwise affected",
        suffix="-PRESERVE",
        conditions=(REPLACEMENT_SIGNED,),
        overrides=(edge("exception", "the instrument’s continuing effect apart from the original surety’s discharge",
                        "the release order or recognizance is not otherwise affected"),),
    ),
    rule(
        "768", "saving", "the surety who already holds the right",
        "Part XXV preserves any existing right of a surety to take and give into custody the person they stand surety for under a release order or recognizance.",
        "Nothing in this Part limits any right that a surety has",
        conditions=(INSTRUMENT, SURETY_RELATION, "The surety already has a right to take and give the person into custody."),
        overrides=(edge("exception", "the surety’s existing right to take and give the person into custody",
                        "Nothing in this Part limits any right that a surety has",
                        "Part XXV preserves the independently existing right."),),
    ),
    rule(
        "769", "applicationGate", "the Act",
        "Apply the provisions of Parts XVI, XXI and XXVII on judicial interim release to the person, with the modifications that the circumstances require.",
        "the provisions of Parts XVI, XXI and XXVII relating to judicial interim release apply",
        suffix="-INTERIM",
        conditions=(RENDERED, COMMITTED),
    ),
    rule(
        "769", "duty", "the person responsible for bringing the person before the justice or judge",
        "For the purposes of those judicial interim release provisions, bring the person forthwith before a justice or judge, as an accused charged with an offence or as an appellant, as the case may be.",
        "shall forthwith be taken before a justice or judge",
        suffix="-APPEARANCE",
        conditions=(RENDERED, COMMITTED),
    ),
]


COMBINATIONS = [
    ("CC-763-1", "the instrument’s application to the resumed proceedings or trial", "deeming"),
    ("CC-764-2", "764(1)", "notwithstanding"),
    ("CC-767.1-1", "766(1)", "exception"),
    ("CC-767.1-1", "767", "exception"),
    ("CC-768", "the surety’s existing right to take and give the person into custody", "exception"),
]
GOLDEN_KINDS = [
    ("forfeiture_application", "CC-762-1", "applicationGate"),
    ("clerk", CLERK_OF_COURT, "definition"),
    ("continuity_after_adjournment", "CC-763-1", "duty"),
    ("sureties_after_committal", "CC-764-3", "exemption"),
    ("appearance_survives_arraignment", "CC-764-1", "saving"),
    ("appearance_survives_other_arrest", "CC-765", "saving"),
    ("written_application", "CC-766-1-APPLICATION", "permission"),
    ("delivery_power", "CC-766-2-ARREST", "power"),
    ("new_surety", "CC-767.1-1", "power"),
    ("instrument_otherwise_continues", "CC-767.1-2-PRESERVE", "saving"),
    ("preexisting_right", "CC-768", "saving"),
    ("post_render_appearance", "CC-769-APPEARANCE", "duty"),
]
GOLDEN_CONDITIONS = [
    ("replacement_signature", "CC-767.1-2-DISCHARGE", REPLACEMENT_SIGNED),
    ("render_before_interim_release", "CC-769-INTERIM", RENDERED),
    ("committal_before_interim_release", "CC-769-INTERIM", COMMITTED),
    ("ontario_appeal_instruments", "CC-SCH-XXV-ON-APPEAL",
     "The instrument is a release order or recognizance for appearance before the Ontario Court of Appeal."),
    ("british_columbia_provincial_route", "CC-SCH-XXV-BC-PROVINCIAL",
     "The undertaking, release order or recognizance requires appearance before a judge of the British Columbia Provincial Court or a justice."),
]


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_name(rule_id):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", rule_id.replace(".", "_dot_"))


def words(value):
    return " ".join(value.split())


def render(rules, definitions):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Claim #1420, parent stmt-18be3d27. Criminal Code ss. 762–769 and the Part XXV schedule.",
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


SCHEDULE_JURISDICTIONS = (
    ("ON", "Ontario", "Ontario", ("APPEAL", "SUPERIOR")),
    ("QC", "Quebec", "Québec", ("",)),
    ("NS", "Nova Scotia", "Nouvelle-Écosse", ("",)),
    ("NB", "New Brunswick", "Nouveau-Brunswick", ("",)),
    ("BC", "British Columbia", "Colombie-Britannique", ("SUPERIOR", "PROVINCIAL")),
    ("PE", "Prince Edward Island", "Île-du-Prince-Édouard", ("",)),
    ("MB", "Manitoba", "Manitoba", ("",)),
    ("SK", "Saskatchewan", "Saskatchewan", ("",)),
    ("AB", "Alberta", "Alberta", ("",)),
    ("NL", "Newfoundland and Labrador", "Terre-Neuve-et-Labrador", ("",)),
    ("YT", "Yukon", "Yukon", ("",)),
    ("NT", "Northwest Territories", "Territoires du Nord-Ouest", ("",)),
    ("NU", "Nunavut", "Nunavut", ("",)),
)

SCHEDULE_CONDITIONS = {
    ("ON", "APPEAL"): "The instrument is a release order or recognizance for appearance before the Ontario Court of Appeal.",
    ("ON", "SUPERIOR"): "The instrument is an undertaking, or a release order or recognizance outside the Ontario Court of Appeal row.",
    ("BC", "SUPERIOR"): "The undertaking, release order or recognizance requires appearance before the British Columbia Supreme Court or Court of Appeal.",
    ("BC", "PROVINCIAL"): "The undertaking, release order or recognizance requires appearance before a judge of the British Columbia Provincial Court or a justice.",
}


def load_source(xml_path, originating_ref):
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    if body is None or root.get(LIMS + "pit-date") != "2026-07-18":
        raise ValueError(f"Missing operative Criminal Code Body or incorrect pin in {xml_path}")
    sections = {}
    for section in body.iter("Section"):
        label = section.findtext("Label")
        if label not in BODY_SCOPE:
            continue
        if label in sections or section.get("in-force") == "no":
            raise ValueError(f"Duplicate or inactive Body section {label} in {xml_path}")
        sections[label] = section
    if set(sections) != set(BODY_SCOPE):
        raise ValueError(f"Incomplete operative scope in {xml_path}: {list(sections)}")

    schedules = [
        schedule for schedule in root.iter("Schedule")
        if schedule.findtext("ScheduleFormHeading/OriginatingRef") == originating_ref
    ]
    if len(schedules) != 1 or schedules[0].get(LIMS + "lastAmendedDate") != "2026-07-15":
        raise ValueError(f"Expected the July 15, 2026 Part XXV schedule in {xml_path}")
    parents = {child: parent for parent in body.iter() for child in parent}
    return sections, parents, schedules[0]


def schedule_pairs(schedule, lang):
    rows = iter(schedule.findall(".//tbody/row"))
    translations = 1 if lang == "en" else 2
    pairs = []
    for jurisdiction in SCHEDULE_JURISDICTIONS:
        code, *_, routes = jurisdiction
        name = jurisdiction[translations]
        for index, route in enumerate(routes):
            row = next(rows, None)
            if row is None:
                raise ValueError(f"Missing schedule pair for {lang}, {name}, {route}")
            cells = row.findall("entry")
            if index == 0:
                if (len(cells) != 3 or words(" ".join(cells[0].itertext())) != name
                        or int(cells[0].get("morerows", "0")) != len(routes) - 1):
                    raise ValueError(f"Misaligned jurisdiction in the {lang} schedule: {name}")
                cells = cells[1:]
            if len(cells) != 2:
                raise ValueError(f"Misaligned court/clerk pair for {lang}, {name}, {route}")
            court, clerk = (words(" ".join(cell.itertext())) for cell in cells)
            if not court or not clerk:
                raise ValueError(f"Empty court/clerk designation for {lang}, {name}, {route}")
            pairs.append((code, route, name, court, clerk))
    if next(rows, None) is not None:
        raise ValueError(f"Unexpected additional {lang} schedule rows")
    return pairs


def schedule_rules(schedules):
    tables = {lang: schedule_pairs(schedule, lang) for lang, schedule in schedules.items()}
    expected_nl = {
        "en": ("The Supreme Court", "The Registrar of the Supreme Court"),
        "fr": ("La Cour suprême", "Le registraire de la Cour suprême"),
    }
    for lang, table in tables.items():
        nl = next((court, clerk) for code, _, _, court, clerk in table if code == "NL")
        if nl != expected_nl[lang]:
            raise ValueError(f"Incorrect Newfoundland and Labrador schedule row for {lang}")

    schedule_records = []
    for code, route, name, court, clerk in tables["en"]:
        suffix = "-".join(component for component in (code, route) if component)
        row_condition = SCHEDULE_CONDITIONS.get((code, route))
        conditions = (f"The jurisdiction designated in column I is {name}.",)
        links = [PART_XXV_SCHEDULE, CLERK_OF_COURT]
        if row_condition:
            conditions = (*conditions, row_condition)
        if (code, route) in {("ON", "APPEAL"), ("BC", "SUPERIOR")}:
            links.append(COURT_OF_APPEAL)
        if (code, route) == ("BC", "PROVINCIAL"):
            links.append(PROVINCIAL_COURT_JUDGE)

        item = rule(
            SCHEDULE, "applicationGate", "the person applying for forfeiture",
            f"The court designated in column II is “{court}”. The clerk designated in column III is “{clerk}”.",
            court,
            conditions=conditions,
            definitions=links,
        )
        item["id"] = f"CC-SCH-XXV-{suffix}"
        schedule_records.append(item)
    return schedule_records


def main():
    sources = {
        lang: load_source(SOURCE / folder / "C-46.xml", ref)
        for lang, folder, ref in (
            ("en", "eng/acts", "(Section 762)"),
            ("fr", "fra/lois", "(article 762)"),
        )
    }
    schedules = {lang: source[2] for lang, source in sources.items()}
    data = [*OPERATIVE_RULES, *schedule_rules(schedules)]
    rules = {item["id"]: item for item in data}
    if len(rules) != len(data) or len({lean_name(rid) for rid in rules}) != len(data):
        raise ValueError("Duplicate rule or Lean name")
    if {item["section"] for item in data} != set(SCOPE):
        raise ValueError("Rules do not cover the approved section and schedule labels")

    definitions = {item["id"] for item in data if item["kind"] == "definition"}
    for block, links in EXTERNAL_DEFINITIONS.items():
        export = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        existing = {entry["id"] for entry in export if entry["kind"] == "definition"}
        if not links <= existing:
            raise ValueError(f"Missing external definitions in {block}: {sorted(links - existing)}")
        definitions.update(links)
    for item in data:
        if set(item["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link: {item['id']}")
    for item in OPERATIVE_RULES:
        section = item["section"]
        subsections = re.findall(r"\(([\w.]+)\)", item["provision"][len(section):])
        for sections, _, _ in sources.values():
            element = sections[section]
            for component in subsections:
                element = find_labelled(element, component)
                if element is None:
                    raise ValueError(f"Missing bilingual provision: {item['provision']}")

        sections, parents, _ = sources["en"]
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
                and any(other is not item and other["provision"] == override["target"] for other in data)
            )

    for rid, target, kind in COMBINATIONS:
        if not any(o["target"] == target and o["kind"] == kind for o in rules[rid]["overrides"]):
            raise ValueError(f"Missing golden edge: {rid} -> {target}")
    for name, rid, kind in GOLDEN_KINDS:
        if rules[rid]["kind"] != kind:
            raise ValueError(f"Wrong golden kind: {name}")
    for name, rid, condition in GOLDEN_CONDITIONS:
        if condition not in rules[rid]["conditions"]:
            raise ValueError(f"Missing golden condition: {name}")
    render(data, definitions)
    RULE_JSON.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [o for item in data for o in item["overrides"]]
    resolved = sum(o["targetEncoded"] for o in edges)
    kinds = Counter(item["kind"] for item in data)
    print(f"C-46 {BLOCK}: {len(data)} rules {dict(sorted(kinds.items()))}; "
          f"{len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); "
          f"{sum(len(item['defLinks']) for item in data)} definition links; "
          f"{sum(len(item['conditions']) for item in data)} prose conditions; "
          f"{len(COMBINATIONS)} combinations; {len(GOLDEN_KINDS) + len(GOLDEN_CONDITIONS)} golden theorems")
    print("All quotes, override wording, nine operative section labels and 15 bilingual schedule pairs checked.")


if __name__ == "__main__":
    main()
