#!/usr/bin/env python3
"""Encode Employment Insurance Act Part VI ss. 111–125 for claim #1131.

Drafting family: OpenAI Codex. Source: Justice Canada E-5.6 XML.
Sections 116–123 and subsection 125(15) are repealed in the main text.
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "E-5.6"
BLOCK = "ei-admin-reconsideration"
EXTERNAL_DEFINITIONS = {}
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EiAdminReconsideration.lean")
NAMESPACE = "CaLaw.Rules.EiAdminReconsideration"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = set()  # no typed formulas in this block

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


def rule(rid, provision, section, kind, actor, statement, *,
         conditions=(), overrides=(), quote="",
         formula=None, amounts=(), def_links=()):
    return {
        "id": rid,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": formula,
        "amounts": list(amounts),
        "defLinks": list(def_links),
    }


GOLDEN = [
    ("golden_ordinary_reconsideration_window",
     '(rule_EIA_112_1.amounts.map (·.2) = [⟨30, 1⟩] && rule_EIA_112_2.kind == .duty) = true'),
    ("golden_prompt_appeal_exception",
     '(rule_EIA_114_2A.amounts.map (·.2) = [⟨21, 1⟩] && '
     'edgeExists rules "EIA-114-2A" "114(1)" .exception) = true'),
    ("golden_prosecution_clock",
     '(rule_EIA_125_4.amounts.map (·.2) = [⟨5, 1⟩] && rule_EIA_125_5.kind == .applicationGate) = true'),
]
EVALUATOR = ""
INTERACTIONS = []

def provision(rid, ref, kind, actor, statement, quote, *, when=None, amounts=(), overrides=()):
    return rule(
        "EIA-" + rid, ref, ref.split("(")[0], kind, actor,
        statement + (" (prose conditions marked debt)." if when else ""),
        quote=quote, conditions=[when] if when else [],
        amounts=amounts, overrides=overrides,
    )


COMMISSION = "the Commission"
GIC = "the Governor in Council"
ACT = "the Act"
COURT = "the court"
DATA = [
    provision("111", "111", "power", COMMISSION,
              "The Commission may rescind or amend its decision on a particular claim for benefits when presented with new facts or when satisfied it decided without knowledge of, or under a mistake about, a material fact.",
              "The Commission may rescind or amend a decision given in any particular claim for benefits",
              when="New facts are presented or the Commission is satisfied it lacked knowledge of, or was mistaken about, a material fact"),
    provision("112-1", "112(1)", "permission", "the claimant, person subject to the decision or claimant's employer",
              "The claimant, another person subject to the Commission’s decision, or the claimant’s employer may request reconsideration in the prescribed form and manner within 30 days after communication of the decision to them, or within additional time the Commission allows.",
              "30 days after the day on which a decision is communicated to them",
              when="Request in the prescribed form and manner within the ordinary time or the additional time the Commission allows",
              amounts=[("ordinary request deadline, days",30,1)]),
    provision("112-2", "112(2)", "duty", COMMISSION,
              "The Commission must reconsider its decision when a request is made under subsection (1).",
              "The Commission must reconsider its decision if a request is made under subsection (1)",
              when="A request is made under s. 112(1)"),
    provision("112-3", "112(3)", "power", GIC,
              "The Governor in Council may prescribe circumstances in which the Commission may allow a longer period for a request under subsection (1).",
              "may make regulations setting out the circumstances in which the Commission may allow a longer period"),
    provision("112.1-WRITE-OFF", "112.1", "applicationGate", ACT,
              "There is no reconsideration under s. 112 of a Commission decision under the Employment Insurance Regulations respecting write-off of a penalty owing, an amount payable, or interest on either.",
              "is not subject to review under section 112",
              when="A Commission decision under those Regulations respects a write-off within s. 112.1",
              overrides=[edge("exception","112(1)","is not subject to review under section 112"),
                         edge("exception","112(2)","is not subject to review under section 112")]),
    provision("113", "113", "permission", "a dissatisfied party",
              "A party dissatisfied with a Commission decision under s. 112, including a decision about further time to request reconsideration, may appeal to the Employment Insurance Board of Appeal under s. 43.01 of the Department of Employment and Social Development Act.",
              "may appeal the decision to the Employment Insurance Board of Appeal",
              when="A party is dissatisfied with a Commission decision under s. 112"),
    provision("114-1-PAY", "114(1)", "applicationGate", ACT,
              "If the General Division of the Social Security Tribunal or the Employment Insurance Board of Appeal allows a benefit claim, benefits are payable in accordance with that decision even while an appeal is pending.",
              "benefits are payable in accordance with the decision of the Tribunal or the Employment Insurance Board of Appeal",
              when="The General Division or Employment Insurance Board of Appeal allows the claim; subject to the exceptions in subsection (2)"),
    provision("114-1-PROTECT", "114(1)", "saving", ACT,
              "Benefits paid under this section after the decision of the General Division or Employment Insurance Board of Appeal are treated as duly paid and cannot be recovered from the claimant even if the final outcome is adverse.",
              "are to be treated as having been duly paid and are not recoverable from the claimant",
              when="Benefits were paid under s. 114 after the applicable decision; subject to the exceptions in subsection (2)"),
    provision("114-2A", "114(2)(a)", "applicationGate", ACT,
              "Subsection (1) does not apply if the appeal to the Appeal Division of the Social Security Tribunal was brought within 21 days after the General Division or Employment Insurance Board of Appeal decision and alleges disentitlement under s. 36.",
              "on the ground that the claimant ought to be disentitled under section 36",
              when="The destination is the Appeal Division, the appeal is within 21 days after the decision, and the ground is disentitlement under s. 36",
              amounts=[("appeal interval, days",21,1)], overrides=[edge("exception","114(1)","Subsection (1) does not apply")]),
    provision("114-2B", "114(2)(b)", "applicationGate", ACT,
              "Subsection (1) also does not apply in other cases prescribed by the Commission by regulation with the approval of the Governor in Council.",
              "in any other case that the Commission may, with the approval of the Governor in Council, prescribe by regulation",
              when="A case prescribed by the Commission with Governor in Council approval",
              overrides=[edge("exception","114(1)","Subsection (1) does not apply")]),
    provision("115", "115", "power", COMMISSION,
              "With the Governor in Council’s approval, the Commission may make regulations prescribing the procedure for reconsideration under s. 112.",
              "make regulations prescribing the procedure to be followed in the reconsideration of decisions under section 112",
              when="Approval of the Governor in Council"),
    provision("124-1", "124(1)", "power", GIC,
              "The Governor in Council may direct the Commission to investigate and report on matters it deems advisable or necessary.",
              "may direct the Commission to investigate and report"),
    provision("124-2", "124(2)", "power", COMMISSION,
              "To conduct an investigation under this Act, the Commission has the powers of a commissioner under Part I of the Inquiries Act.",
              "all the powers of a commissioner under Part I of the Inquiries Act",
              when="The Commission conducts an investigation under the Employment Insurance Act"),
    provision("124-3", "124(3)", "duty", COMMISSION,
              "The Commission gives the public notice it considers sufficient of a proposed authorized investigation and must receive representations submitted by persons or associations that appear to it to have an interest.",
              "give such public notice as it considers sufficient",
              when="The Commission intends to investigate a matter it is authorized to investigate"),
    provision("124-4", "124(4)", "duty", "the Minister",
              "The Minister must table each report in Parliament within 30 days after submission to the Governor in Council, or, if Parliament is not then sitting, on one of the first 30 days either House sits after submission.",
              "within 30 days after it is submitted to the Governor in Council",
              when="A report is submitted under s. 124; the applicable deadline depends on whether Parliament is sitting",
              amounts=[("ordinary tabling deadline, days",30,1),("sittings-based tabling deadline, days",30,1)]),
    provision("125-1-AUTH", "125(1)", "permission", "a member of the RCMP or person acting for the Commission",
              "A Royal Canadian Mounted Police member or a person acting for the Commission may lay an information or make a complaint under the Act outside Part IV.",
              "may be laid or made by a member of the Royal Canadian Mounted Police or by a person acting for the Commission",
              when="The information or complaint is under the Act outside Part IV"),
    provision("125-1-DEEM", "125(1)", "definition", ACT,
              "An information or complaint apparently under the Act outside Part IV is deemed to have been laid or made by a person acting for the Commission. Authority may be challenged only by the Commission or a person acting for it or for the Crown.",
              "is deemed to have been laid or made by a person acting for the Commission",
              when="The information or complaint appears to be under the Act outside Part IV",
              overrides=[
                  edge("deeming","filing by a person acting for the Commission","is deemed to have been laid or made by a person acting for the Commission"),
                  edge("exception","authority challenge by the Commission or a person acting for it or the Crown",
                       "except by the Commission or by a person acting for it or for Her Majesty"),
              ]),
    provision("125-2", "125(2)", "saving", ACT,
              "A non-Part-IV information or complaint may be for multiple offences. The number of offences alone does not make such an information, complaint, warrant, conviction or proceeding objectionable or insufficient.",
              "because it relates to two or more offences",
              when="The prosecution concerns an offence under the Act outside Part IV"),
    provision("125-3", "125(3)", "power", "a provincial court judge as defined in Criminal Code s. 2",
              "A provincial court judge may hear, try or determine a non-Part-IV information or complaint when the accused is resident, carrying on business, found, apprehended or in custody within the judge’s territorial jurisdiction even if the matter arose elsewhere.",
              "although the matter of the information or complaint did not arise within that jurisdiction",
              when="A non-Part-IV offence and one of the accused’s listed connections to the judge’s territorial jurisdiction"),
    provision("125-4", "125(4)", "applicationGate", ACT,
              "A prosecution for an offence outside Part IV may be commenced within five years after the Commission became aware of its subject matter.",
              "within five years after the Commission became aware of the subject-matter of the prosecution",
              when="An offence under the Act outside Part IV and a commencement within five years of the Commission’s awareness",
              amounts=[("prosecution limitation, years",5,1)]),
    provision("125-5", "125(5)", "applicationGate", COURT,
              "A document apparently issued by the Commission certifying the date it became aware of the subject matter is admissible and conclusive proof of that date without proof of the signature or official character of the person appearing to have signed, or any other proof.",
              "is admissible in evidence and shall be considered conclusive proof of that fact",
              when="The document appears to be issued by the Commission and certifies the date of awareness"),
    provision("125-6", "125(6)", "applicationGate", COURT,
              "When personal service is provided for by the Act outside Part IV or the regulations, an affidavit by a Commission representative is evidence of service and the request, notice or demand if it establishes custody of the appropriate records, knowledge of the facts, personal service on the addressee on a named day and an attached true copy.",
              "is evidence of the personal service and of the request, notice or demand",
              when="Personal service is provided for and the affidavit makes all statements required by paragraphs (a) to (c)"),
    provision("125-7", "125(7)", "applicationGate", COURT,
              "An affidavit by a Commission representative responsible for the appropriate records is evidence of noncompliance if it states that a careful examination and search found no required return, statement, answer or certificate filed or made by the person obliged to do so.",
              "is evidence that in that case the person did not do so",
              when="The Act outside Part IV or the regulations require the document, and the affidavit satisfies both paragraphs"),
    provision("125-8", "125(8)", "applicationGate", COURT,
              "An affidavit by a Commission representative responsible for the appropriate records stating that careful examination found the required document filed or made on a particular day is evidence that it was filed or made on that day and not earlier.",
              "is evidence that it was filed or made on that day and not before",
              when="The Act outside Part IV or the regulations require the document, and the affidavit satisfies both paragraphs"),
    provision("125-9", "125(9)", "applicationGate", COURT,
              "An affidavit by a Commission representative responsible for the records identifying an annexed document or true copy made by or for an employer, the Commission or its representative is admissible evidence of nature and contents with the probative force of an original proved ordinarily.",
              "has the same probative force as the original document would have",
              when="The affidavit by a Commission representative meets paragraphs (a) and (b)"),
    provision("125-10", "125(10)", "saving", COURT,
              "If an affidavit offered under s. 125 appears to be from a person acting for the Commission, proof of the affiant’s signature and authority and of the signature or official character of the person before whom it was sworn is unnecessary.",
              "it is not necessary to prove",
              when="An affidavit under s. 125 appears to be from a Commission representative"),
    provision("125-11", "125(11)", "duty", COURT,
              "Take judicial notice of orders made under the Act outside Part IV without special pleading or proof.",
              "without the orders being specially pleaded or proven",
              when="An order is made under the Act outside Part IV"),
    provision("125-12", "125(12)", "definition", ACT,
              "A document apparently executed in the specified administration or enforcement outside Part IV over the written name of the Commission or its representative is deemed signed, made and issued by them unless challenged by the Commission or a person acting for it or for the Crown.",
              "is deemed to be a document signed, made and issued by the Commission or the person",
              when="The document appears to be within the statutory class and is not challenged by an authorized person",
              overrides=[edge("deeming","document signed, made and issued by the Commission or its representative","is deemed to be a document signed, made and issued by the Commission or the person")]),
    provision("125-13", "125(13)", "definition", ACT,
              "A form apparently authorized by the Commission is deemed authorized under the Act outside Part IV unless challenged by the Commission or someone acting for it or for the Crown.",
              "is deemed to be a form authorized by the Commission under this Act",
              when="Apparent Commission authorization and no challenge by an authorized person",
              overrides=[edge("deeming","form authorized by the Commission outside Part IV","is deemed to be a form authorized by the Commission under this Act")]),
    provision("125-14", "125(14)", "applicationGate", COURT,
              "In a non-Part-IV prosecution, production of an apparently filed, delivered, made or signed required return, certificate, statement or answer is proof of that act by or for the accused absent contrary evidence.",
              "in the absence of evidence to the contrary",
              when="A non-Part-IV prosecution, a document required outside Part IV or by regulations, the stated appearance of acts by or for the accused, and no contrary evidence",
              overrides=[edge("exception","contrary evidence","in the absence of evidence to the contrary")]),
    provision("125-16", "125(16)", "applicationGate", COURT,
              "In a prosecution for an offence under this Act, an affidavit of a person acting for the Commission is evidence of the statements it contains if it attests that the person has charge of the appropriate records and that examination of those records shows that the Receiver General did not receive the required amount. The English text identifies fines, penalties, interest and repayment of overpaid benefits. The French instead refers to a required remittance au titre des cotisations (for contributions) and does not list the English categories. This difference in the scope of the evidentiary rule remains unresolved.",
              "is evidence of the statements contained in the affidavit",
              when="A prosecution for an offence under this Act and an affidavit meeting paragraphs (a) and (b)"),
    provision("125-17", "125(17)", "penalty", "an officer, director or agent of the corporation",
              "If a corporation commits an offence outside Part IV, an officer, director or agent who directed, authorized, assented to, acquiesced in or participated in it is a party and guilty. On conviction they face the prescribed punishment whether or not the corporation was prosecuted or convicted.",
              "whether or not the corporation has been prosecuted or convicted",
              when="The corporation commits a non-Part-IV offence and the officer, director or agent engages in any listed form of participation"),
]

COMBOS = [
    ("EIA-112.1-WRITE-OFF", "112(1)", "exception"),
    ("EIA-114-2A", "114(1)", "exception"),
    ("EIA-125-13", "form authorized by the Commission outside Part IV", "deeming"),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    xml = open(path, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", xml, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm:
            label = lm.group(1).strip()
            if label not in out:
                out[label] = strip_tags(body)
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def lean_name(rid):
    return "rule_" + rid.replace("-", "_").replace(".", "_")


def parse_rate(s):
    a, b = s.split("/")
    if "." in a:
        ip, fp = a.split(".")
        scale = 10 ** len(fp)
        return (int(ip) * scale + int(fp), int(b) * scale)
    return (int(a), int(b))


def parse_lit(s):
    if "/" in s:
        return parse_rate(s)
    return (int(s), 1)


def render_expr(e):
    (k, v), = e.items()
    if k == "lit":
        n, d = parse_lit(v)
        return f"Expr.lit ⟨{n}, {d}⟩"
    if k == "var":
        return f"Expr.var {lean_str(v)}"
    if k == "rate":
        n, d = parse_rate(v[0])
        return f"Expr.rate ⟨{n}, {d}⟩ ({render_expr(v[1])})"
    a, b = v
    return f"Expr.{k} ({render_expr(a)}) ({render_expr(b)})"


def check_expr(e, rid, failures):
    if not isinstance(e, dict) or len(e) != 1:
        failures.append(f"{rid}: malformed formula node {e!r}")
        return
    (k, v), = e.items()
    if k == "lit":
        try:
            parse_lit(v)
        except Exception:
            failures.append(f"{rid}: bad lit {v!r}")
    elif k == "var":
        if v not in VARS:
            failures.append(f"{rid}: undeclared variable {v!r}")
    elif k == "rate":
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed rate {v!r}")
            return
        try:
            parse_rate(v[0])
        except Exception:
            failures.append(f"{rid}: bad rate {v[0]!r}")
        check_expr(v[1], rid, failures)
    elif k in ("add", "sub", "mul", "excess", "lesser", "greater"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_expr(v[0], rid, failures)
        check_expr(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown formula node {k!r}")


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Employment Insurance Act (E-5.6), Part VI, ss. 111–125.",
        "import CaLaw.Rules",
        *(f"import CaLaw.Rules.{module}" for module, _ids in EXTERNAL_DEFINITIONS.values()),
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in labels)}]",
        "",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}] ++",
        "  [" + ", ".join(
            f"CaLaw.Rules.{module}.{lean_name(rid)}.id"
            for module, ids in EXTERNAL_DEFINITIONS.values() for rid in ids
        ) + "]",
        "",
    ]
    names = []
    for r in rules:
        name = lean_name(r["id"])
        names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        if "eiReviewCond" in r:
            lines.append(f"    eiReviewCond := some .{r['eiReviewCond']},")
        conds = ", ".join(lean_str(c) for c in r["conditions"])
        lines.append(f"    conditions := [{conds}],")
        if r["overrides"]:
            lines.append("    overrides := [")
            for o in r["overrides"]:
                lines.append(
                    f"      {{ kind := .{o['kind']}, "
                    f"target := {lean_str(o['target'])}, "
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},")
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        if r["formula"] is not None:
            lines.append(f"    formula := some ({render_expr(r['formula'])}),")
        else:
            lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append("""
-- The claimant is the subject of this decision. claimantEmployer refers
-- to an employer of that same claimant. Communication is to the applicant.
private def request : EiReviewCase :=
  { applicant := .claimant, communicationDay := 100, requestDay := 130,
    prescribedForm := true, prescribedManner := true }

example : evalRuleEiReviewCond rule_EIA_111 request = false := by decide
example : evalRuleEiReviewCond rule_EIA_111 { request with newFactsPresented := true } = true := by decide
example : evalRuleEiReviewCond rule_EIA_111 { request with satisfiedMaterialFactUnknown := true } = true := by decide
example : evalRuleEiReviewCond rule_EIA_111 { request with satisfiedDecisionBasedOnMaterialMistake := true } = true := by decide

private def eligible := evalRuleEiReviewCond rule_EIA_112_1

example : eligible request = true := by decide
example : eligible { request with requestDay := 101, applicant := .otherSubject } = true := by decide
example : eligible { request with requestDay := 100 } = false := by decide
example : eligible { request with requestDay := 99 } = false := by decide
example : eligible { request with requestDay := 131 } = false := by decide
example : eligible { request with requestDay := 140, extendedThrough := some 140, applicant := .claimantEmployer } = true := by decide
example : eligible { request with requestDay := 141, extendedThrough := some 140 } = false := by decide
example : eligible { request with prescribedForm := false } = false := by decide
example : eligible { request with prescribedManner := false } = false := by decide
example : eligible { request with applicant := .unrelated } = false := by decide
example : evalRuleEiReviewCond rule_EIA_112_2 request = false := by decide
""")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines += [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ]
    for i, (rid, target, kind) in enumerate(combos):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide")
    lines.append(EVALUATOR)
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    for name, stmt in INTERACTIONS:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines += ["", f"end {NAMESPACE}", ""]
    formula_names = [lean_name(r["id"]) for r in rules if r["formula"] is not None]
    if formula_names:
        lines.append("namespace CaLaw.Rules")
        lines.append(f"export {NAMESPACE} ({' '.join(formula_names)})")
        lines.append("end CaLaw.Rules")
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    lifts = {"EIA-111": "amendmentGrounds", "EIA-112-1": "requestEligible"}
    rules = [dict(r, eiReviewCond=lifts[r["id"]],
                  statement=r["statement"].removesuffix(" (prose conditions marked debt)."))
             if r["id"] in lifts else r for r in DATA]
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    linked_definitions = set(definition_ids)
    for block, (_module, ids) in EXTERNAL_DEFINITIONS.items():
        with open(os.path.join(ROOT, "results", f"{block}-rules.json"), encoding="utf-8") as source:
            definitions = {r["id"] for r in json.load(source) if r["kind"] == "definition"}
        missing = set(ids) - definitions
        if missing:
            failures.append(f"{block}: missing reused definitions {sorted(missing)}")
        linked_definitions.update(set(ids) & definitions)
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"] or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or r["quote"] not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming" and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in linked_definitions:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(o["target"] == target and o["kind"] == kind for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    with open(EXPORT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    total_links = sum(len(r["defLinks"]) for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, {len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
