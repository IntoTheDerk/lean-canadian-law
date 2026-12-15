#!/usr/bin/env python3
"""Rules layer block: Excise Tax Act returns, remittance and interest.

Block id: eta-admin-return-interest. Claim issue #1062.
Statement hash: stmt-4f0fd5bf.

The sub-block has no agent brief (the page 404s). The hash is the
parent eta-imports-admin brief, the hash on claim issue #883, which
Steward approved as the split that created this sub-block.

Scope: Part IX, Division VIII, Subdivision B, ss. 278-280.3.
Depends on eta-import-goods. Does not re-encode s. 123 terms already
in eta-registration-filing, eta-charging-place-of-supply, or
eta-input-tax-credits, or the s. 225 net-tax formula.

Golden expectations, fixed from the statute before the draft:
1. s. 280.1: a $1,000 shortfall and no complete month is a $10 penalty
   (1% of the shortfall). Four complete months add one quarter of that
   $10 four times, $20 in all. Thirteen complete months are capped at
   twelve, the same penalty as twelve months.
2. s. 280(3): the instalment-interest cap is the excess of the interest
   that would have accrued if nothing had been paid over the interest
   on instalments that were paid, and that excess is zero when the
   second amount is not smaller.
3. s. 278(3): an amount of $10,000 or more is an electronic payment;
   $9,999 is not. The $25 ceiling in s. 280.2 cancels interest and
   penalty at $25 and not at $26. Those two are conditions, not formulas.

Design Plan v2: stage prose-encoded. Prose conditions are marked debt.
No Cond.atom string. Typed Expr only where the statute states a closed
arithmetic (the s. 280.1 penalty and the s. 280(3) excess cap).
Interest at the prescribed rate stays in prose: the rate is prescribed
and the day count is not an Expr operation.

Run: python3 tools/rules_eta-admin-return-interest.py
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminReturnInterest.lean")
EXPORT = os.path.join(ROOT, "results", "eta-admin-return-interest-rules.json")
BLOCK = "eta-admin-return-interest"
CHAPTER = "E-15"
NAMESPACE = "CaLaw.Rules.EtaAdminReturnInterest"

VARS = {
    "unpaidAtFilingDeadline",
    "completeMonths",
    "interestIfNoInstalmentPaid",
    "interestOnInstalmentsPaid",
}

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}

DEBT = " Prose conditions marked debt."


def lit(x):
    return {"lit": x}


def var(x):
    return {"var": x}


def add(a, b):
    return {"add": [a, b]}


def mul(a, b):
    return {"mul": [a, b]}


def rate(r, e):
    return {"rate": [r, e]}


def excess(a, b):
    return {"excess": [a, b]}


def lesser(a, b):
    return {"lesser": [a, b]}


def edge(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def rule(rid, provision, section, kind, actor, statement, *,
         conditions=(), overrides=(), formula=None, amounts=(),
         def_links=(), quote_from=None):
    return {
        "id": rid,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": "",
        "formula": formula,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(def_links),
        "quoteFrom": quote_from,
    }


DATA = [
    rule(
        "ETA-278-01", "278(0.1)", "278", "definition", "the Act",
        "In s. 278, electronic payment means a payment or remittance to "
        "the Receiver General made through the electronic services of a "
        "person described in s. 278(3)(a) to (d), or by any electronic "
        "means the Minister specifies.",
        quote_from=("In this section, electronic payment means",
                    "specified by the Minister."),
    ),
    rule(
        "ETA-278-1", "278(1)", "278", "duty",
        "every person required under this Part to file a return",
        "The return shall be filed with the Minister in the prescribed "
        "manner. For the manner of filing a form, s. 123(1) 'prescribed' "
        "means authorized by the Minister (RF-123-PRESCRIBED). French "
        "says the modalities the Minister determines. The particular "
        "manner is a named gap." + DEBT,
        conditions=["The person is required under this Part to file a return"],
        quote_from=("Every person who is required under this Part to file a return "
                    "shall file the return with the Minister in the prescribed manner.",
                    "in the prescribed manner."),
    ),
    rule(
        "ETA-278-2", "278(2)", "278", "duty",
        "every person required under this Part to pay or remit an amount",
        "The amount shall be paid or remitted to the Receiver General, "
        "except where s. 221 requires another person to collect it. "
        "Section 221 is outside this block." + DEBT,
        conditions=[
            "The person is required under this Part to pay or remit an amount",
            "Section 221 does not require another person to collect it",
        ],
        overrides=[
            edge("exception", "221",
                 "except where the amount is required under section 221",
                 "Collection by the supplier under s. 221 is outside this block."),
        ],
        quote_from=("Every person who is required under this Part to pay or remit an amount shall",
                    "pay or remit the amount to the Receiver General."),
    ),
    rule(
        "ETA-278-3", "278(3)", "278", "duty",
        "every person required to pay or remit an amount to the Receiver General",
        "If the amount is $10,000 or more, the payment or remittance shall "
        "be an electronic payment (s. 278(0.1)), unless the person cannot "
        "reasonably pay or remit that way, to the Receiver General's "
        "account at or through a bank (other than a restricted authorized "
        "foreign bank under Bank Act s. 524(2)), a credit union, a public "
        "trustee corporation, or a deposit-taking mortgage lender. The "
        "Bank Act restrictions are a named gap." + DEBT,
        conditions=[
            "The amount to be paid or remitted is $10,000 or more",
            "The person can reasonably pay or remit by electronic payment",
        ],
        amounts=[["$10,000 electronic-payment threshold", 10000, 1]],
        def_links=["ETA-278-01"],
        quote_from=("Every person that is required under this Part to pay or remit an amount to the Receiver General shall, if the amount is $10,000 or more",
                    "hypothecary claims on real estate."),
    ),
    rule(
        "ETA-278p1-1", "278.1(1)", "278.1", "definition", "the Act",
        "For s. 278.1, electronic filing means using electronic media in "
        "a manner the Minister specifies in writing.",
        quote_from=("electronic filing means using electronic media",
                    "specified in writing by the Minister."),
    ),
    rule(
        "ETA-278p1-2", "278.1(2)", "278.1", "permission",
        "a person required to file a return with the Minister",
        "A person who meets the criteria the Minister specifies in "
        "writing for this section may file the return by electronic "
        "filing. The criteria are a named gap." + DEBT,
        conditions=[
            "The person is required to file a return under this Part",
            "The person meets the criteria specified in writing by the Minister",
        ],
        def_links=["ETA-278p1-1"],
        quote_from=("A person who is required to file with the Minister a return under this Part",
                    "may file the return by way of electronic filing."),
    ),
    rule(
        "ETA-278p1-21", "278.1(2.1)", "278.1", "duty",
        "a prescribed person, or a person of a prescribed class",
        "For a reporting period, a prescribed person or a person of a "
        "prescribed class shall file the return by electronic filing in "
        "the manner the Minister specifies for that person. Who is "
        "prescribed is a named gap." + DEBT,
        conditions=[
            "For the reporting period, the person is a prescribed person "
            "or a person of a prescribed class",
        ],
        def_links=["ETA-278p1-1"],
        quote_from=("If a person is, in respect of a reporting period of the person, a prescribed person",
                    "in the manner specified by the Minister for the person."),
    ),
    rule(
        "ETA-278p1-3", "278.1(3)", "278.1", "definition", "the Act",
        "A return filed by electronic filing is deemed, for this Part, "
        "to be a return in prescribed form filed with the Minister on "
        "the day the Minister acknowledges acceptance of it." + DEBT,
        conditions=[
            "The person files the return by way of electronic filing",
        ],
        overrides=[
            edge("deeming",
                 "an electronically filed return, treated as a prescribed-form return filed on the acknowledgement day",
                 "it is deemed to be a return in prescribed form filed with the Minister",
                 "The day is the day the Minister acknowledges acceptance."),
        ],
        def_links=["ETA-278p1-1"],
        quote_from=("where a person files a return by way of electronic filing",
                    "on the day the Minister acknowledges acceptance of it."),
    ),
    rule(
        "ETA-279-A", "279", "279", "duty",
        "a person, other than an individual, who makes a return, certificate or other document",
        "A return (other than one filed by electronic filing under "
        "s. 278.1), certificate or other document made under this Part "
        "or a regulation by a person other than an individual shall be "
        "signed by an individual the person or its governing body has "
        "duly authorized." + DEBT,
        conditions=[
            "The document is a return, other than an electronic filing under s. 278.1, a certificate, or another document under this Part or a regulation",
            "The maker is a person other than an individual",
        ],
        def_links=["ETA-278p1-1"],
        quote_from=("A return (other than a return filed by way of electronic filing under section 278.1)",
                    "by the person or the governing body of the person"),
    ),
    rule(
        "ETA-279-B", "279", "279", "definition", "the Act",
        "These persons are deemed duly authorized to sign: (a) if the "
        "person is a corporation, an association, or an organization "
        "that has duly elected or appointed officers, the president, "
        "vice-president, secretary, treasurer or an equivalent officer; "
        "(b) if the person is the estate of a deceased individual, "
        "the personal representative. 'Officer' and 'personal "
        "representative' are s. 123(1); officer is encoded in "
        "eta-input-tax-credits (ITC-123-OFFICER). Personal representative "
        "is not re-encoded here." + DEBT,
        conditions=[
            "Paragraph (a): the person is a corporation, an association, or an organization that has duly elected or appointed officers",
            "Paragraph (b): the person is the estate of a deceased individual, and the signatory is the personal representative",
        ],
        def_links=["ETA-278p1-1"],
        overrides=[
            edge("deeming",
                 "the listed officers and the estate's personal representative, treated as duly authorized signatories",
                 "the following persons are deemed to be so duly authorized",
                 "Paragraphs (a) and (b) are the two classes."),
        ],
        quote_from=("the following persons are deemed to be so duly authorized",
                    "the personal representative of the estate."),
    ),
    rule(
        "ETA-280-1", "280(1)", "280", "duty", "a person who fails to remit or pay when required",
        "Subject to s. 280 and to s. 281, interest at the prescribed rate "
        "runs on an amount not remitted or paid when required, from the "
        "first day after the day it was due until the day it is remitted "
        "or paid. The prescribed rate and the day count stay in prose: "
        "Expr has no day-count operation, and the rate is prescribed. "
        "Section 281 is eta-admin-relief-penalties." + DEBT,
        conditions=[
            "The person failed to remit or pay an amount to the Receiver General when this Part required it",
        ],
        overrides=[
            edge("subjectTo", "281", "section 281",
                 "Section 281 is the next sub-block, relief and penalties."),
            edge("subjectTo", "this section", "Subject to this section",
                 "The rest of s. 280 qualifies this general interest rule."),
        ],
        quote_from=("Subject to this section and section 281",
                    "ending on the day the amount is remitted or paid."),
    ),
    rule(
        "ETA-280-11", "280(1.1)", "280", "duty",
        "a selected listed financial institution",
        "Despite s. 280(1), if a selected listed financial institution "
        "fails to pay all of the amount s. 228(2.1) requires on account "
        "of its net tax within the time that subsection specifies, it "
        "shall pay interest at the prescribed rate on the unpaid amount "
        "from the first day after that time until the earlier of the day "
        "the amount and interest are paid and the day the final return "
        "is due under s. 238(2.1). Sections 228 and 238, and the "
        "prescribed rate, are outside this block. Net tax is s. 225, "
        "encoded as RF-225-1." + DEBT,
        conditions=[
            "The institution was required to pay an amount under s. 228(2.1) on account of its net tax",
            "It did not pay all of that amount within the time s. 228(2.1) specifies",
        ],
        overrides=[
            edge("notwithstanding", "280(1)", "Despite subsection (1)",
                 "Replaces the general interest rule for this net-tax amount."),
        ],
        quote_from=("Despite subsection (1), if a selected listed financial institution",
                    "to file a final return for that reporting period."),
    ),
    rule(
        "ETA-280-2", "280(2)", "280", "duty",
        "a person who fails to pay an instalment under subsection 237(1)",
        "Despite s. 280(1), interest at the prescribed rate runs on an "
        "unpaid s. 237(1) instalment from the first day after it was due "
        "until the earlier of the day the instalment and interest are "
        "paid and the day the tax the instalment was on account of must "
        "be remitted. Section 237 is outside this block." + DEBT,
        conditions=[
            "An instalment was payable under s. 237(1)",
            "The person did not pay all of it within the time s. 237(1) specifies",
        ],
        overrides=[
            edge("notwithstanding", "280(1)", "Despite subsection (1)",
                 "Replaces the general interest rule for an instalment."),
        ],
        quote_from=("Despite subsection (1), if a person fails to pay all of an instalment",
                    "the instalment was payable is required to be remitted."),
    ),
    rule(
        "ETA-280-3", "280(3)", "280", "definition", "the Act",
        "Despite s. 280(2), the total interest under that subsection for "
        "the period from the first day of the reporting period to the day "
        "the tax must be remitted shall not exceed the excess, if any, of "
        "(a) the interest s. 280(2) would charge if nothing had been paid "
        "on the instalments over (b) the interest at the Receiver General "
        "prescribed rate on each instalment actually paid, from the day "
        "of payment to the day the tax must be remitted. The typed formula "
        "is that excess. Each prescribed-rate interest amount is an input.",
        overrides=[
            edge("notwithstanding", "280(2)", "Despite subsection (2)",
                 "Caps the instalment interest s. 280(2) would otherwise charge."),
        ],
        formula=excess(var("interestIfNoInstalmentPaid"),
                       var("interestOnInstalmentsPaid")),
        quote_from=("Despite subsection (2), the total interest payable by a person under that subsection",
                    "the instalment was payable is required to be remitted."),
    ),
    rule(
        "ETA-280-4", "280(4)", "280", "definition", "the Act",
        "Instalment interest under s. 280(2) that is still unpaid on the "
        "day the tax must be remitted is deemed, for this Part, to be an "
        "amount that was required to be remitted that day and was not."
        + DEBT,
        conditions=[
            "The person is required to pay s. 280(2) interest on an instalment required under s. 237(1)",
            "That interest has not been paid on or before the day the tax the instalment was on account of must be remitted",
        ],
        overrides=[
            edge("deeming",
                 "unpaid s. 280(2) interest, treated as an amount that was required to be remitted and was not",
                 "the interest is deemed, for the purposes of this Part, to be an amount required to be remitted by the person",
                 "The day is the day the tax the instalment was on account of must be remitted."),
        ],
        quote_from=("If a person is required to pay interest under subsection (2)",
                    "that has not been remitted on or before that day."),
    ),
    rule(
        "ETA-280-401", "280(4.01)", "280", "definition", "the Act",
        "Interest a selected listed financial institution owes under "
        "s. 280(1.1) on a s. 228(2.1) amount, still unpaid on the day the "
        "final return is due under s. 238(2.1), is deemed, for this Part, "
        "to be an amount that was required to be remitted that day and was "
        "not. The enacted English text says the s. 228(2.1) time is "
        "'specified in that paragraph' while citing subsection 228(2.1); "
        "the quote keeps those words. French says 'dans le délai imparti'."
        + DEBT,
        conditions=[
            "A selected listed financial institution is required to pay s. 280(1.1) interest on an amount required under s. 228(2.1)",
            "That interest has not been paid on or before the day the final return is due under s. 238(2.1)",
        ],
        overrides=[
            edge("deeming",
                 "unpaid s. 280(1.1) interest, treated as an amount that was required to be remitted and was not",
                 "the interest is deemed, for the purposes of this Part, to be an amount required to be remitted by the financial institution",
                 "The day is the final-return day under s. 238(2.1)."),
        ],
        quote_from=("If a selected listed financial institution is required to pay interest under subsection (1.1)",
                    "that has not been remitted on or before that day."),
    ),
    rule(
        "ETA-280-41", "280(4.1)", "280", "definition", "the Act",
        "Interest compounded on a particular day on an amount not paid or "
        "remitted when required is deemed, for s. 280, to be required to "
        "be paid to the Receiver General at the end of that day. If it is "
        "not paid by the end of the next day, it is added to the amount "
        "at the end of the particular day. The official English XML has a "
        "soft hyphen in the first 'particular'." + DEBT,
        conditions=[
            "Interest is compounded on a particular day on an amount the person failed to pay or remit when this Part required",
            "The compounded interest is deemed required to be paid at the end of that day, and is added to the amount if it has not been paid by the end of the next day",
        ],
        overrides=[
            edge("deeming",
                 "compounded interest, treated as an amount required to be paid at the end of the compounding day",
                 "the interest so compounded is deemed, for the purposes of this section, to be required to be paid",
                 "If still unpaid at the end of the next day, it is added to the amount."),
        ],
        quote_from=("If interest is compounded",
                    "added to the amount at the end of the particular day."),
    ),
    rule(
        "ETA-280-7", "280(7)", "280", "power", "the Minister",
        "If the Minister has demanded payment or remittance, by a "
        "specified date, of all tax, net tax, instalments, s. 264 "
        "amounts, penalties and interest payable on the date of the "
        "demand, and the person pays that total by the specified date, "
        "the Minister may waive interest from the day after the demand "
        "through the day of payment. Section 264 is outside this block."
        + DEBT,
        conditions=[
            "The demand covers all tax, net tax, instalments, amounts under s. 264, penalties and interest payable by the person under this Part on the date of the demand",
            "The person pays that total on or before the specified date",
        ],
        quote_from=("If the Minister has served a demand",
                    "ending on the day of payment."),
    ),
    rule(
        "ETA-280p1", "280.1", "280.1", "penalty",
        "every person who fails to file a return for a reporting period when required",
        "The penalty is (a) 1% of the amounts that were required to be "
        "remitted or paid for the reporting period and were not, by the "
        "day the return was due, plus (b) one quarter of that amount "
        "(a) multiplied by the number of complete months, not more than "
        "12, from the due day to the day the return is filed. The typed "
        "formula is that sum. The month count is an input, capped at 12."
        + DEBT,
        conditions=["The person failed to file a return for a reporting period as and when this Part required"],
        formula=add(
            rate("1/100", var("unpaidAtFilingDeadline")),
            mul(rate("1/4", rate("1/100", var("unpaidAtFilingDeadline"))),
                lesser(var("completeMonths"), lit("12"))),
        ),
        amounts=[
            ["1% of the unpaid amount", 1, 100],
            ["one quarter of the paragraph (a) amount", 1, 4],
            ["12 complete months", 12, 1],
        ],
        quote_from=("Every person who fails to file a return for a reporting period",
                    "the day on which the return is filed."),
    ),
    rule(
        "ETA-280p2", "280.2", "280.2", "power", "the Minister",
        "If the person has paid or remitted all tax, net tax, instalments "
        "and s. 264 amounts for the reporting period, and immediately "
        "before that time the s. 280 interest and s. 280.1 penalties for "
        "the period total not more than $25, the Minister may cancel that "
        "total." + DEBT,
        conditions=[
            "The person pays or remits all tax, net tax, instalments and s. 264 amounts payable under this Part for the reporting period",
            "Immediately before that time, the total of s. 280 interest and s. 280.1 penalties for the period is not more than $25",
        ],
        amounts=[["$25 minimum interest and penalty", 25, 1]],
        quote_from=("If at any time a person pays or remits all tax, net tax, instalments and amounts under section 264",
                    "the Minister may cancel the total of the penalties and interest."),
    ),
    rule(
        "ETA-280p3-1", "280.3", "280.3", "definition", "the Act",
        "For this Part and Financial Administration Act s. 155.1, a "
        "charge that becomes payable under that Act for an instrument "
        "tendered to pay or settle an amount payable or remittable under "
        "this Part is deemed to be an amount that becomes payable under "
        "this Part at that time. The Financial Administration Act text "
        "is a named gap.",
        overrides=[
            edge("deeming",
                 "a Financial Administration Act instrument charge, treated as an amount payable under this Part",
                 "is deemed to be an amount that becomes payable by the person at that time under this Part",
                 "The charge is one under FAA s. 155.1."),
        ],
        quote_from=("For the purposes of this Part and section 155.1 of the Financial Administration Act",
                    "at that time under this Part."),
    ),
    rule(
        "ETA-280p3-2", "280.3", "280.3", "definition", "the Act",
        "Part II of the Interest and Administrative Charges Regulations "
        "does not apply to that charge, and any debt under Financial "
        "Administration Act s. 155.1(3) for the charge is deemed "
        "extinguished when the amount and any interest under this Part "
        "are paid. The Regulations and the Act are named gaps.",
        overrides=[
            edge("exception",
                 "Part II of the Interest and Administrative Charges Regulations",
                 "does not apply",
                 "The Regulations do not apply to the charge."),
            edge("deeming",
                 "the debt under Financial Administration Act s. 155.1(3), treated as extinguished",
                 "is deemed to be extinguished",
                 "Extinguished when the amount and applicable interest under this Part are paid."),
        ],
        quote_from=("Part II of the Interest and Administrative Charges Regulations does not apply",
                    "any applicable interest under this Part is paid."),
    ),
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
        try:
            parse_rate(v[0])
        except Exception:
            failures.append(f"{rid}: bad rate {v[0]!r}")
        check_expr(v[1], rid, failures)
    elif k in ("add", "sub", "mul", "excess", "lesser", "greater"):
        check_expr(v[0], rid, failures)
        check_expr(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown formula node {k!r}")


def cut(text, start, end):
    i = text.find(start)
    if i < 0:
        return None
    j = text.find(end, i)
    if j < 0:
        return None
    return text[i:j + len(end)]


EVALUATOR = r"""
/-- Whole dollars as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))

/-- s. 280.1 filing penalty: `1% of the shortfall + (1/4 of that) x months, months capped at 12`. -/
def filingPenalty (unpaid completeMonths : Amount) : Amount :=
  evalExpr [("unpaidAtFilingDeadline", unpaid),
            ("completeMonths", completeMonths)] (ruleFormula rule_ETA_280p1)

/-- s. 280(3) instalment-interest cap: `excess(interest if nothing paid, interest on instalments paid)`. -/
def instalmentInterestCap (ifNone onPaid : Amount) : Amount :=
  evalExpr [("interestIfNoInstalmentPaid", ifNone),
            ("interestOnInstalmentsPaid", onPaid)] (ruleFormula rule_ETA_280_3)
"""

GOLDEN = [
    ("golden_fp1_penalty_one_percent_no_month",
     "amountEq (filingPenalty (d 1000) (d 0)) (d 10) = true"),
    ("golden_fp2_penalty_four_months",
     "amountEq (filingPenalty (d 1000) (d 4)) (d 20) = true"),
    ("golden_fp3_penalty_month_cap",
     "amountEq (filingPenalty (d 1000) (d 13)) (filingPenalty (d 1000) (d 12)) = true"),
    ("golden_fp4_interest_cap_excess",
     "amountEq (instalmentInterestCap (d 100) (d 40)) (d 60) = true"),
    ("golden_fp5_interest_cap_none_when_paid_interest_is_greater",
     "amountEq (instalmentInterestCap (d 40) (d 100)) (d 0) = true"),
]

INTERACTIONS = [
    ("combo_penalty_grows_then_caps",
     "amountLe (filingPenalty (d 1000) (d 0)) (filingPenalty (d 1000) (d 12)) = true"),
]


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Excise Tax Act (E-15): rules block eta-admin-return-interest,",
        "-- Part IX Division VIII Subdivision B, ss. 278-280.3.",
        "-- Claim issue #1062. Statement hash: stmt-4f0fd5bf.",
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


COMBOS = [
    ("ETA-280-11", "280(1)", "notwithstanding"),
    ("ETA-280-2", "280(1)", "notwithstanding"),
    ("ETA-280-3", "280(2)", "notwithstanding"),
]


def main():
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    failures = []
    for r in rules:
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        start, end = r["quoteFrom"]
        q = cut(text, start, end)
        if q is None:
            failures.append(f"{r['id']}: quote anchors not found in s. {r['section']}")
        else:
            r["quote"] = q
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
        text = texts.get(r["section"], "")
        if not r["quote"] or r["quote"] not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not in s. {r['section']}")
            o["targetEncoded"] = (o["kind"] != "deeming" and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(
                o["target"] == target and o["kind"] == kind for o in r["overrides"])
                   for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    exported = []
    for r in rules:
        item = {k: v for k, v in r.items() if k != "quoteFrom"}
        exported.append(item)
    with open(EXPORT, "w", encoding="utf-8") as f:
        json.dump(exported, f, indent=1, ensure_ascii=False)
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
