#!/usr/bin/env python3
"""Excise Tax Act direct relief and penalties, ss. 281–285.

Claim #1136, statement hash stmt-cb1b0747. Source: E-15.xml EN/FR.
Conditions are prose pending Layer 3. Section 284.01 delegates calculation
to regulations. Formula inputs are statutory intermediate amounts:
reportedAmountOrZero uses zero for failure, Division II tax avoids double
counting collection of the same collectible amount, and both
inputs of an irrelevant section 285 branch are supplied as zero.
"""
# Drafter: OpenAI Codex (GPT-6)
# Reader: separate OpenAI Codex (GPT-6), English and French.
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "E-15"
BLOCK = "eta-admin-relief-direct-penalties"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminReliefDirectPenalties.lean")
NAMESPACE = "CaLaw.Rules.EtaAdminReliefDirectPenalties"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    "actualAmount", "reportedAmountOrZero",
    "divisionIITax", "inputTaxCreditsClaimed",
    "actualNetTax", "representedNetTax", "actualTaxPayable", "representedTaxPayable",
    "representedRebate", "actualRebate",
}

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def lit(x):
    return {"lit": x}


def var(x):
    return {"var": x}


def add(a, b):
    return {"add": [a, b]}


def sub(a, b):
    return {"sub": [a, b]}


def mul(a, b):
    return {"mul": [a, b]}


def rate(r, e):
    return {"rate": [r, e]}


def excess(a, b):
    return {"excess": [a, b]}


def lesser(a, b):
    return {"lesser": [a, b]}


def greater(a, b):
    return {"greater": [a, b]}


def edge(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


MINISTER = "the Minister"
PERSON = "the person"
INSTITUTION = "the reporting institution"
EXTENDED = "The Minister extended the person's time for filing the return or providing information."
WINDOW = "The Minister acts on or before the day ten calendar years after the reporting period ends, or the person applies by that day."

def R(suffix, provision, kind, actor, statement, quote, *conditions, overrides=(), formula=None, amounts=(), def_links=()):
    return dict(id="ETA-RP-" + suffix, provision=provision, section=provision.split("(")[0],
                kind=kind, actor=actor, statement=statement, quote=quote,
                conditions=list(conditions), overrides=list(overrides), formula=formula,
                amounts=list(amounts), defLinks=list(def_links))

actual = var("actualAmount")
reported = var("reportedAmountOrZero")
total = add(
    add(excess(var("actualNetTax"), var("representedNetTax")),
        excess(var("actualTaxPayable"), var("representedTaxPayable"))),
    excess(var("representedRebate"), var("actualRebate")),
)

DATA = [
    R("281-1", "281(1)", "power", MINISTER,
      "The Minister may at any time extend in writing the time to file a return or provide information under Part IX.",
      "extend in writing the time for filing a return, or providing information, under this Part",
      "The filing or provision of information is under Part IX."),
    R("281-2-A", "281(2)(a)", "duty", PERSON,
      "A person whose deadline is extended must file the return or provide the information within the extended time.",
      "the return shall be filed, or information shall be provided, within the time as so extended", EXTENDED),
    R("281-2-B", "281(2)(b)", "duty", PERSON,
      "Pay or remit any tax or net tax payable and required to be reported in the return within the extended time.",
      "any tax or net tax payable that the person is required to report in the return shall be paid or remitted within the time so extended",
      EXTENDED, "The person must report the payable tax or net tax in the return."),
    R("281-2-C", "281(2)(c)", "definition", "the Act",
      "Calculate s. 280 interest on tax or net tax reportable in the return as though the payment deadline were the day the extension expires.",
      "shall be calculated as though the tax or net tax were required to be paid on or before the day on which the extended time expires",
      EXTENDED, "Section 280 interest is payable on tax or net tax required to be reported.",
      overrides=[edge("deeming", "payment deadline for calculating section 280 interest", "as though the tax or net tax were required to be paid on or before the day on which the extended time expires")]),
    R("281-2-D", "281(2)(d)", "definition", "the Act",
      "Calculate s. 280.1 penalty on the return as though the filing deadline were the day the extension expires.",
      "shall be calculated as though the return were required to be filed on or before the day on which the extended time expires",
      EXTENDED, "A section 280.1 penalty is payable in respect of the return.",
      overrides=[edge("deeming", "filing deadline for calculating section 280.1 penalty", "as though the return were required to be filed on or before the day on which the extended time expires")]),
    R("281.1-1", "281.1(1)", "power", MINISTER,
      "The Minister may waive or cancel section 280 interest on an amount the person must remit or pay under Part IX for the reporting period.",
      "on or before the day that is 10 calendar years after the end of a reporting period of a person, or on application by the person on or before that day",
      WINDOW, "Interest under section 280 is payable on an amount required to be remitted or paid under Part IX in respect of the period.",
      amounts=[["calendar years",10,1]]),
    R("281.1-2-A", "281.1(2)(a)", "power", MINISTER,
      "The Minister may waive or cancel all or part of a penalty that became payable under section 280 before April 1, 2007 for the reporting period.",
      "penalty that became payable by the person under section 280 before April 1, 2007, in respect of the reporting period",
      WINDOW, "The penalty under section 280 became payable before April 1, 2007 and relates to the reporting period.",
      amounts=[["calendar years",10,1]]),
    R("281.1-2-B", "281.1(2)(b)", "power", MINISTER,
      "The Minister may waive or cancel all or part of a penalty payable under section 280.1, 280.11 or 284.01 in respect of a return for the period.",
      "penalty payable by the person under section 280.1, 280.11 or 284.01 in respect of a return for the reporting period",
      WINDOW, "A penalty is payable under one of those sections in respect of the period's return.",
      amounts=[["calendar years",10,1]]),
    R("282", "282", "power", MINISTER,
      "The Minister may send a demand requiring any person to file a Part IX return for the designated period or transaction within the reasonable time stipulated.",
      "within any reasonable time stipulated in the demand, a return under this Part for any period or transaction designated in the demand",
      "The Minister sends a demand that designates the period or transaction and stipulates a reasonable time."),
    R("282-DUTY", "282", "duty", PERSON,
      "On a demand by the Minister, the recipient must file the Part IX return for the designated period or transaction within the reasonable time in the demand.",
      "require any person to file, within any reasonable time stipulated in the demand",
      "The Minister has sent a demand under section 282 specifying the period or transaction and a reasonable filing deadline."),
    R("283", "283", "penalty", PERSON,
      "Failure to file as required by a section 282 demand incurs a $250 penalty.",
      "fails to file a return when required pursuant to a demand issued under section 282",
      "The person fails to file when required by a section 282 demand.", amounts=[["dollars",250,1]]),
    R("284", "284", "penalty", PERSON,
      "A person who fails to provide required information or a document when and as required incurs $100 per failure, subject to ministerial waiver and the reasonable-effort exception for information about another person.",
      "liable to a penalty of $100 for every failure",
      "The person fails to provide information or a document when and as required under Part IX or its regulations.",
      "The Minister has not waived the penalty.",
      "Either the information was not required in respect of another person, or the person did not make a reasonable effort to obtain it.",
      amounts=[["dollars per failure",100,1]]),
    R("284-WAIVER", "284", "power", MINISTER,
      "The Minister may waive the section 284 penalty.",
      "except where the Minister waives the penalty",
      "A failure would otherwise attract the section 284 penalty.",
      overrides=[edge("exception", "284", "except where the Minister waives the penalty")]),
    R("284-EFFORT", "284", "exemption", PERSON,
      "The section 284 penalty does not apply to a failure to provide information required in respect of another person if a reasonable effort was made to obtain it.",
      "unless, in the case of information required in respect of another person, a reasonable effort was made by the person to obtain the information",
      "The required information is in respect of another person and the person made a reasonable effort to obtain it.",
      overrides=[edge("exception", "284", "unless, in the case of information required in respect of another person, a reasonable effort was made by the person to obtain the information")]),
    R("284.01", "284.01", "penalty", PERSON,
      "Each failure to report a prescribed amount or supply prescribed information as and when required in a prescribed return, or each misstatement in that return, attracts an additional penalty in an amount determined in the prescribed manner.",
      "equal to an amount determined in prescribed manner for each such failure or misstatement by the person",
      "The person fails to report or provide a prescribed amount or item of information as and when required in the prescribed return, including when nonfiling causes such a failure, or misstates it in that return."),
    R("284.1-1", "284.1(1)", "penalty", INSTITUTION,
      "For each covered failure or misstatement without due diligence, the additional penalty is the lesser of $1,000 and 1% of the absolute difference between the actual amount and zero for failure or the reported amount for a misstatement.",
      "equal to the lesser of $1,000 and 1% of the absolute value of the difference between the actual amount",
      "The reporting institution fails to report when and as required, or misstates, an actual amount in the subsection 273.2(3) information return.",
      "Subsection 273.2(5) does not allow the reporting institution to provide a reasonable estimate for that amount.",
      "The institution does not exercise due diligence in attempting to report the actual amount.",
      formula=lesser(lit("1000"),rate("1/100",add(excess(actual,reported),excess(reported,actual)))),
      amounts=[["dollars cap",1000,1],["percent",1,1]]),
    R("284.1-1-ESTIMATE", "284.1(1)", "exemption", INSTITUTION,
      "The actual-amount penalty excludes an actual amount for which subsection 273.2(5) allows the institution to provide a reasonable estimate.",
      "other than an actual amount for which the reporting institution is allowed to provide a reasonable estimate pursuant to subsection 273.2(5)",
      "Subsection 273.2(5) allows the reporting institution to provide a reasonable estimate of the actual amount.",
      overrides=[edge("exception", "284.1(1)", "other than an actual amount for which the reporting institution is allowed to provide a reasonable estimate pursuant to subsection 273.2(5)")]),
    R("284.1-2", "284.1(2)", "penalty", INSTITUTION,
      "For each covered failure without due diligence, the additional penalty is the lesser of $1,000 and 1% of the sum of amounts that became collectible by or were collected by that institution as or on account of Division II tax and input tax credits it claimed in its filed Division V returns, for reporting periods in the fiscal year.",
      "equal to the lesser of $1,000 and 1% of the total of",
      "The institution fails to provide a reasonable estimate when and as required in the subsection 273.2(3) information return for a fiscal year.",
      "The amount is not an actual amount, or subsection 273.2(5) allows a reasonable estimate of the actual amount.",
      "The institution does not exercise due diligence in attempting to report such an estimate.",
      formula=lesser(lit("1000"),rate("1/100",add(var("divisionIITax"),var("inputTaxCreditsClaimed")))),
      amounts=[["dollars cap",1000,1],["percent",1,1]]),
    R("284.1-3", "284.1(3)", "power", MINISTER,
      "The Minister may waive or cancel all or any portion of a penalty payable under section 284.1.",
      "waive or cancel all or any portion of a penalty payable under this section",
      "A penalty is payable under section 284.1."),
    R("285-RETURN", "285", "definition", "the Act",
      "For section 285, a return includes the listed return, application, form, certificate, statement, invoice or answer made in respect of a reporting period or transaction.",
      "each of which is in this section referred to as a “return”"),
    R("285", "285", "penalty", PERSON,
      "The penalty is the greater of $250 and 25% of the sum of the relevant components: actual net tax for the reporting period less net tax for the same period calculated from the information in the return, with a nil floor under section 125, excess of actual over return-based tax payable, and excess of return-based over actual rebate under Part IX. Use zero for both inputs of any irrelevant branch.",
      "a penalty of the greater of $250 and 25% of the total of",
      "The person makes, participates in, assents to or acquiesces in a false statement or omission knowingly or in circumstances amounting to gross negligence.",
      "The statement or omission is in a return, application, form, certificate, statement, invoice or answer made for a reporting period or transaction.",
      formula=greater(lit("250"),rate("25/100",total)), amounts=[["dollars minimum",250,1],["percent",25,1]], def_links=["ETA-RP-285-RETURN"]),
]

COMBOS = [
    ("ETA-RP-284-WAIVER", "284", "exception"),
    ("ETA-RP-284-EFFORT", "284", "exception"),
    ("ETA-RP-284.1-1-ESTIMATE", "284.1(1)", "exception"),
]
EVALUATOR = """
def penalty (rule : Rule) (values : List (String × Amount)) : Amount :=
  evalExpr values (rule.formula.getD (.lit (Amount.ofInt 0)))
"""
GOLDEN = [
    ("actual_absolute_difference", 'amountEq (penalty rule_ETA_RP_284_1_1 [("actualAmount", ⟨100, 1⟩), ("reportedAmountOrZero", ⟨300, 1⟩)]) ⟨2, 1⟩ = true'),
    ("estimate_capped", 'amountEq (penalty rule_ETA_RP_284_1_2 [("divisionIITax", ⟨90000, 1⟩), ("inputTaxCreditsClaimed", ⟨20000, 1⟩)]) ⟨1000, 1⟩ = true'),
    ("false_statement_floor", 'amountEq (penalty rule_ETA_RP_285 [("actualNetTax", ⟨100, 1⟩), ("representedNetTax", ⟨200, 1⟩)]) ⟨250, 1⟩ = true'),
    ("false_statement_total", 'amountEq (penalty rule_ETA_RP_285 [("actualNetTax", ⟨200, 1⟩), ("representedNetTax", ⟨400, 1⟩), ("actualTaxPayable", ⟨1000, 1⟩), ("representedRebate", ⟨400, 1⟩)]) ⟨350, 1⟩ = true'),
    ("actual_cap_edge", 'amountEq (penalty rule_ETA_RP_284_1_1 [("actualAmount", ⟨100000, 1⟩)]) ⟨1000, 1⟩ = true'),
    ("actual_below_cap", 'amountEq (penalty rule_ETA_RP_284_1_1 [("actualAmount", ⟨99999, 1⟩)]) ⟨99999, 100⟩ = true'),
    ("actual_above_cap", 'amountEq (penalty rule_ETA_RP_284_1_1 [("actualAmount", ⟨100100, 1⟩)]) ⟨1000, 1⟩ = true'),
    ("estimate_below_cap", 'amountEq (penalty rule_ETA_RP_284_1_2 [("divisionIITax", ⟨99999, 1⟩)]) ⟨99999, 100⟩ = true'),
    ("estimate_cap_edge", 'amountEq (penalty rule_ETA_RP_284_1_2 [("divisionIITax", ⟨100000, 1⟩)]) ⟨1000, 1⟩ = true'),
    ("nil_floor_applies_before_aggregation", 'amountEq (penalty rule_ETA_RP_285 [("representedNetTax", ⟨500, 1⟩), ("actualTaxPayable", ⟨2000, 1⟩)]) ⟨500, 1⟩ = true'),
    ("false_statement_floor_edge", 'amountEq (penalty rule_ETA_RP_285 [("actualNetTax", ⟨1000, 1⟩)]) ⟨250, 1⟩ = true'),
    ("false_statement_above_floor", 'amountEq (penalty rule_ETA_RP_285 [("actualNetTax", ⟨1001, 1⟩)]) ⟨1001, 4⟩ = true'),
]
INTERACTIONS = []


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
        "-- Excise Tax Act (E-15): rules block eta-admin-relief-direct-penalties,",
        "-- Part IX Division VIII Subdivision B: ss. 281–285.",
        "import CaLaw.Rules",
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
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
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
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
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
            if link not in definition_ids:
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
    n_formula = sum(1 for r in rules if r["formula"] is not None)
    n_conds = sum(len(r["conditions"]) for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_formula} typed formulas, {n_conds} prose conditions, "
        f"{len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
