#!/usr/bin/env python3
"""Check and render Criminal Code ss. 723–726.3 (claim #1300)."""

import json
from collections import Counter
from pathlib import Path
import re

from accounting import find_labelled, load_sections, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-sentencing-procedure-hearing"
MODULE = "SentencingHearings"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("723", "724", "725", "726", "726.1", "726.11", "726.2", "726.21", "726.22", "726.3")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
COURT = "CC-716-COURT"
AG = "CC-2-AG"
VICTIM = "CC-2-VICTIM"
EXTERNAL_DEFINITIONS = {
    "cc-foundations-general": {AG, VICTIM},
    "cc-sentencing-procedure-commencement": {COURT},
}

BEFORE = "Before the court determines the sentence."
SENTENCING = "The court is determining the sentence."
JURY = "The court is composed of a judge and jury."
DISPUTE = "A fact relevant to determining the sentence is disputed."
IMPOSING = "The court is imposing sentence."
BOTH_CONSENT = "Both the Attorney General and the offender consent."
REASONABLE_DOUBT = "724(3)(e)"
PUBLIC_INTEREST = "The court does not consider separate prosecution necessary in the public interest for the charge in question."
OTHER_CONVICTIONS = (SENTENCING, "The same court found the offender guilty of each other offence.",
                     "It is possible and appropriate to do so.")
GUILTY_PLEA = (SENTENCING, BOTH_CONSENT,
               "The offender consents to plead guilty to the outstanding charge and actually pleads guilty.",
               "The court has jurisdiction to try the charge.", PUBLIC_INTEREST)
VIOLENCE_SCOPE = (
    "Section 3.01(1) includes offences of a sexual nature or committed for a sexual purpose, criminal harassment "
    "(s. 264), and offences under ss. 279.01 and 279.011. For this endorsement, the offence must be against "
    "the offender's intimate partner."
)


def rule(suffix, provision, kind, actor, statement, quote, *, conditions=(), overrides=(), definitions=(COURT,)):
    return {
        "id": f"CC-{suffix}", "provision": provision,
        "section": provision.split("(")[0], "kind": kind, "actor": actor,
        "statement": statement, "conditions": list(conditions),
        "overrides": list(overrides), "quote": quote, "defLinks": list(definitions),
        "amounts": [], "formula": None,
    }


def endorsement(section, trigger, fact, anchor, onset, dependency=()):
    return [
        rule(f"{section}-ENDORSE", section, "duty", "the court",
             f"The court must endorse {fact} on the information or indictment, as the case may be.",
             anchor, conditions=(trigger, onset, *dependency)),
        rule(f"{section}-PROOF", section, "definition", "the Act",
             f"The endorsement is proof of {fact} in the absence of evidence to the contrary.",
             "in the absence of evidence to the contrary, the endorsement is proof of that fact",
             conditions=(trigger, onset, *dependency, "An endorsement under this section exists.",
                         "There is no evidence to the contrary."),
             definitions=()),
    ]


DATA = [
    rule("723-1", "723(1)", "duty", "the court",
         "Give the prosecutor and the offender (or the offender's counsel, as applicable in the French text) an opportunity to make submissions on facts relevant to the proposed sentence.",
         "a court shall give the prosecutor and the offender an opportunity to make submissions",
         conditions=(BEFORE,)),
    rule("723-2", "723(2)", "duty", "the court",
         "Hear all relevant evidence presented by the prosecutor or the offender.",
         "The court shall hear any relevant evidence",
         conditions=("The prosecutor or the offender presents relevant evidence at sentencing.",)),
    rule("723-3", "723(3)", "power", "the court",
         "On its own motion the court may require production of evidence that would assist it in determining the appropriate sentence.",
         "The court may, on its own motion, after hearing argument from the prosecutor and the offender",
         conditions=("The court acts on its own motion.", "The court has heard argument from the prosecutor and the offender.",
                     "The evidence would assist in determining the appropriate sentence.")),
    rule("723-4", "723(4)", "power", "the court",
         "Compel a person who is a compellable witness to appear to assist it in determining the appropriate sentence.",
         "the court may, after consulting the parties, compel the appearance of any person who is a compellable witness",
         conditions=("The court has consulted the parties.", "Compulsion is necessary in the interests of justice.",
                     "The person is a compellable witness whose appearance would assist in determining the appropriate sentence.")),
    rule("723-5-HEARSAY", "723(5)", "permission", "the sentencing court",
         "Hearsay evidence is admissible at sentencing proceedings.",
         "Hearsay evidence is admissible at sentencing proceedings",
         conditions=("The proceeding is a sentencing proceeding.",)),
    rule("723-5-COMPEL", "723(5)", "power", "the court",
         "The court may compel testimony under the separate interests-of-justice test in subsection (5).",
         "if the court considers it to be in the interests of justice, compel a person to testify",
         conditions=("The proceeding is a sentencing proceeding.", "The court considers compulsion in the interests of justice.",
                     "The person has personal knowledge of the matter (paragraph (a)).",
                     "The person is reasonably available; the French text says normally available to appear (paragraph (b)).",
                     "The person is a compellable witness (paragraph (c)).")),
    rule("724-1", "724(1)", "power", "the court",
         "The court may accept as proved information disclosed at trial or at sentencing and facts agreed on by the prosecutor and the offender.",
         "a court may accept as proved any information disclosed at the trial or at the sentencing proceedings",
         conditions=(SENTENCING, "The information was disclosed during trial or sentencing, or both the prosecutor and the offender agreed on the fact.")),
    rule("724-2A", "724(2)(a)", "duty", "the court",
         "Accept as proved all express or implied facts essential to the jury's guilty verdict.",
         "shall accept as proven all facts, express or implied, that are essential to the jury’s verdict of guilty",
         conditions=(JURY, "The fact was essential to the jury's guilty verdict.")),
    rule("724-2B", "724(2)(b)", "power", "the court",
         "Find another relevant fact disclosed by the trial evidence proved, or hear evidence about that fact from either party.",
         "may find any other relevant fact that was disclosed by evidence at the trial to be proven",
         conditions=(JURY, "The other fact is relevant and was disclosed by trial evidence.")),
    rule("724-3A", "724(3)(a)", "duty", "the court",
         "Request evidence of the disputed fact's existence unless satisfied that sufficient evidence was adduced at trial.",
         "the court shall request that evidence be adduced as to the existence of the fact",
         conditions=(DISPUTE, "The court is not satisfied that sufficient evidence was adduced at the trial.")),
    rule("724-3B", "724(3)(b)", "duty", "the party relying on the disputed fact",
         "The party wishing to rely on a disputed relevant fact bears the burden of proving it, including when the fact appears in a presentence report.",
         "the party wishing to rely on a relevant fact, including a fact contained in a presentence report, has the burden of proving it",
         conditions=(DISPUTE, "The party wishes to rely on the fact."), definitions=()),
    rule("724-3C", "724(3)(c)", "permission", "either party",
         "Cross-examine any witness called by the other party.",
         "either party may cross-examine any witness called by the other party",
         conditions=(DISPUTE, "The other party called the witness."), definitions=()),
    rule("724-3D", "724(3)(d)", "duty", "the court",
         "Subject to paragraph (e), be satisfied on a balance of probabilities that the disputed fact exists before relying on it to determine sentence.",
         "the court must be satisfied on a balance of probabilities of the existence of the disputed fact",
         conditions=(DISPUTE, "The court proposes to rely on the fact to determine the sentence.", "Paragraph (e) does not govern the fact."),
         overrides=({"kind": "subjectTo", "target": REASONABLE_DOUBT, "words": "subject to paragraph (e)",
                     "note": "The prosecutor must prove an aggravating fact or prior conviction beyond reasonable doubt under paragraph (e)."},)),
    rule("724-3E", REASONABLE_DOUBT, "duty", "the prosecutor",
         "Establish the existence of any disputed aggravating fact or previous conviction of the offender by proof beyond a reasonable doubt.",
         "the prosecutor must establish, by proof beyond a reasonable doubt",
         conditions=(DISPUTE, "The dispute concerns an aggravating fact or previous conviction of the offender."), definitions=()),
    rule("725-1A", "725(1)(a)", "duty", "the court",
         "Consider the other offences of which the same court found the offender guilty when it is possible and appropriate to do so.",
         "shall consider, if it is possible and appropriate to do so",
         conditions=OTHER_CONVICTIONS),
    rule("725-1A-SENTENCE", "725(1)(a)", "duty", "the court",
         "Determine the sentence to impose for each of the other offences of which the same court found the offender guilty when it is possible and appropriate to do so.",
         "shall determine the sentence to be imposed for each of those offences",
         conditions=OTHER_CONVICTIONS),
    rule("725-1B", "725(1)(b)", "duty", "the court",
         "Consider each eligible outstanding charge against the offender, subject to the court's public-interest separate-prosecution exception.",
         "shall consider, if the Attorney General and the offender consent",
         conditions=GUILTY_PLEA, definitions=(COURT, AG)),
    rule("725-1B-SENTENCE", "725(1)(b)", "duty", "the court",
         "Determine the sentence to impose for each eligible outstanding charge, subject to the court's public-interest separate-prosecution exception.",
         "shall determine the sentence to be imposed for each charge",
         conditions=GUILTY_PLEA, definitions=(COURT, AG)),
    rule("725-1B.1", "725(1)(b.1)", "duty", "the court",
         "Consider each eligible outstanding charge against the offender, except where the court considers separate prosecution necessary in the public interest. All five statutory conditions apply.",
         "shall consider any outstanding charges against the offender",
         conditions=(SENTENCING, PUBLIC_INTEREST,
                     "(i) Both the Attorney General and the offender consent.",
                     "(ii) The court has jurisdiction to try each charge.",
                     "(iii) Each charge was described in open court. The French text says the proceeding took place in a public hearing.",
                     "(iv) The offender agreed with the facts asserted in the description of each charge. The French text says the offender acknowledged the truth of the facts in question.",
                     "(v) The offender acknowledged having committed the offence described in each charge."), definitions=(COURT, AG)),
    rule("725-1C", "725(1)(c)", "power", "the court",
         "Consider facts that form part of the circumstances of the offence and could form the basis of a separate charge.",
         "may consider any facts forming part of the circumstances of the offence",
         conditions=(SENTENCING, "The facts form part of the circumstances of the offence and could support a separate charge.")),
    rule("725-1.1", "725(1.1)", "duty", "the Attorney General",
         "Take the public interest into account before giving consent for paragraph (1)(b) or (1)(b.1).",
         "the Attorney General shall take the public interest into account before consenting",
         conditions=("Consent under paragraph (1)(b) or (1)(b.1) is under consideration.",), definitions=(AG,)),
    rule("725-2A", "725(2)(a)", "duty", "the court",
         "Note the outstanding charges considered under paragraph (1)(b.1) on the information or indictment.",
         "any outstanding charges considered in determining the sentence under paragraph (1)(b.1)",
         conditions=("An outstanding charge was considered in determining sentence under paragraph (1)(b.1).",)),
    rule("725-2B", "725(2)(b)", "duty", "the court",
         "Note the facts considered under paragraph (1)(c) on the information or indictment.",
         "any facts considered in determining the sentence under paragraph (1)(c)",
         conditions=("Facts were considered in determining sentence under paragraph (1)(c).",)),
    rule("725-2-BAR", "725(2)", "prohibition", "a person bringing further proceedings",
         "Further proceedings may not be taken for an offence described in the charges the court must note under paragraph (a) or disclosed by the facts it must note under paragraph (b), unless the underlying conviction for which sentence is imposed is set aside or quashed on appeal.",
         "no further proceedings may be taken with respect to any offence described in those charges or disclosed by those facts",
         conditions=("The offence was described in a charge the court must note under paragraph (a) or disclosed by facts it must note under paragraph (b).",
                     "The underlying conviction has not been set aside or quashed on appeal."), definitions=()),
    rule("726-ALLOCUTION", "726", "duty", "the court",
         "Before determining sentence, ask the offender, if present, whether they have anything to say. The French text expresses this as giving the present offender the opportunity to make submissions.",
         "the court shall ask whether the offender, if present, has anything to say",
         conditions=(BEFORE, "The offender is present.")),
    rule("726.1-CONSIDER", "726.1", "duty", "the court",
         "Consider all relevant information placed before the court, including representations or submissions by or on behalf of the prosecutor or the offender.",
         "a court shall consider any relevant information placed before it",
         conditions=(SENTENCING, "Relevant information was placed before the court.")),
    *endorsement("726.11", "An offender is found guilty under s. 263.1(1).",
                 "the included offence referred to in s. 263.1(1) and proved by the evidence",
                 "the included offence that has been proved by the evidence",
                 "Section 726.11 is in force from July 17, 2026.",
                 ("From July 18, 2026 the offence reference in s. 263.1(1) is read with s. 3.01(1) and (2)(b.1).",)),
    rule("726.2-STATE", "726.2", "duty", "the court",
         "State the terms of the sentence imposed and the reasons for it.",
         "a court shall state the terms of the sentence imposed, and the reasons for it",
         conditions=(IMPOSING,)),
    rule("726.2-RECORD", "726.2", "duty", "the court",
         "Enter the sentence terms and reasons into the record of the proceedings. The French text expresses the record requirement in the passive voice.",
         "enter those terms and reasons into the record of the proceedings",
         conditions=(IMPOSING,)),
    *endorsement("726.21",
                 "The court finds the offender guilty of an offence involving the use, threat or attempt of violence against the offender's intimate partner, including an offence against that partner within s. 3.01(1) and (2)(e).",
                 "the fact that the offence involved violence used, threatened or attempted against the offender's intimate partner as read with s. 3.01",
                 "the court shall endorse that fact on the information or indictment",
                 "Section 726.21 is in force from July 18, 2026, including matters or proceedings ongoing at commencement under S.C. 2026, c. 19, s. 113.",
                 (VIOLENCE_SCOPE,)),
    *endorsement("726.22", "An offender is found guilty under s. 320.1001(1).",
                 "the included offence proved by the evidence", "the included offence that has been proved by the evidence",
                 "The coordinated s. 726.22 is in force from July 18, 2026."),
    rule("726.3-INQUIRE", "726.3", "duty", "the court",
         "Ask the prosecutor whether reasonable steps were taken to determine whether the victim wishes to receive information about the sentence and its administration.",
         "a court must inquire of the prosecutor if reasonable steps were taken",
         conditions=(IMPOSING, "Section 726.3 is in force from October 26, 2023."), definitions=(COURT, VICTIM)),
    rule("726.3-RECORD", "726.3", "duty", "the court",
         "Enter the victim's wishes concerning information about the sentence and its administration in the record of proceedings if those wishes are known. The French text expresses the record requirement in the passive voice.",
         "if known, enter the victim’s wishes into the record of the proceedings",
         conditions=(IMPOSING, "The victim's wishes are known.", "Section 726.3 is in force from October 26, 2023."), definitions=(COURT, VICTIM)),
]


COMBINATIONS = [
    ("CC-724-3D", REASONABLE_DOUBT, "subjectTo"),
]

GOLDEN_KINDS = [
    ("hearsay", "CC-723-5-HEARSAY", "permission"),
    ("compel_testimony", "CC-723-5-COMPEL", "power"),
    ("jury_fact", "CC-724-2A", "duty"),
    ("aggravating_fact", "CC-724-3E", "duty"),
    ("pending_charge", "CC-725-1B.1", "duty"),
    ("further_proceedings", "CC-725-2-BAR", "prohibition"),
    ("personal_submissions", "CC-726-ALLOCUTION", "duty"),
    ("endorsement_proof", "CC-726.21-PROOF", "definition"),
    ("record_preferences", "CC-726.3-RECORD", "duty"),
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
        "-- Claim #1300, stmt-ecbed150. Criminal Code ss. 723–726.3.",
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
        links = ", ".join(map(lean_str, item["defLinks"]))
        lines.extend([f"    defLinks := [{links}] }}", ""])
    names = ", ".join(lean_name(item["id"]) for item in rules)
    lines.extend([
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
                override["kind"] != "deeming" and override["target"] in provisions
            )
        if set(item["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link: {item['id']}")
    for rid, target, kind in COMBINATIONS:
        if not any(o["target"] == target and o["kind"] == kind for o in rules[rid]["overrides"]):
            raise ValueError(f"Missing golden edge: {rid} -> {target}")
    for name, rid, kind in GOLDEN_KINDS:
        if rules[rid]["kind"] != kind:
            raise ValueError(f"Wrong golden kind: {name}")
    render(DATA, definitions)
    RULE_JSON.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [o for item in DATA for o in item["overrides"]]
    resolved = sum(o["targetEncoded"] for o in edges)
    kinds = Counter(item["kind"] for item in DATA)
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(kinds.items()))}; "
          f"{len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combinations; {len(GOLDEN_KINDS)} golden kind theorems")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
