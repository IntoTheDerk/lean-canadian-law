#!/usr/bin/env python3
"""Check and render Criminal Code ss. 361–365 (claim #1322)."""

import json
from collections import Counter
from pathlib import Path
import re

from accounting import find_labelled, load_sections, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-false-pretences"
MODULE = "FalsePretences"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ('361', '362', '363', '364')
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXTERNAL_DEFINITIONS = {'cc-foundations-general': {'CC-2-VS', 'CC-2-PROP'}, 'cc-parties-defences': {'CC-2-ORG'}}


def rule(suffix, provision, kind, actor, statement, quote, *, conditions=(), overrides=(), definitions=(), amounts=()):
    return {
        "id": f"CC-{suffix}", "provision": provision,
        "section": provision.split("(")[0], "kind": kind, "actor": actor,
        "statement": statement, "conditions": list(conditions),
        "overrides": list(overrides), "quote": quote, "defLinks": list(definitions),
        "amounts": list(amounts), "formula": None,
    }


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


ACTOR = "a person"
ACCUSED = "the accused"
FALSE = "CC-361-1"
CHEQUE_362 = "CC-362-5"
CHEQUE_364 = "CC-364-3"
ORG = "CC-2-ORG"
SECURITY = "CC-2-VS"
FALSE_FINANCES = "The writing is false and concerns the financial condition, means or ability to pay of the actor or of a person or organization the actor is interested in or acts for."
PROP = "CC-2-PROP"
FINANCIAL_PURPOSES = (
    "delivery of personal property", "payment of money", "making of a loan",
    "grant or extension of credit", "discount of an account receivable",
    "making, accepting, discounting or endorsing of a bill of exchange, cheque, draft or promissory note",
)
INDICTMENT = "The offence proceeds by indictment."
SUMMARY = "The offence proceeds by summary conviction."
OBTAINING = "The accused committed the offence in paragraph 362(1)(a)."
HIGH = "The property obtained is a testamentary instrument within section 2 or what was obtained exceeds $5,000."
LOW = "The value of what was obtained is at most $5,000."
FINANCIAL_OFFENCE = "The accused committed an offence under paragraph 362(1)(b), (c) or (d)."
SECURITY_OFFENCE = "With intent to defraud or injure another person, the actor causes or induces someone by false pretence to do an act in paragraph (a) or (b)."
REBUT_362 = "unless the court is satisfied by evidence"
PRESUME_362 = "it shall be presumed to have been obtained by a false pretence"
REBUT_364 = "in the absence of any evidence to the contrary"
PROOF_364 = "is, in the absence of any evidence to the contrary, proof of fraud"
NONPAYMENT = "In proceedings under this section, the evidence shows the accused obtained food, a beverage or accommodation at a business providing it and did not pay for it."
STAY = "Food, beverages and accommodation are covered. French uses 'd’autres commodités' for the third category. Any application to amenities beyond accommodation is reserved."
CHEQUE_SCOPE = (
    "cheque includes its ordinary meaning and a bill of exchange drawn on an institution whose business practice is to honour bills of exchange drawn on it by its depositors. "
    "English also mentions a practice confined to particular kinds of bills, while French uses 'de tout genre'. The particular-kind-only case is reserved."
)
CHEQUE_PRACTICE = "For the extension, the bill is drawn on an institution that makes a business practice of honouring bills of exchange drawn on it by its depositors."
CAUSE = "The actor intended to defraud or injure another person and caused or induced someone by false pretence."
PLACE = "The food, beverage or accommodation was obtained at a place in the business of providing the relevant item."

DATA = [
    rule("361-1", "361(1)", "definition", "the Act",
         "A false pretence is a representation of present or past fact in words or otherwise, known by its maker to be false and made with fraudulent intent to induce the recipient to act on it.",
         "a representation of a matter of fact either present or past"),
    rule("361-2", "361(2)", "applicationGate", "the court deciding whether there was a false pretence",
         "Exaggerated praise or depreciation of the quality of anything qualifies as a false pretence only if it amounts to fraudulent misrepresentation of fact.",
         "is not a false pretence unless",
         conditions=("The representation is exaggerated praise or depreciation concerning quality.", "The exaggeration does not amount to fraudulent misrepresentation of fact."),
         overrides=(edge("exception", "361(1)", "is not a false pretence unless"),), definitions=(FALSE,)),
    rule("361-3", "361(3)", "definition", "the Act",
         "For subsection (2), whether praise or depreciation amounts to fraudulent misrepresentation of fact is a question of fact.",
         "it is a question of fact whether commendation or depreciation amounts to a fraudulent misrepresentation of fact",
         conditions=("Subsection (2) is engaged.",)),
    rule("362-1A", "362(1)(a)", "prohibition", ACTOR,
         "It is an offence to obtain anything in respect of which theft may be committed, or cause its delivery to another, by false pretence directly or through a contract obtained by false pretence.",
         "obtains anything in respect of which the offence of theft may be committed or causes it to be delivered to another person",
         conditions=("The thing is capable of being stolen under the Code. Section 322 is the general theft provision.", "The false pretence operates directly or through a contract obtained by false pretence."), definitions=(FALSE,)),
    rule("362-1B", "362(1)(b)", "prohibition", ACTOR,
         "It is an offence to obtain credit by false pretence or by fraud.",
         "obtains credit by a false pretence or by fraud",
         conditions=("The actor obtains credit by false pretence or fraud.",), definitions=(FALSE,)),
    rule("362-1C", "362(1)(c)", "prohibition", ACTOR,
         "It is an offence knowingly to make or cause to be made, directly or indirectly, a false written financial statement with intent that it be relied upon for any of the six listed procurement purposes.",
         "knowingly makes or causes to be made, directly or indirectly, a false statement in writing",
         conditions=(FALSE_FINANCES, "The actor knowingly makes or causes the false writing to be made, directly or indirectly, intending reliance.", "The actor’s purpose is to procure, in any form, one of the six listed outcomes for themself or the person or organization whose finances the statement concerns: " + "; ".join(FINANCIAL_PURPOSES) + "."), definitions=(ORG, CHEQUE_362, PROP)),
    rule("362-1D", "362(1)(d)", "prohibition", ACTOR,
         "It is an offence to procure any of the six listed benefits on the faith of a false written financial statement, knowing the statement has been made and is false.",
         "procures on the faith of that statement",
         conditions=(FALSE_FINANCES, "The actor knows the false writing was made and actually procures a listed outcome on its faith for themself or the person or organization concerned.", "The thing actually procured is one of the six in paragraph (c): " + "; ".join(FINANCIAL_PURPOSES) + "."), definitions=(ORG, CHEQUE_362, PROP)),
    rule("362-2A-I", "362(2)(a)(i)", "penalty", ACCUSED,
         "On indictment the maximum is ten years’ imprisonment under this branch.",
         "an indictable offence and liable to imprisonment for a term of not more than 10 years",
         conditions=(OBTAINING, HIGH, INDICTMENT), definitions=(PROP,), amounts=(("value threshold in CAD",5000,1),("maximum imprisonment in years",10,1))),
    rule("362-2A-II", "362(2)(a)(ii)", "penalty", ACCUSED,
         "The offence may proceed by summary conviction under this branch. The general summary penalty under subsection 787(1) is outside the slice.",
         "an offence punishable on summary conviction",
         conditions=(OBTAINING, HIGH, SUMMARY), definitions=(PROP,), amounts=(("value threshold in CAD",5000,1),)),
    rule("362-2B-I", "362(2)(b)(i)", "penalty", ACCUSED,
         "On indictment the express maximum in this branch is two years’ imprisonment. The text supplies no express priority for a testamentary instrument that also meets the low-value language.",
         "of an indictable offence and is liable to imprisonment for a term not exceeding two years",
         conditions=(OBTAINING, LOW, INDICTMENT), amounts=(("value threshold in CAD",5000,1),("maximum imprisonment in years",2,1))),
    rule("362-2B-II", "362(2)(b)(ii)", "penalty", ACCUSED,
         "The offence may proceed by summary conviction under this branch. The general summary penalty under subsection 787(1) is outside the slice.",
         "of an offence punishable on summary conviction",
         conditions=(OBTAINING, LOW, SUMMARY), amounts=(("value threshold in CAD",5000,1),)),
    rule("362-3A", "362(3)(a)", "penalty", ACCUSED,
         "On indictment the maximum is ten years’ imprisonment.",
         "an indictable offence and liable to imprisonment for a term of not more than 10 years",
         conditions=(FINANCIAL_OFFENCE, INDICTMENT), amounts=(("maximum imprisonment in years",10,1),)),
    rule("362-3B", "362(3)(b)", "penalty", ACCUSED,
         "The offence may proceed by summary conviction. The general summary penalty under subsection 787(1) is outside the slice.",
         "an offence punishable on summary conviction",
         conditions=(FINANCIAL_OFFENCE, SUMMARY)),
    rule("362-4", "362(4)", "definition", "the Act",
         "Presume the accused obtained the thing by false pretence when the cheque conditions are satisfied, subject to the statutory rebuttal.",
         PRESUME_362,
         conditions=("The proceeding is under paragraph 362(1)(a).", "The evidence in that proceeding shows the accused obtained a thing by the qualifying cheque.", "On presentation for payment within a reasonable time, the cheque was dishonoured for no or insufficient funds on deposit to the accused’s credit at the drawee bank or other institution.", "The court is not satisfied on the evidence that at issuance the accused reasonably believed it would be honoured if presented within a reasonable time after issuance."),
         overrides=(edge("deeming", "obtaining by false pretence", PRESUME_362), edge("exception", "362(4)", REBUT_362)),
         definitions=(FALSE, CHEQUE_362)),
    rule("362-5", "362(5)", "definition", "the Act",
         "For section 362, " + CHEQUE_SCOPE,
         "cheque includes, in addition to its ordinary meaning",
         conditions=("The definition is applied in section 362.", CHEQUE_PRACTICE)),
    rule("363-A", "363(a)", "prohibition", ACTOR,
         "It is an offence, with intent to defraud or injure another person, to use false pretence to cause or induce someone to execute, make, accept, endorse or destroy the whole or any part of a valuable security.",
         "to execute, make, accept, endorse or destroy the whole or any part of a valuable security",
         conditions=(CAUSE, "The act concerns the whole or part of a valuable security."), definitions=(FALSE, SECURITY)),
    rule("363-B", "363(b)", "prohibition", ACTOR,
         "It is an offence, with intent to defraud or injure another person, to use false pretence to cause or induce someone to write, impress or affix a name or seal on paper or parchment so that it may later be made or converted into, used as, or dealt with as valuable security.",
         "to write, impress or affix a name or seal on any paper or parchment",
         conditions=(CAUSE, "The name or seal is put on paper or parchment for the purpose of enabling the paper or parchment later to become, be converted into, be used as or be dealt with as a valuable security."), definitions=(FALSE, SECURITY)),
    rule("363-I", "363", "penalty", ACCUSED,
         "On indictment the maximum is five years’ imprisonment.",
         "is guilty of an indictable offence and liable to imprisonment for a term of not more than five years",
         conditions=(SECURITY_OFFENCE, INDICTMENT), definitions=(FALSE,), amounts=(("maximum imprisonment in years",5,1),)),
    rule("363-S", "363", "penalty", ACCUSED,
         "The offence may proceed by summary conviction. The general summary penalty under subsection 787(1) is outside the slice.",
         "is guilty of an offence punishable on summary conviction",
         conditions=(SECURITY_OFFENCE, SUMMARY), definitions=(FALSE,)),
    rule("364-1-OFF", "364(1)", "prohibition", ACTOR,
         "It is an offence to fraudulently obtain food, a beverage or accommodation at a place in the business of providing the relevant item. " + STAY,
         "fraudulently obtains food, a beverage or accommodation", conditions=(PLACE,)),
    rule("364-1-S", "364(1)", "penalty", ACCUSED,
         "The offence under subsection (1) is punishable on summary conviction. The general summary penalty under subsection 787(1) is outside the slice.",
         "is guilty of an offence punishable on summary conviction",
         conditions=("The accused committed the offence under subsection (1).",)),
    rule("364-2", "364(2)", "definition", "the Act",
         "Proof of nonpayment and at least one listed circumstance is proof of fraud in the absence of any contrary evidence. " + STAY,
         PROOF_364,
         conditions=(NONPAYMENT, "The evidence also shows at least one of these circumstances: feigned possession of baggage, false or pretended baggage, surreptitious removal or attempted removal of the accused’s baggage or a material part of it, absconding or leaving those premises surreptitiously, knowingly making a false statement to get credit or time to pay, or offering a worthless cheque, draft or security in payment for the food, beverage or accommodation obtained.", "No contrary evidence exists."),
         overrides=(edge("deeming", "proof of fraud", PROOF_364), edge("exception", "364(2)", REBUT_364)),
         definitions=(CHEQUE_364,)),
    rule("364-3", "364(3)", "definition", "the Act",
         "For section 364, " + CHEQUE_SCOPE,
         "cheque includes, in addition to its ordinary meaning",
         conditions=("The definition is applied in section 364.", CHEQUE_PRACTICE)),
]

COMBINATIONS = [
    ("CC-361-2", "361(1)", "exception"),
    ("CC-362-4", "obtaining by false pretence", "deeming"),
    ("CC-362-4", "362(4)", "exception"),
    ("CC-364-2", "proof of fraud", "deeming"),
    ("CC-364-2", "364(2)", "exception"),
]

GOLDEN_KINDS = [
    ("false_pretence", "CC-361-1", "definition"),
    ("exaggeration", "CC-361-2", "applicationGate"),
    ("upper_tier", "CC-362-2A-I", "penalty"),
    ("lower_tier", "CC-362-2B-I", "penalty"),
    ("cheque_presumption", "CC-362-4", "definition"),
    ("commercial_presumption", "CC-364-2", "definition"),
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
        "-- Claim #1322, stmt-7c0cda15. Criminal Code ss. 361–365.",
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
        amounts = ", ".join(f"({lean_str(label)}, {{ num := {num}, den := {den} }})" for label, num, den in item["amounts"])
        lines.append(f"    amounts := [{amounts}],")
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
