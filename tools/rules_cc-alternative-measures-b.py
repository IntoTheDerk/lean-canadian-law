#!/usr/bin/env python3
"""Rules block cc-alternative-measures-b, Criminal Code ss. 715.53–715.6.

Drafter-of-record role: rule drafter; model family: OpenAI Codex;
model version: gpt-6-luna; date: 2026-12-16.
Second-reader role: independent blind second reader; model family: OpenAI Codex;
model version: gpt-6-luna; date: 2026-12-16. Same model family as drafter;
no cross-family credit. Isolated reader saw only draft data, full EN/FR text,
and docs/rule-shape.md. Requested gpt-6.2-sol was unavailable.
Source version: Justice Canada Criminal Code (C-46), laws-lois-xml commit
855cdfc65207a6906c414e09a77d7f93267c5356; lims:pit-date 2026-07-18,
lims:current-date 2026-07-21;
EN SHA-256 acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518;
FR SHA-256 b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679.
Statement hash: stmt-bb984339 (from claim issue #1306; inherited from split #1221).

Definition closure estimate: 10 defined terms. Three Part XXII.2 terms are
encoded below from s. 715.44; organization, peace officer, victim and court
link to existing Criminal Code definition rules. Justice, person and prosecutor
definitions without a reusable rule are named gaps; undefined role terms are
also listed separately in the closure file.
Prose conditions remain marked debt under Design Plan v2. This scope contains
no typed formulas. There is no identified CBCA or provincial Securities Act
intersection.

Golden cases were fixed before drafting and are emitted as closing Lean proofs.
"""

import html
import json
import os
import re
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XML = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "C-46.xml")
CACHE = os.path.join(ROOT, "src-data", "cache.json")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "AlternativeMeasuresB.lean")
OUT = os.path.join(ROOT, "results", "cc-alternative-measures-b-rules.json")
CLOSURE_OUT = os.path.join(ROOT, "results", "cc-alternative-measures-b-definition-closure.json")
BLOCK = "cc-alternative-measures-b"
SCOPE = ["715.53", "715.54", "715.55", "715.56", "715.57", "715.58", "715.59", "715.6"]
RULE_SECTIONS = ["715.44"] + SCOPE
KINDS = {"duty", "power", "permission", "prohibition", "definition", "exemption", "penalty", "applicationGate", "saving"}
OKINDS = {"subjectTo", "notwithstanding", "forGreaterCertainty", "exception", "deeming"}

DEFINITION_CLOSURE = {
    "count": 10,
    "encodedInBlock": [
        {"term": "alternative measures", "ruleId": "CC-715.44-ALTMEAS"},
        {"term": "restorative justice", "ruleId": "CC-715.44-RJ"},
        {"term": "restorative justice process", "ruleId": "CC-715.44-RJP"},
    ],
    "encodedEarlier": [
        {"term": "organization", "ruleId": "CC-2-ORG", "block": "cc-parties-defences"},
        {"term": "peace officer", "ruleId": "CC-2-PO", "block": "cc-assaults"},
        {"term": "victim", "ruleId": "CC-2-VICTIM", "block": "cc-foundations-general"},
        {"term": "court", "ruleId": "CC-716-COURT", "block": "cc-sentencing-procedure-commencement"},
    ],
    "gaps": [
        {"term": "justice", "definedAt": "Criminal Code s. 2", "reason": "definition is outside this block and no reusable definition rule is published"},
        {"term": "person", "definedAt": "Criminal Code s. 2", "reason": "the inclusive definition is outside this block; the rule retains the statutory actor wording"},
        {"term": "prosecutor", "definedAt": "Criminal Code s. 2", "reason": "definition is outside this block and no reusable definition rule is published"},
    ],
    "otherNamedGaps": [
        {"term": "judge", "reason": "used as a statutory office, but no general Criminal Code definition was found in the pinned source"},
        {"term": "police officer", "reason": "used in ss. 715.57 and 715.58(1), but no standalone Criminal Code definition was found"},
        {"term": "police force", "reason": "used in s. 715.58(1), but no Criminal Code definition was found"},
        {"term": "offender", "reason": "used in Part XXII.2 without a general definition in the pinned source"},
        {"term": "offence", "reason": "no general Criminal Code definition was found in the pinned source"},
    ],
}

def R(rid, prov, sec, kind, actor, statement, quoteProv, conditions=(), overrides=(), defLinks=()):
    return {"id": rid, "provision": prov, "section": sec, "kind": kind,
            "actor": actor, "statement": statement, "conditions": list(conditions),
            "overrides": [dict(kind=k, target=t, targetEncoded=False, words=w, note=n)
                          for k, t, w, n in overrides],
            "quoteProvision": quoteProv, "quote": "", "formula": None,
            "amounts": [], "defLinks": list(defLinks)}

DATA = [
    # Definitions used in the scoped provisions (the sibling A block owns s. 715.44).
    R("CC-715.44-ALTMEAS", "715.44", "715.44", "definition", "the Act",
      "The following definition applies in this Part: alternative measures means measures other than judicial proceedings under this Act that are applicable in respect of a person who is 18 years of age or older and is alleged to have committed an offence.", "715.44:alternative measures"),
    R("CC-715.44-RJ", "715.44", "715.44", "definition", "the Act",
      "The following definition applies in this Part: restorative justice, in respect of the criminal justice system, means an approach to justice that seeks to repair the harm caused by an offence to individuals and their relationships.", "715.44:restorative justice"),
    R("CC-715.44-RJP", "715.44", "715.44", "definition", "the Act",
      "The following definition applies in this Part: restorative justice process means a process that provides an opportunity for a person alleged to have committed an offence, an offender, a victim or members of a community, as the case may be, to communicate, directly or indirectly, about the causes, circumstances and impacts of an offence or alleged offence in order to seek a resolution to repair the harm caused.", "715.44:restorative justice process"),
    # 715.53: principles governing restorative justice processes.
    R("CC-715.53-1", "715.53", "715.53", "definition", "restorative justice processes",
      "The following additional principles apply to the use of restorative justice processes: they prioritize acknowledgement and acceptance by the person alleged to have committed an offence or the offender of responsibility for harm caused to victims and communities and repair of that harm; they are voluntary, require participants' full and free consent, and permit withdrawal at any time; they consider participant safety and security and seek to prevent further harm; they are based on courtesy, compassion and respect, including respect for every participant's dignity; they foster meaningful participation by those affected, including victims, persons alleged to have committed an offence and offenders and their communities; they enable open and honest communication and an active role for participants in deciding how to address needs as they perceive them; and they provide opportunities for understanding, healing and change and contribute to victims' restoration and recovery and to the rehabilitation and reintegration of persons alleged to have committed an offence or offenders.", "715.53",
      defLinks=("CC-715.44-RJP", "CC-715.44-RJ", "CC-2-VICTIM")),
    # 715.54: use, forms, and related-process interaction.
    R("CC-715.54-1", "715.54(1)", "715.54", "permission", "not specified in the provision",
      "A restorative justice process may be used at any stage of a criminal justice process, including as an alternative measure.", "715.54(1)",
      defLinks=("CC-715.44-RJP", "CC-715.44-RJ", "CC-715.44-ALTMEAS")),
    R("CC-715.54-2", "715.54(2)", "715.54", "permission", "a restorative justice process",
      "A restorative justice process may take various forms, including mediation or dialogue between the victim and the person alleged to have committed an offence or the offender, a restorative conference, or a sentencing circle.", "715.54(2)",
      defLinks=("CC-715.44-RJP", "CC-715.44-RJ", "CC-2-VICTIM")),
    R("CC-715.54-3", "715.54(3)", "715.54", "definition", "the Act",
      "For greater certainty, sections 715.49 to 715.52 apply when a restorative justice process is used as an alternative measure under this Part.", "715.54(3)",
      overrides=(("forGreaterCertainty", "sections 715.49 to 715.52", "For greater certainty, sections 715.49 to 715.52 apply", "Those sections are outside this block's scope."),),
      defLinks=("CC-715.44-RJP", "CC-715.44-RJ", "CC-715.44-ALTMEAS")),
    # 715.55: conferences.
    R("CC-715.55-1", "715.55(1)", "715.55", "power", "a judge, justice or person authorized under the rules and practices referred to in subsection 715.55(3)",
      "A judge, justice or person authorized under the rules and practices referred to in subsection 715.55(3) may, on request or on their own initiative, convene or cause a conference to be convened in which a prosecutor, the person alleged to have committed the offence or the offender, and any other person who could assist with the objectives in subsection 715.55(2) participate.", "715.55(1)",
      conditions=("The conference is convened on request or on the convenor's own initiative", "A prosecutor, the person alleged to have committed the offence or the offender, and any other person who could assist with the objectives in subsection 715.55(2) participate in the conference"),
      defLinks=("CC-715.44-ALTMEAS", "CC-2-ORG")),
    R("CC-715.55-2", "715.55(2)", "715.55", "definition", "a conference",
      "A conference has the objective, among other things, of facilitating the use of alternative measures or restorative justice processes for the person and, where appropriate, making recommendations about resolution options, treatment plans, counselling, and health and social services.", "715.55(2)",
      defLinks=("CC-715.44-ALTMEAS", "CC-715.44-RJ", "CC-715.44-RJP")),
    R("CC-715.55-3", "715.55(3)", "715.55", "power", "the Attorney General or another minister designated by the lieutenant governor in council of a province",
      "The Attorney General or designated minister may establish rules and practices for convening and conducting conferences, except conferences convened or caused to be convened by a judge or justice.", "715.55(3)",
      conditions=("The conference is not convened or caused to be convened by a judge or justice",)),
    R("CC-715.55-4", "715.55(4)", "715.55", "duty", "a conference",
      "In a province or territory where rules and practices are established under subsection 715.55(3), a conference to which those rules and practices apply must be convened and conducted in accordance with them.", "715.55(4)",
      conditions=("Rules and practices have been established under subsection 715.55(3) in the province or territory", "The conference is one to which those rules and practices apply")),
    # 715.56: application gate for the record provisions below.
    R("CC-715.56-1", "715.56", "715.56", "applicationGate", "sections 715.57 to 715.6",
      "Sections 715.57 to 715.6 apply only to a person issued a warning or referral under section 715.47 or 715.48, regardless of the person's compliance with the alternative-measures terms and conditions.", "715.56",
      conditions=("The person has been issued a warning or a referral under section 715.47 or 715.48", "The application gate applies regardless of the degree of the person's compliance with the alternative-measures terms and conditions"),
      defLinks=("CC-715.44-ALTMEAS",)),
    # 715.57: warning and referral records.
    R("CC-715.57-1", "715.57", "715.57", "duty", "the police officer who issues a warning or makes a referral",
      "The police officer must keep a record of the warning or referral made under section 715.47, including the identity of the person warned or referred.", "715.57",
      conditions=("The police officer issues a warning or makes a referral under section 715.47",)),
    # 715.58: police force records and disclosure.
    R("CC-715.58-1", "715.58(1)", "715.58", "permission", "a police force responsible for or participating in an offence investigation",
      "A police force responsible for, or participating in, an offence investigation may keep a record relating to an offence alleged to have been committed by a person, including original or copied fingerprints or photographs of that person.", "715.58(1)",
      conditions=("The police force is responsible for the investigation of the offence or participates in the investigation",)),
    R("CC-715.58-2", "715.58(2)", "715.58", "permission", "a peace officer",
      "A peace officer may disclose to any person information in a record kept under section 715.58 that is necessary to disclose in conducting an offence investigation.", "715.58(2)",
      conditions=("The information is contained in a record kept under section 715.58", "Disclosure is necessary in conducting an offence investigation"),
      defLinks=("CC-2-PO",)),
    R("CC-715.58-3", "715.58(3)", "715.58", "permission", "a peace officer",
      "A peace officer may disclose to an insurance company information in a record kept under section 715.58 to investigate a claim arising out of an offence committed or alleged to have been committed by the person to whom the record relates.", "715.58(3)",
      conditions=("The disclosure is to an insurance company to investigate a claim arising out of an offence committed or alleged to have been committed by the person to whom the record relates",),
      defLinks=("CC-2-PO",)),
    # 715.59: government and other records from investigations or measures.
    R("CC-715.59-1", "715.59(1)", "715.59", "permission", "a department or agency of a government in Canada",
      "A department or agency of a government in Canada may keep records containing information it obtained for an investigation of an offence alleged to have been committed by a person, for proceedings against a person under this Act, or as a result of alternative measures used to deal with a person.", "715.59(1)",
      conditions=("The information was obtained by the department or agency for one of the three purposes listed in subsection 715.59(1)",),
      defLinks=("CC-715.44-ALTMEAS",)),
    R("CC-715.59-2", "715.59(2)", "715.59", "permission", "any person or organization",
      "A person or organization may keep records containing information obtained as a result of alternative measures used to deal with a person alleged to have committed an offence.", "715.59(2)",
      conditions=("The information was obtained as a result of alternative measures used to deal with a person alleged to have committed an offence",),
      defLinks=("CC-715.44-ALTMEAS", "CC-2-ORG")),
    # 715.6(1): permitted recipients and the judge-controlled disclosure branch.
    R("CC-715.6-1-A", "715.6(1)(a)", "715.6", "permission", "a judge or court",
      "Information in a record kept under sections 715.57 to 715.59 may be made available to any judge or court for a purpose relating to proceedings concerning offences committed or alleged to have been committed by the person to whom the record relates.", "715.6(1)(a)",
      conditions=("The information is in a record kept under sections 715.57 to 715.59", "The purpose relates to proceedings concerning an offence committed or alleged to have been committed by the person to whom the record relates"),
      defLinks=("CC-716-COURT",)),
    R("CC-715.6-1-B", "715.6(1)(b)", "715.6", "permission", "a peace officer",
      "Information in a record kept under sections 715.57 to 715.59 may be made available to a peace officer for (i) investigating an offence the person is suspected on reasonable grounds of having committed, or an offence in respect of which the person has been arrested or charged; or (ii) any purpose related to administration of the case to which the record relates.", "715.6(1)(b)",
      conditions=("The information is in a record kept under sections 715.57 to 715.59", "The information is made available for either of the investigation purposes in subparagraph 715.6(1)(b)(i) or any purpose related to administration of the case to which the record relates under subparagraph 715.6(1)(b)(ii)"),
      defLinks=("CC-2-PO",)),
    R("CC-715.6-1-C", "715.6(1)(c)", "715.6", "permission", "any member of a department or agency of a government in Canada, or any agent of that department or agency",
      "Information in a record kept under sections 715.57 to 715.59 may be made available to a member of a department or agency of a government in Canada, or its agent, engaged in administering alternative measures in respect of the person or preparing a report in respect of that person as required under this Act.", "715.6(1)(c)",
      conditions=("The recipient is engaged in administering alternative measures in respect of the person or preparing a report in respect of that person as required under this Act",),
      defLinks=("CC-715.44-ALTMEAS",)),
    R("CC-715.6-1-D", "715.6(1)(d)", "715.6", "permission", "any other person, or any person within a class of persons, deemed by a judge of a court to have a valid interest in the record",
      "Information in a record kept under sections 715.57 to 715.59 may be made available to any other person, or any person within a class of persons, deemed by a judge of a court to have a valid interest, to the extent directed by the judge, if disclosure is desirable in the public interest for research or statistical purposes or in the interest of the proper administration of justice.", "715.6(1)(d)",
      conditions=("A judge of a court deems the person or class to have a valid interest in the record", "Disclosure is limited to the extent directed by the judge", "The judge is satisfied disclosure is desirable in the public interest for research or statistical purposes or in the interest of the proper administration of justice"),
      overrides=(("deeming", "a person deemed to have a valid interest in the record", "any other person who is deemed", "The judge may deem a person to have a valid interest in the record for this disclosure provision; this is a statutory deeming edge to subject matter, not another provision."),
                 ("deeming", "a person within a class deemed to have a valid interest in the record", "any person within a class of persons that is deemed", "The same judicial deeming applies to a person within a class; this edge accounts for the second deeming phrase.")),
      defLinks=("CC-716-COURT",)),
    # 715.6(2)–(6): monitoring, re-disclosure, copies, evidentiary use and expiry.
    R("CC-715.6-2", "715.6(2)", "715.6", "permission", "any member of a department or agency of a government in Canada, or any agent of that department or agency",
      "Information in a record, other than the identity of the person to whom it relates, may be made available to a member of a department or agency of a government in Canada, or its agent, engaged in assessing and monitoring the use of alternative measures and assessing their effectiveness, including for research or statistical purposes.", "715.6(2)",
      conditions=("The information does not include the identity of the person to whom the record relates", "The recipient is engaged in assessing and monitoring the use of alternative measures", "The recipient is engaged in assessing the effectiveness of alternative measures"),
      defLinks=("CC-715.44-ALTMEAS",)),
    R("CC-715.6-3-P", "715.6(3)", "715.6", "permission", "a person to whom a record is made available under subparagraph 715.6(1)(d)(i)",
      "A person to whom a record is made available for inspection under subparagraph 715.6(1)(d)(i) may subsequently disclose information in the record.", "715.6(3)",
      conditions=("A record is made available for inspection to the person under subparagraph 715.6(1)(d)(i)",)),
    R("CC-715.6-3-X", "715.6(3)", "715.6", "prohibition", "a person to whom a record is made available under subparagraph 715.6(1)(d)(i)",
      "That person may not subsequently disclose the information in a form that would reasonably be expected to identify the person to whom it relates.", "715.6(3)",
      conditions=("The proposed disclosure is in a form that would reasonably be expected to identify the person to whom the record relates",)),
    R("CC-715.6-4", "715.6(4)", "715.6", "permission", "a person authorized to receive a record under section 715.6",
      "A person to whom a record may be made available under section 715.6 may be given information contained in it and a copy of any part of it.", "715.6(4)"),
    R("CC-715.6-5", "715.6(5)", "715.6", "prohibition", "a court",
      "Evidence that an individual received a warning or referral, that a police officer took no further action about an offence, or of the offence itself is inadmissible to prove the individual's prior offending behaviour in court proceedings concerning that individual.", "715.6(5)",
      conditions=("The evidence is offered to prove prior offending behaviour in proceedings before a court concerning the individual",),
      defLinks=("CC-716-COURT",)),
    R("CC-715.6-6", "715.6(6)", "715.6", "prohibition", "a party seeking to introduce a record",
      "A record kept under sections 715.57 to 715.59 may not be introduced into evidence more than two years after the end of the period during which the alternative measure was applied, except for the purposes set out in paragraph 721(3)(c).", "715.6(6)",
      conditions=("More than two years have elapsed after the end of the period during which the alternative measure was applied",),
      overrides=(("exception", "paragraph 721(3)(c)", "except for the purposes set out in paragraph 721(3)(c)", "The exception is outside this block's scope."),),
      defLinks=("CC-715.44-ALTMEAS",)),
]

GOLDEN = [
    ("golden_restorative_process_at_any_stage", '(rule_CC_715_54_1.kind == .permission && rule_CC_715_54_1.defLinks.contains "CC-715.44-RJP" && rule_CC_715_54_1.defLinks.contains "CC-715.44-ALTMEAS") = true'),
    ("golden_record_access_gate_and_privacy", '(rule_CC_715_56_1.kind == .applicationGate && rule_CC_715_6_1_D.conditions.length == 3 && rule_CC_715_6_3_X.kind == .prohibition) = true'),
    ("golden_record_retention_limit_exception", '(rule_CC_715_6_6.conditions.length == 1 && edgeExists rules "CC-715.6-6" "paragraph 721(3)(c)" .exception) = true'),
]

COMBINATIONS = [
    ("combo_1", 'edgeExists rules "CC-715.54-3" "sections 715.49 to 715.52" .forGreaterCertainty = true'),
    ("combo_2", 'edgeExists rules "CC-715.6-6" "paragraph 721(3)(c)" .exception = true'),
    ("combo_3", '(edgeExists rules "CC-715.6-1-D" "a person deemed to have a valid interest in the record" .deeming && edgeExists rules "CC-715.6-1-D" "a person within a class deemed to have a valid interest in the record" .deeming) = true'),
]

def clean_text(s):
    return re.sub(r"\s+", " ", html.unescape(s).replace("\u00a0", " ").replace("\u202f", " ")).strip()

def tag(e):
    return e.tag.split("}")[-1]

def direct_label(e):
    return next((c.text or "" for c in list(e) if tag(c) == "Label"), "")

def text_content(e):
    # Use operative Text elements only, omitting marginal notes, labels and history.
    chunks = []
    for x in e.iter():
        if tag(x) == "Text":
            chunks.extend(t.strip() for t in x.itertext() if t and t.strip())
    return clean_text(" ".join(chunks))

def read_sections():
    root = ET.parse(XML).getroot()
    body = next((x for x in root.iter() if tag(x) == "Body"), root)
    out = {}
    for e in body.iter():
        if tag(e) == "Section":
            label = direct_label(e)
            if label and label not in out:
                out[label] = e
    return out

def quote_for(sections, key):
    if ":" in key:
        sec, term = key.split(":", 1)
        sub = []
    else:
        sec, *sub = key.split("(")
        term = None
    section = sections[sec]
    if not sub:
        if term is not None:
            d = next((x for x in list(section) if tag(x) == "Definition"
                      and any(tag(y) == "DefinedTermEn" and (y.text or "").strip() == term
                              for y in x.iter())), None)
            if d is None:
                raise ValueError(f"missing definition term {term}")
            text_node = next((x for x in d.iter() if tag(x) == "Text"), None)
            # English operative text ends before the parenthetical French term.
            if text_node is None:
                return ""
            pieces = []
            for child in list(text_node):
                if tag(child) == "DefinedTermFr":
                    break
                if child.text:
                    pieces.append(child.text)
                if child.tail:
                    pieces.append(child.tail)
            return clean_text(" ".join(pieces).replace(" (", " "))
        if sec == "715.53":
            # Include the complete principles text and its paragraph labels;
            # omit the non-operative section label, marginal note and history.
            return clean_text(" ".join(" ".join(x.itertext()) for x in list(section)
                                       if tag(x) not in {"Label", "MarginalNote", "HistoricalNote"}))
        return text_content(section)
    path = re.findall(r"\(([^)]+)\)", key[len(sec):])
    node = section
    for component in path:
        node = next((x for x in list(node)
                     if tag(x) in {"Subsection", "Paragraph", "Subparagraph"}
                     and direct_label(x) == f"({component})"), None)
        if node is None:
            raise ValueError(f"missing source subdivision {key}")
    if sec == "715.6" and len(path) == 2 and path[0] == "1" and path[1] in {"b", "c"}:
        # Retain nested (i)/(ii) labels because they carry the alternatives.
        return clean_text(" ".join(" ".join(x.itertext()) for x in list(node)
                                   if tag(x) != "Label"))
    if sec == "715.6" and len(path) == 2 and path[0] == "1":
        # Quote one operative XML Text run so nested paragraph labels do not
        # interrupt its source text.
        return clean_text(" ".join(x.text or "" for x in list(node) if tag(x) == "Text"))
    if len(path) == 1:
        # Preserve paragraph/subparagraph labels inside a complete subsection
        # quote, while excluding its citation label and non-operative marginal note.
        return clean_text(" ".join(" ".join(x.itertext()) for x in list(node)
                                   if tag(x) not in {"Label", "MarginalNote"}))
    return text_content(node)

def lean(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'

def main():
    sections = read_sections()
    errors = []
    ids = [r["id"] for r in DATA]
    if len(ids) != len(set(ids)):
        errors.append("duplicate rule ids")
    provisions = {r["provision"] for r in DATA}
    for r in DATA:
        if r["section"] not in RULE_SECTIONS:
            errors.append(f"{r['id']}: outside scope or definition closure")
        quote_section = r["quoteProvision"].split(":", 1)[0].split("(", 1)[0]
        if quote_section not in sections:
            errors.append(f"{r['id']}: source provision missing")
            continue
        r["quote"] = quote_for(sections, r["quoteProvision"])
        section_text = clean_text(" ".join(sections[r["section"]].itertext()))
        if not r["quote"] or r["quote"] not in section_text:
            errors.append(f"{r['id']}: quote is not a source substring")
        for edge in r["overrides"]:
            if edge["words"] not in section_text:
                errors.append(f"{r['id']}: override words are not a source substring: {edge['words']}")
            edge["targetEncoded"] = edge["target"] in provisions
    if errors:
        raise SystemExit("\n".join(errors))
    cache = json.load(open(CACHE, encoding="utf-8"))
    labels = [x["label"] for a in cache["en-acts"] if a["chapter"] == "C-46"
              for x in a["sections"] if x.get("ctx") == "body" and x["label"] in RULE_SECTIONS]
    names = ["rule_" + r["id"].replace("-", "_").replace(".", "_") for r in DATA]
    def_ids = [r["id"] for r in DATA if r["kind"] == "definition"] + ["CC-2-ORG", "CC-2-PO", "CC-2-VICTIM", "CC-716-COURT"]
    lines = ["-- Generated by tools/rules_cc-alternative-measures-b.py; do not edit.",
             "import CaLaw.Rules", "import CaLaw.Rules.CcAssaults",
             "import CaLaw.Rules.FoundationsGeneral", "import CaLaw.Rules.PartiesDefences",
             "import CaLaw.Rules.SentencingProcedureCommencement", "",
             "set_option maxRecDepth 8192", "set_option maxHeartbeats 0", "",
             "namespace CaLaw.Rules.AlternativeMeasuresB", "", "open CaLaw.Rules", "",
             f"def sectionLabels : List String := [{', '.join(lean(x) for x in labels)}]",
             f"def definitionIds : List String := [{', '.join(lean(x) for x in def_ids)}]", ""]
    for r, n in zip(DATA, names):
        lines += [f"def {n} : Rule :=", f"  {{ id := {lean(r['id'])},",
                  f"    provision := {lean(r['provision'])},", f"    sectionLabel := {lean(r['section'])},",
                  f"    kind := .{r['kind']},", f"    actor := {lean(r['actor'])},",
                  f"    statement := {lean(r['statement'])},",
                  f"    conditions := [{', '.join(lean(x) for x in r['conditions'])}],", "    overrides := ["]
        for e in r["overrides"]:
            lines.append(f"      {{ kind := .{e['kind']}, target := {lean(e['target'])}, targetEncoded := {'true' if e['targetEncoded'] else 'false'}, words := {lean(e['words'])}, note := {lean(e['note'])} }},")
        lines += ["    ],", f"    quote := {lean(r['quote'])},", "    formula := none,", "    amounts := [],",
                  f"    defLinks := [{', '.join(lean(x) for x in r['defLinks'])}] }}", ""]
    lines += [f"def rules : List Rule := [{', '.join(names)}]", "",
              "theorem ids_unique : idsUnique rules = true := by decide",
              "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
              "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
              "theorem quotes_present : quotesPresent rules = true := by decide",
              "theorem overrides_resolve : overridesResolve rules = true := by decide",
              "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide", ""]
    for name, statement in GOLDEN:
        lines += [f"theorem {name} : {statement} := by decide"]
    for name, statement in COMBINATIONS:
        lines += [f"theorem {name} : {statement} := by decide"]
    lines += ["", "end CaLaw.Rules.AlternativeMeasuresB", ""]
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    open(SLICE, "w", encoding="utf-8").write("\n".join(lines))
    json.dump(DATA, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(DEFINITION_CLOSURE, open(CLOSURE_OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{BLOCK}: {len(DATA)} rules, {sum(len(r['overrides']) for r in DATA)} override edges; all quote, override-words and section checks pass")

if __name__ == "__main__":
    main()
