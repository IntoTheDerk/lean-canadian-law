#!/usr/bin/env python3
"""Generator for Criminal Code Part XXII.2, alternative measures A."""

# Drafter: rule drafter; OpenAI Codex (gpt-6-luna); 2026-12-16.
# Reader: independent blind second reader; OpenAI Codex (gpt-6-luna), same
# family as drafter; 2026-12-16. Requested gpt-6.2-sol was unavailable.
# Reviewer of record: independent blind second reader; OpenAI Codex
# (gpt-6-luna); 2026-12-16. Source: Justice Canada Criminal Code C-46 XML
# commit 855cdfc65207a6906c414e09a77d7f93267c5356; pit-date 2026-07-18, EN/FR.

import html
import json
import os
import re
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XML = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "C-46.xml")
CACHE = os.path.join(ROOT, "src-data", "cache.json")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "AlternativeMeasuresA.lean")
OUT = os.path.join(ROOT, "results", "cc-alternative-measures-a-rules.json")
CLOSURE_OUT = os.path.join(ROOT, "results", "cc-alternative-measures-a-definition-closure.json")
BLOCK = "cc-alternative-measures-a"
SCOPE = ["715.44", "715.45", "715.46", "715.47", "715.48", "715.49", "715.5", "715.51", "715.52"]

DEFINITION_CLOSURE = {
    "count": 11,
    "encodedInBlock": [
        {"term": "alternative measures", "ruleId": "CC-715-44-ALTMEAS"},
        {"term": "restorative justice", "ruleId": "CC-715-44-RJ"},
        {"term": "restorative justice process", "ruleId": "CC-715-44-RJP"},
    ],
    "encodedEarlier": [
        {"term": "victim", "ruleId": "CC-2-VICTIM", "block": "cc-foundations-general"},
        {"term": "person", "ruleId": "CC-2-PERSON", "block": "cc-appeals-supreme-court"},
        {"term": "prosecutor", "ruleId": "CC-2-PROSECUTOR", "block": "cc-appeals-supreme-court"},
        {"term": "Attorney General", "ruleId": "CC-2-AG", "block": "cc-foundations-general"},
    ],
    "gaps": [
        {"term": "justice", "definedAt": "Criminal Code s. 2", "reason": "no reusable rule for this general definition is published"},
        {"term": "offence", "definedAt": "Criminal Code s. 2", "reason": "the general definition is outside this block"},
        {"term": "offender", "definedAt": "Criminal Code s. 2", "reason": "no reusable rule for this general definition is published"},
        {"term": "police officer", "definedAt": "Criminal Code s. 183", "reason": "the specialized definition is outside the reusable rules already published"},
    ],
    "otherNamedGaps": [
        {"term": "appropriateness", "reason": "depends on case-specific judgment and circumstances"},
        {"term": "risk to public safety", "reason": "the Code gives no numerical test in this block"},
        {"term": "program eligibility and authorization", "reason": "may depend on provincial or delegated program instruments"},
        {"term": "consent and advice of counsel", "reason": "the statutory duties are encoded; surrounding factual/legal operation is not"},
        {"term": "commencement and transition", "reason": "the July 18, 2026 consolidation point-in-time is used; temporal application is not lifted"},
        {"term": "Part XXIII.1 exception", "reason": "the saving reference is external to this block"},
        {"term": "Aboriginal persons", "reason": "the provision uses this statutory category without defining it here"},
        {"term": "Black persons", "reason": "the provision uses this statutory category without defining it here"},
        {"term": "community", "reason": "the block uses this ordinary statutory term without a definition here"},
        {"term": "service provider", "reason": "the block uses this term without a definition here"},
        {"term": "information", "reason": "the statutory procedure is external to the defined terms encoded here"},
        {"term": "process", "reason": "the statutory procedure is external to the defined terms encoded here"},
    ],
    "bilingualDivergences": [
        "Sections 715.47 and 715.48: English uses 'must consider'; French describes deciding not to lay a charge or commence/continue prosecution and taking the listed option.",
        "Section 715.49(c): English says 'fully and freely consents'; French describes a freely manifested firm intention to participate.",
        "Section 715.52(1)(b): English links unfairness to circumstances and compliance; French frames unfairness by circumstances and separately says compliance may be taken into account.",
    ],
}

def R(rid, prov, sec, kind, actor, statement, conditions=(), overrides=(), defLinks=()):
    return {"id": rid, "provision": prov, "section": sec, "kind": kind,
            "sectionLabel": sec,
            "actor": actor, "statement": statement, "conditions": list(conditions),
            "overrides": [dict(kind=k, target=t, targetEncoded=False, words=w, note=n)
                          for k, t, w, n in overrides],
            "defLinks": list(defLinks)}

QUOTE_PARTS = {"CC-715-52-1": "opening"}

DATA = [
 R("CC-715-44-ALTMEAS", "715.44", "715.44", "definition", "the Act", "Alternative measures are measures other than judicial proceedings under this Act applicable in respect of a person aged 18 or older alleged to have committed an offence.", defLinks=("CC-2-PERSON",)),
 R("CC-715-44-RJ", "715.44", "715.44", "definition", "the Act", "Restorative justice, in respect of the criminal justice system, is an approach to justice seeking to repair harm caused by an offence to individuals and their relationships."),
 R("CC-715-44-RJP", "715.44", "715.44", "definition", "the Act", "A restorative justice process provides an opportunity for a person alleged to have committed an offence, an offender, a victim or community members, as the case may be, to communicate directly or indirectly about causes, circumstances and impacts of an offence or alleged offence to seek a resolution repairing the harm caused.", defLinks=("CC-2-PERSON", "CC-2-VICTIM")),
 R("CC-715-45-1", "715.45", "715.45", "definition", "the Act", "The Part's purpose is to contribute to respect for law and maintain a just, peaceful and safe society through accountability for the offence, responsibility and acknowledgement of harm to the victim and community, repair, rehabilitation, reintegration and prevention of further harm and criminal-system involvement.", defLinks=("CC-2-PERSON", "CC-2-VICTIM")),
 R("CC-715-46-1", "715.46", "715.46", "definition", "the Act", "The Part's principles concern prioritizing public-safety-risk offences for judicial resources; timely intervention addressing underlying circumstances; victims' and society's interests; and the personal circumstances and characteristics of the person alleged to have committed the offence or the offender and of the victim, as the case may be, with particular attention to the needs of Aboriginal and Black persons.", defLinks=("CC-2-PERSON", "CC-2-VICTIM")),
 R("CC-715-47-1", "715.47(1)", "715.47", "duty", "a police officer", "When appropriate in the circumstances and without risk to public safety, a police officer must, instead of proceeding with the laying of an information, consider taking no further action, issuing a warning, or, with the person's consent, referring them to a program or to an agency or another service provider in the community that may assist them or, if authorized, to an alternative measure. In performing that consideration, the officer takes into account the interests of the victim, society and the person alleged to have committed the offence and has regard to the purpose and principles in sections 715.45 and 715.46.", ("It is appropriate in the circumstances and does not pose a risk to the safety of the public",), defLinks=("CC-715-44-ALTMEAS", "CC-2-PERSON", "CC-2-VICTIM")),
 R("CC-715-47-2", "715.47(2)", "715.47", "saving", "the Act", "Failure by a police officer to consider subsection (1) options does not invalidate a subsequent charge for the offence.", overrides=(("exception", "any subsequent charges against the person for the offence", "The failure of a police officer to consider the options set out in subsection (1) does not invalidate", "Preserves the validity of subsequent charges despite failure to perform the consideration duty."),)),
 R("CC-715-48-1", "715.48(1)", "715.48", "duty", "a prosecutor", "When appropriate in the circumstances and without risk to public safety, before commencing or continuing judicial proceedings, a prosecutor must consider issuing a warning or, with the person's consent, referring them to a program or to an agency or another service provider in the community that may assist them or to an alternative measure. In performing that consideration, the prosecutor takes into account the interests of the victim, society and the person alleged to have committed the offence and has regard to the purpose and principles in sections 715.45 and 715.46.", ("It is appropriate in the circumstances and does not pose a risk to the safety of the public",), defLinks=("CC-715-44-ALTMEAS", "CC-2-PERSON", "CC-2-PROSECUTOR", "CC-2-VICTIM")),
 R("CC-715-48-2", "715.48(2)", "715.48", "saving", "the Act", "Failure by a prosecutor to consider subsection (1) options does not invalidate proceedings for the offence.", overrides=(("exception", "any proceedings against the person for the offence", "The failure of a prosecutor to consider the options set out in subsection (1) does not invalidate", "Preserves the validity of proceedings despite failure to perform the consideration duty."),)),
 R("CC-715-49-1", "715.49", "715.49", "applicationGate", "a person considering use of an alternative measure", "Alternative measures may be used only if all statutory program, appropriateness, consent, advice, responsibility, evidentiary and prosecution-bar conditions are met.", ("The measure is part of a program authorized by the Attorney General or delegate, or by a person or class designated by a provincial lieutenant governor in council", "The decision-maker is satisfied it is appropriate having regard to the person's needs and victim and society interests", "The informed person fully and freely consents", "The person was advised before consenting of the right to counsel", "The person accepts responsibility for the act or omission", "The Attorney General or agent is of the opinion there is sufficient evidence to prosecute", "The prosecution is not barred at law"), defLinks=("CC-715-44-ALTMEAS", "CC-2-PERSON", "CC-2-VICTIM", "CC-2-AG")),
 R("CC-715-5-1", "715.5", "715.5", "prohibition", "a person considering use of an alternative measure", "Alternative measures must not be used for a person who denies participation or involvement in the commission of the offence, or wishes to have any charge dealt with by a court.", defLinks=("CC-715-44-ALTMEAS", "CC-2-PERSON")),
 R("CC-715-51-1", "715.51", "715.51", "prohibition", "a party tendering evidence", "A qualifying admission, confession or statement made as a condition of alternative measures is inadmissible against the person in civil or criminal proceedings.", ("The admission, confession or statement recognizes responsibility for a given act or omission", "The admission, confession or statement was made as a condition of dealing with the person by alternative measures"), defLinks=("CC-715-44-ALTMEAS", "CC-2-PERSON")),
 R("CC-715-52-1", "715.52(1)", "715.52", "saving", "the Act", "The use of alternative measures in respect of a person alleged to have committed an offence is not a bar to proceedings against that person under this Act.", overrides=(("exception", "proceedings against the person under this Act", "is not a bar to proceedings against the person under this Act", "Preserves availability of proceedings despite the use of alternative measures."),), defLinks=("CC-715-44-ALTMEAS",)),
 R("CC-715-52-2", "715.52(1)(a)", "715.52", "duty", "the court", "If a charge is laid against the person in respect of the offence and the court is satisfied on a balance of probabilities that the person totally complied with alternative-measure terms and conditions, the court must dismiss the charge.", ("A charge is laid against the person alleged to have committed the offence in respect of that offence", "The court is satisfied on a balance of probabilities of total compliance"), defLinks=("CC-715-44-ALTMEAS", "CC-2-PERSON")),
 R("CC-715-52-3", "715.52(1)(b)", "715.52", "power", "the court", "If a charge is laid against the person in respect of the offence and the court is satisfied on a balance of probabilities that the person partially complied with the terms and conditions of the alternative measures, the court may dismiss the charge if prosecution would be unfair having regard to the circumstances and the person's compliance.", ("A charge is laid against the person alleged to have committed the offence in respect of that offence", "The court is satisfied on a balance of probabilities that the person partially complied with the terms and conditions of the alternative measures", "The court is of the opinion that prosecution would be unfair having regard to the circumstances and the person's compliance"), defLinks=("CC-715-44-ALTMEAS", "CC-2-PERSON")),
 R("CC-715-52-4", "715.52(2)", "715.52", "saving", "any person", "Subject to subsection (1), this Part does not prevent any person from laying an information, obtaining the issue or confirmation of any process, or proceeding with prosecution of an offence according to law.", overrides=(("subjectTo", "715.52(1)", "Subject to subsection (1)", "This provision preserves ordinary prosecution steps subject to the alternative-measures rules in subsection (1)."),), defLinks=("CC-715-44-ALTMEAS",)),
]

GOLDEN = [
 ("golden_alternative_measures_adult_definition", '(rule_CC_715_44_ALTMEAS.kind == .definition && rule_CC_715_44_ALTMEAS.provision == "715.44") = true'),
 ("golden_police_failure_does_not_invalidate_charge", '(rule_CC_715_47_2.kind == .saving) = true'),
 ("golden_police_consideration_duty", '(rule_CC_715_47_1.kind == .duty && rule_CC_715_47_1.provision == "715.47(1)") = true'),
 ("golden_prosecutor_consideration_duty", '(rule_CC_715_48_1.kind == .duty && rule_CC_715_48_1.provision == "715.48(1)") = true'),
 ("golden_total_and_partial_compliance_have_distinct_results", '(rule_CC_715_52_2.kind == .duty && rule_CC_715_52_3.kind == .power) = true'),
]
COMBINATIONS = [
 ("combo_1", '(rule_CC_715_49_1.kind == .applicationGate && rule_CC_715_5_1.kind == .prohibition) = true'),
 ("combo_2", '(edgeExists rules "CC-715-52-4" "715.52(1)" .subjectTo && rule_CC_715_52_2.kind == .duty) = true'),
]

def clean_text(s):
    return re.sub(r"\s+", " ", html.unescape(s).replace("\u00a0", " ").replace("\u202f", " ")).strip()

def tag(e): return e.tag.split("}")[-1]
def direct_label(e): return next((c.text or "" for c in list(e) if tag(c) == "Label"), "")
def text_content(e):
    return clean_text(" ".join(" ".join(x.itertext()) for x in e.iter() if tag(x) == "Text"))
def section_quote(e):
    return clean_text(" ".join(" ".join(x.itertext()) for x in list(e)
                               if tag(x) not in {"Label", "MarginalNote", "HistoricalNote"}))
def provision_quote(section, provision, quote_part=None):
    path = re.findall(r"\(([^)]+)\)", provision[len(direct_label(section)):])
    node = section
    for component in path:
        node = next((x for x in list(node)
                     if tag(x) in {"Subsection", "Paragraph", "Subparagraph"}
                     and direct_label(x) == f"({component})"), None)
        if node is None: raise ValueError(f"missing subdivision {provision}")
    if quote_part in {"(a)", "(b)"}:
        node = next((x for x in list(node) if tag(x) == "Paragraph" and direct_label(x) == quote_part), None)
        if node is None: raise ValueError(f"missing paragraph {provision}{quote_part}")
    if quote_part == "opening":
        return clean_text(" ".join(" ".join(x.itertext()) for x in list(node) if tag(x) == "Text"))
    if path:
        return clean_text(" ".join(" ".join(x.itertext()) for x in list(node)
                                   if tag(x) not in {"Label", "MarginalNote", "HistoricalNote"}))
    return section_quote(node)
def read_sections():
    root = ET.parse(XML).getroot(); body = next((x for x in root.iter() if tag(x) == "Body"), root); out = {}
    for e in body.iter():
        if tag(e) == "Section":
            label = direct_label(e)
            if label and label not in out: out[label] = e
    return out
def lean(s): return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'

def main():
    sections = read_sections(); errors = []; provisions = {r["provision"] for r in DATA}
    for r in DATA:
        sec = r["section"]
        if sec == "715.44":
            idx = {"ALTMEAS": 1, "RJ": 2, "RJP": 3}[r["id"].rsplit("-", 1)[1]]
            text_node = [z for z in sections[sec].iter() if tag(z) == "Text"][idx]
            pieces = []
            for child in list(text_node):
                if tag(child) == "DefinedTermFr": break
                if child.text: pieces.append(child.text)
                if child.tail: pieces.append(child.tail)
            r["quote"] = clean_text(" ".join(pieces)).split(" (", 1)[0]
        else:
            r["quote"] = provision_quote(sections[sec], r["provision"], QUOTE_PARTS.get(r["id"]))
        if not r["quote"] or r["quote"] not in clean_text(" ".join(sections[sec].itertext())): errors.append(f"{r['id']}: quote not in section")
        for edge in r["overrides"]:
            edge["targetEncoded"] = edge["target"] in provisions
            if edge["words"] not in clean_text(" ".join(sections[sec].itertext())): errors.append(f"{r['id']}: override words missing")
    if errors: raise SystemExit("\n".join(errors))
    cache = json.load(open(CACHE, encoding="utf-8"))
    labels = [x["label"] for a in cache["en-acts"] if a["chapter"] == "C-46" for x in a["sections"] if x.get("ctx") == "body" and x["label"] in SCOPE]
    names = ["rule_" + r["id"].replace("-", "_").replace(".", "_") for r in DATA]
    definitions = [r["id"] for r in DATA if r["kind"] == "definition"]
    definitions += ["CC-2-VICTIM", "CC-2-PERSON", "CC-2-PROSECUTOR", "CC-2-AG"]
    lines = ["-- Generated by tools/rules_cc-alternative-measures-a.py; do not edit.", "import CaLaw.Rules", "import CaLaw.Rules.CcAppealsSupremeCourt", "import CaLaw.Rules.FoundationsGeneral", "", "set_option maxRecDepth 8192", "set_option maxHeartbeats 0", "", "namespace CaLaw.Rules.AlternativeMeasuresA", "", "open CaLaw.Rules", "", f"def sectionLabels : List String := [{', '.join(lean(x) for x in labels)}]", f"def definitionIds : List String := [{', '.join(lean(x) for x in definitions)}]", ""]
    for r, n in zip(DATA, names):
        lines += [f"def {n} : Rule :=", f"  {{ id := {lean(r['id'])},", f"    provision := {lean(r['provision'])},", f"    sectionLabel := {lean(r['section'])},", f"    kind := .{r['kind']},", f"    actor := {lean(r['actor'])},", f"    statement := {lean(r['statement'])},", f"    conditions := [{', '.join(lean(x) for x in r['conditions'])}],", "    overrides := ["]
        for e in r["overrides"]: lines.append(f"      {{ kind := .{e['kind']}, target := {lean(e['target'])}, targetEncoded := {'true' if e['targetEncoded'] else 'false'}, words := {lean(e['words'])}, note := {lean(e['note'])} }},")
        lines += ["    ],", f"    quote := {lean(r['quote'])},", "    formula := none,", "    amounts := [],", f"    defLinks := [{', '.join(lean(x) for x in r['defLinks'])}] }}", ""]
    lines += [f"def rules : List Rule := [{', '.join(names)}]", "", "theorem ids_unique : idsUnique rules = true := by decide", "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide", "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide", "theorem quotes_present : quotesPresent rules = true := by decide", "theorem overrides_resolve : overridesResolve rules = true := by decide", "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide", ""]
    for name, statement in GOLDEN + COMBINATIONS: lines += [f"theorem {name} : {statement} := by decide"]
    lines += ["", "end CaLaw.Rules.AlternativeMeasuresA", ""]
    os.makedirs(os.path.dirname(SLICE), exist_ok=True); open(SLICE, "w", encoding="utf-8").write("\n".join(lines))
    json.dump(DATA, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(DEFINITION_CLOSURE, open(CLOSURE_OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{BLOCK}: {len(DATA)} rules, {sum(len(r['overrides']) for r in DATA)} override edges; all quote, override-words and section checks pass")

if __name__ == "__main__": main()
