#!/usr/bin/env python3
"""Encode Excise Tax Act Part IX assessment provisions, ss. 296–300.1.

Drafting family: OpenAI Codex. Source: Justice Canada E-15 XML.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "E-15"
BLOCK = "eta-admin-assessments"
EXTERNAL_DEFINITIONS = {
    "eta-registration-filing": ("EtaRegistrationFiling", ["RF-123-REPORTING-PERIOD", "RF-225-1"]),
}
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminAssessments.lean")
NAMESPACE = "CaLaw.Rules.EtaAdminAssessments"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {"remittedNetTax", "negativeNetTaxRefund", "positiveNetTax", "netTaxRefundPaid"}

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def lit(x):
    return {"lit": str(x)}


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


# Worked independently from s. 296(8):
# 140 remitted against 100 positive net tax and no refunds yields 40.
# With 40 negative net tax to refund, none remitted and 50 already refunded,
# the amount by which the first total exceeds the second is zero.
EVALUATOR = """
def cad (n : Int) : Amount := Amount.ofInt n
def overpayment (remitted negativeRefund positiveTax refundPaid : Int) : Amount :=
  evalExpr [("remittedNetTax", cad remitted), ("negativeNetTaxRefund", cad negativeRefund),
    ("positiveNetTax", cad positiveTax), ("netTaxRefundPaid", cad refundPaid)]
    (rule_ETA_296_8.formula.getD (.lit (cad 0)))

theorem overpayment_nonnegative (remitted negativeRefund positiveTax refundPaid : Int) :
    ale (cad 0) (overpayment remitted negativeRefund positiveTax refundPaid) := by
  exact excess_nonneg
"""

GOLDEN = [
    ("golden_296_8_positive_excess",
     "overpayment 140 0 100 0 = cad 40"),
    ("golden_296_8_excess_floors_at_zero",
     "overpayment 0 40 0 50 = cad 0"),
    ("golden_298_special_net_tax_period",
     '(rule_ETA_298_1_A.amounts.map (·.2) = [⟨4, 1⟩] && '
     'rule_ETA_298_1_A01.amounts.map (·.2) = [⟨7, 1⟩] && '
     'edgeExists rules "ETA-298-1-A01" "298(1)(a)" .notwithstanding) = true'),
]

INTERACTIONS = []
MINISTER = "the Minister"
ACT = "the Act"

def p(rid, ref, kind, statement, quote, *, actor=MINISTER, when=None,
      amounts=(), overrides=(), formula=None, links=()):
    return rule(
        "ETA-" + rid, ref, ref.split("(")[0], kind, actor,
        statement + (" (prose conditions marked debt)." if when else ""),
        quote=quote, conditions=[when] if when else [], amounts=amounts,
        overrides=overrides, formula=formula, def_links=links,
    )

def edge_to(kind, target, words):
    return edge(kind, target, words)

DATA = [
    p("296-1", "296(1)", "power",
      "The Minister may assess, reassess or additionally assess net tax under Division V, Division II, IV or IV.1 tax, Part IX penalties and interest, amounts under ss. 228(2.1)(b), 228(2.3)(d), 230.1, 232.01(5)(c) and 232.02(4)(c), and amounts under s. 177(1.1) or Subdivision A or B.1 of Division VII.",
      "and may reassess or make an additional assessment"),
    p("296-2", "296(2)", "duty",
      "In assessing net tax for a period, the Minister must allow an unclaimed or previously disallowed input tax credit or deduction as though the person had claimed it in the period’s return, if it qualified on the return due date assuming required documentation, and would still qualify on the notice date or fail then only because the claim period expired.",
      "the Minister shall take the allowable credit into account in assessing the net tax",
      when="The Minister makes the eligibility determinations in s. 296(2)(a) and (c), and the credit was either unclaimed before notice or claimed but disallowed",
      overrides=[edge_to("deeming","claim of allowable credit in the period return","as if the person had claimed the allowable credit")]),
    p("296-2.1", "296(2.1)", "duty",
      "In assessing period net tax or an overdue Part IX amount, the Minister must apply an allowable unclaimed rebate as though the person paid the amount applied on the return due date or the date the overdue amount became payable, respectively. The hypothetical rebate must qualify at that date assuming payment if it relates to the assessed amount. It must also qualify at the notice date or fail then only because its claim period expired.",
      "the Minister shall apply all or part of the allowable rebate against that net tax or overdue amount",
      when="The findings in s. 296(2.1)(a) to (c) are met; the rebate was not claimed before notice",
      overrides=[edge_to("deeming","payment or remittance of applied rebate on the particular day","as if the person had, on the particular day, paid or remitted")]),
    p("296-3", "296(3)", "duty",
      "First apply the overpayment against Part IX defaults existing by the return due date and unpaid on notice, as if paid or remitted on the due date. Then apply the remainder with prescribed interest to defaults arising later and still unpaid on notice, as if paid on the later default date. Refund the final remainder with prescribed interest. Interest begins 30 days after the latest applicable date: return due date, filing date, and any later payment or remittance that caused the overpayment. It ends on the later default date for set-off or on payment for refund. Subsections (4) and (7) limit payment.",
      "the Minister shall",
      when="An overpayment of period net tax on assessment, except a late assessment under s. 298(4)(a) or (b)",
      amounts=[("interest start offset, days",30,1)],links=["ETA-296-8"],
      overrides=[edge_to("exception","298(4)","except where the assessment is made in the circumstances described in paragraph 298(4)(a) or (b)")]),
    p("296-3.1", "296(3.1)", "duty",
      "First apply the unused allowable rebate against Part IX defaults existing by the applicable return due date or overdue amount payable date and unpaid on notice, as if paid on that applicable date. Then apply remaining rebate with prescribed interest to later defaults remaining unpaid on notice, deemed paid on that default date. Refund the final remainder with prescribed interest. Interest runs from 30 days after that applicable date or, for a net-tax assessment when later, the filing date; it ends on default for set-off or payment for refund. Subsections (4.1) and (7) limit payment.",
      "the Minister shall",
      when="Any rebate remains unapplied under s. 296(2.1), except a late assessment under s. 298(4)(a) or (b)",
      amounts=[("interest start offset, days",30,1)],
      overrides=[edge_to("exception","298(4)","except where the assessment is made in the circumstances described in paragraph 298(4)(a) or (b)")]),
    p("296-4", "296(4)", "prohibition",
      "Do not apply net-tax overpayment or interest under paragraph (3)(b) unless its credit or deduction could be allowed for another period on a return filed on the default date, treating the person as not specified for s. 225(4). Do not refund under paragraph (3)(c) unless it could be allowed for another period on a return filed on the assessment notice date.",
      "shall not be applied under paragraph (3)(b)", when="Set-off or refund of an overpayment and interest under the specified paragraph",
      links=["ETA-296-8"]),
    p("296-4.1", "296(4.1)", "prohibition",
      "Do not apply unused rebate or interest under paragraph (3.1)(b) unless the rebate would qualify on an application filed on the default date, with the special four-year assumption for s. 261 in paragraph (a). Do not refund under paragraph (3.1)(c) unless the rebate would qualify on an application filed on the assessment notice date and, if it relates to an amount under assessment, assuming payment or remittance of that amount.",
      "shall not be applied under paragraph (3.1)(b)", when="Set-off or refund of an unapplied allowable rebate and interest",
      amounts=[("section 261 hypothetical application, years",4,1)]),
    p("296-5", "296(5)", "definition",
      "An allowable amount taken into account under subsection (2) or applied or refunded under subsection (2.1), (3) or (3.1) is deemed claimed in a return or application. To the extent set off against Part IX tax or another payable or remittable amount, the Minister is deemed to have paid or refunded it and the person is deemed to have paid or remitted the liability.",
      "the person is deemed to have claimed the amount", actor=ACT,
      overrides=[
          edge_to("deeming","claim in return or application","the person is deemed to have claimed the amount"),
          edge_to("deeming","Minister refunded or paid the amount","the Minister is deemed to have refunded or paid the amount"),
          edge_to("deeming","person paid or remitted the liability","the person is deemed to have paid or remitted the tax or other amount"),
      ],
      when="The Minister is assessing net tax, tax or another payable amount and one of the specified allowance, application or refund events occurs"),
    p("296-6", "296(6)", "duty",
      "Refund the excess of the amount paid over the amount established on reassessment and add prescribed interest from the day the person paid to the day the refund is paid.",
      "the Minister shall refund to the person the amount of the excess",
      when="The taxpayer has paid more than the amount payable or remittable determined on reassessment"),
    p("296-6.1", "296(6.1)", "duty",
      "If paid interest or penalty is cancelled under s. 281.1, refund the amount and prescribed interest beginning 30 days after receipt of a satisfactory request under that section and ending when the refund is paid.",
      "Despite subsection (6)", amounts=[("interest start offset, days",30,1)],
      overrides=[edge_to("notwithstanding","296(6)","Despite subsection (6)")],
      when="The person paid the amount and the Minister cancels it under s. 281.1"),
    p("296-7", "296(7)", "prohibition",
      "No refund under s. 296 unless all returns known to the Minister and already due for the person under the Excise Tax Act, Income Tax Act, Air Travellers Security Charge Act, Excise Act, 2001, Underused Housing Tax Act, Select Luxury Items Tax Act and Global Minimum Tax Act have been filed with the Minister.",
      "An amount under this section shall not be refunded to a person at any time unless",
      when="An amount under s. 296 would be refunded"),
    p("296-8", "296(8)", "definition",
      "For s. 296, overpayment of net tax is the positive excess of remitted net tax plus the net-tax refund for a negative-tax period over the positive net tax plus net-tax refunds already paid for the period. The net-tax inputs are zero when their respective signs do not apply. The net tax determination is under s. 225 and the net tax refund is the refund under s. 229.",
      "means the amount, if any, by which the total of", actor=ACT,
      formula=excess(add(var("remittedNetTax"),var("negativeNetTaxRefund")),
                     add(var("positiveNetTax"),var("netTaxRefundPaid"))), links=["RF-123-REPORTING-PERIOD","RF-225-1"]),
    p("297-1", "297(1)", "duty",
      "On receiving a rebate application under s. 215.1 or Division VI, consider it with all due dispatch and assess any rebate payable.",
      "the Minister shall, with all due dispatch, consider the application and assess", when="Receipt of the specified application"),
    p("297-2", "297(2)", "power",
      "The Minister may reassess or additionally assess a rebate despite any previous assessment of it.",
      "notwithstanding any previous assessment of the amount of the rebate",
      overrides=[edge_to("notwithstanding","previous rebate assessment","notwithstanding any previous assessment of the amount of the rebate")]),
    p("297-2.1", "297(2.1)", "power",
      "The Minister may assess, reassess or additionally assess an amount payable under s. 264 despite any previous assessment.",
      "notwithstanding any previous assessment of the amount",
      overrides=[edge_to("notwithstanding","previous assessment of the section 264 amount","notwithstanding any previous assessment of the amount")]),
    p("297-3", "297(3)", "duty",
      "Pay any rebate determined payable on assessment under s. 297.",
      "the Minister shall pay the rebate to the person", when="An assessment determines a rebate is payable"),
    p("297-4", "297(4)", "duty",
      "Pay prescribed interest to the person on a rebate under s. 215.1 or Division VI other than s. 253, from 30 days after the date the person filed the application to the date of payment.",
      "the Minister shall pay interest at the prescribed rate",
      amounts=[("interest start offset, days",30,1)],
      when="A qualifying rebate is paid under s. 297(3)"),
    p("297.1-1", "297.1(1)", "definition",
      "Amounts owed to Canada under this Part are deemed nil if the Minister determines their total does not exceed two dollars.",
      "those amounts are deemed to be nil", actor=ACT, amounts=[("maximum total, dollars",2,1)],
      when="The Minister determines the Part IX total is at most $2",
      overrides=[edge_to("deeming","amounts owing deemed nil","those amounts are deemed to be nil")]),
    p("297.1-2", "297.1(2)", "power",
      "If all amounts payable by the Minister to a person under this Part total at most two dollars, the Minister may set them off against amounts owed to Canada at that time. If the person owes Canada nothing at that time, the amounts payable are deemed nil.",
      "the Minister may apply those amounts against any amount owing",
      amounts=[("maximum total, dollars",2,1)],when="Total amounts payable are at most $2",
      overrides=[edge_to("deeming","amounts payable deemed nil if the person owes nothing","those amounts payable are deemed to be nil")]),
]

BASE_298 = [
    ("A","a","Net tax and the s. 230.1 refund and refund-interest amounts specified in paragraph (a)","the later of the s. 238 return due date and actual filing date",4,"an assessment of net tax of the person for a reporting period"),
    ("A01","a.01","Net tax assessed solely to account for s. 218.01 tax","the later of the s. 238 return due date and actual filing date",7,"despite paragraph (a)"),
    ("A1","a.1","An amount payable under any of ss. 228(2.1)(b), 228(2.3)(d), 232.01(5)(c) or 232.02(4)(c)","the required payment date",4,"more than four years after that day"),
    ("B","b","Division II tax on a supply to which s. 221(2) or (2.1) applies","the later of the reporting return due date and actual filing",4,"in respect of a supply to which subsection 221(2) or (2.1) applies"),
    ("C","c","Other Division II tax","the date the tax became payable",4,"more than four years after the tax became payable"),
    ("DI","d)(i","Division IV tax under s. 218.01 or s. 218.1(1.2)","the later of the reporting return due date and actual filing",7,"if the tax is payable under section 218.01 or subsection 218.1(1.2)"),
    ("DII","d)(ii","Other Division IV tax","the later of the reporting return due date and actual filing",4,"in any other case, more than four years after the later"),
    ("D1","d.1","Division IV.1 tax","the later of the return due and filing dates if reportable in a return, or the required date of payment to the Receiver General otherwise",4,"in the case of an assessment of tax payable by the person under Division IV.1"),
    ("E","e","A penalty other than under ss. 280.1, 285, 285.01, 285.02, 285.03 or 285.1","the date liability for the penalty arose",4,"more than four years after the person became liable to pay the penalty"),
    ("F","f","Amounts under ss. 177(1.1), 266, 267.1, 270(4) or Subdivision B.1 of Division VII","the date liability arose",4,"more than four years after the person became liable"),
]
for rid, paragraph, items, start, years, anchor in BASE_298:
    DATA.append(p(
        f"298-1-{rid}", f"298(1)({paragraph})", "prohibition",
        f"Subject to ss. 298(3) to (6.1), an assessment under s. 296 for {items} is barred more than {years} years after {start}.",
        anchor, when=items,
        amounts=[("assessment period, years",years,1)],
        overrides=[
            edge_to("subjectTo","subsections 298(3) to (6.1)","Subject to subsections (3) to (6.1)"),
            *([edge_to("notwithstanding","298(1)(a)","despite paragraph (a)")] if rid=="A01" else []),
        ],
    ))

DATA += [
    p("298-1-G", "298(1)(g)", "prohibition",
      "Subject to ss. 298(3) to (6.1), an assessment of a trustee in bankruptcy for Division VII Subdivision A liability is barred after the earlier of the 90-day date measured from filing the supporting return or the Minister receiving other evidence, and the expiration of the applicable paragraph (a) to (e) period.",
      "after the earlier of", amounts=[("return or evidence period, days",90,1)],
      when="Assessment of a trustee’s Subdivision A Division VII liability"),
    p("298-2", "298(2)", "applicationGate",
      "Subject to ss. 298(3) to (6.1), an initial rebate assessment under s. 297(1) may be made at any time. Reassessments and additional assessments under s. 297, and s. 297(2.1) assessments of paid or applied rebates or related interest, are barred more than four years after the rebate application was filed in accordance with Part IX.",
      "shall not be made more than four years after the day the application",
      amounts=[("reassessment period, years",4,1)],
      overrides=[edge_to("subjectTo","subsections 298(3) to (6.1)","Subject to subsections (3) to (6.1)")]),
    p("298-3", "298(3)", "exemption",
      "The periods in subsections (1) and (2) do not apply to a reassessment implementing an objection or appeal decision, disposing of an appeal with the person’s written consent, or carrying out an alternative basis or argument under subsection (6.1).",
      "Subsections (1) and (2) do not apply in respect of a reassessment",
      when="The reassessment satisfies one of s. 298(3)(a), (b) or (c)",
      overrides=[edge_to("exception","298(2)","Subsections (1) and (2) do not apply")]),
    p("298-4", "298(4)", "power",
      "The Minister may assess a matter at any time if the person made a misrepresentation attributable to neglect, carelessness or wilful default, committed fraud when making or filing a Part IX return or Division VI rebate application or supplying or failing to supply information under Part IX, or filed an effective waiver covering the matter.",
      "An assessment in respect of any matter may be made at any time",
      when="Any condition in paragraphs (a), (b) or (c) applies to the matter"),
    p("298-5", "298(5)", "power",
      "When an assessment establishes an amount paid as or on account of tax or net tax for one period actually belonged to another period, the Minister may at any time assess that other period for the same matter.",
      "the Minister may at any time make an assessment for that other period",
      when="The existing payment for the matter has been attributed to the wrong reporting period"),
    p("298-6", "298(6)", "power",
      "If an objection reassessment or appeal decision reduces tax payable and consequently reduces a claimed input tax credit or rebate, the Minister may assess or reassess the applicable period or rebate application solely to account for that reduction.",
      "only for the purpose of taking the reduction of tax into account",
      when="The tax reduction means the previously claimed credit or rebate should be reduced"),
    p("298-6.1", "298(6.1)", "power",
      "After the ordinary period, the Minister may advance an alternative basis or argument for an assessment or some or all of its amount unless, on appeal, relevant evidence can no longer be adduced without leave and it is inappropriate to order its admission.",
      "The Minister may advance an alternative basis or argument",
      when="An ordinary period expired and the conjunctive appeal exception does not apply"),
    p("298-6.2", "298(6.2)", "prohibition",
      "A reassessment giving effect to the Minister’s alternative basis or argument must not exceed the total amount of the particular assessment.",
      "the Minister shall not reassess for an amount that is greater than the total amount",
      when="Reassessment gives effect to an argument under s. 298(6.1), subject to s. 298(6.3)"),
    p("298-6.3", "298(6.3)", "exemption",
      "The subsection (6.2) cap excludes portions the Minister could independently reassess outside the ordinary period if Part IX were read without the alternative-argument rule.",
      "Subsection (6.2) does not apply to any portion",
      when="The Minister has independent outside-period reassessment authority for the portion",
      overrides=[edge_to("exception","298(6.2)","Subsection (6.2) does not apply")]),
    p("298-7", "298(7)", "permission",
      "Within the ordinary period a person may waive the limitation by filing the prescribed form specifying the matter.",
      "by filing with the Minister a waiver in the prescribed form", actor="the assessed person",
      when="Within the ordinary s. 298(1) or (2) assessment period"),
    p("298-8", "298(8)", "permission",
      "A person may revoke a filed waiver on six months’ notice to the Minister by filing prescribed notice.",
      "may revoke the waiver on six months notice", actor="the person who filed the waiver",
      amounts=[("revocation notice, months",6,1)],when="The person has filed a waiver under subsection (7)"),
    p("299-1", "299(1)", "power",
      "The Minister is not bound by a return, application or information provided by or for a person and may assess whether or not any was provided.",
      "notwithstanding any return, application or information",
      overrides=[edge_to("notwithstanding","returns, applications or information","notwithstanding any return, application or information")]),
    p("299-2", "299(2)", "saving",
      "An incorrect, incomplete or absent assessment does not affect Part IX liability to pay or remit tax, penalties, interest or other amounts.",
      "is not affected by an incorrect or incomplete assessment", actor=ACT),
    p("299-3", "299(3)", "definition",
      "An assessment is deemed valid and binding subject to reassessment or being vacated on objection or appeal.",
      "shall be deemed to be valid and binding", actor=ACT,
      overrides=[edge_to("deeming","valid and binding assessment","shall be deemed to be valid and binding")]),
    p("299-3.1", "299(3.1)", "applicationGate",
      "An assessment of a body other than an individual or corporation is not invalid merely because its liable representatives did not receive notice. It binds each representative subject to reassessment of the body and the body’s objection and appeal rights. A same-matter assessment of the representative binds subject to their reassessment and their objection or appeal on the grounds of lack of representative liability, reassessment of the body on that matter, or vacation of the body’s assessment on that matter.",
      "the assessment is binding on each representative of the body", actor=ACT,
      when="An assessment concerns a body other than an individual or corporation and a representative liable for obligations of the body",
      overrides=[edge_to("subjectTo","reassessment of the body and rights of the body to object or appeal","subject to a reassessment of the body and the rights of the body")]),
    p("299-4", "299(4)", "definition",
      "An assessment is deemed valid and binding despite errors, defects or omissions in the assessment or related Part IX proceedings, subject to reassessment or vacation as a result of objection or appeal.",
      "notwithstanding any error, defect or omission", actor=ACT,
      overrides=[edge_to("notwithstanding","errors, defects or omissions","notwithstanding any error, defect or omission"),
                 edge_to("deeming","valid and binding assessment","be deemed to be valid and binding")]),
    p("299-5", "299(5)", "prohibition",
      "Do not allow an appeal solely for an irregularity, informality, omission or error in observing a directory provision of Part IX.",
      "An appeal from an assessment shall not be allowed", actor="the appeal court",
      when="The reason asserted is only a failure in observing a directory provision"),
    p("300-1", "300(1)", "duty",
      "After assessing a person, send that person a notice of assessment.",
      "the Minister shall send to the person assessed a notice of the assessment"),
    p("300-2", "300(2)", "permission",
      "A notice can include assessments of any number or combination of periods, transactions, rebates or amounts payable or remittable under Part IX.",
      "may include assessments in respect of any number or combination"),
    p("300.1-COLLECTED", "300.1", "definition",
      "For an agreement under s. 8.3 of the Federal-Provincial Fiscal Arrangements Act, and despite any other Part IX provision, an assessed amount is deemed not payable or remittable as a result of assessment until the Minister collects it where relevant information was provided to CRA under a contract in its tax non-compliance information program.",
      "until the amount is collected by the Minister", actor=ACT,
      when="Relevant information was supplied under the specified CRA contract, the amount has not yet been collected, and the question is for an agreement under s. 8.3",
      overrides=[edge_to("notwithstanding","other provisions of Part IX","Despite any other provision of this Part"),
                 edge_to("deeming","amount not payable or remittable as a result of assessment for the specified agreement","deemed for the purpose of any agreement")]),
]
COMBOS = [
    ("ETA-298-1-A01","298(1)(a)","notwithstanding"),
    ("ETA-296-6.1","296(6)","notwithstanding"),
    ("ETA-298-6.3","298(6.2)","exception"),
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
        "-- Excise Tax Act (E-15): rules block eta-admin-assessments (first sub-block of cc-offences-person),",
        "-- assault and its tiers, torture, and assaults on peace officers and others (ss. 265-270.03).",
        "import CaLaw.Rules.Properties",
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
