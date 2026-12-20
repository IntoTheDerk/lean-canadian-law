#!/usr/bin/env python3
"""Check and render Criminal Code ss. 727–729.2 (claim #1310)."""

import json
from collections import Counter
from pathlib import Path
import re

from accounting import find_labelled, load_sections, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-sentencing-procedure-proof-orders"
MODULE = "SentencingProofOrders"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("727", "728", "729", "729.1", "729.2")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
COURT = "CC-716-COURT"
ACCUSED = "CC-716-ACCUSED"
ORG = "CC-2-ORG"
VICTIM = "CC-2-VICTIM"
ANALYST = "CC-729-2"
BODY_ANALYST = "CC-729.1-2"
EXTERNAL_DEFINITIONS = {
    "cc-foundations-general": {VICTIM, "CC-2-AG"},
    "cc-parties-defences": {ORG},
    "cc-sentencing-procedure-commencement": {COURT, ACCUSED},
}

PRIOR = "The offender is convicted of an offence eligible for greater punishment by reason of previous convictions."
SUMMARY_TRIAL = "A summary conviction court actually holds a trial under s. 803(2) and convicts the offender."
ORG_TRIAL = "The court proceeds under s. 623 with a trial of an organization that has neither appeared nor pleaded."
DRUG_PROBATION = "The proceeding is a prosecution for breach of a probation condition requiring the accused to refrain from possessing or using drugs."
DRUG_CONDITIONAL = "The proceeding is a hearing into breach of a conditional sentence condition requiring the offender to refrain from possessing or using drugs."
ABSTINENCE = "The proceeding is a prosecution for the accused’s breach of a probation abstinence condition or a hearing on the offender’s breach of a conditional sentence abstinence condition. The condition concerns consumption of drugs, alcohol or another intoxicating substance."
ORDER_DATE = "The qualifying offence was committed on or after July 18, 2026 (S.C. 2026, c. 19, ss. 96, 114 and 205)."
VARIATION = "A person identified in the order or the prosecutor applies to vary it."
BREACH = "The person fails without lawful excuse to comply with an order made under s. 729.2(1)."


def rule(suffix, provision, kind, actor, statement, quote, *, conditions=(), overrides=(), definitions=()):
    return {
        "id": f"CC-{suffix}", "provision": provision,
        "section": provision.split("(")[0], "kind": kind, "actor": actor,
        "statement": statement, "conditions": list(conditions),
        "overrides": list(overrides), "quote": quote, "defLinks": list(definitions),
        "amounts": [], "formula": None,
    }


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


def certificate_limitation(section, cross_sub, analyst):
    notice_statement = (
        "A certificate may be admitted only if the intending producer gave the adverse party reasonable notice "
        "of that intent and a copy before the applicable trial or hearing."
    )
    notice_conditions = [
        "The producing party gave the adverse party reasonable notice before the trial or hearing. The French text identifies it as notice of intent to produce the certificate.",
        "The producing party gave the adverse party a copy of the certificate before that trial or hearing.",
    ]
    if section == "729":
        notice_statement += " French expressly gives a reasonable period before the proceeding for both items."
        notice_conditions.append("The French text places the notice and copy within a reasonable time before the trial or hearing.")
    return [
        rule(f"{section}-3", f"{section}(3)", "applicationGate", "the party intending to produce the certificate",
             notice_statement,
             "No certificate shall be admitted in evidence unless",
             conditions=notice_conditions,
             overrides=(edge("exception", f"{section}(1)", "No certificate shall be admitted in evidence unless",
                             "Limits the special admission and dependent proof effect for certificates under subsection (1)."),)),
        rule(f"{section}-{cross_sub}", f"{section}({cross_sub})", "permission", "the party against whom the certificate is produced",
             "With leave of the court, require the analyst's attendance for cross-examination.",
             "with leave of the court, require the attendance of the analyst for cross-examination",
             conditions=("A certificate of the analyst is produced against the party.", "The court grants leave."),
             definitions=(COURT, analyst)),
    ]


DATA = [
    rule("727-1", "727(1)", "prohibition", "the court",
         "Subject to subsections (3) and (4), do not impose greater punishment due to previous convictions unless the prosecutor satisfies the court that the offender was notified before pleading that a greater punishment would be sought on that ground.",
         "no greater punishment shall be imposed on the offender by reason thereof unless",
         conditions=(PRIOR, "Neither subsection (3) nor subsection (4) displaces the notice requirement.",
                     "The prosecutor has not satisfied the court that the offender received the specified notice before pleading."),
         overrides=(edge("subjectTo", "727(3)", "Subject to subsections (3) and (4)",
                         "Special trials under ss. 803(2) and 623 can proceed without the standard notice."),
                    edge("subjectTo", "727(4)", "Subject to subsections (3) and (4)")), definitions=(COURT,)),
    rule("727-2-ASK", "727(2)", "duty", "the court",
         "Ask whether the offender was previously convicted when the prosecutor applies and the court is satisfied that the notice in subsection (1) was given.",
         "the court shall, on application by the prosecutor and on being satisfied that the offender was notified in accordance with subsection (1), ask",
         conditions=(PRIOR, "The prosecutor applies.", "The court is satisfied that subsection (1) notice was given."),
         definitions=(COURT,)),
    rule("727-2-EVIDENCE", "727(2)", "permission", "the party adducing evidence of previous convictions",
         "Evidence of previous convictions may be adduced if the offender does not admit any previous convictions in this procedure.",
         "if the offender does not admit to any previous convictions, evidence of previous convictions may be adduced",
         conditions=(PRIOR, "The prosecutor applied and the court was satisfied with notice under subsection (1).",
                     "The offender does not admit any previous convictions."), definitions=(COURT,)),
    rule("727-3-INQUIRE", "727(3)", "power", "the summary conviction court",
         "The summary conviction court referred to in s. 785 may make inquiries and hear evidence concerning the offender's previous convictions whether or not notice of an increased punishment was given.",
         "make inquiries and hear evidence with respect to previous convictions of the offender",
         conditions=(SUMMARY_TRIAL,),
         overrides=(edge("exception", "727(1)", "whether or not the offender was notified",
                         "The statutory treatment of previous convictions in this proceeding is available without subsection (1) notice."),),
         definitions=(COURT,)),
    rule("727-3-INCREASE", "727(3)", "power", "the summary conviction court",
         "The summary conviction court referred to in s. 785 may impose greater punishment by reason of a previous conviction that is proved, even without prior notice.",
         "if any such conviction is proved, may impose a greater punishment by reason thereof",
         conditions=(SUMMARY_TRIAL, "A previous conviction is proved."),
         overrides=(edge("exception", "727(1)", "whether or not the offender was notified",
                         "The notice exception extends to the increase when the prior conviction is proved."),), definitions=(COURT,)),
    rule("727-4-INQUIRE", "727(4)", "power", "the court",
         "Under the English wording, the court may inquire into the organization's previous convictions and hear evidence even without notice of increased punishment. The French text expressly requires prior inquiry before an increase and leaves evidence-taking implicit.",
         "make inquiries and hear evidence with respect to previous convictions of the organization",
         conditions=(ORG_TRIAL, "The English text expressly requires conviction of the organization."),
         overrides=(edge("exception", "727(1)", "whether or not the organization was notified",
                         "The special organization procedure does not depend on the ordinary notice."),), definitions=(COURT, ORG)),
    rule("727-4-INCREASE", "727(4)", "power", "the court",
         "The court may impose greater punishment because of the organization's prior conviction despite lack of notice. English expressly requires conviction in the trial and proof of a previous conviction. French expressly requires a prior inquiry concerning the previous convictions.",
         "if any such conviction is proved, may impose a greater punishment by reason of that conviction",
         conditions=(ORG_TRIAL, "Under the English wording, the organization was convicted and a previous conviction was proved.",
                     "Under the French wording, the court has first inquired into the previous convictions."),
         overrides=(edge("exception", "727(1)", "whether or not the organization was notified",
                         "The ordinary notice requirement does not apply to this increase."),), definitions=(COURT, ORG)),
    rule("727-5", "727(5)", "applicationGate", "the Act",
         "Section 727 does not apply to a person referred to in paragraph 745(b).",
         "This section does not apply to a person referred to in paragraph 745(b)",
         conditions=("The person is referred to in s. 745(b).",), overrides=tuple(
             edge("exception", f"727({n})", "This section does not apply",
                  "Excludes a person referred to in paragraph 745(b) from section 727." if n == 1 else "") for n in range(1, 5))),
    rule("728-VALID", "728", "definition", "the Act",
         "A single sentence on a guilty verdict on two or more counts of an indictment is valid if any one count would justify the sentence.",
         "the sentence is good if any of the counts would have justified the sentence",
         conditions=("One sentence was passed on a guilty verdict for at least two counts of an indictment.",
                     "At least one count would justify that sentence.")),
    rule("729-1-ADMIT", "729(1)", "permission", "the court applying the certificate rule",
         "A certificate apparently signed by an analyst is admissible, subject to subsection (3), if it states that the signing analyst analyzed or examined a substance and states the result. The English probation limb refers to the accused and the conditional-sentence limb to the offender. The French text uses délinquant for the common condition.",
         "a certificate purporting to be signed by an analyst",
         conditions=(f"Either: {DRUG_PROBATION} Or: {DRUG_CONDITIONAL}",
                     "The certificate apparently bears the analyst's signature and states that the signing analyst analyzed or examined a substance and states the result.",
                     "The notice and copy requirements in subsection (3) have been met."),
         definitions=(COURT, ACCUSED, ANALYST)),
    rule("729-1-PROOF", "729(1)", "definition", "the Act",
         "An admitted certificate is proof of its contents absent contrary evidence without proof of the signature or the apparent signer's official character.",
         "in the absence of evidence to the contrary, is proof of the statements contained in the certificate",
         conditions=(f"Either: {DRUG_PROBATION} Or: {DRUG_CONDITIONAL}",
                     "The certificate satisfies subsection (1) and the subsection (3) notice and copy requirements.",
                     "There is no evidence to the contrary."), definitions=(ACCUSED, ANALYST)),
    rule("729-2", "729(2)", "definition", "the Act",
         "For s. 729 only, analyst means a person designated as an analyst under the Controlled Drugs and Substances Act or the Cannabis Act.",
         "analyst means a person designated as an analyst under the Controlled Drugs and Substances Act or the Cannabis Act"),
    *certificate_limitation("729", 6, ANALYST),
    rule("729.1-1-ADMIT", "729.1(1)", "permission", "the court applying the certificate rule",
         "Subject to subsection (3), a certificate apparently signed by an analyst is admissible if it states that the analyst analyzed a sample of a bodily substance and states the result. English refers to the accused in the probation branch and the offender in the conditional-sentence branch. French uses délinquant.",
         "a certificate purporting to be signed by an analyst that states that the analyst has analyzed a sample of a bodily substance",
         conditions=(ABSTINENCE, "The certificate apparently bears the analyst's signature and states that the analyst analyzed a sample of a bodily substance and gives the result.",
                     "The notice and copy requirements in subsection (3) have been met."),
         definitions=(COURT, ACCUSED, BODY_ANALYST)),
    rule("729.1-1-PROOF", "729.1(1)", "definition", "the Act",
         "An admitted bodily-substance analysis certificate is proof of its contents absent contrary evidence without proof of the signature or the apparent signer's official character.",
         "in the absence of evidence to the contrary, is proof of the statements contained in the certificate",
         conditions=(ABSTINENCE, "The certificate satisfies subsection (1) and the subsection (3) notice and copy requirements.",
                     "There is no evidence to the contrary."), definitions=(ACCUSED, BODY_ANALYST)),
    rule("729.1-2", "729.1(2)", "definition", "the Act",
         "For s. 729.1, analyst has the meaning in s. 320.11. It includes a person designated or a member of a class designated by the Attorney General under s. 320.4(b)(ii) or (c). S.C. 2018, c. 21, s. 38 deems analysts designated under former s. 254(1) immediately before the changeover to be designated under both provisions.",
         "analyst has the same meaning as in section 320.11", definitions=("CC-2-AG",)),
    *certificate_limitation("729.1", 4, BODY_ANALYST),
    rule("729.2-1", "729.2(1)", "power", "the sentencing or discharging court",
         "The court may order the offender to have no contact, including communication by any means, with any identified victim, witness or other person except under conditions specified in the order that the court considers necessary. The intimate-partner branch uses the Code s. 2 definition.",
         "the court that imposes a sentence on the offender or directs the discharge may make an order prohibiting the offender",
         conditions=(ORDER_DATE, "The offender is convicted or receives a discharge under s. 730 on conditions in a probation order.",
                     "The offence is of a sexual nature, committed for a sexual purpose, related to criminal harassment or trafficking in persons, or committed against the offender's intimate partner.",
                     "The order identifies each protected person. Contact exceptions depend on specified conditions the court considers necessary."),
         definitions=(COURT, VICTIM)),
    rule("729.2-2", "729.2(2)", "power", "the court",
         "Set the prohibition for life or for any shorter duration the court considers desirable.",
         "The prohibition may be for life or for any shorter duration that the court considers desirable",
         conditions=("The court makes an order under subsection (1).",), definitions=(COURT,)),
    rule("729.2-3-APPEAR", "729.2(3)", "power", "the court of competent jurisdiction",
         "On an application, the court may require the offender to appear before it at any time. French places its equivalent of ‘at any time’ before the application language.",
         "require the offender to appear before it at any time",
         conditions=(VARIATION, "The court has jurisdiction under subsection (4)."), definitions=(COURT,)),
    rule("729.2-3-VARY", "729.2(3)", "power", "the court of competent jurisdiction",
         "The court may vary the order after hearing the parties if it considers variation desirable because circumstances changed after the conditions were prescribed. The French time phrase precedes the application and both powers. The English time phrase is attached to the power to require appearance.",
         "after hearing the parties, the court may vary the order",
         conditions=(VARIATION, "The court has jurisdiction under subsection (4).", "The court heard the parties.",
                     "The court considers variation desirable because circumstances changed after the conditions were prescribed."),
         definitions=(COURT,)),
    rule("729.2-4A", "729.2(4)(a)", "duty", "the person applying to vary a civilian order",
         "Apply to the court that made the order. If it is for any reason unable to act, apply to another court of equivalent jurisdiction in the same province. The French text states the same fora as the competent courts.",
         "the court that made the order or, if that court is for any reason unable to act, another court of equivalent jurisdiction in the same province",
         conditions=("The order was made under subsection (1).", "The alternative court is available only if the issuing court cannot act."),
         definitions=(COURT,)),
    rule("729.2-4B", "729.2(4)(b)", "duty", "the person applying to vary a military order",
         "Apply to a superior court of criminal jurisdiction within the Code s. 2 definition if the order was made under NDA s. 203.73(1) and the Chief Military Judge lacks jurisdiction under NDA s. 203.73(4). French frames this as identifying the competent court.",
         "the Chief Military Judge does not have jurisdiction to receive the application under subsection 203.73(4) of that Act",
         conditions=("An order was made under NDA s. 203.73(1).",
                     "The Chief Military Judge lacks jurisdiction to receive the application under NDA s. 203.73(4)."),
         definitions=(COURT,)),
    rule("729.2-5A", "729.2(5)(a)", "penalty", "the person bound by the contact order",
         "Failure to comply without lawful excuse is an indictable offence under this branch and carries a maximum of two years' imprisonment.",
         "guilty of an indictable offence and liable to imprisonment for a term not exceeding two years",
         conditions=(BREACH, "The offence proceeds by indictment.")),
    rule("729.2-5B", "729.2(5)(b)", "penalty", "the person bound by the contact order",
         "Failure to comply without lawful excuse is an offence punishable on summary conviction under this branch. The general summary penalty is governed separately.",
         "guilty of an offence punishable on summary conviction",
         conditions=(BREACH, "The offence proceeds by summary conviction.")),
]

COMBINATIONS = [
    ("CC-727-1", "727(3)", "subjectTo"),
    ("CC-727-1", "727(4)", "subjectTo"),
    ("CC-727-5", "727(1)", "exception"),
    ("CC-729-3", "729(1)", "exception"),
    ("CC-729.1-3", "729.1(1)", "exception"),
]

GOLDEN_KINDS = [
    ("notice", "CC-727-1", "prohibition"),
    ("single_sentence", "CC-728-VALID", "definition"),
    ("certificate_notice", "CC-729-3", "applicationGate"),
    ("bodily_certificate", "CC-729.1-1-PROOF", "definition"),
    ("contact_order", "CC-729.2-1", "power"),
    ("military_venue", "CC-729.2-4B", "duty"),
    ("indictable_breach", "CC-729.2-5A", "penalty"),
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
        "-- Claim #1310, stmt-c0c70f5a. Criminal Code ss. 727–729.2.",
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
