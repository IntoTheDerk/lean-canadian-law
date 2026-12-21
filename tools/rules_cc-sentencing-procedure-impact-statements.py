#!/usr/bin/env python3
"""Check and render Criminal Code ss. 722–722.2.

Claim #1291, statement hash stmt-bf97569f. The block concerns the
sentencing and discharge uses of victim and community impact statements.
The pre-draft scope, historical saving and associated rules are recorded
with the block's verification evidence.
"""

import json
from collections import Counter
from pathlib import Path
import re

from accounting import find_labelled, load_sections, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-sentencing-procedure-impact-statements"
MODULE = "SentencingImpactStatements"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("722", "722.1", "722.2")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
COURT = "CC-716-COURT"
VICTIM = "CC-2-VICTIM"
EXTERNAL_DEFINITIONS = {
    "cc-foundations-general": {VICTIM},
    "cc-sentencing-procedure-commencement": {COURT},
}

SENTENCING = "The court is determining the sentence or whether to discharge the offender under s. 730."
INQUIRY = "As soon as feasible after a finding of guilt, and before imposing sentence."
ADJOURNMENT = "The court is satisfied the adjournment would not interfere with the proper administration of justice."
VIEWING = "Arrangements allow both the offender and the judge or justice to watch by closed-circuit television or videoconference."
COUNSEL = "The offender is permitted to communicate with their counsel while watching (French: during the presentation)."
PHOTO = "In the court's opinion, the photograph would not disrupt the proceedings."


def rule(suffix, provision, kind, actor, statement, quote, *,
         conditions=(), overrides=(), definitions=()):
    return {
        "id": f"CC-{suffix}", "provision": provision,
        "section": provision.split("(")[0], "kind": kind, "actor": actor,
        "statement": statement, "conditions": list(conditions),
        "overrides": list(overrides), "quote": quote, "defLinks": list(definitions),
        "amounts": [], "formula": None,
    }


def exclusion_edge(target):
    return dict(kind="exception", target=target,
                words="shall not present", note="Limits only presentation outside the courtroom.")


def presentation(section, sub, presenter, request, definitions):
    """The same four statutory modes occur in both statement provisions."""
    modes = [
        ("a", "by reading it.", "reading it", ()),
        ("b", f"by reading it in the presence and close proximity of a support person of {presenter}'s choice or a support animal.",
         "or a support animal", ()),
        ("c", "by reading it outside the courtroom or behind a screen or other device that lets the presenter avoid seeing the offender. "
         "The separate outside-courtroom safeguards apply.",
         "reading it outside the court room or behind a screen or other device",
         ("The reading is outside the courtroom or uses a screen or another device that lets the presenter avoid seeing the offender.",)),
        ("d", "in another manner that the court considers appropriate.",
         "presenting it in any other manner that the court considers appropriate",
         ("The court considers the proposed manner appropriate.",)),
    ]
    return [
        rule(f"{section}-{sub}{letter.upper()}", f"{section}({sub})({letter})", "duty", "the court",
             f"On request, the court must permit {presenter} to present the statement {statement}",
             quote, conditions=(request, *additional_conditions), definitions=definitions)
        for letter, statement, quote, additional_conditions in modes
    ]


DATA = [
    rule("722-1", "722(1)", "duty", "the court",
         "When sentencing or deciding a discharge under s. 730 for any offence, the court must consider a compliant, filed victim statement. It describes the physical or emotional harm, property damage or economic loss the offender's offence caused the victim and the offence's impact on the victim.",
         "the court shall consider any statement of a victim prepared in accordance with this section and filed with the court",
         conditions=(SENTENCING, "A victim statement was prepared in accordance with s. 722 and filed with the court.",
                     "It describes the specified offence-caused harms or loss and the impact of the offence on the victim."),
         definitions=(COURT, VICTIM)),
    rule("722-2", "722(2)", "duty", "the court",
         "The court must ask the prosecutor whether reasonable steps were taken to give the victim a chance to prepare a statement under subsection (1), as soon as feasible after guilt is found and before sentencing.",
         "the court shall inquire of the prosecutor if reasonable steps have been taken",
         conditions=(INQUIRY,), definitions=(COURT, VICTIM)),
    rule("722-3", "722(3)", "power", "the court",
         "The court may adjourn to allow the victim to prepare a statement under subsection (1) or present evidence under subsection (9), on an application from the prosecutor or a victim or on its own motion, subject to the proper-administration-of-justice test.",
         "On application of the prosecutor or a victim or on its own motion",
         conditions=("A prosecutor or victim applies, or the court moves on its own initiative.",
                     "The adjournment allows the victim to prepare the statement or present evidence under subsection (9).",
                     ADJOURNMENT), definitions=(COURT, VICTIM)),
    rule("722-4", "722(4)", "duty", "the preparer of the victim statement",
         "Prepare the statement in writing on Form 34.2 in Part XXVIII under the procedures of the program designated for that purpose by the lieutenant governor in council of the province where the court exercises jurisdiction. The French text identifies the province where the court sits. Form details and local designation procedures are outside this slice.",
         "The statement must be prepared in writing, using Form 34.2 in Part XXVIII",
         definitions=(COURT,)),
    *presentation("722", "5", "the victim", "The victim requests to present the statement in this mode.", (COURT, VICTIM)),
    rule("722-6A", "722(6)(a)", "permission", "the victim presenting the statement",
         "During presentation, the victim may have a photograph of themselves from before the offence if the court considers it non-disruptive.",
         "the victim may have with them a photograph of themselves taken before the commission of the offence",
         conditions=("Presentation is underway and the victim has a photograph of themselves taken before the offence.", PHOTO),
         definitions=(COURT, VICTIM)),
    rule("722-6B", "722(6)(b)", "permission", "the individual presenting the statement for the victim",
         "During presentation on the victim's behalf, the presenter may have a photograph of the victim from before the offence if the court considers it non-disruptive. Representative eligibility remains governed by s. 2.2.",
         "that individual may have with them a photograph of the victim taken before the commission of the offence",
         conditions=("The individual is presenting for the victim and has a photograph of the victim taken before the offence.", PHOTO),
         definitions=(COURT, VICTIM)),
    rule("722-7", "722(7)", "applicationGate", "the victim presenting the statement",
         "Outside-room presentation is permitted only if the offender and the judge or justice can watch by closed-circuit television or videoconference and the offender is permitted to communicate with their counsel while watching. The French text ties that permission to the presentation.",
         "The victim shall not present the statement outside the court room unless arrangements are made",
         conditions=("The presentation is outside the courtroom.", VIEWING, COUNSEL),
         overrides=(exclusion_edge("722(5)(c)"),), definitions=(VICTIM,)),
    rule("722-8", "722(8)", "duty", "the court",
         "When assessing the victim statement, take into account the portions the court considers relevant to the decision in subsection (1) and disregard the rest.",
         "shall take into account the portions of the statement that it considers relevant",
         conditions=("The court is considering the statement for a determination under subsection (1).",
                     "Its assessment of relevance governs which portions it takes into account; it disregards all other portions."),
         definitions=(COURT,)),
    rule("722-9", "722(9)", "power", "the court",
         "The court may consider other evidence concerning any victim of the offence for sentencing or a s. 730 discharge decision. This applies regardless of whether a statement was prepared and filed in accordance with this section.",
         "the court may consider any other evidence concerning any victim of the offence",
         conditions=(SENTENCING,), definitions=(COURT, VICTIM)),
    rule("722.1-COPY", "722.1", "duty", "the clerk of the court",
         "As soon as practicable after a finding of guilt, give a copy of the subsection 722(1) statement to the offender or defence counsel and also to the prosecutor.",
         "The clerk of the court shall provide a copy of a statement referred to in subsection 722(1)",
         conditions=("There is a finding of guilt and a subsection 722(1) statement to copy.",
                     "Delivery takes place as soon as practicable after the finding."), definitions=(COURT,)),
    rule("722.2-1", "722.2(1)", "duty", "the court",
         "When sentencing or deciding discharge under s. 730 for any offence, the court must consider a compliant filed statement made by an individual on the community's behalf, describing the offence-caused harm or loss and impact on the community. The French text expressly attaches filing to the individual acting for the community.",
         "the court shall consider any statement made by an individual on a community’s behalf",
         conditions=(SENTENCING, "An individual made the statement on behalf of the community.",
                     "The statement was prepared in accordance with this section and filed with the court; French expressly attributes filing to the individual acting for the community.",
                     "It identifies the offence-caused harm or loss and the impact on the community."),
         definitions=(COURT,)),
    rule("722.2-1.1", "722.2(1.1)", "duty", "the court",
         "As soon as feasible after guilt is found and before imposing sentence, the court must ask the prosecutor whether reasonable steps were taken to provide an opportunity to prepare the subsection (1) statement.",
         "the court shall inquire of the prosecutor whether reasonable steps have been taken",
         conditions=(INQUIRY,), definitions=(COURT,)),
    rule("722.2-1.2", "722.2(1.2)", "power", "the court",
         "On application from the prosecutor or the community or on its own motion, the court may adjourn to allow preparation of the subsection (1) statement or presentation of evidence under subsection (6), subject to the proper-administration-of-justice test.",
         "On application of the prosecutor or the community or on its own motion",
         conditions=("The prosecutor or community applies, or the court moves on its own initiative.",
                     "The adjournment allows the statement to be prepared or other evidence to be presented under subsection (6).",
                     ADJOURNMENT), definitions=(COURT,)),
    rule("722.2-2", "722.2(2)", "duty", "the preparer of the community statement",
         "Prepare the statement in writing on Form 34.3 in Part XXVIII under the procedures of the program designated for that purpose by the lieutenant governor in council of the province where the court exercises jurisdiction. The French text identifies the province where the court sits. Form details and local designation procedures are outside this slice.",
         "The statement must be prepared in writing, using Form 34.3 in Part XXVIII",
         definitions=(COURT,)),
    *presentation("722.2", "3", "the individual making the statement",
                  "The individual making the statement requests to present it in this mode.", (COURT,)),
    rule("722.2-4", "722.2(4)", "applicationGate", "the individual making the statement",
         "Outside-room presentation is permitted only if the offender and the judge or justice can watch by closed-circuit television or videoconference and the offender is permitted to communicate with their counsel while watching. The French text ties that permission to the presentation.",
         "The individual making the statement shall not present it outside the court room unless arrangements are made",
         conditions=("The presentation is outside the courtroom.", VIEWING, COUNSEL),
         overrides=(exclusion_edge("722.2(3)(c)"),)),
    rule("722.2-5", "722.2(5)", "duty", "the clerk of the court",
         "As soon as feasible after a finding of guilt, give a copy of the community statement to the offender or defence counsel and also to the prosecutor.",
         "The clerk of the court shall, as soon as feasible after a finding of guilt, provide a copy",
         conditions=("There is a finding of guilt and a community statement to copy.",
                     "Delivery takes place as soon as feasible after the finding."), definitions=(COURT,)),
    rule("722.2-6", "722.2(6)", "power", "the court",
         "The court may consider other evidence concerning the community for sentencing or a s. 730 discharge decision, regardless of whether a statement was prepared and filed in accordance with the section.",
         "the court may consider any other evidence concerning the community",
         conditions=(SENTENCING,), definitions=(COURT,)),
]


COMBINATIONS = [
    ("CC-722-7", "722(5)(c)", "exception"),
    ("CC-722.2-4", "722.2(3)(c)", "exception"),
]

GOLDEN_KINDS = [
    ("consider_victim", "CC-722-1", "duty"),
    ("victim_support", "CC-722-5B", "duty"),
    ("victim_photo", "CC-722-6A", "permission"),
    ("representative_photo", "CC-722-6B", "permission"),
    ("victim_copy", "CC-722.1-COPY", "duty"),
    ("community_copy", "CC-722.2-5", "duty"),
    ("community_adjournment", "CC-722.2-1.2", "power"),
    ("community_other_evidence", "CC-722.2-6", "power"),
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
        "-- Claim #1291, stmt-bf97569f. Criminal Code ss. 722–722.2.",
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
