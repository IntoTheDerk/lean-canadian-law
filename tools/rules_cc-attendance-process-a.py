#!/usr/bin/env python3
"""Drafter: OpenAI Codex, gpt-6-luna (agent role), 2026-12-16.
Reader: OpenAI Codex, gpt-6-luna (separate isolated second reading,
same model family; gpt-6.2-sol unavailable), 2026-12-16.
Source: Justice Canada Criminal Code (C-46), bilingual XML snapshot
855cdfc65207a6906c414e09a77d7f93267c5356, point-in-time 2026-07-18.
This child has no identified CBCA or provincial Securities Act intersection.
"""
"""Rules block cc-attendance-process-a, first child of the split
approved on claim issue #1221: Criminal Code ss. 697–703.2.

Statement hash: stmt-bb984339 (parent claim #1221).

Definition closure for the child is 10 defined terms: 0 encoded here,
2 reused from earlier slices (organization, CC-2-ORG; peace officer,
CC-2-PO), and 8 named gaps (person, court, provincial court judge,
justice, superior court of criminal jurisdiction, court of appeal,
court of criminal jurisdiction, and appeal court). The definitions
are in s. 2 or s. 812. The ordinary-language concepts of proceedings,
materiality, service qualifications and evidence are not treated as
defined terms.

Golden cases fixed before drafting:
G1: A person likely to give material evidence may be subpoenaed under
s. 698(1); encode that power separately from its judicial issuer rules.
G2: Under s. 698(2), a warrant is available if the witness will not
attend or evades service; s. 698(3) ordinarily requires a subpoena
first, except for the former ground.
G3: A justice's subpoena has province-wide effect under s. 702(2),
while a qualifying court-issued subpoena has Canada-wide effect under
s. 702(1).

No amounts or typed formulas occur in this scope. Prose conditions
remain marked debt under Design Plan v2. Run this generator to check
quotes and render the Lean slice and results JSON.
"""

import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "C-46.xml")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "AttendanceProcessA.lean")
OUT = os.path.join(ROOT, "results", "cc-attendance-process-a-rules.json")
BLOCK = "cc-attendance-process-a"
SCOPE = ["697", "698", "699", "700", "701", "702", "703", "703.1", "703.2"]
DEFINITION_CLOSURE = {
    "count": 10,
    "encodedInBlock": [],
    "encodedEarlier": [
        {"term": "organization", "ruleId": "CC-2-ORG", "block": "cc-sentencing-principles"},
        {"term": "peace officer", "ruleId": "CC-2-PO", "block": "cc-assaults"},
    ],
    "gaps": [
        {"term": "person", "definedAt": "Criminal Code s. 2", "reason": "outside this child's scope; no reusable rule linked in this slice"},
        {"term": "court", "definedAt": "Criminal Code s. 2", "reason": "outside this child's scope; not duplicated"},
        {"term": "provincial court judge", "definedAt": "Criminal Code s. 2", "reason": "outside this child's scope; not duplicated"},
        {"term": "justice", "definedAt": "Criminal Code s. 2", "reason": "outside this child's scope; not duplicated"},
        {"term": "superior court of criminal jurisdiction", "definedAt": "Criminal Code s. 2", "reason": "outside this child's scope; not duplicated"},
        {"term": "court of appeal", "definedAt": "Criminal Code s. 2", "reason": "outside this child's scope; not duplicated"},
        {"term": "court of criminal jurisdiction", "definedAt": "Criminal Code s. 2", "reason": "outside this child's scope; not duplicated"},
        {"term": "appeal court", "definedAt": "Criminal Code s. 812", "reason": "outside this child's scope; no reusable rule linked in this slice"},
    ],
}


def R(id, provision, section, kind, actor, statement, quote, conditions=(), overrides=(), defLinks=()):
    return {"id": id, "provision": provision, "section": section,
            "kind": kind, "actor": actor, "statement": statement,
            "conditions": list(conditions), "overrides": list(overrides),
            "quote": quote, "formula": None, "amounts": [], "defLinks": list(defLinks)}


DATA = [
 R("CC-697", "697", "697", "applicationGate", "this Part", "This Part applies when a person is required to attend to give evidence in a proceeding to which the Act applies, except where section 527 applies.", "Except where section 527 applies, this Part applies where a person is required to attend to give evidence in a proceeding to which this Act applies", ["A person is required to attend to give evidence in a proceeding to which this Act applies", "Section 527 does not apply"], [{"kind":"exception", "target":"section 527", "words":"Except where section 527 applies", "note":"Section 527 is outside this child scope."}]),
 R("CC-698-1", "698(1)", "698", "power", "the authority issuing a subpoena", "A subpoena may require a person likely to give material evidence in an applicable proceeding to attend to give evidence.", "Where a person is likely to give material evidence in a proceeding to which this Act applies, a subpoena may be issued in accordance with this Part requiring that person to attend to give evidence", ["The person is likely to give material evidence in a proceeding to which this Act applies"]),
 R("CC-698-2", "698(2)", "698", "power", "a court, justice or provincial court judge having power to issue the subpoena", "The authority may issue a Form 17 warrant to arrest and bring a likely material witness to give evidence if it appears the witness will not attend if subpoenaed or is evading service.", "Where it is made to appear that a person who is likely to give material evidence (a) will not attend in response to a subpoena if a subpoena is issued, or (b) is evading service of a subpoena, a court, justice or provincial court judge having power to issue a subpoena to require the attendance of that person to give evidence may issue a warrant in Form 17 to cause that person to be arrested and to be brought to give evidence", ["It is made to appear that the person likely to give material evidence will not attend in response to a subpoena if issued, or is evading service of a subpoena"]),
 R("CC-698-3", "698(3)", "698", "prohibition", "the authority issuing a warrant", "Except where paragraph 698(2)(a) applies, a Form 17 warrant may not issue unless a subpoena was first issued.", "Except where paragraph (2)(a) applies, a warrant in Form 17 shall not be issued unless a subpoena has first been issued", ["Paragraph 698(2)(a) does not apply"], [{"kind":"exception", "target":"paragraph 698(2)(a)", "words":"Except where paragraph (2)(a) applies", "note":"The exception permits immediate warrant process for a witness who will not attend if subpoenaed."}]),
 R("CC-699-1", "699(1)", "699", "duty", "the court before which attendance is required", "For the listed courts and proceedings, the subpoena must issue out of the court before which attendance is required. The English text also lists an appeal court, a separate category not expressly listed in French s. 699(1); this bilingual divergence is unresolved.", "If a person is required to attend to give evidence before a superior court of criminal jurisdiction, a court of appeal, an appeal court or a court of criminal jurisdiction other than a provincial court judge acting under Part XIX, a subpoena directed to that person shall be issued out of the court before which the attendance of that person is required", ["Attendance is required before one of the courts listed in subsection 699(1)"]),
 R("CC-699-2", "699(2)", "699", "duty", "a provincial court judge or justice, or the specified superior court", "For the listed proceedings, a subpoena must issue from an authorized provincial court judge or justice when the witness is in the province, or from a provincial court judge or the specified superior court when the witness is outside it.", "If a person is required to attend to give evidence before a provincial court judge acting under Part XIX or a summary conviction court under Part XXVII or in proceedings over which a justice has jurisdiction, a subpoena directed to the person shall be issued (a) by a provincial court judge or a justice, where the person whose attendance is required is within the province in which the proceedings were instituted; or (b) by a provincial court judge or out of a superior court of criminal jurisdiction of the province in which the proceedings were instituted, where the person whose attendance is required is not within the province", ["Attendance is required in a proceeding described in subsection 699(2)"]),
 R("CC-699-3", "699(3)", "699", "prohibition", "a superior court of criminal jurisdiction", "A subpoena under paragraph 699(2)(b) may issue out of a superior court only on a judge's order made on a party's application.", "A subpoena shall not be issued out of a superior court of criminal jurisdiction pursuant to paragraph (2)(b), except pursuant to an order of a judge of the court made on application by a party to the proceedings", ["The subpoena is issued under paragraph 699(2)(b)"]),
 R("CC-699-4", "699(4)", "699", "duty", "the issuing court, judge or clerk", "A subpoena or warrant issued by a court under this Part must bear the court's seal and be signed by a judge or court clerk.", "A subpoena or warrant that is issued by a court under this Part shall be under the seal of the court and shall be signed by a judge of the court or by the clerk of the court"),
 R("CC-699-5", "699(5)", "699", "duty", "the issuing justice or provincial court judge, or the clerk of the court", "A subpoena or warrant issued by a justice or provincial court judge must be signed by that official or the court clerk.", "A subpoena or warrant that is issued by a justice or provincial court judge under this Part must be signed by the justice, provincial court judge or the clerk of the court"),
 R("CC-699-5.1", "699(5.1)", "699", "duty", "a judge or the clerk of the court", "Despite subsections 699(1) to (5), a subpoena in a section 278.11 offence that requires a witness to bring a record or therapeutic record whose production is governed by sections 278.1 to 278.19 must be issued by a judge and signed by a judge or court clerk.", "Despite anything in subsections (1) to (5), in the case of an offence referred to in section 278.11, a subpoena requiring a witness to bring to the court a record or a therapeutic record the production of which is governed by sections 278.1 to 278.19 must be issued by a judge and signed by the judge or the clerk of the court", ["The offence is referred to in section 278.11 and the subpoena requires the witness to bring a record or therapeutic record whose production is governed by sections 278.1 to 278.19"], [{"kind":"notwithstanding", "target":"subsections 699(1) to (5)", "words":"Despite anything in subsections (1) to (5)", "note":"The rule itself states an exception to the ordinary issuer and signature requirements."}]),
 R("CC-699-6", "699(6)", "699", "permission", "the issuing authority", "Subject to subsection 699(7), a subpoena under this Part may be in Form 16.", "Subject to subsection (7), a subpoena issued under this Part may be in Form 16", [], [{"kind":"subjectTo", "target":"699(7)", "words":"Subject to subsection (7)", "note":"Subsection 699(7) prescribes Form 16.1 for its cases."}]),
 R("CC-699-7", "699(7)", "699", "duty", "the issuing authority", "For an offence referred to in section 278.11, a subpoena requiring a witness to bring anything to court must be in Form 16.1.", "In the case of an offence referred to in section 278.11, a subpoena requiring a witness to bring anything to the court shall be in Form 16.1", ["The offence is referred to in section 278.11 and the subpoena requires the witness to bring anything to court"]),
 R("CC-700-1", "700(1)", "700", "duty", "the subpoena", "A subpoena must state the time and place for attendance to give evidence and, if required, to bring things in the person's possession or control relating to the proceeding's subject matter.", "A subpoena shall require the person to whom it is directed to attend, at a time and place to be stated in the subpoena, to give evidence and, if required, to bring with him anything that he has in his possession or under his control relating to the subject-matter of the proceedings"),
 R("CC-700-2", "700(2)", "700", "duty", "a person served with a subpoena under this Part", "A person served with a subpoena under this Part must attend and remain throughout the proceedings unless excused by the presiding judge, justice or provincial court judge.", "A person who is served with a subpoena issued under this Part shall attend and shall remain in attendance throughout the proceedings unless he is excused by the presiding judge, justice or provincial court judge", ["The person is served with a subpoena issued under this Part"]),
 R("CC-701-1", "701(1)", "701", "duty", "a peace officer or other person qualified to serve civil process in the province", "Subject to subsection 701(2), a subpoena must be served in a province by a peace officer or a person qualified there to serve civil process, in accordance with subsection 509(2) with necessary modifications.", "Subject to subsection (2), a subpoena shall be served in a province by a peace officer or any other person who is qualified in that province to serve civil process, in accordance with subsection 509(2), with such modifications as the circumstances require", [], [{"kind":"subjectTo", "target":"701(2)", "words":"Subject to subsection (2)", "note":"Subsection 701(2) requires personal service in its case."}], ["CC-2-PO"]),
 R("CC-701-2", "701(2)", "701", "duty", "the person serving the subpoena", "A subpoena issued under paragraph 699(2)(b) must be served personally on its addressee.", "A subpoena that is issued pursuant to paragraph 699(2)(b) shall be served personally on the person to whom it is directed", ["The subpoena is issued under paragraph 699(2)(b)"]),
 R("CC-702-1", "702(1)", "702", "definition", "a qualifying court-issued subpoena", "A subpoena issued by a provincial court judge or from one of the listed courts has effect throughout Canada according to its terms.", "A subpoena that is issued by a provincial court judge or out of a superior court of criminal jurisdiction, a court of appeal, an appeal court or a court of criminal jurisdiction has effect anywhere in Canada according to its terms"),
 R("CC-702-2", "702(2)", "702", "definition", "a justice-issued subpoena", "A subpoena issued by a justice has effect throughout the province where it was issued.", "A subpoena that is issued by a justice has effect anywhere in the province in which it is issued"),
 R("CC-703-1", "703(1)", "703", "permission", "a qualifying court-issued warrant", "A warrant of arrest or committal issued out of a superior court of criminal jurisdiction, court of appeal, appeal court within the meaning of section 812, or court of criminal jurisdiction other than a provincial court judge acting under Part XIX may be executed anywhere in Canada.", "Notwithstanding any other provision of this Act, a warrant of arrest or committal that is issued out of a superior court of criminal jurisdiction, a court of appeal, an appeal court within the meaning of section 812 or a court of criminal jurisdiction other than a provincial court judge acting under Part XIX may be executed anywhere in Canada", [], [{"kind":"notwithstanding", "target":"any other provision of this Act", "words":"Notwithstanding any other provision of this Act", "note":"The territorial execution authority prevails over inconsistent provisions of the Act."}]),
 R("CC-703-2", "703(2)", "703", "permission", "a justice- or provincial-court-judge-issued warrant", "Subject to the specified provisions, a warrant of arrest or committal issued by a justice or provincial court judge may be executed anywhere in the issuing province.", "Despite any other provision of this Act but subject to subsections 487.0551(2), 490.03121(3) and 705(3), a warrant of arrest or committal that is issued by a justice or provincial court judge may be executed anywhere in the province in which it is issued", [], [{"kind":"notwithstanding", "target":"any other provision of this Act", "words":"Despite any other provision of this Act", "note":"The territorial execution authority prevails over other provisions but remains subject to the listed subsections."}, {"kind":"subjectTo", "target":"subsections 487.0551(2), 490.03121(3) and 705(3)", "words":"subject to subsections 487.0551(2), 490.03121(3) and 705(3)", "note":"These provisions qualify the authority."}]),
 R("CC-703-1-SUMMONS", "703.1", "703.1", "permission", "the issuing authority", "A summons may be served anywhere in Canada and, if served, is effective despite the territorial jurisdiction of its issuing authority.", "A summons may be served anywhere in Canada and, if served, is effective notwithstanding the territorial jurisdiction of the authority that issued the summons", [], [{"kind":"notwithstanding", "target":"the territorial jurisdiction of the authority that issued the summons", "words":"notwithstanding the territorial jurisdiction of the authority that issued the summons", "note":"The summons has effect notwithstanding territorial jurisdiction."}]),
 R("CC-703-2-ORG", "703.2", "703.2", "permission", "a person serving process on an organization", "Where no other service method is provided, a summons, notice or other process required or permitted to be served on an organization may be delivered, for a municipality, to its mayor, warden, reeve, other chief officer, secretary, treasurer or clerk; and for any other organization, to its manager, secretary or other senior officer of the organization or one of its branches.", "Where any summons, notice or other process is required to be or may be served on an organization, and no other method of service is provided, service may be effected by delivery", ["No other method of service is provided"], [], ["CC-2-ORG"]),
]

GOLDEN = [
 ("golden_698_warrant_precondition", '(rule_CC_698_1.kind == .power && rule_CC_698_2.conditions == ["It is made to appear that the person likely to give material evidence will not attend in response to a subpoena if issued, or is evading service of a subpoena"] && rule_CC_698_3.conditions == ["Paragraph 698(2)(a) does not apply"] && edgeExists rules "CC-698-3" "paragraph 698(2)(a)" .exception) = true'),
 ("golden_sexual_record_subpoena_override", '(rule_CC_699_5_1.conditions == ["The offence is referred to in section 278.11 and the subpoena requires the witness to bring a record or therapeutic record whose production is governed by sections 278.1 to 278.19"] && rule_CC_699_7.conditions == ["The offence is referred to in section 278.11 and the subpoena requires the witness to bring anything to court"] && edgeExists rules "CC-699-5.1" "subsections 699(1) to (5)" .notwithstanding) = true'),
 ("golden_process_territorial_reach", '(rule_CC_702_1.statement == "A subpoena issued by a provincial court judge or from one of the listed courts has effect throughout Canada according to its terms." && rule_CC_702_2.statement == "A subpoena issued by a justice has effect throughout the province where it was issued." && rule_CC_703_1.statement == "A warrant of arrest or committal issued out of a superior court of criminal jurisdiction, court of appeal, appeal court within the meaning of section 812, or court of criminal jurisdiction other than a provincial court judge acting under Part XIX may be executed anywhere in Canada." && rule_CC_703_2.statement == "Subject to the specified provisions, a warrant of arrest or committal issued by a justice or provincial court judge may be executed anywhere in the issuing province.") = true'),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def section_texts():
    source = open(XML, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", source, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm and lm.group(1).strip() not in out:
            out[lm.group(1).strip()] = strip_tags(body)
    return out


def lean(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    texts = section_texts()
    errors = []
    ids = [r["id"] for r in DATA]
    if len(ids) != len(set(ids)):
        errors.append("duplicate rule ids")
    provisions = {r["provision"] for r in DATA}
    for r in DATA:
        if r["section"] not in SCOPE:
            errors.append(f"{r['id']}: outside declared scope")
        if r["quote"] not in texts.get(r["section"], ""):
            errors.append(f"{r['id']}: quote is not a source substring")
        for edge in r["overrides"]:
            if edge["words"] not in texts[r["section"]]:
                errors.append(f"{r['id']}: override words are not a source substring")
            edge["targetEncoded"] = edge["target"] in provisions
    if errors:
        raise SystemExit("\n".join(errors))
    labels = [x["label"] for x in json.load(open(CACHE))["en-acts"] if x["chapter"] == "C-46" for x in x["sections"] if x["ctx"] == "body" and x["label"] in SCOPE]
    names = ["rule_" + r["id"].replace("-", "_").replace(".", "_") for r in DATA]
    definition_ids = [r["id"] for r in DATA if r["kind"] == "definition"]
    definition_ids += ["CC-2-ORG", "CC-2-PO"]
    lines = ["-- Generated by tools/rules_cc-attendance-process-a.py; do not edit.", "import CaLaw.Rules", "import CaLaw.Rules.CcAssaults", "import CaLaw.Rules.SentencingPrinciples", "", "set_option maxRecDepth 8192", "set_option maxHeartbeats 0", "", "namespace CaLaw.Rules.AttendanceProcessA", "", "open CaLaw.Rules", "", f"def sectionLabels : List String := [{', '.join(lean(x) for x in labels)}]", f"def definitionIds : List String := [{', '.join(lean(x) for x in definition_ids)}]", ""]
    for r, name in zip(DATA, names):
        lines += [f"def {name} : Rule :=", f"  {{ id := {lean(r['id'])},", f"    provision := {lean(r['provision'])},", f"    sectionLabel := {lean(r['section'])},", f"    kind := .{r['kind']},", f"    actor := {lean(r['actor'])},", f"    statement := {lean(r['statement'])},", f"    conditions := [{', '.join(lean(x) for x in r['conditions'])}],", "    overrides := ["]
        for e in r["overrides"]:
            lines.append(f"      {{ kind := .{e['kind']}, target := {lean(e['target'])}, targetEncoded := {'true' if e['targetEncoded'] else 'false'}, words := {lean(e['words'])}, note := {lean(e['note'])} }},")
        lines += ["    ],", f"    quote := {lean(r['quote'])},", "    formula := none,", "    amounts := [],", f"    defLinks := [{', '.join(lean(x) for x in r['defLinks'])}] }}", ""]
    lines += [f"def rules : List Rule := [{', '.join(names)}]", "", "theorem ids_unique : idsUnique rules = true := by decide", "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide", "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide", "theorem quotes_present : quotesPresent rules = true := by decide", "theorem overrides_resolve : overridesResolve rules = true := by decide", "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide", ""]
    for name, stmt in GOLDEN:
        lines += [f"theorem {name} : {stmt} := by decide"]
    lines += ["", "end CaLaw.Rules.AttendanceProcessA", ""]
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    open(SLICE, "w").write("\n".join(lines))
    json.dump(DATA, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(DEFINITION_CLOSURE, open(os.path.join(ROOT, "results", f"{BLOCK}-definition-closure.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{BLOCK}: {len(DATA)} rules, {sum(len(r['overrides']) for r in DATA)} override edges; all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
