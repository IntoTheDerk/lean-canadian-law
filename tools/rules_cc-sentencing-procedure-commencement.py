#!/usr/bin/env python3
"""Check and render Criminal Code ss. 716, 718.4 and 719–721.

Claim #1279, statement hash stmt-a1308510. The July 18, 2026
source window and pre-draft goldens are recorded alongside the second
reading. The two formulas are ceilings on custody credit in days.
"""

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import re

from accounting import find_labelled, load_sections, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-sentencing-procedure-commencement"
MODULE = "SentencingProcedureCommencement"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("716", "718.4", "719", "720", "721")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
FR_ONLY = "CC-716-MANDAT"
EXTERNAL_DEFINITIONS = {
    "cc-foundations-general": {"CC-2-AG", "CC-2-VICTIM"},
    "cc-sentencing-principles": {"CC-2-ORG"},
}
COURT = "CC-716-COURT"


def edge(kind, target, words, note=""):
    return dict(kind=kind, target=target, words=words, note=note)


def rule(suffix, provision, kind, actor, statement, quote, *,
         conditions=(), overrides=(), definitions=(), amounts=(), rate=None):
    return {
        "id": f"CC-{suffix}", "provision": provision,
        "section": provision.split("(")[0], "kind": kind, "actor": actor,
        "statement": statement, "conditions": list(conditions),
        "overrides": list(overrides), "quote": quote, "defLinks": list(definitions),
        "amounts": [list(amount) for amount in amounts],
        "formula": {"rate": [rate, {"var": "eligibleCustodyDays"}]} if rate else None,
    }


DATA = [
    rule("716-ACCUSED", "716", "definition", "the Act",
         "For Part XXIII, accused includes a defendant.",
         "accused includes a defendant"),
    rule("716-COURT", "716", "definition", "the Act",
         "For Part XXIII, court means a superior court of criminal jurisdiction, "
         "a court of criminal jurisdiction, a justice or provincial court judge acting "
         "as a summary conviction court under Part XXVII, or a court hearing an appeal. "
         "The Code s. 2 definitions of the two criminal courts, justice and provincial court judge are outside this slice.",
         "a superior court of criminal jurisdiction"),
    rule("716-FINE", "716", "definition", "the Act",
         "For Part XXIII, fine includes a pecuniary penalty or other sum of money "
         "and excludes restitution.",
         "includes a pecuniary penalty or other sum of money, but does not include restitution"),
    rule("716-MANDAT", "716", "definition", "the Act",
         "In the French text of Part XXIII, mandat d’incarcération includes mandat de dépôt. "
         "The French version alone supplies this express definition.",
         "Est assimilé au mandat d’incarcération le mandat de dépôt."),
    rule("718.4-1", "718.4(1)", "duty", "the court sentencing the offender",
         "A sentencing court must impose a term shorter than the specified statutory minimum "
         "when the minimum would constitute cruel and unusual punishment for that offender in the circumstances. "
         "The assessment depends on case law outside this slice. The English text expressly says a specified term; the French text refers to minimum imprisonment and both exclude life under subsection (2). The s. 2 offender definition is outside this slice.",
         "a court shall impose a shorter term of imprisonment than the specified term",
         conditions=("The court is imposing sentence for an offence with a specified minimum term of imprisonment.",
                     "The specified minimum would amount to cruel and unusual punishment for the offender in the circumstances."),
         definitions=(COURT,)),
    rule("718.4-2", "718.4(2)", "applicationGate", "the sentencing court",
         "The shorter-term rule in subsection (1) does not apply when the offence carries a minimum punishment of life imprisonment.",
         "Subsection (1) does not apply with respect to an offence for which the minimum punishment is imprisonment for life.",
         conditions=("The offence carries a minimum punishment of imprisonment for life.",),
         overrides=(edge("exception", "718.4(1)", "Subsection (1) does not apply"),),
         definitions=(COURT,)),
    rule("718.4-3", "718.4(3)", "saving", "the sentencing court",
         "The shorter-term rule leaves section 320.23, the specific treatment-program provision, operative.",
         "subsection (1) does not affect the operation of section 320.23",
         overrides=(edge("exception", "320.23", "For greater certainty, subsection (1) does not affect the operation of section 320.23",
                         "The greater-certainty wording preserves both the treatment-program delay and the consequences of successful completion under section 320.23, outside this slice."),)),
    rule("718.4-4", "718.4(4)", "duty", "the court imposing the shorter term",
         "A court imposing the shorter term under subsection (1) must put its reasons in the record. The French text describes a sentence below the minimum without expressly citing subsection (1); the surrounding section supplies the same shorter-term context.",
         "shall include in the record a statement of its reasons for doing so",
         conditions=("The court imposes a shorter term in the subsection 718.4(1) context; the French words do not expressly cite subsection (1).",),
         definitions=(COURT,)),
    rule("718.4-5", "718.4(5)", "definition", "the Act",
         "For Part XXIII, a shorter term imposed under subsection (1) is a minimum term of imprisonment.",
         "the shorter term of imprisonment imposed under subsection (1) is a minimum term of imprisonment",
         conditions=("A shorter term was imposed under subsection 718.4(1).",),
         overrides=(edge("deeming", "minimum term of imprisonment for Part XXIII",
                         "is a minimum term of imprisonment"),)),
    rule("719-1", "719(1)", "definition", "the Act",
         "A sentence starts when it is imposed, subject to a relevant enactment that provides a different start.",
         "A sentence commences when it is imposed, except where a relevant enactment otherwise provides.",
         conditions=("No relevant enactment otherwise provides for commencement.",),
         overrides=(edge("exception", "relevant enactment", "except where a relevant enactment otherwise provides",
                         "The applicable enactment depends on the facts."),)),
    rule("719-2", "719(2)", "prohibition", "the authority calculating the term of imprisonment",
         "Time unlawfully at large or lawfully at large on interim release granted under the Criminal Code does not count toward the convicted person's term of imprisonment.",
         "does not count as part of any term of imprisonment imposed on the person",
         conditions=("The person has been convicted and a term of imprisonment was imposed.",
                     "During the period the person was unlawfully at large or lawfully at large on interim release granted under the Criminal Code.")),
    rule("719-3A", "719(3)", "power", "the court determining sentence",
         "In determining the sentence, the court may credit time the convicted person spent in custody as a result of the offence, within the statutory ceiling.",
         "a court may take into account any time spent in custody by the person as a result of the offence",
         conditions=("The court is determining sentence for a person convicted of the offence.",
                     "The person spent the time in custody as a result of that offence."),
         definitions=(COURT,)),
    rule("719-3B", "719(3)", "duty", "the court granting custody credit",
         "The sentencing court must limit eligible credit to at most one day per day spent in custody as a result of the offence. The formula gives the ceiling, in days. It leaves the court's actual award and any rounding outside the expression.",
         "the court shall limit any credit for that time to a maximum of one day for each day spent in custody",
         conditions=("The court is determining sentence for a person convicted of the offence.",
                     "The court grants credit for custody resulting from that offence."),
         definitions=(COURT,), rate="1"),
    rule("719-3.1", "719(3.1)", "definition", "the Act",
         "Where the circumstances justify it, the ceiling rises to one and one-half days per day in custody. The formula gives the ceiling, in days. The actual award, rounding and the judicial assessment of justification remain outside the expression.",
         "if the circumstances justify it, the maximum is one and one-half days for each day spent in custody",
         conditions=("The credit concerns custody resulting from the offence under subsection 719(3).",
                     "The circumstances justify the higher ceiling."),
         overrides=(edge("notwithstanding", "719(3)", "Despite subsection (3)",
                         "The higher ceiling displaces the ordinary limit, while the power to give credit remains."),),
         rate="3/2"),
    rule("719-3.2", "719(3.2)", "duty", "the court granting custody credit",
         "The court must give reasons for any credit granted and have them entered in the record.",
         "The court shall give reasons for any credit granted and shall cause those reasons to be stated in the record.",
         conditions=("The court grants custody credit.",), definitions=(COURT,)),
    rule("719-3.3", "719(3.3)", "duty", "the sentencing court",
         "The court must have the offence, custody time, term before credit, time credited if any, and sentence imposed entered both in the record and on the warrant of committal.",
         "The court shall cause to be stated in the record and on the warrant of committal",
         definitions=(COURT, FR_ONLY)),
    rule("719-3.4", "719(3.4)", "saving", "the Act",
         "Failure to comply with the subsection (3.2) reasons or subsection (3.3) recording requirement leaves the sentence’s validity unaffected.",
         "Failure to comply with subsection (3.2) or (3.3) does not affect the validity of the sentence imposed by the court.",
         conditions=("The court failed to comply with subsection 719(3.2) or 719(3.3).",),
         overrides=(edge("exception", "validity of the sentence",
                         "Failure to comply with subsection (3.2) or (3.3) does not affect the validity of the sentence imposed by the court",
                         "Preserves the sentence’s legal status despite noncompliance while leaving both duties in place."),),
         definitions=(COURT,)),
    rule("719-4", "719(4)", "definition", "the Act",
         "For imprisonment imposed at trial or on appeal, the term begins or is deemed resumed, as applicable, on the day the convicted person is arrested and taken into custody under the sentence.",
         "commences or shall be deemed to be resumed, as the case may be",
         conditions=("A trial or appeal court imposed a term of imprisonment.",
                     "The convicted person is arrested and taken into custody under the sentence."),
         overrides=(edge("notwithstanding", "719(1)", "Notwithstanding subsection (1)"),
                    edge("deeming", "resumption of the term of imprisonment", "shall be deemed to be resumed")),
         definitions=(COURT, "CC-719-6")),
    rule("719-5", "719(5)", "prohibition", "the authority calculating imprisonment in default of a fine",
         "If a fine carries imprisonment in default of payment, time before the day of execution of the warrant of committal does not count toward that imprisonment. The subsection does not resolve counting within the execution day.",
         "no time prior to the day of execution of the warrant of committal counts as part of the term of imprisonment",
         conditions=("The sentence imposed is a fine with a term of imprisonment in default of payment.",
                     "The time falls before the day of execution of the warrant of committal."),
         overrides=(edge("notwithstanding", "719(1)", "Notwithstanding subsection (1)"),),
         definitions=("CC-716-FINE", FR_ONLY)),
    rule("719-6", "719(6)", "definition", "the Act",
         "For section 719, an application for leave to appeal is an appeal.",
         "An application for leave to appeal is an appeal for the purposes of this section.",
         overrides=(edge("deeming", "appeal for purposes of section 719",
                         "is an appeal for the purposes of this section"),)),
    rule("720-1", "720(1)", "duty", "the sentencing court",
         "The court must conduct proceedings to determine the appropriate sentence as soon as practicable after a finding of guilt. The s. 2 offender definition is outside this slice.",
         "as soon as practicable after an offender has been found guilty",
         conditions=("An offender has been found guilty.",
                     "Conduct the proceedings as soon as practicable after that finding."), definitions=(COURT,)),
    rule("720-2", "720(2)", "power", "the sentencing court",
         "With both consents and after considering the interests of justice and of any victim, the court may delay sentencing so the offender can participate under court supervision in a provincially approved treatment program, such as addiction treatment or domestic violence counselling, or in a provincially approved restorative justice process. The s. 2 offender and s. 715.44 restorative justice process definitions are outside this slice. This version applies from July 18, 2026, including to any matter or proceeding ongoing on that day under S.C. 2026, c. 19, s. 111(2).",
         "The court may, with the consent of the Attorney General and the offender",
         conditions=("The Attorney General and the offender consent.",
                     "The court considers the interests of justice and of any victim of the offence.",
                     "The delay enables court-supervised participation in either a provincially approved treatment program or a provincially approved restorative justice process as defined in s. 715.44."),
         definitions=(COURT, "CC-2-AG", "CC-2-VICTIM")),
    rule("721-1", "721(1)", "duty", "the probation officer required to report",
         "The probation officer must prepare and file a written report relating to the accused with the court to assist with sentencing or a discharge decision under section 730, subject to regulations under subsection (2).",
         "a probation officer shall, if required to do so by a court, prepare and file with the court a report in writing",
         conditions=("The accused is not an organization and has pleaded guilty or been found guilty of an offence.",
                     "The court requires the report.",
                     "Any applicable regulations under subsection 721(2) govern."),
         overrides=(edge("subjectTo", "721(2)", "Subject to regulations made under subsection (2)"),),
         definitions=(COURT, "CC-716-ACCUSED", "CC-2-ORG")),
    rule("721-2", "721(2)", "power", "the lieutenant governor in council of a province",
         "A provincial lieutenant governor in council may regulate which types of offences the court may require a report for, and the form and content of the report.",
         "may make regulations respecting the types of offences for which a court may require a report",
         definitions=(COURT,)),
    rule("721-3A", "721(3)(a)", "duty", "the probation officer preparing the report",
         "The report must include the offender's age, maturity, character, behaviour and willingness to make amends, wherever possible and unless the court specifies otherwise. English lists attitude separately from behaviour; French lists comportement without a separate item. The s. 2 offender definition is outside this slice.",
         "age, maturity, character, behaviour, attitude and willingness to make amends",
         conditions=("The information is possible to include.",
                     "The court has not otherwise specified."), definitions=(COURT,)),
    rule("721-3B", "721(3)(b)", "duty", "the probation officer preparing the report",
         "The report must include the offender's prior Young Offenders Act dispositions, Youth Criminal Justice Act sentences and findings of guilt under the Code or any other Act of Parliament, wherever possible and unless the court specifies otherwise. This reporting duty is subject to Youth Criminal Justice Act subsection 119(2). The s. 2 offender definition is outside this slice.",
         "the history of previous sentences under the Youth Criminal Justice Act",
         conditions=("The information is possible to include and the court has not otherwise specified.",
                     "The history is subject to subsection 119(2) of the Youth Criminal Justice Act."),
         overrides=(edge("subjectTo", "Youth Criminal Justice Act 119(2)", "subject to subsection 119(2) of the Youth Criminal Justice Act"),),
         definitions=(COURT,)),
    rule("721-3C", "721(3)(c)", "duty", "the probation officer preparing the report",
         "The report must include the history of alternative measures or restorative justice processes actually used in dealing with the offender, wherever possible and unless the court specifies otherwise. English asks for the offender's response; French asks for their effects on the offender. The s. 2 offender and s. 715.44 definitions are outside this slice. The amendment applies from July 18, 2026, including to any matter or proceeding ongoing at commencement under S.C. 2026, c. 19, s. 111(2). Under subsection 111(1), a measure used under former ss. 717 to 717.4 in respect of a person alleged to have committed an offence is deemed, on or after July 18, to be an alternative measure as defined in s. 715.44.",
         "the history of any alternative measure or restorative justice process",
         conditions=("The information is possible to include.",
                     "The court has not otherwise specified.",
                     "The measure or process was used to deal with the offender."), definitions=(COURT,)),
    rule("721-3D", "721(3)(d)", "duty", "the probation officer preparing the report",
         "The report must include any matter required by a subsection (2) regulation, wherever possible and unless the court specifies otherwise.",
         "any matter required, by any regulation made under subsection (2), to be included in the report.",
         conditions=("A regulation under subsection 721(2) requires the matter.",
                     "The information is possible to include and the court has not otherwise specified."),
         definitions=(COURT,)),
    rule("721-4", "721(4)", "duty", "the probation officer preparing the report",
         "The report must also include any other matter the court requires after hearing argument from the prosecutor and the offender, subject to any contrary regulation under subsection (2). The French text is generally subject to the regulations under subsection (2); both texts give the regulations priority where they affect inclusion. The s. 2 definitions of prosecutor and offender are outside this slice.",
         "after hearing argument from the prosecutor and the offender",
         conditions=("The court requires inclusion after hearing both the prosecutor and the offender.",
                     "No contrary regulation under subsection 721(2) prevents inclusion."),
         overrides=(edge("subjectTo", "721(2)", "subject to any contrary regulation made under subsection (2)"),),
         definitions=(COURT,)),
    rule("721-5", "721(5)", "duty", "the clerk of the court",
         "As soon as practicable after filing, the clerk must give a copy to the prosecutor and must give a copy to the offender or the offender's counsel, with the court directing the choice between those two recipients. The s. 2 prosecutor and offender definitions are outside this slice.",
         "as soon as practicable after filing",
         conditions=("The report has been filed and both deliveries occur as soon as practicable after filing.",
                     "Follow the court’s direction as between the offender and their counsel; delivery to the prosecutor does not depend on that direction."),
         definitions=(COURT,)),
]


COMBINATIONS = [
    ("CC-718.4-2", "718.4(1)", "exception"),
    ("CC-719-3.1", "719(3)", "notwithstanding"),
    ("CC-719-4", "719(1)", "notwithstanding"),
    ("CC-719-5", "719(1)", "notwithstanding"),
    ("CC-721-1", "721(2)", "subjectTo"),
    ("CC-721-3B", "Youth Criminal Justice Act 119(2)", "subjectTo"),
]
GOLDEN_CAPS = [
    ("ordinary_twelve_days", "CC-719-3B", 12, Fraction(12)),
    ("enhanced_eight_days", "CC-719-3.1", 8, Fraction(12)),
    ("enhanced_one_day", "CC-719-3.1", 1, Fraction(3, 2)),
]


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_name(rule_id):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", rule_id)


def words(value):
    return " ".join(value.split())


def render(rules, definitions):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Claim #1279, stmt-a1308510. Criminal Code ss. 716, 718.4 and 719–721.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "",
        f"namespace CaLaw.Rules.{MODULE}",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(map(lean_str, SCOPE))}]",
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
        if item["formula"]:
            rate = Fraction(item["formula"]["rate"][0])
            lines.append(
                f'    formula := some (.rate ⟨{rate.numerator}, {rate.denominator}⟩ '
                '(.var "eligibleCustodyDays")),'
            )
        amounts = ", ".join(
            f"({lean_str(label)}, ⟨{n}, {d}⟩)" for label, n, d in item["amounts"]
        )
        links = ", ".join(map(lean_str, item["defLinks"]))
        lines.append(f"    amounts := [{amounts}],")
        lines.extend([f"    defLinks := [{links}] }}", ""])
    names = ", ".join(lean_name(item["id"]) for item in rules)
    lines.extend([
        f"def rules : List Rule := [{names}]",
        "",
        "def creditCap (rule : Rule) (eligibleDays : Amount) : Amount :=",
        '  evalExpr [("eligibleCustodyDays", eligibleDays)] (rule.formula.getD (.lit (Amount.ofInt 0)))',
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
    for label, rule_id, days, expected in GOLDEN_CAPS:
        lines.extend([
            f"theorem golden_{label} :",
            f"    amountEq (creditCap {lean_name(rule_id)} ⟨{days}, 1⟩) "
            f"⟨{expected.numerator}, {expected.denominator}⟩ = true := by decide",
        ])
    lines.extend(["", f"end CaLaw.Rules.{MODULE}", ""])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    sources = {
        lang: load_sections(SOURCE / folder / "C-46.xml", set(SCOPE))
        for lang, folder in (("en", "eng/acts"), ("fr", "fra/lois"))
    }
    for sections, _ in sources.values():
        if set(sections) != set(SCOPE):
            raise ValueError(f"Pinned XML scope mismatch: {sorted(sections)}")
    rules = {item["id"]: item for item in DATA}
    if len(rules) != len(DATA) or len({lean_name(rid) for rid in rules}) != len(DATA):
        raise ValueError("Duplicate rule or Lean name")
    definitions = {item["id"] for item in DATA if item["kind"] == "definition"}
    for block, links in EXTERNAL_DEFINITIONS.items():
        export = json.loads((ROOT / "results" / f"{block}-rules.json").read_text())
        if not links <= {entry["id"] for entry in export if entry["kind"] == "definition"}:
            raise ValueError(f"Missing external definitions in {block}: {links}")
        definitions.update(links)
    provisions = {item["provision"] for item in DATA}
    for item in DATA:
        section = item["section"]
        subsections = re.findall(r"\(([\w.]+)\)", item["provision"][len(section):])
        for sections, _ in sources.values():
            element = sections[section]
            for component in subsections:
                element = find_labelled(element, component)
                if element is None:
                    raise ValueError(f"Missing bilingual provision: {item['provision']}")
        sections, parents = sources["fr" if item["id"] == FR_ONLY else "en"]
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
                override["kind"] != "deeming" and override["target"] in provisions
            )
        if set(item["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link: {item['id']}")
    for rid, target, kind in COMBINATIONS:
        if not any(o["target"] == target and o["kind"] == kind for o in rules[rid]["overrides"]):
            raise ValueError(f"Missing golden edge: {rid} -> {target}")
    for name, rid, days, expected in GOLDEN_CAPS:
        if Fraction(rules[rid]["formula"]["rate"][0]) * days != expected:
            raise ValueError(f"Wrong golden custody-credit ceiling: {name}")
    render(DATA, definitions)
    RULE_JSON.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [o for item in DATA for o in item["overrides"]]
    resolved = sum(o["targetEncoded"] for o in edges)
    kinds = Counter(item["kind"] for item in DATA)
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(kinds.items()))}; "
          f"{len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combinations; {len(GOLDEN_CAPS)} worked caps")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
