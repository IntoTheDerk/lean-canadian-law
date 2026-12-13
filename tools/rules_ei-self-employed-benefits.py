#!/usr/bin/env python3
"""Rules layer: Employment Insurance Act (E-5.6), block
ei-self-employed-benefits: Part VII.1 — special benefits for
self-employed persons who opt in (ss. 152.01 to 152.34).

Block id: ei-self-employed-benefits. Claim issue #1041
(Claim: ei-self-employed-fishing). Statement hash:
stmt-0dc33ee3 (the parent claim's hash, the accepted sibling
pattern for sub-blocks without their own brief page).

Steward's split on issue #1041: the parent block
ei-self-employed-fishing is replaced by this first sub-block
(Part VII.1, ss. 152.01-152.34) plus ei-fishing-provincial-plans
(Part VIII s. 153 and Part VIII.2 s. 153.2) as an unclaimed stub.
Claim issue #1041 stays open.

Source: E-5.6.xml (EN and FR), lims:pit-date 2026-06-18,
laws-lois-xml commit 855cdfc.

Golden expectations, fixed from the statute before the draft:
1. s. 152.16(1): weekly earnings amount (aggregate / 52) of
   $1,000 gives a weekly benefit rate of $550 at 55%, and $330
   at the 33% extended parental rate; $0 gives $0.
2. s. 152.18(2): with a weekly earnings amount of $1,000 (90%
   threshold $900), week earnings of $800 give a deduction of
   $400 (50% of $800); earnings of $1,000 give $550 (50% of $900
   plus 100% of the $100 excess); earnings of $0 give $0.
3. s. 152.19(1): weekly rate $500 with 2 excluded working days
   gives a deduction of $200 (2 x 1/5 x $500); 0 days give $0.
4. s. 152.21(2): self-employed earnings $80,000, maximum yearly
   insurable earnings $60,000 and insurable earnings $10,000
   give a premium base of $50,000 (the lesser of $80,000 and
   $60,000 - $10,000); self-employed earnings of $30,000 give
   $30,000.
5. s. 152.25(2): a premium of $900 gives a December 31 farmer
   payment of $600 (two thirds). s. 152.25(3)(a): a premium of
   $800 gives a quarterly payment of $200 (one quarter).
   s. 152.25(3)(b): preceding year premium $1,000 and second
   preceding year premium $600 give a September/December amount
   of $350 (one half of $1,000 - $300).
6. s. 152.27(1): an unpaid premium of $2,000 gives a late-filing
   penalty of $100 (5%).
7. Division caps: s. 152.05(13) standard, two claimants at 35
   and 5 weeks combine to the 40-week cap, 20 and 10 give 30;
   extended, 61 and 8 combine to the 69-week cap.
   s. 152.06(8): 20 and 10 weeks combine to the 26-week cap.
   s. 152.061(9): 30 and 10 combine to the 35-week cap.
   s. 152.062(7): 10 and 10 combine to the 15-week cap.
8. s. 152.17(4): a weekly self-employed earnings amount of
   $800 gives a maximum family supplement increase of $200
   (25%). s. 152.17(5): maximum yearly insurable earnings of
   $52,000 give a maximum weekly rate of $550 (55% of 1/52).

Design Plan v2: the rules that compute amounts carry typed
Expr formulas (17 of them). Computations the Expr type cannot
state stay in prose and their statements say so: the s. 152.21(1)
premium (the premium rate is set under s. 66 or 66.32, not a
literal in this Part), the s. 152.26 interest (the rate is
prescribed by regulation), the s. 152.07(1)(d)(ii) violation
multipliers (the multiplier is one of four values or a
prescribed one, chosen by classification), and the
s. 152.01(2) amount of self-employed earnings (an Income Tax
Act computation over several cases). All conditions are prose,
kept as marked debt beside the rules; no typed Cond is claimed,
so this block lands at stage prose-encoded and a lift is a
separate Lift claim. Part VII.1 applies other Parts with
modifications (notably s. 152.31): those applications are
stated as prose conditions and named edges, not new machinery.

Run: python3 tools/rules_ei-self-employed-benefits.py
Then: lake build CaLaw (the slice is imported by CaLaw.lean)

Drafter: Anthropic Claude, Muse Spark.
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
BLOCK = "ei-self-employed-benefits"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EiSelfEmployedBenefits.lean")
NAMESPACE = "CaLaw.Rules.EiSelfEmployedBenefits"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    "weeklyEarningsAmount",
    "weekEarnings",
    "weeklyBenefitRate",
    "excludedDays",
    "selfEmployedEarnings",
    "maxYearlyInsurableEarnings",
    "insurableEarnings",
    "premiumAmount",
    "precedingYearPremium",
    "secondPrecedingYearPremium",
    "unpaidPremium",
    "parent1Weeks",
    "parent2Weeks",
    "claimant1Weeks",
    "claimant2Weeks",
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


def rule(rid, provision, section, kind, actor, statement, quote, *,
         conditions=(), overrides=(), formula=None, amounts=(),
         def_links=()):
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
        "amounts": [list(a) for a in amounts],
        "defLinks": list(def_links),
    }


SEP = "a self-employed person"
COMM = "the Commission"
ACT = "the Act"

DATA = [
    # =====================================================================
    # SECTION 152.01: DEFINITIONS AND INTERPRETATION
    # =====================================================================
    rule(
        "EIA-152.01-BDD", "152.01(1)", "152.01", "definition", ACT,
        "“balance-due day” of a self-employed person for a year: "
        "(a) if the person died after October in the year and before "
        "May in the following year, the day 6 months after the day of "
        "death; (b) in any other case, April 30 in the following year.",
        "balance-due day of a self-employed person for a year means "
        "(a) if the person died after October in the year and before "
        "May in the immediately following year, the day that is 6 "
        "months after the day of death, and (b) in any other case, "
        "April 30 in the immediately following year",
    ),
    rule(
        "EIA-152.01-BUS", "152.01(1)", "152.01", "definition", ACT,
        "“business” includes a profession, calling, trade, manufacture "
        "or undertaking of any kind whatever, and an adventure or "
        "concern in the nature of trade, but does not include an "
        "office or employment.",
        "business includes a profession, calling, trade, manufacture "
        "or undertaking of any kind whatever, and includes an "
        "adventure or concern in the nature of trade but does not "
        "include an office or employment",
    ),
    rule(
        "EIA-152.01-DIS", "152.01(1)", "152.01", "definition", ACT,
        "“disentitled” means not entitled under sections 49, 50, "
        "152.03, 152.15 or 152.2 or under the regulations. Sections "
        "49 and 50 sit in Part I and are named gaps for this slice.",
        "disentitled means not entitled under sections 49, 50, "
        "152.03, 152.15 or 152.2 or under the regulations",
    ),
    rule(
        "EIA-152.01-ICB", "152.01(1)", "152.01", "definition", ACT,
        "“initial claim for benefits” means a claim made for the "
        "purpose of establishing a self-employed person’s benefit "
        "period.",
        "initial claim for benefits means a claim made for the "
        "purpose of establishing a self-employed person’s benefit "
        "period",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.01-QP", "152.01(1)", "152.01", "definition", ACT,
        "“qualifying period” means the period described in section "
        "152.08 (encoded at EIA-152.08-1).",
        "qualifying period means the period described in section "
        "152.08",
        def_links=["EIA-152.08-1"],
    ),
    rule(
        "EIA-152.01-SEP", "152.01(1)", "152.01", "definition", ACT,
        "“self-employed person” means an individual who (a) is or was "
        "engaged in a business, or (b) is employed but does not have "
        "insurable employment by reason of paragraph 5(2)(b). "
        "Individuals to whom Part VIII regulations apply, and "
        "individuals whose employment is included in insurable "
        "employment by a paragraph 5(4)(c) regulation, are not "
        "included. The definition of “family member” in this "
        "subsection was repealed in 2017 and is not encoded; the "
        "term as used in ss. 152.06 to 152.062 takes its meaning "
        "from the regulations and is a named gap.",
        "self-employed person means an individual who (a) is or was "
        "engaged in a business; or (b) is employed but does not have "
        "insurable employment by reason of paragraph 5(2)(b)",
        def_links=["EIA-152.01-BUS"],
    ),
    rule(
        "EIA-152.01-WP", "152.01(1)", "152.01", "definition", ACT,
        "“waiting period” means the one week of the benefit period "
        "described in section 152.15 (encoded at EIA-152.15).",
        "waiting period means the one week of the benefit period "
        "described in section 152.15",
    ),
    rule(
        "EIA-152.01-2", "152.01(2)", "152.01", "definition", ACT,
        "Amount of self-employed earnings for a year: (a) for a "
        "paragraph (a) individual, the aggregate of (i) business "
        "income computed under the Income Tax Act (excluding a "
        "business more than half of whose gross revenue was rent "
        "from land or buildings) minus all business losses computed "
        "under that Act, and (ii) income from employment described "
        "in paragraph 5(6)(c) excluded from insurable employment by "
        "a subsection 5(6) regulation; (b) for a paragraph (b) "
        "individual, the insurable earnings the person would have "
        "had if the employment had not been excluded; (c) for an "
        "individual in both paragraphs, the aggregate of both "
        "amounts. The computation is an Income Tax Act computation "
        "over several cases and stays in prose; the statement says "
        "so.",
        "the amount that is the aggregate of (i) an amount equal to "
        "(A) their income for the year, computed under the Income "
        "Tax Act , from their businesses, other than a business more "
        "than fifty per cent of the gross revenue of which consisted "
        "of rent from land or buildings, minus (B) all losses, "
        "computed under the Income Tax Act , sustained by the "
        "self-employed person in the year in carrying on the "
        "businesses they are engaged in",
        def_links=["EIA-152.01-SEP", "EIA-152.01-BUS"],
    ),
    rule(
        "EIA-152.01-3", "152.01(3)", "152.01", "definition", ACT,
        "For clause (2)(a)(i)(A), the income of an Indian (Indian "
        "Act, s. 2(1)) on a reserve is calculated without reference "
        "to paragraph 81(1)(a) of the Income Tax Act.",
        "the income of an Indian, as defined in subsection 2(1) of "
        "the Indian Act , on a reserve, as defined in that "
        "subsection, is to be calculated without reference to "
        "paragraph 81(1)(a) of the Income Tax Act",
        def_links=["EIA-152.01-2"],
    ),
    rule(
        "EIA-152.01-4", "152.01(4)", "152.01", "definition", ACT,
        "For this Part, a week of unemployment for a self-employed "
        "person is a week of unemployment as defined or determined "
        "in accordance with the regulations (s. 152.33(a) is the "
        "regulation power).",
        "a week of unemployment for a self-employed person is a "
        "week of unemployment as defined or determined in "
        "accordance with the regulations",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.01-5", "152.01(5)", "152.01", "definition", ACT,
        "Rounding: a reference in this Part to an amount equal to a "
        "percentage or fraction of earnings or benefits in a period "
        "is rounded to the nearest multiple of one dollar, or to "
        "the higher multiple if the amount is equidistant from two "
        "multiples.",
        "A reference in this Part to an amount equal to a "
        "percentage or fraction of earnings or benefits in a period "
        "shall be rounded to the nearest multiple of one dollar or, "
        "if the amount is equidistant from two multiples of one "
        "dollar, to the higher multiple",
        amounts=[("one dollar rounding multiple", 1, 1)],
    ),
    # =====================================================================
    # SECTION 152.02: THE OPT-IN AGREEMENT
    # =====================================================================
    rule(
        "EIA-152.02-1", "152.02(1)", "152.02", "applicationGate", ACT,
        "Scope of the Part: this Part applies in respect of every "
        "self-employed person who is a Canadian citizen or a "
        "permanent resident (Immigration and Refugee Protection "
        "Act, s. 2(1)) who has entered into an agreement with the "
        "Commission regarding the application of this Part.",
        "This Part applies in respect of every self-employed "
        "person who is a Canadian citizen or a permanent resident "
        "within the meaning of subsection 2(1) of the Immigration "
        "and Refugee Protection Act who has entered into an "
        "agreement with the Commission regarding the application "
        "of this Part",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.02-2", "152.02(2)", "152.02", "definition", ACT,
        "Term of agreement: subject to subsections (4) to (7), the "
        "agreements are of indefinite duration.",
        "Subject to subsections (4) to (7), the agreements are of "
        "indefinite duration",
        overrides=[
            edge("subjectTo", "152.02(4)", "Subject to subsections (4) to (7)"),
            edge("subjectTo", "152.02(5)", "Subject to subsections (4) to (7)"),
            edge("subjectTo", "152.02(6)", "Subject to subsections (4) to (7)"),
            edge("subjectTo", "152.02(7)", "Subject to subsections (4) to (7)"),
        ],
    ),
    rule(
        "EIA-152.02-3", "152.02(3)", "152.02", "power", COMM,
        "The Commission may fix the form and the conditions of the "
        "agreements under this Part.",
        "The Commission may fix the form and the conditions of the "
        "agreements",
    ),
    rule(
        "EIA-152.02-4", "152.02(4)", "152.02", "definition", ACT,
        "Termination of agreement: an agreement is deemed to be "
        "terminated if any circumstance set out in the regulations "
        "exists. It may also be terminated, by notice to the "
        "Commission in the prescribed form and manner, by the "
        "individual who entered into it, if the notice is given "
        "before any benefits are paid under this Part or, if "
        "benefits have been paid, if a prescribed circumstance "
        "exists. It may not be terminated in any other manner or at "
        "any other time.",
        "An agreement is deemed to be terminated if any of the "
        "circumstances set out in the regulations exist",
        overrides=[
            edge("deeming", "the agreement",
                 "An agreement is deemed to be terminated if any of "
                 "the circumstances set out in the regulations exist",
                 "The agreement is treated as terminated when a "
                 "regulation circumstance exists (s. 152.33(b) is "
                 "the regulation power)."),
        ],
    ),
    rule(
        "EIA-152.02-5", "152.02(5)", "152.02", "definition", ACT,
        "Date of deemed termination: if an agreement is deemed to "
        "be terminated as a result of circumstances set out in the "
        "regulations, it is deemed to be terminated on the "
        "prescribed date.",
        "the agreement is deemed to be terminated on the "
        "prescribed date",
        overrides=[
            edge("deeming", "the agreement",
                 "the agreement is deemed to be terminated on the "
                 "prescribed date"),
        ],
        def_links=["EIA-152.02-4"],
    ),
    rule(
        "EIA-152.02-6", "152.02(6)", "152.02", "definition", ACT,
        "Date of termination on notice: if notice is given under "
        "subsection (4), the agreement is terminated on December 31 "
        "of the year the notice is given, unless (a) a benefit "
        "period is established under this Part for the individual "
        "in the period from the notice date to December 31, in "
        "which case the notice is deemed never to have been given, "
        "or (b) the individual withdraws the notice in the "
        "prescribed manner before December 31.",
        "the agreement is terminated on December 31 of the year in "
        "which the notice is given unless (a) a benefit period is "
        "established under this Part for the individual during the "
        "period that begins on the date the notice was given and "
        "that ends on December 31 of that year, in which case the "
        "notice is deemed never to have been given",
        overrides=[
            edge("deeming", "the notice",
                 "the notice is deemed never to have been given",
                 "Paragraph (a): the notice is treated as never "
                 "given when a benefit period is established in "
                 "the notice period."),
        ],
        def_links=["EIA-152.02-4"],
    ),
    rule(
        "EIA-152.02-7", "152.02(7)", "152.02", "definition", ACT,
        "Sixty-day exception: despite subsection (6), if the notice "
        "is given within 60 days after the agreement was entered "
        "into, the agreement is deemed never to have been entered "
        "into.",
        "Despite subsection (6), if the notice is given within 60 "
        "days after the agreement was entered into, the agreement "
        "is deemed never to have been entered into",
        overrides=[
            edge("notwithstanding", "152.02(6)", "Despite subsection (6)"),
            edge("deeming", "the agreement",
                 "the agreement is deemed never to have been entered into"),
        ],
        amounts=[("60 days notice window after entering the agreement", 60, 1)],
        def_links=["EIA-152.02-4"],
    ),
    # =====================================================================
    # SECTION 152.03: SICKNESS BENEFITS
    # =====================================================================
    rule(
        "EIA-152.03-1", "152.03(1)", "152.03", "duty", COMM,
        "Sickness entitlement: subject to this Part, a "
        "self-employed person who ceases to work as a self-employed "
        "person because of a prescribed illness, injury or "
        "quarantine and who would be otherwise working is entitled "
        "to receive benefits while unable to work as a "
        "self-employed person for that reason (prose conditions "
        "marked debt).",
        "a self-employed person who ceases to work as a "
        "self-employed person because of a prescribed illness, "
        "injury or quarantine and who would be otherwise working, "
        "is entitled to receive benefits while unable to work as a "
        "self-employed person for that reason",
        conditions=[
            "Subject to this Part",
            "The person ceased to work as a self-employed person "
            "because of a prescribed illness, injury or quarantine",
            "The person would be otherwise working",
            "The person is unable to work as a self-employed person "
            "for that reason",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.03-1-1", "152.03(1.1)", "152.03", "duty", COMM,
        "Sickness entitlement without ceasing work: a self-employed "
        "person to whom benefits are payable under any of sections "
        "152.05 to 152.062 is entitled to benefits under subsection "
        "(1) even though the person did not cease to work because "
        "of a prescribed illness, injury or quarantine and would "
        "not be working even without it (prose conditions marked "
        "debt).",
        "A self-employed person to whom benefits are payable under "
        "any of sections 152.05 to 152.062 is entitled to benefits "
        "under subsection (1) even though the person did not cease "
        "to work as a self-employed person because of a prescribed "
        "illness, injury or quarantine",
        conditions=[
            "Benefits are payable to the person under any of "
            "sections 152.05 to 152.062",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.03-2", "152.03(2)", "152.03", "duty", COMM,
        "Provincial sickness offset: if benefits are payable as a "
        "result of illness, injury or quarantine and allowances, "
        "money or other benefits are payable for it under a "
        "provincial law, the benefits under this Part shall be "
        "reduced or eliminated as prescribed (prose conditions "
        "marked debt).",
        "the benefits payable to the person under this Part shall "
        "be reduced or eliminated as prescribed",
        conditions=[
            "Benefits are payable as a result of illness, injury "
            "or quarantine",
            "Allowances, money or other benefits are payable for "
            "that illness, injury or quarantine under a provincial "
            "law",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.03-3", "152.03(3)", "152.03", "duty", COMM,
        "Employer plan deduction (sickness): subject to subsection "
        "152.18(3) (undeclared earnings), if benefits are payable "
        "under this section for a week of unemployment, allowances, "
        "money or other benefits payable for that week under an "
        "employer plan whose employer premium was reduced under "
        "subsection 69(1) regulations shall be deducted (prose "
        "conditions marked debt). Subsection 69(1) sits in Part "
        "III and is a named gap.",
        "Subject to subsection 152.18(3), if benefits are payable "
        "under this section to a self-employed person for a week "
        "of unemployment, there shall be deducted from those "
        "benefits any allowances, money or other benefits payable "
        "to the person for that week under a plan that covers "
        "insured persons employed by an employer",
        conditions=[
            "Subject to subsection 152.18(3)",
            "Benefits are payable under this section for a week of "
            "unemployment",
            "Plan benefits are payable for that week under an "
            "employer plan with a reduced employer premium under "
            "subsection 69(1) regulations",
        ],
        overrides=[
            edge("subjectTo", "152.18(3)", "Subject to subsection 152.18(3)"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.03-4", "152.03(4)", "152.03", "prohibition", SEP,
        "Sickness disentitlement: a self-employed person, other "
        "than one referred to in subsection (1.1), is not entitled "
        "to benefits under subsection (1) if, were it not for the "
        "illness, injury or quarantine, the person would be deemed "
        "under the regulations to be not working (s. 152.33(e) is "
        "the regulation power; prose conditions marked debt).",
        "A self-employed person, other than one referred to in "
        "subsection (1.1), is not entitled to benefits under "
        "subsection (1) if, were it not for the prescribed illness, "
        "injury or quarantine, the self-employed person would be "
        "deemed, in accordance with the regulations, to be not "
        "working",
        conditions=[
            "The person is not one referred to in subsection (1.1)",
            "Were it not for the prescribed illness, injury or "
            "quarantine, the person would be deemed under the "
            "regulations to be not working",
        ],
        overrides=[
            edge("deeming", "the self-employed person",
                 "the self-employed person would be deemed, in "
                 "accordance with the regulations, to be not working",
                 "The deemed-not-working status comes from the "
                 "regulations."),
        ],
        def_links=["EIA-152.01-DIS", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.04: MATERNITY BENEFITS
    # =====================================================================
    rule(
        "EIA-152.04-1", "152.04(1)", "152.04", "duty", COMM,
        "Maternity entitlement: subject to this Part, benefits are "
        "payable to a self-employed person who proves her pregnancy "
        "(prose conditions marked debt).",
        "Subject to this Part, benefits are payable to a "
        "self-employed person who proves her pregnancy",
        conditions=[
            "Subject to this Part",
            "The self-employed person proves her pregnancy",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.04-2", "152.04(2)", "152.04", "definition", ACT,
        "Maternity window: subject to section 152.14, benefits are "
        "payable for each week of unemployment in the period "
        "beginning the earlier of 12 weeks before the expected "
        "confinement week and the actual confinement week, and "
        "ending 17 weeks after the later of those two weeks.",
        "Subject to section 152.14, benefits are payable to a "
        "self-employed person under this section for each week of "
        "unemployment in the period (a) that begins the earlier of "
        "(i) 12 weeks before the week in which her confinement is "
        "expected, and (ii) the week in which her confinement "
        "occurs",
        overrides=[
            edge("subjectTo", "152.14(1)", "Subject to section 152.14",
                 "Yields to the 15-week pregnancy maximum in "
                 "s. 152.14(1)(a)."),
        ],
        amounts=[
            ("12 weeks before expected confinement, earliest maternity start", 12, 1),
            ("17 weeks after confinement, latest maternity end", 17, 1),
        ],
        def_links=["EIA-152.01-4", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.04-3", "152.04(3)", "152.04", "duty", COMM,
        "Provincial pregnancy offset: when benefits are payable for "
        "unemployment caused by pregnancy and allowances, money or "
        "other benefits are payable for that pregnancy under a "
        "provincial law, the benefits under this Part shall be "
        "reduced or eliminated as prescribed (prose conditions "
        "marked debt).",
        "the benefits payable to the self-employed person under "
        "this Part shall be reduced or eliminated as prescribed",
        conditions=[
            "Benefits are payable for unemployment caused by pregnancy",
            "Allowances, money or other benefits are payable for "
            "that pregnancy under a provincial law",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.04-3-1", "152.04(3.1)", "152.04", "definition", ACT,
        "Waiting-period presumption: for serving the waiting period "
        "under section 152.15, the week immediately before the "
        "subsection (2) period is deemed to be a week included in "
        "that period.",
        "the week that immediately precedes the period described "
        "in subsection (2) is deemed to be a week that is included "
        "in that period",
        overrides=[
            edge("deeming", "the week before the maternity period",
                 "the week that immediately precedes the period "
                 "described in subsection (2) is deemed to be a week "
                 "that is included in that period"),
        ],
        def_links=["EIA-152.01-WP", "EIA-152.04-2"],
    ),
    rule(
        "EIA-152.04-4", "152.04(4)", "152.04", "duty", COMM,
        "Employer plan deduction (maternity): subject to subsection "
        "152.18(3), if benefits are payable under this section for "
        "a week of unemployment, allowances, money or other "
        "benefits payable for that week under an employer plan "
        "whose employer premium was reduced under subsection 69(1) "
        "regulations shall be deducted (prose conditions marked "
        "debt).",
        "Subject to subsection 152.18(3), if benefits are payable "
        "under this section to a self-employed person for a week "
        "of unemployment, there shall be deducted from those "
        "benefits any allowances, money or other benefits payable "
        "to the person for that week under a plan that covers "
        "insured persons employed by an employer",
        conditions=[
            "Subject to subsection 152.18(3)",
            "Benefits are payable under this section for a week of "
            "unemployment",
            "Plan benefits are payable for that week under an "
            "employer plan with a reduced employer premium under "
            "subsection 69(1) regulations",
        ],
        overrides=[
            edge("subjectTo", "152.18(3)", "Subject to subsection 152.18(3)"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.04-5", "152.04(5)", "152.04", "definition", ACT,
        "Hospitalization extension: if a child born of the "
        "pregnancy is hospitalized, the subsection (2) period is "
        "extended by the number of weeks the child is hospitalized.",
        "the period for which benefits are payable under "
        "subsection (2) shall be extended by the number of weeks "
        "during which the child is hospitalized",
        def_links=["EIA-152.04-2", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.04-6", "152.04(6)", "152.04", "definition", ACT,
        "Maternity extension cap: the extended period ends no later "
        "than 52 weeks after the week of confinement.",
        "The extended period shall end no later than 52 weeks "
        "after the week of confinement",
        amounts=[("52 weeks after confinement, maternity extension cap", 52, 1)],
        def_links=["EIA-152.04-5"],
    ),
    # =====================================================================
    # SECTION 152.05: PARENTAL BENEFITS
    # =====================================================================
    rule(
        "EIA-152.05-1", "152.05(1)", "152.05", "duty", COMM,
        "Parental entitlement: subject to this Part, benefits are "
        "payable to a self-employed person to care for one or more "
        "new-born children of the person or one or more children "
        "placed with the person for adoption under the adoption "
        "laws of the province of residence (prose conditions marked "
        "debt).",
        "Subject to this Part, benefits are payable to a "
        "self-employed person to care for one or more new-born "
        "children of the person or one or more children placed "
        "with the person for the purpose of adoption",
        conditions=[
            "Subject to this Part",
            "The care is for one or more new-born children of the "
            "person, or children placed with the person for "
            "adoption under the laws of the province of residence",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-1-1", "152.05(1.1)", "152.05", "duty", SEP,
        "Parental election: in a claim under this section, the "
        "self-employed person shall elect the maximum number of "
        "weeks in either subparagraph 152.14(1)(b)(i) (35, "
        "standard) or (ii) (61, extended) for which benefits may "
        "be paid.",
        "a self-employed person shall elect the maximum number of "
        "weeks referred to in either subparagraph 152.14(1)(b)(i) "
        "or (ii) for which benefits may be paid",
        amounts=[
            ("35 standard parental weeks, subparagraph 152.14(1)(b)(i)", 35, 1),
            ("61 extended parental weeks, subparagraph 152.14(1)(b)(ii)", 61, 1),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-1-2", "152.05(1.2)", "152.05", "definition", ACT,
        "Irrevocability of election: the election is irrevocable "
        "once benefits are paid under this section or under "
        "section 23 in respect of the same child or children.",
        "The election is irrevocable once benefits are paid under "
        "this section or under section 23 in respect of the same "
        "child or children",
    ),
    rule(
        "EIA-152.05-1-3", "152.05(1.3)", "152.05", "definition", ACT,
        "First to elect: if two self-employed persons each claim "
        "under this section, or one claims under this section and "
        "another person claims under section 23, for the same "
        "child or children, the election made by the first person "
        "to claim under either section is binding on both persons.",
        "the election made under subsection (1.1) or subsection "
        "23(1.1) by the first person to make a claim for benefits "
        "under this section or under section 23 is binding on "
        "both persons",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-2", "152.05(2)", "152.05", "definition", ACT,
        "Parental window: subject to section 152.14, benefits are "
        "payable for each week of unemployment in the period "
        "beginning with the week the child is born or actually "
        "placed for adoption and ending 52 weeks after that week.",
        "Subject to section 152.14, benefits under this section "
        "are payable for each week of unemployment in the period "
        "(a) that begins with the week in which the child or "
        "children of the self-employed person are born or the "
        "child or children are actually placed with the "
        "self-employed person for the purpose of adoption; and "
        "(b) that ends 52 weeks after the week in which the child "
        "or children of the self-employed person are born",
        overrides=[
            edge("subjectTo", "152.14(1)", "Subject to section 152.14",
                 "Yields to the parental maximums in "
                 "s. 152.14(1)(b)."),
        ],
        amounts=[("52 weeks parental benefit window", 52, 1)],
        def_links=["EIA-152.01-4", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-3", "152.05(3)", "152.05", "definition", ACT,
        "Hospital extension (parental): if the child is "
        "hospitalized during the subsection (2) period, the period "
        "is extended by the number of weeks of hospitalization.",
        "the period is extended by the number of weeks during "
        "which the child or children are hospitalized",
        def_links=["EIA-152.05-2"],
    ),
    rule(
        "EIA-152.05-4", "152.05(4)", "152.05", "definition", ACT,
        "Hospital extension cap: no extension under subsection (3) "
        "may make the subsection (2) period longer than 104 weeks.",
        "No extension under subsection (3) may result in the "
        "period being longer than 104 weeks",
        amounts=[("104 weeks parental period cap after hospital extension", 104, 1)],
        def_links=["EIA-152.05-3"],
    ),
    rule(
        "EIA-152.05-5", "152.05(5)", "152.05", "definition", ACT,
        "Multi-reason extension (parental window): if benefits were "
        "paid for more than one of the reasons in paragraphs "
        "152.14(1)(a) to (f), the maximum total weeks for those "
        "reasons is greater than 50, and benefits were paid for "
        "the paragraph (b) reason for fewer than the applicable "
        "maximum, the subsection (2) period is extended so benefits "
        "may be paid up to that paragraph (b) maximum.",
        "the period referred to in subsection (2) is extended so "
        "that benefits may be paid up to the applicable maximum "
        "number of weeks referred to in subparagraph 152.14(1)(b)(i) "
        "or (ii)",
        amounts=[("50 weeks combined maximum threshold for the extension", 50, 1)],
        def_links=["EIA-152.05-2", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-5-1", "152.05(5.1)", "152.05", "definition", ACT,
        "Extended-parental-only extension: if no benefits were "
        "paid for any reason in paragraph 152.14(1)(a), (c), (d), "
        "(e) or (f) and benefits were paid for the paragraph (b) "
        "reason under the subparagraph (ii) (extended) maximum, "
        "the subsection (2) period is extended by 26 weeks so "
        "benefits may be paid up to that maximum.",
        "the period referred to in subsection (2) is extended by "
        "26 weeks so that benefits may be paid up to that maximum "
        "number of weeks",
        amounts=[("26 weeks extension for extended parental only", 26, 1)],
        def_links=["EIA-152.05-2", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-6", "152.05(6)", "152.05", "definition", ACT,
        "Extension cap under subsection (5): the extension must not "
        "make the subsection (2) period longer than the maximum "
        "benefit period calculated under subsection 152.11(16).",
        "An extension under subsection (5) must not result in the "
        "period referred to in subsection (2) being longer than "
        "the maximum benefit period calculated under subsection "
        "152.11(16)",
        def_links=["EIA-152.05-5"],
    ),
    rule(
        "EIA-152.05-7", "152.05(7)", "152.05", "definition", ACT,
        "Extension cap under s. 152.11: an extension under one or "
        "more of subsections 152.11(11) to (14.1) must not make "
        "the subsection (2) period longer than 104 weeks.",
        "An extension under one or more of subsections 152.11(11) "
        "to (14.1) must not result in the period referred to in "
        "subsection (2) being longer than 104 weeks",
        amounts=[("104 weeks parental period cap after s. 152.11 extensions", 104, 1)],
        def_links=["EIA-152.05-2"],
    ),
    rule(
        "EIA-152.05-11", "152.05(11)", "152.05", "duty", COMM,
        "Provincial parental offset: if benefits are payable for "
        "the reasons in this section and allowances, money or "
        "other benefits are payable for the same reasons under a "
        "provincial law, the benefits under this Part are to be "
        "reduced or eliminated as prescribed (prose conditions "
        "marked debt). Subsections (8) to (10) of this section "
        "were repealed in 2012 and are not encoded.",
        "the benefits payable to the self-employed person under "
        "this Part are to be reduced or eliminated as prescribed",
        conditions=[
            "Benefits are payable for the reasons set out in this section",
            "Allowances, money or other benefits are payable for "
            "the same reasons under a provincial law",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-12", "152.05(12)", "152.05", "definition", ACT,
        "Division of parental weeks: if two self-employed persons "
        "claim under this section, or one claims under this "
        "section and another person claims under section 23, for "
        "the same child or children, the weeks payable under this "
        "section, section 23 or both may be divided between them "
        "up to 40 weeks (standard election) or 69 weeks (extended "
        "election). If they cannot agree, the weeks are divided "
        "under the prescribed rules.",
        "the weeks of benefits payable under this section, under "
        "section 23 or under both those sections may be divided "
        "between them up to a maximum of 40, if the maximum number "
        "of weeks that has been elected under subsection (1.1) or "
        "23(1.1) is established under subparagraph 152.14(1)(b)(i) "
        "or 12(3)(b)(i), or up to a maximum of 69",
        amounts=[
            ("40 maximum divided standard parental weeks", 40, 1),
            ("69 maximum divided extended parental weeks", 69, 1),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-13S", "152.05(13)", "152.05", "definition", ACT,
        "Maximum divisible weeks, standard election: for greater "
        "certainty, where a self-employed person claims under this "
        "section and another person claims under section 23 for "
        "the same child or children, the total weeks payable under "
        "both sections that may be divided may not exceed 40 if "
        "the elected maximum is under subparagraph 152.14(1)(b)(i) "
        "or 12(3)(b)(i). The typed formula computes the combined "
        "divided weeks: each claimant capped at 35, the pair "
        "capped at 40 (the per-claimant cap is s. 152.05(13.01)).",
        "the total number of weeks of benefits payable under this "
        "section and section 23 that may be divided between them "
        "may not exceed (a) 40, if the maximum number of weeks "
        "that has been elected under subsection (1.1) or 23(1.1) "
        "is established under subparagraph 152.14(1)(b)(i) or "
        "12(3)(b)(i)",
        overrides=[
            edge("forGreaterCertainty", "152.05(12)",
                 "For greater certainty, if, in respect of the same "
                 "child or children, a self-employed person makes a "
                 "claim for benefits under this section and another "
                 "person makes a claim for benefits under section 23",
                 "Clarifies the division rule in subsection (12) "
                 "for mixed Part VII.1 / Part I claims."),
        ],
        formula=lesser(add(lesser(var("parent1Weeks"), lit("35")),
                           lesser(var("parent2Weeks"), lit("35"))),
                       lit("40")),
        amounts=[
            ("35 maximum weeks per claimant, standard election", 35, 1),
            ("40 maximum combined divided weeks, standard election", 40, 1),
        ],
        def_links=["EIA-152.05-12", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-13E", "152.05(13)", "152.05", "definition", ACT,
        "Maximum divisible weeks, extended election: for greater "
        "certainty, the total weeks payable under this section and "
        "section 23 that may be divided may not exceed 69 if the "
        "elected maximum is under subparagraph 152.14(1)(b)(ii) or "
        "12(3)(b)(ii). The typed formula computes the combined "
        "divided weeks: each claimant capped at 61, the pair "
        "capped at 69.",
        "the total number of weeks of benefits payable under this "
        "section and section 23 that may be divided between them "
        "may not exceed (a) 40, if the maximum number of weeks "
        "that has been elected under subsection (1.1) or 23(1.1) "
        "is established under subparagraph 152.14(1)(b)(i) or "
        "12(3)(b)(i); or (b) 69, if that number of weeks is "
        "established under subparagraph 152.14(1)(b)(ii) or "
        "12(3)(b)(ii)",
        overrides=[
            edge("forGreaterCertainty", "152.05(12)",
                 "For greater certainty, if, in respect of the same "
                 "child or children, a self-employed person makes a "
                 "claim for benefits under this section and another "
                 "person makes a claim for benefits under section 23"),
        ],
        formula=lesser(add(lesser(var("parent1Weeks"), lit("61")),
                           lesser(var("parent2Weeks"), lit("61"))),
                       lit("69")),
        amounts=[
            ("61 maximum weeks per claimant, extended election", 61, 1),
            ("69 maximum combined divided weeks, extended election", 69, 1),
        ],
        def_links=["EIA-152.05-12", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-13-01", "152.05(13.01)", "152.05", "definition", ACT,
        "Per-claimant cap on division: even if the weeks are "
        "divided under subsections (12) and (13), the maximum "
        "weeks payable to a claimant is 35 or 61, in accordance "
        "with the election under subsection (1.1) or 23(1.1).",
        "Even if the weeks of benefits payable are divided in "
        "accordance with subsections (12) and (13), the maximum "
        "number of weeks for which benefits may be paid to a "
        "claimant is 35 or 61 weeks, in accordance with the "
        "election made under subsection (1.1) or 23(1.1)",
        overrides=[
            edge("notwithstanding", "152.05(12)",
                 "Even if the weeks of benefits payable are divided "
                 "in accordance with subsections (12) and (13)",
                 "The per-claimant cap holds even where the weeks "
                 "are divided."),
            edge("notwithstanding", "152.05(13)",
                 "Even if the weeks of benefits payable are divided "
                 "in accordance with subsections (12) and (13)"),
        ],
        amounts=[
            ("35 maximum weeks per claimant, standard election", 35, 1),
            ("61 maximum weeks per claimant, extended election", 61, 1),
        ],
    ),
    rule(
        "EIA-152.05-14", "152.05(14)", "152.05", "permission", SEP,
        "Waiting period deferral (parental): a self-employed "
        "person claiming under this section may defer the waiting "
        "period until another claim in the same benefit period "
        "otherwise than under section 152.04 or this section, if "
        "(a) the person already claimed under s. 152.04 or this "
        "section for the same child and served the waiting period, "
        "(b) another self-employed person claimed under s. 152.04 "
        "or this section for the same child and served or is "
        "serving it, (c) another self-employed person is claiming "
        "at the same time and elects to serve it, or (d) the "
        "person or another self-employed person meets the "
        "prescribed requirements (prose conditions marked debt).",
        "A self-employed person who makes a claim for benefits "
        "under this section may have his or her waiting period "
        "deferred until he or she makes another claim for benefits "
        "in the same benefit period, otherwise than under section "
        "152.04 or this section, if (a) the self-employed person "
        "has already made a claim for benefits under section "
        "152.04 or this section in respect of the same child or "
        "children and has served the waiting period",
        conditions=[
            "One of the paragraph (a) to (d) grounds holds: prior "
            "served waiting period for the same child, another "
            "claimant serving it, a concurrent claimant electing "
            "to serve it, or prescribed requirements met",
        ],
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.05-15", "152.05(15)", "152.05", "definition", ACT,
        "Cross-Part waiting period: if a self-employed person "
        "claims under this Part and another person claims under "
        "section 22 or 23 for the same child or children and one "
        "of them has served or elected to serve the waiting "
        "period, then (a) the self-employed person, if not the one "
        "who served or elected, is not required to serve a waiting "
        "period, or (b) the section 22 or 23 claimant, if not that "
        "one, may defer the waiting period under section 23.",
        "if the self-employed person is not the one who served or "
        "elected to serve the waiting period, the self-employed "
        "person is not required to serve a waiting period",
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.06: COMPASSIONATE CARE BENEFITS
    # =====================================================================
    rule(
        "EIA-152.06-1", "152.06(1)", "152.06", "duty", COMM,
        "Compassionate care entitlement: subject to this Part, "
        "benefits are payable to a self-employed person if a "
        "medical doctor or nurse practitioner has issued a "
        "certificate stating that (a) a family member has a "
        "serious medical condition with a significant risk of "
        "death within 26 weeks from the certificate date (or from "
        "the certified date for an earlier claim), and (b) the "
        "family member requires the care or support of one or more "
        "other family members. “family member” takes its meaning "
        "from the regulations in this Part and is a named gap "
        "(prose conditions marked debt).",
        "Subject to this Part, benefits are payable to a "
        "self-employed person if a medical doctor or nurse "
        "practitioner has issued a certificate stating that (a) a "
        "family member of the self-employed person has a serious "
        "medical condition with a significant risk of death within "
        "26 weeks",
        conditions=[
            "Subject to this Part",
            "A medical doctor or nurse practitioner has issued a "
            "certificate stating the family member has a serious "
            "medical condition with a significant risk of death "
            "within 26 weeks",
            "The certificate states the family member requires the "
            "care or support of one or more other family members",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        amounts=[("26 weeks significant risk of death window", 26, 1)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.06-2", "152.06(2)", "152.06", "permission", ACT,
        "Prescribed practitioner: in the circumstances set out in "
        "the regulations, the subsection (1) certificate may be "
        "issued by a member of a prescribed class of medical "
        "practitioners.",
        "the certificate required under subsection (1) may be "
        "issued by a member of a prescribed class of medical "
        "practitioners",
    ),
    rule(
        "EIA-152.06-3", "152.06(3)", "152.06", "definition", ACT,
        "Compassionate care window: subject to section 152.14, "
        "benefits are payable for each week of unemployment in the "
        "period beginning on the first day of the week of the "
        "first qualifying certificate (or of the certified date "
        "for an earlier claim) and ending on the last day of the "
        "week in which benefits are exhausted, the family member "
        "dies, or the 52-week period after that first day ends.",
        "Subject to section 152.14, benefits under this section "
        "are payable for each week of unemployment in the period "
        "(a) that begins on the first day of the week in which one "
        "of the following falls, namely, (i) the day of issuance "
        "of the first certificate in respect of the family member "
        "that meets the requirements of subsection (1) and is "
        "filed with the Commission",
        overrides=[
            edge("subjectTo", "152.14(1)", "Subject to section 152.14",
                 "Yields to the 26-week compassionate care maximum "
                 "in s. 152.14(1)(d) and the combined maximum in "
                 "s. 152.14(5)."),
        ],
        amounts=[("52 weeks compassionate care window", 52, 1)],
        def_links=["EIA-152.01-4"],
    ),
    rule(
        "EIA-152.06-3-1", "152.06(3.1)", "152.06", "definition", ACT,
        "No additional certificate: for greater certainty, but "
        "subject to subsections (3) and 50(8.1), benefits under "
        "this section may be payable after the 26-week period in "
        "paragraph (1)(a) without a medical doctor or nurse "
        "practitioner issuing an additional subsection (1) "
        "certificate. Subsection 50(8.1) sits in Part I and is a "
        "named gap.",
        "For greater certainty, but subject to subsections (3) "
        "and 50(8.1), for benefits under this section to be "
        "payable after the end of the period of 26 weeks set out "
        "in paragraph (1)(a), it is not necessary for a medical "
        "doctor or nurse practitioner to issue an additional "
        "certificate under subsection (1)",
        overrides=[
            edge("forGreaterCertainty", "152.06(1)",
                 "For greater certainty, but subject to subsections "
                 "(3) and 50(8.1), for benefits under this section "
                 "to be payable after the end of the period of 26 "
                 "weeks set out in paragraph (1)(a)"),
            edge("subjectTo", "152.06(3)",
                 "subject to subsections (3) and 50(8.1)"),
            edge("subjectTo", "50(8.1)",
                 "subject to subsections (3) and 50(8.1)"),
        ],
        amounts=[("26 weeks certificate period in paragraph (1)(a)", 26, 1)],
    ),
    rule(
        "EIA-152.06-4", "152.06(4)", "152.06", "definition", ACT,
        "Shorter prescribed period: if a shorter period is "
        "prescribed for this section, (a) the subsection (1) "
        "certificate must state a significant risk of death within "
        "that period, and (b) that period applies for subparagraph "
        "(3)(b)(iii).",
        "If a shorter period is prescribed for the purposes of "
        "this section, (a) the certificate referred to in "
        "subsection (1) must state that the family member has a "
        "serious medical condition with a significant risk of "
        "death within that period; and (b) that period applies "
        "for the purposes of subparagraph (3)(b)(iii)",
        def_links=["EIA-152.06-3"],
    ),
    rule(
        "EIA-152.06-5", "152.06(5)", "152.06", "applicationGate", ACT,
        "Exception to the early-claim start: subparagraph (3)(a)(ii) "
        "does not apply to a claim if (a) all benefits that may "
        "otherwise have been payable on the claim are already "
        "exhausted when the certificate is filed, (b) the "
        "subsection (3) period start has already been determined "
        "for the family member and filing would move it earlier, "
        "or (c) the claim is made in other circumstances set out "
        "in the regulations.",
        "Subparagraph (3)(a)(ii) does not apply to a claim if (a) "
        "at the time the certificate is filed with the Commission, "
        "all benefits that may otherwise have been payable in "
        "relation to that claim have already been exhausted",
        overrides=[
            edge("exception", "152.06(3)",
                 "Subparagraph (3)(a)(ii) does not apply to a claim if",
                 "The early-claim start in subparagraph (3)(a)(ii) "
                 "is switched off for the listed claims."),
        ],
        def_links=["EIA-152.06-3"],
    ),
    rule(
        "EIA-152.06-6", "152.06(6)", "152.06", "permission", SEP,
        "Waiting period deferral (compassionate care): a "
        "self-employed person claiming under this section may "
        "defer the waiting period until another claim in the same "
        "benefit period if (a) another claimant claimed under "
        "this section or section 23.1 for the same family member "
        "in the subsection (3) period and served or is serving "
        "the waiting period, (b) another claimant is claiming at "
        "the same time under either section and elects to serve "
        "it, or (c) the person or another such claimant meets the "
        "prescribed requirements (prose conditions marked debt).",
        "A self-employed person who makes a claim for benefits "
        "under this section may have their waiting period deferred "
        "until they make another claim for benefits in the same "
        "benefit period if (a) another claimant has made a claim "
        "for benefits under this section or section 23.1 in "
        "respect of the same family member during the period "
        "described in subsection (3) and that other claimant has "
        "served or is serving their waiting period in respect of "
        "that claim",
        conditions=[
            "One of the paragraph (a) to (c) grounds holds: "
            "another claimant served or is serving the waiting "
            "period, a concurrent claimant elects to serve it, or "
            "prescribed requirements are met",
        ],
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.06-7", "152.06(7)", "152.06", "definition", ACT,
        "Division of compassionate care weeks: if a self-employed "
        "person claims under this section and another person "
        "claims under this section or section 23.1 for the same "
        "family member, any remaining weeks payable under either "
        "section, up to 26 weeks, may be divided as they agree. If "
        "they cannot agree, the weeks are divided under the "
        "prescribed rules.",
        "any remaining weeks of benefits payable under this "
        "section, under section 23.1 or under both those sections, "
        "up to a maximum of 26 weeks, may be divided in the manner "
        "agreed to by the self-employed person and the other person",
        amounts=[("26 maximum divided compassionate care weeks", 26, 1)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.06-8", "152.06(8)", "152.06", "definition", ACT,
        "Maximum divisible compassionate care weeks: for greater "
        "certainty, where a self-employed person claims under this "
        "section and another person claims under section 23.1 for "
        "the same family member, the total weeks payable under "
        "both sections that may be divided may not exceed 26. The "
        "typed formula computes the combined divided weeks capped "
        "at 26.",
        "the total number of weeks of benefits payable under this "
        "section and section 23.1 that may be divided between "
        "them may not exceed 26 weeks",
        overrides=[
            edge("forGreaterCertainty", "152.06(7)",
                 "For greater certainty, if, in respect of the same "
                 "family member, a self-employed person makes a "
                 "claim for benefits under this section and another "
                 "person makes a claim for benefits under section 23.1",
                 "Clarifies the division rule in subsection (7) "
                 "for mixed Part VII.1 / Part I claims."),
        ],
        formula=lesser(add(var("claimant1Weeks"), var("claimant2Weeks")),
                       lit("26")),
        amounts=[("26 maximum combined divided compassionate care weeks", 26, 1)],
        def_links=["EIA-152.06-7", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.06-9", "152.06(9)", "152.06", "duty", COMM,
        "Provincial compassionate care offset: if benefits are "
        "payable for the reasons in this section and allowances, "
        "money or other benefits are payable under a provincial "
        "law for the same or substantially the same reasons, the "
        "benefits under this section shall be reduced or "
        "eliminated as prescribed (prose conditions marked debt).",
        "the benefits payable to the person under this section "
        "shall be reduced or eliminated as prescribed",
        conditions=[
            "Benefits are payable for the reasons set out in this section",
            "Allowances, money or other benefits are payable under "
            "a provincial law for the same or substantially the "
            "same reasons",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.061: BENEFITS FOR A CRITICALLY ILL CHILD
    # =====================================================================
    rule(
        "EIA-152.061-1", "152.061(1)", "152.061", "duty", COMM,
        "Critically ill child entitlement: subject to this Part, "
        "benefits are payable to a self-employed person who is a "
        "family member of a critically ill child, to care for or "
        "support that child, if a medical doctor or nurse "
        "practitioner has issued a certificate that (a) states the "
        "child is a critically ill child and requires the care or "
        "support of one or more family members, and (b) sets out "
        "the period the child requires that care or support. "
        "“critically ill child” and “family member” take their "
        "meanings from the regulations in this Part and are named "
        "gaps (prose conditions marked debt).",
        "Subject to this Part, benefits are payable to a "
        "self-employed person who is a family member of a "
        "critically ill child, in order to care for or support "
        "that child, if a medical doctor or nurse practitioner has "
        "issued a certificate that (a) states that the child is a "
        "critically ill child and requires the care or support of "
        "one or more of their family members",
        conditions=[
            "Subject to this Part",
            "The person is a family member of a critically ill child",
            "The claim is to care for or support that child",
            "A medical doctor or nurse practitioner certificate "
            "states the child is critically ill, needs family care "
            "or support, and sets out the period of that need",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.061-2", "152.061(2)", "152.061", "permission", ACT,
        "Prescribed practitioner (child): in the circumstances set "
        "out in the regulations, the subsection (1) certificate "
        "may be issued by a member of a prescribed class of "
        "medical practitioners.",
        "the certificate referred to in subsection (1) may be "
        "issued by a member of a prescribed class of medical "
        "practitioners",
    ),
    rule(
        "EIA-152.061-3", "152.061(3)", "152.061", "definition", ACT,
        "Critically ill child window: subject to section 152.14, "
        "benefits are payable for each week of unemployment in the "
        "period beginning on the first day of the week of the "
        "first qualifying certificate (or of the certified date "
        "for an earlier claim) and ending on the last day of the "
        "week in which benefits are exhausted, the child dies, or "
        "52 weeks from that first day expire.",
        "Subject to section 152.14, benefits under this section "
        "are payable for each week of unemployment in the period "
        "(a) that begins on the first day of the week in which "
        "either of the following falls: (i) the day on which the "
        "first certificate is issued in respect of the child that "
        "meets the requirements of subsection (1) and is filed "
        "with the Commission",
        overrides=[
            edge("subjectTo", "152.14(1)", "Subject to section 152.14",
                 "Yields to the 35-week critically ill child "
                 "maximum in s. 152.14(1)(e) and the combined "
                 "maximum in s. 152.14(5.1)."),
        ],
        amounts=[("52 weeks critically ill child window", 52, 1)],
        def_links=["EIA-152.01-4"],
    ),
    rule(
        "EIA-152.061-5", "152.061(5)", "152.061", "applicationGate", ACT,
        "Exception to the early-claim start (child): subparagraph "
        "(3)(a)(ii) does not apply to a claim if (a) all benefits "
        "that may otherwise have been payable on the claim are "
        "already exhausted when the certificate is filed, (b) the "
        "subsection (3) period start has already been determined "
        "and filing would move it earlier, or (c) the claim is "
        "made in other circumstances set out in the regulations. "
        "Subsections (4) and (7) of this section were repealed in "
        "2017 and are not encoded.",
        "Subparagraph (3)(a)(ii) does not apply to a claim if (a) "
        "at the time the certificate is filed with the Commission, "
        "all benefits that may otherwise have been payable in "
        "relation to that claim have already been exhausted",
        overrides=[
            edge("exception", "152.061(3)",
                 "Subparagraph (3)(a)(ii) does not apply to a claim if"),
        ],
        def_links=["EIA-152.061-3"],
    ),
    rule(
        "EIA-152.061-6", "152.061(6)", "152.061", "permission", SEP,
        "Waiting period deferral (critically ill child): a "
        "self-employed person claiming under this section may "
        "defer the waiting period until another claim in the same "
        "benefit period if (a) another claimant claimed under "
        "this section or section 23.2 for the same child in the "
        "subsection (3) period and served or is serving the "
        "waiting period, (b) another claimant is claiming at the "
        "same time under either section and elects to serve it, "
        "or (c) the person or another such claimant meets the "
        "prescribed requirements (prose conditions marked debt).",
        "A self-employed person who makes a claim for benefits "
        "under this section may have their waiting period deferred "
        "until they make another claim for benefits in the same "
        "benefit period if (a) another claimant has made a claim "
        "for benefits under this section or section 23.2 in "
        "respect of the same child during the period described in "
        "subsection (3) and that other claimant has served or is "
        "serving their waiting period in respect of that claim",
        conditions=[
            "One of the paragraph (a) to (c) grounds holds",
        ],
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.061-8", "152.061(8)", "152.061", "definition", ACT,
        "Division of critically ill child weeks: if a "
        "self-employed person claims under this section and "
        "another person claims under this section or section 23.2 "
        "for the same child, any remaining weeks payable under "
        "either section, up to 35 weeks, may be divided as they "
        "agree. If they cannot agree, the weeks are divided under "
        "the prescribed rules.",
        "any remaining weeks of benefits payable under this "
        "section, under section 23.2 or under both those sections, "
        "up to a maximum of 35 weeks, may be divided in the manner "
        "agreed to by the self-employed person and the other person",
        amounts=[("35 maximum divided critically ill child weeks", 35, 1)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.061-9", "152.061(9)", "152.061", "definition", ACT,
        "Maximum divisible critically ill child weeks: for greater "
        "certainty, where a self-employed person claims under this "
        "section and another person claims under section 23.2 for "
        "the same child, the total weeks payable under both "
        "sections that may be divided must not exceed 35. The "
        "typed formula computes the combined divided weeks capped "
        "at 35.",
        "the total number of weeks of benefits payable under this "
        "section and section 23.2 that may be divided between "
        "them must not exceed 35 weeks",
        overrides=[
            edge("forGreaterCertainty", "152.061(8)",
                 "For greater certainty, if, in respect of the same "
                 "child, a self-employed person makes a claim for "
                 "benefits under this section and another person "
                 "makes a claim for benefits under section 23.2"),
        ],
        formula=lesser(add(var("claimant1Weeks"), var("claimant2Weeks")),
                       lit("35")),
        amounts=[("35 maximum combined divided critically ill child weeks", 35, 1)],
        def_links=["EIA-152.061-8", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.061-10", "152.061(10)", "152.061", "prohibition", ACT,
        "No overlap with compassionate care (child): benefits "
        "under section 23.1 or 152.06 are not payable in respect "
        "of a child during the subsection (3) or 23.2(3) period "
        "established for that child.",
        "Benefits under section 23.1 or 152.06 are not payable in "
        "respect of a child during the period referred to in "
        "subsection (3) or 23.2(3) that is established in respect "
        "of that child",
        def_links=["EIA-152.061-3"],
    ),
    rule(
        "EIA-152.061-10-1", "152.061(10.1)", "152.061", "prohibition", ACT,
        "No critically ill adult benefits after child benefits: "
        "benefits under section 23.3 or 152.062 are not payable "
        "during the 52 weeks beginning on the first day of the "
        "week in paragraph (3)(a), in respect of a person who was "
        "a critically ill child, if benefits were paid for that "
        "person under this section.",
        "Benefits under section 23.3 or 152.062 are not payable "
        "during the period of 52 weeks that begins on the first "
        "day of the week referred to in paragraph (3)(a) in "
        "respect of a person who was a critically ill child if "
        "benefits were paid in respect of that person under this "
        "section",
        amounts=[("52 weeks critically ill adult exclusion after child benefits", 52, 1)],
        def_links=["EIA-152.061-3"],
    ),
    rule(
        "EIA-152.061-11", "152.061(11)", "152.061", "duty", COMM,
        "Provincial offset (critically ill child): when benefits "
        "are payable for the reasons in this section and "
        "allowances, money or other benefits are payable under a "
        "provincial law for the same or substantially the same "
        "reasons, the benefits under this section shall be reduced "
        "or eliminated as prescribed (prose conditions marked "
        "debt).",
        "the benefits payable to the person under this section "
        "shall be reduced or eliminated as prescribed",
        conditions=[
            "Benefits are payable for the reasons set out in this section",
            "Allowances, money or other benefits are payable under "
            "a provincial law for the same or substantially the "
            "same reasons",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.062: BENEFITS FOR A CRITICALLY ILL ADULT
    # =====================================================================
    rule(
        "EIA-152.062-1", "152.062(1)", "152.062", "duty", COMM,
        "Critically ill adult entitlement: subject to this Part, "
        "benefits are payable to a self-employed person who is a "
        "family member of a critically ill adult, to care for or "
        "support that adult, if a medical doctor or nurse "
        "practitioner has issued a certificate that (a) states the "
        "adult is a critically ill adult and requires the care or "
        "support of one or more family members, and (b) sets out "
        "the period the adult requires that care or support "
        "(prose conditions marked debt).",
        "Subject to this Part, benefits are payable to a "
        "self-employed person who is a family member of a "
        "critically ill adult, in order to care for or support "
        "that adult, if a medical doctor or nurse practitioner has "
        "issued a certificate that (a) states that the adult is a "
        "critically ill adult and requires the care or support of "
        "one or more of their family members",
        conditions=[
            "Subject to this Part",
            "The person is a family member of a critically ill adult",
            "The claim is to care for or support that adult",
            "A medical doctor or nurse practitioner certificate "
            "states the adult is critically ill, needs family care "
            "or support, and sets out the period of that need",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.062-2", "152.062(2)", "152.062", "permission", ACT,
        "Prescribed practitioner (adult): in the circumstances set "
        "out in the regulations, the subsection (1) certificate "
        "may be issued by a member of a prescribed class of "
        "medical practitioners.",
        "the certificate referred to in subsection (1) may be "
        "issued by a member of a prescribed class of medical "
        "practitioners",
    ),
    rule(
        "EIA-152.062-3", "152.062(3)", "152.062", "definition", ACT,
        "Critically ill adult window: subject to section 152.14, "
        "benefits are payable for each week of unemployment in the "
        "period beginning on the first day of the week of the "
        "first qualifying certificate (or of the certified date "
        "for an earlier claim) and ending on the last day of the "
        "week in which benefits are exhausted, the adult dies, or "
        "the 52 weeks after that first day expire.",
        "Subject to section 152.14, benefits under this section "
        "are payable for each week of unemployment in the period "
        "(a) that begins on the first day of the week in which "
        "either of the following falls: (i) the day on which the "
        "first certificate is issued in respect of the adult that "
        "meets the requirements of subsection (1) and is filed "
        "with the Commission",
        overrides=[
            edge("subjectTo", "152.14(1)", "Subject to section 152.14",
                 "Yields to the 15-week critically ill adult "
                 "maximum in s. 152.14(1)(f) and the combined "
                 "maximum in s. 152.14(5.2)."),
        ],
        amounts=[("52 weeks critically ill adult window", 52, 1)],
        def_links=["EIA-152.01-4"],
    ),
    rule(
        "EIA-152.062-4", "152.062(4)", "152.062", "applicationGate", ACT,
        "Exception to the early-claim start (adult): subparagraph "
        "(3)(a)(ii) does not apply to a claim if (a) all benefits "
        "that may otherwise have been payable on the claim are "
        "already exhausted when the certificate is filed, (b) the "
        "subsection (3) period start has already been determined "
        "and filing would move it earlier, or (c) the claim is "
        "made in other circumstances set out in the regulations.",
        "Subparagraph (3)(a)(ii) does not apply to a claim if (a) "
        "at the time the certificate is filed with the Commission, "
        "all benefits that may otherwise have been payable in "
        "relation to that claim have already been exhausted",
        overrides=[
            edge("exception", "152.062(3)",
                 "Subparagraph (3)(a)(ii) does not apply to a claim if"),
        ],
        def_links=["EIA-152.062-3"],
    ),
    rule(
        "EIA-152.062-5", "152.062(5)", "152.062", "permission", SEP,
        "Waiting period deferral (critically ill adult): a "
        "self-employed person claiming under this section may "
        "defer the waiting period until another claim in the same "
        "benefit period if (a) another claimant claimed under "
        "this section or section 23.3 for the same adult in the "
        "subsection (3) period and served or is serving the "
        "waiting period, (b) another claimant is claiming at the "
        "same time under either section and elects to serve it, "
        "or (c) the person or another such claimant meets the "
        "prescribed requirements (prose conditions marked debt).",
        "A self-employed person who makes a claim for benefits "
        "under this section may have their waiting period deferred "
        "until they make another claim for benefits in the same "
        "benefit period if (a) another claimant has made a claim "
        "for benefits under this section or section 23.3 in "
        "respect of the same adult during the period described in "
        "subsection (3) and that other claimant has served or is "
        "serving their waiting period in respect of that claim",
        conditions=[
            "One of the paragraph (a) to (c) grounds holds",
        ],
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.062-6", "152.062(6)", "152.062", "definition", ACT,
        "Division of critically ill adult weeks: if a "
        "self-employed person claims under this section and "
        "another person claims under this section or section 23.3 "
        "for the same adult, any remaining weeks payable under "
        "either section, up to 15 weeks, may be divided as they "
        "agree. If they cannot agree, the weeks are divided under "
        "the prescribed rules.",
        "any remaining weeks of benefits payable under this "
        "section, under section 23.3 or under both those sections, "
        "up to a maximum of 15 weeks, may be divided in the manner "
        "agreed to by the self-employed person and the other person",
        amounts=[("15 maximum divided critically ill adult weeks", 15, 1)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.062-7", "152.062(7)", "152.062", "definition", ACT,
        "Maximum divisible critically ill adult weeks: for greater "
        "certainty, where a self-employed person claims under this "
        "section and another person claims under section 23.3 for "
        "the same adult, the total weeks payable under both "
        "sections that may be divided must not exceed 15. The "
        "typed formula computes the combined divided weeks capped "
        "at 15.",
        "the total number of weeks of benefits payable under this "
        "section and section 23.3 that may be divided between "
        "them must not exceed 15 weeks",
        overrides=[
            edge("forGreaterCertainty", "152.062(6)",
                 "For greater certainty, if, in respect of the same "
                 "adult, a self-employed person makes a claim for "
                 "benefits under this section and another person "
                 "makes a claim for benefits under section 23.3"),
        ],
        formula=lesser(add(var("claimant1Weeks"), var("claimant2Weeks")),
                       lit("15")),
        amounts=[("15 maximum combined divided critically ill adult weeks", 15, 1)],
        def_links=["EIA-152.062-6", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.062-8", "152.062(8)", "152.062", "prohibition", ACT,
        "No overlap with compassionate care (adult): benefits "
        "under section 23.1 or 152.06 are not payable in respect "
        "of an adult during the subsection (3) or 23.3(3) period "
        "established for that adult.",
        "Benefits under section 23.1 or 152.06 are not payable in "
        "respect of an adult during the period referred to in "
        "subsection (3) or 23.3(3) that is established in respect "
        "of that adult",
        def_links=["EIA-152.062-3"],
    ),
    rule(
        "EIA-152.062-9", "152.062(9)", "152.062", "duty", COMM,
        "Provincial offset (critically ill adult): when benefits "
        "are payable for the reasons in this section and "
        "allowances, money or other benefits are payable under a "
        "provincial law for the same or substantially the same "
        "reasons, the benefits under this section shall be reduced "
        "or eliminated as prescribed (prose conditions marked "
        "debt).",
        "the benefits payable to the person under this section "
        "shall be reduced or eliminated as prescribed",
        conditions=[
            "Benefits are payable for the reasons set out in this section",
            "Allowances, money or other benefits are payable under "
            "a provincial law for the same or substantially the "
            "same reasons",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.07: QUALIFICATION AND VIOLATIONS
    # =====================================================================
    rule(
        "EIA-152.07-1", "152.07(1)", "152.07", "applicationGate", SEP,
        "Qualification requirements: a self-employed person "
        "qualifies for benefits if (a) at least 12 months (or a "
        "longer prescribed period) have expired since the day the "
        "person entered into the s. 152.02(1) agreement, (b) the "
        "agreement has not been terminated or deemed terminated, "
        "(c) the person has had an interruption of earnings from "
        "self-employment, and (d) the person had, in the "
        "qualifying period, self-employed earnings at least equal "
        "to the threshold: without a violation in the 260 weeks "
        "before the initial claim, $5,000 (benefit period "
        "beginning January 3 to September 25, 2021), $5,289 "
        "(September 26, 2021 to September 24, 2022), or in any "
        "other case $6,000 or the amount fixed or determined under "
        "the regulations (s. 152.33(c) sets a $6,000 floor); with "
        "a violation, that amount multiplied by 1.25 (minor), 1.5 "
        "(serious), 1.75 (very serious) or 2 (subsequent), or the "
        "prescribed multiplier. The multiplier branch is a choice "
        "among four values or a prescribed value and stays in "
        "prose; the statement says so (prose conditions marked "
        "debt).",
        "A self-employed person qualifies for benefits if (a) at "
        "least 12 months have expired since the day on which the "
        "person entered into an agreement referred to in "
        "subsection 152.02(1) with the Commission",
        conditions=[
            "At least 12 months, or a longer prescribed period, "
            "have expired since the agreement was entered into",
            "The agreement has not been terminated or deemed to "
            "have been terminated",
            "The person has had an interruption of earnings from "
            "self-employment",
            "Self-employed earnings in the qualifying period meet "
            "the paragraph (d) threshold for the person's case",
        ],
        overrides=[
            edge("notwithstanding",
                 "the amount fixed or determined in accordance with the regulations",
                 "despite any amount fixed or determined in "
                 "accordance with the regulations for that "
                 "qualifying period",
                 "The $5,000 (clause (A)) and $5,289 (clause (B)) "
                 "thresholds apply despite the regulation amount "
                 "for the qualifying period; the phrase occurs in "
                 "both clauses with the same words."),
        ],
        amounts=[
            ("12 months minimum since entering the agreement", 12, 1),
            ("260 weeks violation look-back before the initial claim", 260, 1),
            ("$5,000 threshold, benefit period beginning Jan 3 to Sep 25, 2021", 5000, 1),
            ("$5,289 threshold, benefit period beginning Sep 26, 2021 to Sep 24, 2022", 5289, 1),
            ("$6,000 threshold in any other case", 6000, 1),
            ("1.25 multiplier for a minor violation", 5, 4),
            ("1.5 multiplier for a serious violation", 3, 2),
            ("1.75 multiplier for a very serious violation", 7, 4),
            ("2 multiplier for a subsequent violation", 2, 1),
        ],
        def_links=["EIA-152.01-QP", "EIA-152.01-SEP", "EIA-152.01-2",
                   "EIA-152.01-ICB"],
    ),
    rule(
        "EIA-152.07-2", "152.07(2)", "152.07", "definition", ACT,
        "Accumulating a violation: a self-employed person "
        "accumulates a violation if the Commission issues a notice "
        "of violation where (a) one or more penalties are imposed "
        "under section 38, or under section 41.1 for acts or "
        "omissions in section 38, (b) the person is found guilty "
        "of offences under section 135 or 136 for those acts or "
        "omissions, or (c) the person is found guilty of Criminal "
        "Code offences for acts or omissions relating to the "
        "application of this Act. Sections 38, 41.1, 135 and 136 "
        "sit outside this Part and are named gaps.",
        "A self-employed person accumulates a violation if in any "
        "of the following circumstances the Commission issues a "
        "notice of violation to the person: (a) one or more "
        "penalties are imposed on the person under section 38, or "
        "under section 41.1 as a result of acts or omissions "
        "mentioned in section 38",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.07-3", "152.07(3)", "152.07", "definition", ACT,
        "Value of a violation: the total of (a) the amount of the "
        "overpayment of benefits under this Part resulting from "
        "the acts or omissions on which the violation is based, "
        "and (b) if the person is disentitled from benefits under "
        "this Part, or the act or omission relates to the "
        "subsection (1) qualification requirements, the amount "
        "determined under subsection (4) by multiplying the "
        "person's weekly rate of benefits by the average number "
        "of weeks of benefits under this Part, as determined "
        "under the regulations (s. 152.33(d)). The multiplication "
        "is recorded in prose because the average number of weeks "
        "is a regulation-determined input and the product is only "
        "one branch of the value; the statement says so.",
        "The value of a violation is the total of (a) the amount "
        "of the overpayment of benefits under this Part resulting "
        "from the acts or omissions on which the violation is "
        "based, and (b) if the self-employed person is "
        "disentitled from receiving benefits under this Part, or "
        "the act or omission on which the violation is based "
        "relates to qualification requirements under subsection "
        "(1), the amount determined, subject to subsection (4), "
        "by multiplying the self-employed person’s weekly rate of "
        "benefits by the average number of weeks of benefits under "
        "this Part, as determined under the regulations",
        overrides=[
            edge("subjectTo", "152.07(4)",
                 "the amount determined, subject to subsection (4), "
                 "by multiplying"),
        ],
        def_links=["EIA-152.01-DIS", "EIA-152.07-2", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.07-4", "152.07(4)", "152.07", "definition", ACT,
        "Cap on violation value: the maximum amount determined "
        "under paragraph (3)(b) is the amount of benefits that "
        "could have been paid to the self-employed person if they "
        "had not been disentitled or had met the subsection (1) "
        "qualification requirements.",
        "The maximum amount to be determined under paragraph "
        "(3)(b) is the amount of benefits that could have been "
        "paid to the self-employed person if they had not been "
        "disentitled or had met the qualification requirements "
        "under subsection (1)",
        def_links=["EIA-152.07-3", "EIA-152.01-DIS", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.07-5", "152.07(5)", "152.07", "definition", ACT,
        "Classification of violations: except for violations for "
        "which a warning was imposed, each violation is classified "
        "by value: less than $1,000 minor; $1,000 or more but less "
        "than $5,000 serious; $5,000 or more very serious. A "
        "violation whose notice is issued within 260 weeks after "
        "the person accumulates another violation is a subsequent "
        "violation, even if its acts or omissions came first.",
        "each violation is classified as a minor, serious, very "
        "serious or subsequent violation as follows: (a) if the "
        "value of the violation is (i) less than $1,000, it is a "
        "minor violation, (ii) $1,000 or more, but less than "
        "$5,000, it is a serious violation, or (iii) $5,000 or "
        "more, it is a very serious violation",
        amounts=[
            ("$1,000 lower bound of a serious violation", 1000, 1),
            ("$5,000 lower bound of a very serious violation", 5000, 1),
            ("260 weeks window for a subsequent violation", 260, 1),
        ],
        def_links=["EIA-152.07-3"],
    ),
    rule(
        "EIA-152.07-6", "152.07(6)", "152.07", "definition", ACT,
        "Deemed violation: a violation accumulated under section "
        "7.1 is deemed to be a violation accumulated under this "
        "section on the day the notice of violation was given. "
        "Section 7.1 sits in Part I and is a named gap.",
        "A violation accumulated by an individual under section "
        "7.1 is deemed to be a violation accumulated by the "
        "individual under this section on the day on which the "
        "notice of violation was given to the individual",
        overrides=[
            edge("deeming", "a violation under section 7.1",
                 "A violation accumulated by an individual under "
                 "section 7.1 is deemed to be a violation "
                 "accumulated by the individual under this section"),
        ],
        def_links=["EIA-152.07-2"],
    ),
    rule(
        "EIA-152.07-7", "152.07(7)", "152.07", "definition", ACT,
        "Two-claim limit: a violation may not be taken into "
        "account under paragraph (1)(d) in more than two initial "
        "claims by an individual for benefits under this Act if "
        "the individual qualified for benefits in each of those "
        "two claims, taking the violation into account.",
        "A violation may not be taken into account under "
        "paragraph (1)(d) in more than two initial claims by an "
        "individual for benefits under this Act if the individual "
        "who accumulated the violation qualified for benefits in "
        "each of those two initial claims",
        amounts=[("two initial claims maximum for one violation", 2, 1)],
        def_links=["EIA-152.01-ICB"],
    ),
    # =====================================================================
    # SECTION 152.08: QUALIFYING PERIOD
    # =====================================================================
    rule(
        "EIA-152.08-1", "152.08(1)", "152.08", "definition", ACT,
        "Qualifying period: the qualifying period of a "
        "self-employed person is the year immediately before the "
        "year during which their benefit period begins (the "
        "calendar year before the claim year).",
        "The qualifying period of a self-employed person is the "
        "year immediately before the year during which their "
        "benefit period begins",
        def_links=["EIA-152.01-QP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.08-2", "152.08(2)", "152.08", "prohibition", ACT,
        "Earnings counted once: a self-employed person's "
        "self-employed earnings during a qualifying period may not "
        "be taken into account for more than one initial claim "
        "for benefits.",
        "A self-employed person’s self-employed earnings during a "
        "qualifying period may not be taken into account in "
        "respect of more than one initial claim for benefits",
        def_links=["EIA-152.01-2", "EIA-152.01-ICB", "EIA-152.08-1", "EIA-152.01-QP", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.09: ELECTION BETWEEN THIS PART AND PART I
    # =====================================================================
    rule(
        "EIA-152.09-1", "152.09(1)", "152.09", "duty", SEP,
        "One Part only: an individual who qualifies for benefits "
        "under this Part as a self-employed person and under Part "
        "I as an insured person may receive benefits under one "
        "Part only, and must, in the prescribed manner at the time "
        "of the initial claim, elect under which Part benefits "
        "are to be paid.",
        "the individual may receive benefits under one Part only "
        "and, to do so, the individual must, in the prescribed "
        "manner, at the time of making an initial claim for "
        "benefits, elect under which Part benefits are to be paid",
        def_links=["EIA-152.01-ICB", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.09-2", "152.09(2)", "152.09", "definition", ACT,
        "Effect of election: the election binds the individual for "
        "the initial claim for all benefits payable during the "
        "benefit period for any of: (a) pregnancy; (b) caring for "
        "new-born or adopted children; (c) a prescribed illness, "
        "injury or quarantine; (d) care or support of family "
        "members; (e) care or support of critically ill children; "
        "(f) care or support of critically ill adults.",
        "The election is binding on the individual in respect of "
        "the initial claim for all benefits payable, for any of "
        "the following reasons, during the benefit period "
        "established in relation to the initial claim: (a) "
        "pregnancy; (b) caring for one or more new-born children "
        "of the self-employed person",
        def_links=["EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.1: ESTABLISHMENT OF THE BENEFIT PERIOD
    # =====================================================================
    rule(
        "EIA-152.1-1", "152.1(1)", "152.1", "duty", COMM,
        "Establishment: when a self-employed person who qualifies "
        "under section 152.07 makes an initial claim for benefits, "
        "a benefit period shall be established and, once "
        "established, benefits are payable in accordance with this "
        "Part for each week of unemployment in the benefit period.",
        "When a self-employed person who qualifies under section "
        "152.07 makes an initial claim for benefits, a benefit "
        "period shall be established and, once it is established, "
        "benefits are payable to the person in accordance with "
        "this Part for each week of unemployment that falls in "
        "the benefit period",
        def_links=["EIA-152.01-ICB", "EIA-152.01-4", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.1-2", "152.1(2)", "152.1", "prohibition", COMM,
        "Conditions for establishment: no benefit period is to be "
        "established unless (a) the person makes an initial claim "
        "in accordance with section 50 and the regulations and "
        "proves qualification, and (b) the person supplies the "
        "information the Commission directs or requires, "
        "including employment circumstances and the circumstances "
        "of any interruption of earnings. Section 50 sits in Part "
        "I and is a named gap.",
        "No benefit period is to be established for a "
        "self-employed person unless (a) the person makes an "
        "initial claim for benefits in accordance with section 50 "
        "and the regulations and proves that the person is "
        "qualified to receive benefits",
        def_links=["EIA-152.01-ICB", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.11: THE BENEFIT PERIOD
    # =====================================================================
    rule(
        "EIA-152.11-1", "152.11(1)", "152.11", "definition", ACT,
        "Beginning of benefit period: a benefit period begins on "
        "the later of (a) the Sunday of the week in which the "
        "interruption of earnings occurs, and (b) the Sunday of "
        "the week in which the initial claim for benefits is made.",
        "A benefit period begins on the later of (a) the Sunday "
        "of the week in which the interruption of earnings "
        "occurs, and (b) the Sunday of the week in which the "
        "initial claim for benefits is made",
        def_links=["EIA-152.01-ICB"],
    ),
    rule(
        "EIA-152.11-2", "152.11(2)", "152.11", "definition", ACT,
        "Length of benefit period: 52 weeks, except as otherwise "
        "provided in subsections (11) to (19) (the extension "
        "subsections; (17) to (19) were repealed in 2012).",
        "The length of a benefit period is 52 weeks, except as "
        "otherwise provided in subsections (11) to (19)",
        overrides=[
            edge("exception", "152.11(11)",
                 "except as otherwise provided in subsections (11) to (19)",
                 "The extension subsections (11) to (16) displace "
                 "the 52-week length; the full note sits on this "
                 "first edge."),
            edge("exception", "152.11(12)",
                 "except as otherwise provided in subsections (11) to (19)"),
            edge("exception", "152.11(13)",
                 "except as otherwise provided in subsections (11) to (19)"),
            edge("exception", "152.11(14)",
                 "except as otherwise provided in subsections (11) to (19)"),
            edge("exception", "152.11(14.1)",
                 "except as otherwise provided in subsections (11) to (19)"),
            edge("exception", "152.11(15)",
                 "except as otherwise provided in subsections (11) to (19)"),
            edge("exception", "152.11(16)",
                 "except as otherwise provided in subsections (11) to (19)"),
        ],
        amounts=[("52 weeks standard benefit period length", 52, 1)],
    ),
    rule(
        "EIA-152.11-3", "152.11(3)", "152.11", "prohibition", ACT,
        "Prior benefit period: subject to any change or "
        "cancellation of a benefit period under this section, a "
        "benefit period shall not be established if a prior "
        "benefit period has not ended.",
        "Subject to any change or cancellation of a benefit "
        "period under this section, a benefit period shall not be "
        "established for a self-employed person if a prior benefit "
        "period has not ended",
        overrides=[
            edge("subjectTo", "152.11(7)",
                 "Subject to any change or cancellation of a "
                 "benefit period under this section",
                 "The cancellation power in subsection (7) is the "
                 "change this bar yields to."),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-4", "152.11(4)", "152.11", "definition", ACT,
        "Late initial claim: an initial claim made after the day "
        "the person first qualified is regarded as made on an "
        "earlier day if the person shows they qualified on the "
        "earlier day and there was good cause for the delay "
        "throughout the period from the earlier day to the claim "
        "day.",
        "An initial claim for benefits made after the day on "
        "which the self-employed person first qualified to make "
        "the claim shall be regarded as having been made on an "
        "earlier day if the self-employed person shows that they "
        "qualified to receive benefits on the earlier day and "
        "that there was good cause for the delay throughout the "
        "period",
        overrides=[
            edge("deeming", "the initial claim",
                 "shall be regarded as having been made on an "
                 "earlier day",
                 "The late claim is treated as made on the earlier "
                 "day when qualification and good cause are shown."),
        ],
        def_links=["EIA-152.01-ICB", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-5", "152.11(5)", "152.11", "definition", ACT,
        "Other late claims: a claim other than an initial claim, "
        "made after the prescribed time, is regarded as made on "
        "an earlier day if the person shows good cause for the "
        "delay throughout the period from the earlier day to the "
        "claim day.",
        "A claim for benefits, other than an initial claim for "
        "benefits, made after the time prescribed for making the "
        "claim shall be regarded as having been made on an "
        "earlier day if the self-employed person shows that there "
        "was good cause for the delay throughout the period",
        overrides=[
            edge("deeming", "the claim",
                 "shall be regarded as having been made on an "
                 "earlier day"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-5-1", "152.11(5.1)", "152.11", "definition", ACT,
        "Good cause tied to the 2021 threshold: for subsections "
        "(4) and (5), the fact that, but for clause "
        "152.07(1)(d)(i)(A) (the $5,000 threshold for benefit "
        "periods beginning in 2021), the claimant would not have "
        "qualified is good cause for a delay in claiming those "
        "benefits.",
        "the fact that, but for clause 152.07(1)(d)(i)(A), the "
        "claimant would not have qualified to receive benefits is "
        "good cause for a delay in making a claim for those "
        "benefits",
        def_links=["EIA-152.11-4", "EIA-152.11-5"],
    ),
    rule(
        "EIA-152.11-6", "152.11(6)", "152.11", "applicationGate", ACT,
        "No antedating for compassionate care claims: a section "
        "152.06 claim for a family member is not regarded as made "
        "on an earlier day under subsection (4) or (5) if (a) all "
        "benefits that may otherwise have been payable are already "
        "exhausted when the claim is made, (b) the s. 152.06(3) "
        "period start has already been determined and the claim "
        "would move it earlier, or (c) the claim is made in other "
        "circumstances set out in the regulations.",
        "A claim for benefits referred to in section 152.06 with "
        "respect to a family member shall not be regarded as "
        "having been made on an earlier day under subsection (4) "
        "or (5) if (a) at the time the claim is made, all benefits "
        "that may otherwise have been payable in relation to that "
        "claim have already been exhausted",
        overrides=[
            edge("exception", "152.11(4)",
                 "shall not be regarded as having been made on an "
                 "earlier day under subsection (4) or (5) if",
                 "The antedating rules in subsections (4) and (5) "
                 "are switched off for these s. 152.06 claims; the "
                 "full note sits on this first edge."),
            edge("exception", "152.11(5)",
                 "shall not be regarded as having been made on an "
                 "earlier day under subsection (4) or (5) if"),
        ],
    ),
    rule(
        "EIA-152.11-6-1", "152.11(6.1)", "152.11", "applicationGate", ACT,
        "No antedating for critically ill child claims: a section "
        "152.061 claim for a child must not be regarded as made on "
        "an earlier day under subsection (4) or (5) in the same "
        "three cases as subsection (6) (benefits exhausted, period "
        "start already determined, prescribed circumstances).",
        "A claim for benefits referred to in section 152.061 with "
        "respect to a critically ill child must not be regarded as "
        "having been made on an earlier day under subsection (4) "
        "or (5) if (a) at the time the claim is made, all benefits "
        "that may otherwise have been payable in relation to that "
        "claim have already been exhausted",
        overrides=[
            edge("exception", "152.11(4)",
                 "must not be regarded as having been made on an "
                 "earlier day under subsection (4) or (5) if"),
            edge("exception", "152.11(5)",
                 "must not be regarded as having been made on an "
                 "earlier day under subsection (4) or (5) if"),
        ],
    ),
    rule(
        "EIA-152.11-6-2", "152.11(6.2)", "152.11", "applicationGate", ACT,
        "No antedating for critically ill adult claims: a section "
        "152.062 claim for an adult must not be regarded as made "
        "on an earlier day under subsection (4) or (5) in the same "
        "three cases as subsection (6).",
        "A claim for benefits referred to in section 152.062 with "
        "respect to a critically ill adult must not be regarded "
        "as having been made on an earlier day under subsection "
        "(4) or (5) if (a) at the time the claim is made, all "
        "benefits that may otherwise have been payable in "
        "relation to that claim have already been exhausted",
        overrides=[
            edge("exception", "152.11(4)",
                 "must not be regarded as having been made on an "
                 "earlier day under subsection (4) or (5) if"),
            edge("exception", "152.11(5)",
                 "must not be regarded as having been made on an "
                 "earlier day under subsection (4) or (5) if"),
        ],
    ),
    rule(
        "EIA-152.11-7", "152.11(7)", "152.11", "power", COMM,
        "Cancelling a benefit period: once a benefit period is "
        "established, the Commission may (a) cancel it if it has "
        "ended and no benefits were paid or payable during it, or "
        "(b) whether or not it has ended, cancel at the person's "
        "request the portion immediately before the first week "
        "benefits were paid or payable, if the person establishes "
        "a new benefit period under this Part (or under Part I as "
        "an insured person) beginning that first week and shows "
        "good cause for the delay in requesting throughout the "
        "period.",
        "the Commission may (a) cancel the benefit period if it "
        "has ended and no benefits were paid or payable during "
        "the period; or (b) whether or not the period has ended, "
        "cancel at the request of the self-employed person that "
        "portion of the benefit period immediately before the "
        "first week for which benefits were paid or payable",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-8", "152.11(8)", "152.11", "definition", ACT,
        "Effect of cancellation: a cancelled benefit period or "
        "portion of a benefit period is deemed never to have begun.",
        "A cancelled benefit period or portion of a benefit "
        "period is deemed never to have begun",
        overrides=[
            edge("deeming", "the cancelled benefit period",
                 "is deemed never to have begun"),
        ],
    ),
    rule(
        "EIA-152.11-9", "152.11(9)", "152.11", "definition", ACT,
        "End of benefit period: a benefit period ends when the "
        "first of these occurs: (a) no further benefits are "
        "payable, including because the s. 152.14 maximum weeks "
        "have been paid; (b) the period would otherwise end under "
        "this section; or (c) the person requests the period end, "
        "makes a new initial claim, and qualifies under this Part "
        "or under Part I as an insured person.",
        "A benefit period ends when any of the following first "
        "occurs: (a) no further benefits are payable to the "
        "self-employed person in their benefit period, including "
        "for the reason that benefits have been paid for the "
        "maximum number of weeks for which benefits may be paid "
        "under section 152.14",
        def_links=["EIA-152.01-ICB", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-10", "152.11(10)", "152.11", "definition", ACT,
        "Late end requests: whether or not the benefit period has "
        "ended, a paragraph (9)(c) request is regarded as made on "
        "an earlier day if the person shows good cause for the "
        "delay throughout the period from the earlier day to the "
        "request day.",
        "a request under paragraph (9)(c) shall be regarded as "
        "having been made on an earlier day if the self-employed "
        "person shows that there was good cause for the delay "
        "throughout the period that begins on the earlier day and "
        "ends on the day on which the request was made",
        overrides=[
            edge("deeming", "the request",
                 "shall be regarded as having been made on an "
                 "earlier day"),
        ],
        def_links=["EIA-152.11-9", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-11", "152.11(11)", "152.11", "definition", ACT,
        "Extension for non-entitlement weeks: the benefit period "
        "is extended by the aggregate of any weeks in it for which "
        "the person proves, as the Commission directs, that they "
        "were not entitled to benefits because they were (a) "
        "confined in a jail, penitentiary or similar institution "
        "and not found guilty of the offence for which they were "
        "held or any other offence from the same transaction, "
        "(b) in receipt of severance earnings from a former "
        "employer, (c) in receipt of workers’ compensation for an "
        "illness or injury, or (d) in receipt of provincial-law "
        "payments for ceasing work because continuing would "
        "endanger the person, her unborn child or a child she was "
        "breast-feeding.",
        "A self-employed person’s benefit period is extended by "
        "the aggregate of any weeks during the benefit period for "
        "which the self-employed person proves, in the manner "
        "that the Commission may direct, that they were not "
        "entitled to benefits because they were (a) confined in a "
        "jail, penitentiary or other similar institution",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-12", "152.11(12)", "152.11", "definition", ACT,
        "Further extension: the benefit period is extended by the "
        "aggregate of any weeks during a subsection (11) extension "
        "for which the person proves non-entitlement for a "
        "subsection (11) reason.",
        "A self-employed person’s benefit period is extended by "
        "the aggregate of any weeks during an extension of a "
        "benefit period under subsection (11) for which the "
        "self-employed person proves, in the manner that the "
        "Commission may direct, that they were not entitled to "
        "benefits because of a reason specified in that subsection",
        def_links=["EIA-152.11-11", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-13", "152.11(13)", "152.11", "definition", ACT,
        "Extension, child in hospital: if the child referred to in "
        "subsection 152.05(1) is hospitalized during the "
        "s. 152.05(2) period, the benefit period is extended by "
        "the number of weeks of hospitalization.",
        "the benefit period is extended by the number of weeks "
        "during which the child or children are hospitalized",
        def_links=["EIA-152.05-3"],
    ),
    rule(
        "EIA-152.11-14", "152.11(14)", "152.11", "definition", ACT,
        "Extension for combined reasons: if benefits were paid for "
        "more than one of the reasons in paragraphs 152.14(1)(a) "
        "to (f), at least one was paid for fewer than its "
        "applicable maximum, and the maximum total weeks for those "
        "reasons is greater than 50, the benefit period is "
        "extended so the benefits may be paid up to that maximum "
        "total.",
        "the benefit period is extended so that those benefits "
        "may be paid up to that maximum total number of weeks",
        amounts=[("50 weeks combined maximum threshold for the extension", 50, 1)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-14-1", "152.11(14.1)", "152.11", "definition", ACT,
        "Extension, extended parental only: if no benefits were "
        "paid for any reason in paragraph 152.14(1)(a), (c), (d), "
        "(e) or (f) and benefits were paid for the paragraph (b) "
        "reason under the subparagraph (ii) (extended) maximum, "
        "the benefit period is extended by 26 weeks so benefits "
        "may be paid up to that maximum.",
        "the benefit period is extended by 26 weeks so that "
        "benefits may be paid up to that maximum number of weeks",
        amounts=[("26 weeks benefit period extension, extended parental only", 26, 1)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.11-15", "152.11(15)", "152.11", "definition", ACT,
        "Maximum extension: an extension under one or more of "
        "subsections (11) to (14.1) must not result in a benefit "
        "period of more than 104 weeks. Subsections (17) to (19) "
        "were repealed in 2012 and are not encoded.",
        "An extension under one or more of subsections (11) to "
        "(14.1) must not result in a benefit period of more than "
        "104 weeks",
        amounts=[("104 weeks maximum extended benefit period", 104, 1)],
        def_links=["EIA-152.11-11"],
    ),
    rule(
        "EIA-152.11-16", "152.11(16)", "152.11", "definition", ACT,
        "Maximum extension under subsection (14): subject to "
        "subsection (15), unless the period is also extended under "
        "any of subsections (11) to (13), a subsection (14) "
        "extension must not make the benefit period longer than "
        "two weeks plus the total of the s. 152.14(1) maximum "
        "weeks for each benefit paid for a paragraph (a) to (f) "
        "reason before the extension.",
        "Subject to subsection (15), unless the benefit period is "
        "also extended under any of subsections (11) to (13), an "
        "extension under subsection (14) must not result in a "
        "benefit period of more than the sum of two weeks and the "
        "total of the maximum number of weeks established under "
        "subsection 152.14(1)",
        overrides=[
            edge("subjectTo", "152.11(15)", "Subject to subsection (15)"),
        ],
        amounts=[("two weeks added to the combined maximums cap", 2, 1)],
        def_links=["EIA-152.11-14", "EIA-152.11-15", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTIONS 152.12 AND 152.13: DECISION AND PAYMENT
    # =====================================================================
    rule(
        "EIA-152.12", "152.12", "152.12", "duty", COMM,
        "Notification: on receiving an initial claim for benefits, "
        "the Commission shall decide whether the self-employed "
        "person is qualified to receive benefits and notify the "
        "person of its decision.",
        "the Commission shall decide whether the self-employed "
        "person is qualified to receive benefits and notify the "
        "person of its decision",
        def_links=["EIA-152.01-ICB", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.13", "152.13", "152.13", "duty", COMM,
        "Benefits payable: if a benefit period has been "
        "established, benefits may be paid for each week of "
        "unemployment in the benefit period, subject to the "
        "maximums established by section 152.14.",
        "benefits may be paid to the person for each week of "
        "unemployment that falls in the benefit period, subject "
        "to the maximums established by section 152.14",
        overrides=[
            edge("subjectTo", "152.14(1)",
                 "subject to the maximums established by section 152.14"),
        ],
        def_links=["EIA-152.01-4", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.14: MAXIMUM WEEKS
    # =====================================================================
    rule(
        "EIA-152.14-1", "152.14(1)", "152.14", "definition", ACT,
        "Maximum weeks in a benefit period under this Part: "
        "(a) pregnancy 15; (b) parental care, per the s. 152.05 "
        "election, 35 (standard) or 61 (extended); (c) prescribed "
        "illness, injury or quarantine 26; (d) care or support of "
        "family members under s. 152.06, 26; (e) care or support "
        "of critically ill children under s. 152.061, 35; "
        "(f) care or support of critically ill adults under "
        "s. 152.062, 15.",
        "The maximum number of weeks for which benefits under "
        "this Part may be paid in a benefit period to a "
        "self-employed person (a) because of pregnancy is 15; "
        "(b) because the self-employed person is caring for one "
        "or more new-born children of the self-employed person, "
        "or one or more children placed with the self-employed "
        "person for the purpose of adoption is, in accordance "
        "with the election under section 152.05, (i) 35, or (ii) "
        "61; (c) because of a prescribed illness, injury or "
        "quarantine is 26",
        amounts=[
            ("15 maximum maternity weeks, paragraph (a)", 15, 1),
            ("35 maximum standard parental weeks, subparagraph (b)(i)", 35, 1),
            ("61 maximum extended parental weeks, subparagraph (b)(ii)", 61, 1),
            ("26 maximum sickness weeks, paragraph (c)", 26, 1),
            ("26 maximum compassionate care weeks, paragraph (d)", 26, 1),
            ("35 maximum critically ill child weeks, paragraph (e)", 35, 1),
            ("15 maximum critically ill adult weeks, paragraph (f)", 15, 1),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.14-2", "152.14(2)", "152.14", "definition", ACT,
        "Per-event maximums: (a) 15 weeks for a single pregnancy; "
        "(b) for care of one or more new-born or adopted children "
        "from a single pregnancy or placement, 35 weeks (or 40 if "
        "the weeks are divided under section 152.05) under the "
        "standard election, or 61 weeks (or 69 if divided) under "
        "the extended election.",
        "The maximum number of weeks for which benefits under "
        "this Part may be paid (a) for a single pregnancy is 15; "
        "and (b) for the care of one or more new-born or adopted "
        "children as a result of a single pregnancy or placement "
        "is, (i) if the maximum number of weeks that has been "
        "elected under subsection 152.05(1.1) is established "
        "under subparagraph (1)(b)(i), 35 or, if the weeks for "
        "which benefits may be paid are divided in accordance "
        "with section 152.05, 40",
        amounts=[
            ("15 maximum weeks for a single pregnancy", 15, 1),
            ("35 maximum single-claimant standard parental weeks", 35, 1),
            ("40 maximum shared standard parental weeks", 40, 1),
            ("61 maximum single-claimant extended parental weeks", 61, 1),
            ("69 maximum shared extended parental weeks", 69, 1),
        ],
        def_links=["EIA-152.05-12"],
    ),
    rule(
        "EIA-152.14-3", "152.14(3)", "152.14", "definition", ACT,
        "Adoption placements: the placement with a self-employed "
        "person, at the same or substantially the same time, of "
        "two or more children for adoption is to be regarded as a "
        "single placement of a child or children for adoption.",
        "the placement with a self-employed person, at the same "
        "or substantially the same time, of two or more children "
        "for the purpose of adoption is to be regarded as a "
        "single placement of a child or children for the purpose "
        "of adoption",
        overrides=[
            edge("deeming", "two or more simultaneous adoption placements",
                 "is to be regarded as a single placement of a "
                 "child or children for the purpose of adoption"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.14-4", "152.14(4)", "152.14", "definition", ACT,
        "Combined Part VII.1 / Part I parental maximum: if claims "
        "are made under this Part and under section 23 for the "
        "same child or children, the maximum weeks payable under "
        "the Act for that child are (a) 35 (or 40 if divided) "
        "under the standard election, or (b) 61 (or 69 if divided) "
        "under the extended election.",
        "the maximum number of weeks of benefits payable under "
        "this Act in respect of the child or children is, (a) if "
        "the maximum number of weeks that has been elected under "
        "subsection 152.05(1.1) is established under subparagraph "
        "(1)(b)(i), 35 or, if the weeks for which benefits may be "
        "paid are divided in accordance with section 152.05, 40",
        amounts=[
            ("35 combined standard parental weeks, single claimant", 35, 1),
            ("40 combined standard parental weeks, divided", 40, 1),
            ("61 combined extended parental weeks, single claimant", 61, 1),
            ("69 combined extended parental weeks, divided", 69, 1),
        ],
    ),
    rule(
        "EIA-152.14-5", "152.14(5)", "152.14", "definition", ACT,
        "Combined compassionate care maximum: even if more than "
        "one claim is made under the Act (at least one under "
        "section 152.06) or more than one certificate is issued "
        "(at least one for section 152.06) for the same reason and "
        "family member, the maximum payable under the Act for that "
        "family member is 26 weeks in the 52-week period beginning "
        "on the first day of the week in paragraph 152.06(3)(a).",
        "Even if more than one claim is made under this Act, at "
        "least one of which is made under section 152.06 — or "
        "even if more than one certificate is issued for the "
        "purposes of this Act, at least one of which is issued "
        "for the purposes of section 152.06 — for the same reason "
        "and in respect of the same family member, the maximum "
        "number of weeks of benefits payable under this Act in "
        "respect of that family member is 26 weeks during the "
        "period of 52 weeks",
        overrides=[
            edge("notwithstanding", "152.06(1)",
                 "Even if more than one claim is made under this "
                 "Act, at least one of which is made under section "
                 "152.06",
                 "Caps combined compassionate care claims across "
                 "Part I and Part VII.1 at 26 weeks in 52 weeks."),
            edge("notwithstanding", "23.1(2)",
                 "Even if more than one claim is made under this "
                 "Act, at least one of which is made under section "
                 "152.06"),
        ],
        amounts=[
            ("26 maximum compassionate care weeks per family member", 26, 1),
            ("52 weeks compassionate care window", 52, 1),
        ],
        def_links=["EIA-152.06-3"],
    ),
    rule(
        "EIA-152.14-5-1", "152.14(5.1)", "152.14", "definition", ACT,
        "Combined critically ill child maximum: even if more than "
        "one claim is made under the Act (at least one under "
        "section 152.061) or more than one certificate is issued "
        "(at least one for section 152.061) for the same reason "
        "and child, the maximum payable under the Act for that "
        "child is 35 weeks in the 52-week period beginning on the "
        "first day of the week in paragraph 152.061(3)(a).",
        "Even if more than one claim is made under this Act, at "
        "least one of which is made under section 152.061 — or "
        "even if more than one certificate is issued for the "
        "purposes of this Act, at least one of which is issued "
        "for the purposes of section 152.061 — for the same "
        "reason and in respect of the same critically ill child, "
        "the maximum number of weeks of benefits payable under "
        "this Act in respect of that child is 35 weeks during the "
        "period of 52 weeks",
        overrides=[
            edge("notwithstanding", "152.061(1)",
                 "Even if more than one claim is made under this "
                 "Act, at least one of which is made under section "
                 "152.061"),
            edge("notwithstanding", "23.2(1)",
                 "Even if more than one claim is made under this "
                 "Act, at least one of which is made under section "
                 "152.061"),
        ],
        amounts=[
            ("35 maximum critically ill child weeks per child", 35, 1),
            ("52 weeks critically ill child window", 52, 1),
        ],
        def_links=["EIA-152.061-3"],
    ),
    rule(
        "EIA-152.14-5-2", "152.14(5.2)", "152.14", "definition", ACT,
        "Combined critically ill adult maximum: even if more than "
        "one claim is made under the Act (at least one under "
        "section 152.062) or more than one certificate is issued "
        "(at least one for section 152.062) for the same reason "
        "and adult, the maximum payable under the Act for that "
        "adult is 15 weeks in the 52-week period beginning on the "
        "first day of the week in paragraph 152.062(3)(a).",
        "Even if more than one claim is made under this Act, at "
        "least one of which is made under section 152.062 — or "
        "even if more than one certificate is issued for the "
        "purposes of this Act, at least one of which is issued "
        "for the purposes of section 152.062 — for the same "
        "reason and in respect of the same critically ill adult, "
        "the maximum number of weeks of benefits payable under "
        "this Act in respect of that adult is 15 weeks during the "
        "period of 52 weeks",
        overrides=[
            edge("notwithstanding", "152.062(1)",
                 "Even if more than one claim is made under this "
                 "Act, at least one of which is made under section "
                 "152.062"),
            edge("notwithstanding", "23.3(1)",
                 "Even if more than one claim is made under this "
                 "Act, at least one of which is made under section "
                 "152.062"),
        ],
        amounts=[
            ("15 maximum critically ill adult weeks per adult", 15, 1),
            ("52 weeks critically ill adult window", 52, 1),
        ],
        def_links=["EIA-152.062-3"],
    ),
    rule(
        "EIA-152.14-6", "152.14(6)", "152.14", "definition", ACT,
        "Shorter period applies: if a shorter period is prescribed "
        "for subsection 152.06(4), that shorter period applies for "
        "subsection (5).",
        "If a shorter period is prescribed for the purposes of "
        "subsection 152.06(4), then that shorter period applies "
        "for the purposes of subsection (5)",
        def_links=["EIA-152.06-4", "EIA-152.14-5"],
    ),
    rule(
        "EIA-152.14-7", "152.14(7)", "152.14", "prohibition", ACT,
        "After a shorter period expires: when a subsection (6) "
        "shorter period has expired for a family member, no "
        "further benefits are payable under section 152.06 for "
        "that family member until the minimum prescribed number "
        "of weeks has elapsed.",
        "no further benefits are payable under section 152.06 in "
        "respect of that family member until the minimum "
        "prescribed number of weeks has elapsed",
        def_links=["EIA-152.14-6"],
    ),
    rule(
        "EIA-152.14-8", "152.14(8)", "152.14", "definition", ACT,
        "Combined weeks cap: in a benefit period, the person may, "
        "subject to the applicable maximums, combine weeks of "
        "benefits for the subsection (1) reasons, but the maximum "
        "combined weeks is 50. If the benefit period is extended "
        "under subsection 152.11(14), the maximum combined weeks "
        "equals the maximum benefit period calculated under "
        "subsection 152.11(16) less two weeks.",
        "the maximum number of combined weeks is 50. However, if "
        "the benefit period is extended under subsection "
        "152.11(14), the maximum number of combined weeks equals "
        "the maximum number of weeks in the benefit period "
        "calculated under subsection 152.11(16) less two weeks",
        overrides=[
            edge("subjectTo", "152.14(1)",
                 "subject to the applicable maximums",
                 "Combination is subject to each reason's own "
                 "subsection (1) maximum."),
        ],
        amounts=[
            ("50 maximum combined weeks of benefits", 50, 1),
            ("two weeks subtracted from the extended combined cap", 2, 1),
        ],
        def_links=["EIA-152.14-1", "EIA-152.11-16", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTIONS 152.15 AND 152.151: WAITING PERIOD
    # =====================================================================
    rule(
        "EIA-152.15", "152.15", "152.15", "prohibition", SEP,
        "Waiting period: a self-employed person is not entitled "
        "to be paid benefits in a benefit period until, after the "
        "beginning of the benefit period, the person has served a "
        "waiting period of one week of unemployment for which "
        "benefits would otherwise be payable.",
        "A self-employed person is not entitled to be paid "
        "benefits in a benefit period until, after the beginning "
        "of the benefit period, the person has served a waiting "
        "period of one week of unemployment for which benefits "
        "would otherwise be payable",
        amounts=[("one week waiting period", 1, 1)],
        def_links=["EIA-152.01-WP", "EIA-152.01-4", "EIA-152.01-DIS", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.151-1", "152.151(1)", "152.151", "definition", ACT,
        "Deemed waiting-period week: for determining the waiting "
        "period, a week of unemployment is deemed to be a week for "
        "which benefits would otherwise be payable if, were it not "
        "the waiting period, the benefits payable for the week "
        "after the deductions in paragraphs (a) and (b) would be "
        "greater than zero: (a) the earnings over $50, if the "
        "weekly rate is less than $200; (b) the earnings over 25% "
        "of the weekly rate, if the rate is $200 or more. The "
        "greater-than-zero test is a comparison, not an amount "
        "computation, and stays in prose; the statement says so.",
        "a week of unemployment is deemed to be a week of "
        "unemployment for which benefits would otherwise be "
        "payable if — were the week not the waiting period — the "
        "amount of the benefits that would have been payable in "
        "that week after deducting the following would be greater "
        "than zero: (a) the amount of the earnings, if any, that "
        "is greater than $50, if the person’s rate of weekly "
        "benefits is less than $200",
        overrides=[
            edge("deeming", "the week of unemployment",
                 "a week of unemployment is deemed to be a week of "
                 "unemployment for which benefits would otherwise "
                 "be payable if"),
        ],
        amounts=[
            ("$50 earnings disregard where the weekly rate is under $200", 50, 1),
            ("$200 weekly rate dividing line", 200, 1),
            ("25 percent of the weekly rate as the earnings disregard", 25, 100),
        ],
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.151-2", "152.151(2)", "152.151", "definition", ACT,
        "References for subsection (1): (a) the subsection "
        "152.18(2) deduction is excluded when determining the "
        "benefits that would have been payable; (b) earnings means "
        "earnings as determined for subsection 152.18(2).",
        "in determining the amount of the benefits that would "
        "have been payable, the deduction referred to in "
        "subsection 152.18(2) is to be excluded; and (b) a "
        "reference to earnings means earnings as determined for "
        "the purpose of subsection 152.18(2)",
        def_links=["EIA-152.151-1"],
    ),
    # =====================================================================
    # SECTION 152.16: RATE OF WEEKLY BENEFITS
    # =====================================================================
    rule(
        "EIA-152.16-1", "152.16(1)", "152.16", "definition", ACT,
        "Rate of weekly benefits (standard): 55% of the result of "
        "dividing the aggregate of (a) the person's self-employed "
        "earnings for the qualifying period under s. 152.01(2) and "
        "(b) any insurable earnings from employment for the "
        "qualifying period (excluding prescribed insurable "
        "earnings) by 52. The typed formula takes the divided "
        "amount (aggregate / 52) as its input and applies the 55% "
        "rate; s. 152.16(2) caps the aggregate at the maximum "
        "yearly insurable earnings.",
        "The rate of weekly benefits payable to a self-employed "
        "person is 55% — or 33% for the weeks for which the "
        "self-employed person is paid benefits under section "
        "152.05 in the case where the applicable maximum number "
        "of weeks is established in subparagraph 152.14(1)(b)(ii) "
        "— of the result obtained by dividing the aggregate of "
        "the amounts referred to in the following paragraphs (a) "
        "and (b) by 52",
        formula=rate("55/100", var("weeklyEarningsAmount")),
        amounts=[
            ("55 percent standard rate of weekly benefits", 55, 100),
            ("52 weeks divisor for the aggregate", 52, 1),
        ],
        def_links=["EIA-152.01-2", "EIA-152.01-QP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.16-1E", "152.16(1)", "152.16", "definition", ACT,
        "Rate of weekly benefits (extended parental): 33% of the "
        "same divided aggregate, for the weeks the person is paid "
        "benefits under section 152.05 where the applicable "
        "maximum is established in subparagraph 152.14(1)(b)(ii). "
        "The typed formula takes the divided amount (aggregate / "
        "52) as its input and applies the 33% rate.",
        "The rate of weekly benefits payable to a self-employed "
        "person is 55% — or 33% for the weeks for which the "
        "self-employed person is paid benefits under section "
        "152.05 in the case where the applicable maximum number "
        "of weeks is established in subparagraph 152.14(1)(b)(ii) "
        "— of the result obtained by dividing the aggregate of "
        "the amounts referred to in the following paragraphs (a) "
        "and (b) by 52",
        formula=rate("33/100", var("weeklyEarningsAmount")),
        amounts=[
            ("33 percent extended parental rate of weekly benefits", 33, 100),
            ("52 weeks divisor for the aggregate", 52, 1),
        ],
        def_links=["EIA-152.01-2", "EIA-152.01-QP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.16-2", "152.16(2)", "152.16", "definition", ACT,
        "Cap on the rate aggregate: only the portion of the "
        "paragraph (1)(a) and (b) aggregate that does not exceed "
        "the maximum yearly insurable earnings calculated under "
        "section 4 is taken into account for subsection (1). "
        "Section 4 sits in Part I and is a named gap.",
        "Only the portion of the aggregate of the amounts "
        "referred to in paragraphs (1)(a) and (b) that does not "
        "exceed the maximum yearly insurable earnings as "
        "calculated under section 4 is to be taken into account "
        "for the purposes of subsection (1)",
        def_links=["EIA-152.16-1"],
    ),
    # =====================================================================
    # SECTION 152.17: FAMILY SUPPLEMENT
    # =====================================================================
    rule(
        "EIA-152.17-1", "152.17(1)", "152.17", "duty", COMM,
        "Family supplement: the rate of weekly benefits of a "
        "self-employed person with one or more dependent children "
        "shall be increased by a family supplement determined "
        "under the regulations if the person establishes, as the "
        "Commission directs, that they meet the prescribed "
        "low-income family eligibility criteria (prose conditions "
        "marked debt).",
        "The rate of weekly benefits of a self-employed person "
        "who has one or more dependent children shall be "
        "increased by the amount of a family supplement "
        "determined in accordance with the regulations if the "
        "person establishes, in the manner that the Commission "
        "may direct, that the person meets the prescribed "
        "low-income family eligibility criteria",
        conditions=[
            "The person has one or more dependent children",
            "The person establishes, as the Commission directs, "
            "that they meet the prescribed low-income family "
            "eligibility criteria",
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.17-2", "152.17(2)", "152.17", "definition", ACT,
        "Low-income criteria: the criteria for low-income family "
        "eligibility may include criteria that are the same as or "
        "similar to the criteria for receiving a Canada child "
        "benefit.",
        "The criteria for low-income family eligibility may "
        "include criteria that are the same as or similar to the "
        "criteria for receiving a Canada child benefit",
        def_links=["EIA-152.17-3"],
    ),
    rule(
        "EIA-152.17-3", "152.17(3)", "152.17", "definition", ACT,
        "Canada child benefit: for subsection (2), a Canada child "
        "benefit is a deemed overpayment under subdivision a.1 of "
        "Division E of Part I of the Income Tax Act.",
        "a Canada child benefit is a deemed overpayment under "
        "subdivision a.1 of Division E of Part I of the Income "
        "Tax Act",
        overrides=[
            edge("deeming", "a Canada child benefit",
                 "a Canada child benefit is a deemed overpayment "
                 "under subdivision a.1 of Division E of Part I of "
                 "the Income Tax Act"),
        ],
    ),
    rule(
        "EIA-152.17-4", "152.17(4)", "152.17", "definition", ACT,
        "Maximum supplement increase: the increase shall not "
        "exceed the prescribed percentage of the person's "
        "self-employed earnings for the year divided by 52 or, if "
        "no percentage is prescribed, 25%. The typed formula "
        "computes the unprescribed case: 25% of the weekly "
        "self-employed earnings amount (earnings / 52).",
        "The amount of the increase in the self-employed "
        "person’s rate of weekly benefits shall not exceed the "
        "prescribed percentage of their amount of self-employed "
        "earnings for the year divided by 52 or, if no percentage "
        "is prescribed, 25%",
        formula=rate("25/100", var("weeklyEarningsAmount")),
        amounts=[
            ("25 percent default cap on the family supplement increase", 25, 100),
            ("52 weeks divisor for self-employed earnings", 52, 1),
        ],
        def_links=["EIA-152.01-2", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.17-5", "152.17(5)", "152.17", "definition", ACT,
        "Maximum weekly rate with supplement: the maximum rate of "
        "weekly benefits payable under this section is 55% of the "
        "maximum yearly insurable earnings, as calculated under "
        "section 4, divided by 52. The typed formula computes "
        "55% of (1/52 of the maximum yearly insurable earnings).",
        "The maximum rate of weekly benefits that may be paid "
        "under this section is 55% of the maximum yearly "
        "insurable earnings, as calculated under section 4, "
        "divided by 52",
        formula=rate("55/100",
                     rate("1/52", var("maxYearlyInsurableEarnings"))),
        amounts=[
            ("55 percent of maximum yearly insurable earnings", 55, 100),
            ("52 weeks divisor", 52, 1),
        ],
    ),
    # =====================================================================
    # SECTION 152.18: EARNINGS DEDUCTIONS
    # =====================================================================
    rule(
        "EIA-152.18-1", "152.18(1)", "152.18", "duty", COMM,
        "Waiting-period earnings: if a self-employed person has "
        "earnings during the waiting period, an amount not "
        "exceeding those earnings shall, as prescribed, be "
        "deducted from the benefits payable for the first three "
        "weeks for which benefits would otherwise be payable.",
        "an amount not exceeding those earnings shall, as "
        "prescribed, be deducted from the benefits payable for "
        "the first three weeks for which benefits would otherwise "
        "be payable",
        amounts=[("first three weeks for the waiting-period earnings deduction", 3, 1)],
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.18-2", "152.18(2)", "152.18", "duty", COMM,
        "Earnings deduction in other weeks: subject to subsections "
        "(3), 152.03(3) and 152.04(4), if the person has earnings "
        "in any other week of unemployment, there shall be "
        "deducted from that week's benefits the total of (a) 50% "
        "of the earnings up to 90% of the weekly earnings amount "
        "(the s. 152.16(1) aggregate divided by 52, capped by "
        "subsection (2.1)), and (b) 100% of the earnings over that "
        "90% threshold. The typed formula computes that total.",
        "there shall be deducted from benefits payable in that "
        "week the amount equal to the total of (a) 50% of the "
        "earnings that are less than or equal to 90% of the "
        "result obtained by dividing the aggregate of the amounts "
        "referred to in paragraphs 152.16(1)(a) and (b) by 52, "
        "and (b) 100% of the earnings that are greater than 90% "
        "of the result obtained by dividing the aggregate of the "
        "amounts referred to in paragraphs 152.16(1)(a) and (b) "
        "by 52",
        overrides=[
            edge("subjectTo", "152.18(3)", "Subject to subsections (3), 152.03(3) and 152.04(4)",
                 "Yields to the undeclared-earnings rule in "
                 "subsection (3) and to the employer-plan "
                 "deductions in ss. 152.03(3) and 152.04(4); the "
                 "full note sits on this first edge."),
            edge("subjectTo", "152.03(3)", "Subject to subsections (3), 152.03(3) and 152.04(4)"),
            edge("subjectTo", "152.04(4)", "Subject to subsections (3), 152.03(3) and 152.04(4)"),
        ],
        formula=add(
            rate("50/100", lesser(var("weekEarnings"),
                                  rate("90/100", var("weeklyEarningsAmount")))),
            excess(var("weekEarnings"),
                   rate("90/100", var("weeklyEarningsAmount")))),
        amounts=[
            ("50 percent of earnings up to the 90 percent threshold", 50, 100),
            ("90 percent of the weekly earnings amount as the threshold", 90, 100),
            ("100 percent of earnings over the threshold", 100, 100),
            ("52 weeks divisor for the aggregate", 52, 1),
        ],
        def_links=["EIA-152.01-4", "EIA-152.16-1", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.18-2-1", "152.18(2.1)", "152.18", "definition", ACT,
        "Cap for subsection (2): only the portion of the "
        "s. 152.16(1)(a) and (b) aggregate that does not exceed "
        "the maximum yearly insurable earnings calculated under "
        "section 4 is taken into account for subsection (2).",
        "Only the portion of the aggregate of the amounts "
        "referred to in paragraphs 152.16(1)(a) and (b) that does "
        "not exceed the maximum yearly insurable earnings as "
        "calculated under section 4 is to be taken into account "
        "for the purpose of subsection (2)",
    ),
    rule(
        "EIA-152.18-3", "152.18(3)", "152.18", "duty", COMM,
        "Undeclared earnings: if the person failed to declare all "
        "or some earnings for a regulation-determined period for "
        "which benefits were claimed, (a) the amount deducted "
        "from the benefits for that period is (i) the undeclared "
        "earnings, if the Commission is of the opinion the person "
        "knowingly failed to declare them, or (ii) otherwise the "
        "undeclared earnings less the difference between all "
        "amounts determined under paragraph (2)(a) or (b) for the "
        "period and all amounts applied under those paragraphs "
        "for the declared earnings; and (b) the deduction is made "
        "from the benefits for the weeks beginning with the first "
        "week of undeclared earnings, in consecutive weeks each "
        "equal to that week's benefits. The two-branch amount "
        "depends on the Commission's opinion and stays in prose; "
        "the statement says so.",
        "the following amount shall be deducted from the benefits "
        "paid to the person for that period: (i) the amount of "
        "the undeclared earnings, if, in the opinion of the "
        "Commission, the person knowingly failed to declare the "
        "earnings, or (ii) in any other case, the amount of the "
        "undeclared earnings less the difference between (A) all "
        "amounts determined under paragraph (2)(a) or (b) for the "
        "period, and (B) all amounts that were applied under "
        "those paragraphs in respect of the declared earnings "
        "for the period",
        def_links=["EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.19: EXCLUDED DAYS DEDUCTION
    # =====================================================================
    rule(
        "EIA-152.19-1", "152.19(1)", "152.19", "duty", COMM,
        "Excluded days in the waiting period: if a self-employed "
        "person is not entitled to benefits for a working day in "
        "the waiting period, 1/5 of the weekly rate for each such "
        "day shall be deducted from the benefits payable for the "
        "three weeks described in subsection 152.18(1). The typed "
        "formula computes the deduction: excluded days x (1/5 x "
        "weekly rate).",
        "an amount equal to 1/5 of their weekly rate of benefits "
        "for each such working day shall be deducted from the "
        "benefits payable for the three weeks described in "
        "subsection 152.18(1)",
        formula=mul(var("excludedDays"),
                    rate("1/5", var("weeklyBenefitRate"))),
        amounts=[
            ("1/5 of the weekly rate per excluded working day", 1, 5),
            ("three weeks described in subsection 152.18(1)", 3, 1),
        ],
        def_links=["EIA-152.01-WP", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.19-2", "152.19(2)", "152.19", "duty", COMM,
        "Disentitled days in other weeks: if a self-employed "
        "person is disentitled from benefits for a working day in "
        "a week of unemployment outside the waiting period, 1/5 "
        "of the weekly rate for each such day shall be deducted "
        "from that week's benefits. The typed formula computes "
        "the deduction: disentitled days x (1/5 x weekly rate).",
        "an amount equal to 1/5 of their weekly rate of benefits "
        "for each such working day shall be deducted from the "
        "benefits payable for that week",
        formula=mul(var("excludedDays"),
                    rate("1/5", var("weeklyBenefitRate"))),
        amounts=[("1/5 of the weekly rate per disentitled working day", 1, 5)],
        def_links=["EIA-152.01-DIS", "EIA-152.01-SEP", "EIA-152.01-WP"],
    ),
    # =====================================================================
    # SECTION 152.2: PRISON AND ABSENCE FROM CANADA
    # =====================================================================
    rule(
        "EIA-152.2", "152.2", "152.2", "prohibition", SEP,
        "No benefits in prison or outside Canada: except as may "
        "otherwise be prescribed, a self-employed person is not "
        "entitled to receive benefits for any period during which "
        "the person (a) is an inmate of a prison or similar "
        "institution, or (b) is not in Canada.",
        "Except as may otherwise be prescribed, a self-employed "
        "person is not entitled to receive benefits for any "
        "period during which the person (a) is an inmate of a "
        "prison or similar institution; or (b) is not in Canada",
        overrides=[
            edge("exception", "the regulations",
                 "Except as may otherwise be prescribed",
                 "Prescribed exceptions sit in the regulations, "
                 "outside this slice."),
        ],
        def_links=["EIA-152.01-DIS", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.21: THE SELF-EMPLOYMENT PREMIUM
    # =====================================================================
    rule(
        "EIA-152.21-1", "152.21(1)", "152.21", "duty", SEP,
        "Premium payable: every self-employed person who has "
        "entered into a s. 152.02(1) agreement that has not been "
        "terminated or deemed terminated shall, for every year, "
        "pay a self-employment premium equal to the subsection "
        "(2) amount multiplied by the premium rate set under "
        "section 66 or 66.32, as the case may be. The premium "
        "rate is set outside this Part, so the product stays in "
        "prose and the typed formula sits on subsection (2); the "
        "statement says so.",
        "Every self-employed person who has entered into an "
        "agreement referred to in subsection 152.02(1) that has "
        "not been terminated or that is not deemed to have been "
        "terminated shall, in respect of every year, pay a "
        "self-employment premium equal to the amount determined "
        "under subsection (2) multiplied by the premium rate set "
        "under section 66 or 66.32, as the case may be",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.21-2", "152.21(2)", "152.21", "definition", ACT,
        "Premium base amount: the lesser of (a) the person's "
        "self-employed earnings for the year, and (b) the maximum "
        "yearly insurable earnings for the year, as calculated "
        "under section 4, minus the person's insurable earnings, "
        "if any. The typed formula computes that lesser amount.",
        "The amount for the purpose of subsection (1) is the "
        "lesser of (a) the amount of the person’s self-employed "
        "earnings for the year, and (b) the maximum yearly "
        "insurable earnings for the year, as calculated under "
        "section 4, minus the person’s insurable earnings, if any",
        formula=lesser(var("selfEmployedEarnings"),
                       sub(var("maxYearlyInsurableEarnings"),
                           var("insurableEarnings"))),
        def_links=["EIA-152.01-2"],
    ),
    rule(
        "EIA-152.21-3", "152.21(3)", "152.21", "definition", ACT,
        "Premium years clarified: for greater certainty, a premium "
        "is required (a) for the year the person entered into the "
        "agreement, regardless of the date, and (b) for the year "
        "the agreement is terminated or deemed terminated, "
        "regardless of the date.",
        "For greater certainty, a premium is required to be paid "
        "(a) in respect of the year during which the self-employed "
        "person entered into the agreement, regardless of the date "
        "on which it was entered into; and (b) in respect of the "
        "year during which the agreement is terminated or deemed "
        "to be terminated, regardless of the date on which it was "
        "terminated or deemed to be terminated",
        overrides=[
            edge("forGreaterCertainty", "152.21(1)",
                 "For greater certainty, a premium is required to "
                 "be paid (a) in respect of the year during which "
                 "the self-employed person entered into the "
                 "agreement"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTIONS 152.22 TO 152.24: RETURNS AND ASSESSMENT
    # =====================================================================
    rule(
        "EIA-152.22-1", "152.22(1)", "152.22", "duty", SEP,
        "Return to be filed: a self-employed person required to "
        "pay a premium for a year shall, without notice or demand, "
        "file a return of self-employed earnings for the year with "
        "the Minister of National Revenue, in the form and manner "
        "and with the information that Minister specifies, by the "
        "day the person's Part I Income Tax Act return is required "
        "(or would be required, if tax were payable). If the "
        "person is unable to file, a representative files it.",
        "a return of the person’s self-employed earnings for the "
        "year shall, without notice or demand for it, be filed "
        "with the Minister of National Revenue in the form and "
        "manner, and containing the information, specified by that "
        "Minister, by that person (or, if the person is unable "
        "for any reason to file the return, by their "
        "representative) on or before the day on which the "
        "person’s return of income under Part I of the Income Tax "
        "Act is required by that Part to be filed",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.22-2", "152.22(2)", "152.22", "duty", SEP,
        "Return on demand: whether or not liable for a premium "
        "and whether or not a return has been filed, every "
        "self-employed person shall, on demand from the Minister "
        "of National Revenue served personally or by registered "
        "letter, file a return of earnings from self-employment "
        "for the year designated in the demand, in the specified "
        "form, within any reasonable time the demand specifies.",
        "every self-employed person shall, on demand from the "
        "Minister of National Revenue, served personally or by "
        "registered letter, file with that Minister, in the form "
        "and containing information specified by that Minister, "
        "within any reasonable time that may be specified in the "
        "demand, a return of their earnings from self-employment "
        "for the year designated in the demand",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.22-3", "152.22(3)", "152.22", "duty",
        "a trustee in bankruptcy, assignee, liquidator, curator, "
        "receiver or other person administering a self-employed "
        "person's property, business, estate or income",
        "Return by trustee and others: every trustee in "
        "bankruptcy, assignee, liquidator, curator, receiver, "
        "receiver-manager trustee or committee and every agent, "
        "mandatary or other person administering, managing, "
        "winding-up, controlling or otherwise dealing with the "
        "property, business, estate, succession or income of a "
        "self-employed person who has not filed a return as "
        "required must file a return of the person's "
        "self-employed earnings for the year, in the form the "
        "Minister of National Revenue specifies.",
        "Every trustee in bankruptcy, assignee, liquidator, "
        "curator, receiver, receiver-manager trustee or committee "
        "and every agent, mandatary or other person "
        "administering, managing, winding-up, controlling or "
        "otherwise dealing with the property, business, estate or "
        "succession, or income of a self-employed person who has "
        "not filed a return of the person’s self-employed earnings "
        "for a year as required by this section must file with "
        "the Minister of National Revenue a return",
        def_links=["EIA-152.01-BUS", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.22-4", "152.22(4)", "152.22", "duty", SEP,
        "Province of residence: the information in any such return "
        "must identify the province in which the self-employed "
        "person was resident on the last day of that year.",
        "The information to be contained in any such return must "
        "identify the province in which the self-employed person "
        "was resident on the last day of that year",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.23", "152.23", "152.23", "duty", SEP,
        "Estimate in the return: every self-employed person "
        "required by section 152.22 to file a return must, in the "
        "return, estimate the amount of the premium to be paid for "
        "those earnings.",
        "Every self-employed person required by section 152.22 to "
        "file a return of their self-employed earnings must, in "
        "the return, estimate the amount of the premium to be "
        "paid in respect of those earnings",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.24", "152.24", "152.24", "duty",
        "the Minister of National Revenue",
        "Examination and assessment: the Minister of National "
        "Revenue must, with all due dispatch, examine each return "
        "of self-employed earnings and assess the premium to be "
        "paid for the year and the interest and penalties, if any, "
        "and then send a notice of assessment to the person who "
        "filed the return.",
        "The Minister of National Revenue must, with all due "
        "dispatch, examine each return of self-employed earnings "
        "and assess the premium to be paid for the year in "
        "respect of those earnings and the interest and "
        "penalties, if any, payable, and, after the examination, "
        "send a notice of assessment to the person who filed the "
        "return",
    ),
    # =====================================================================
    # SECTION 152.25: PAYMENT OF THE PREMIUM
    # =====================================================================
    rule(
        "EIA-152.25-1", "152.25(1)", "152.25", "duty", SEP,
        "Payment in full: a self-employed person who is not "
        "required by section 155 or 156 of the Income Tax Act to "
        "pay instalments for the year shall pay the whole premium "
        "to the Receiver General on or before the balance-due day "
        "for the year.",
        "A self-employed person shall, on or before their "
        "balance-due day for the year, pay to the Receiver "
        "General the whole amount of the premium if they are not "
        "required by section 155 or 156 of the Income Tax Act to "
        "pay instalments for that year in respect of their income "
        "tax",
        def_links=["EIA-152.01-BDD", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.25-2", "152.25(2)", "152.25", "duty", SEP,
        "Farmers: a self-employed person to whom section 155 of "
        "the Income Tax Act applies (and subsection (1) does not) "
        "shall pay to the Receiver General, on or before December "
        "31, two thirds of (a) the premium required for the year "
        "as estimated, or (b) the premium required for the "
        "preceding year; and shall pay the remainder of the "
        "estimated premium on or before the balance-due day. No "
        "amount is required that would become due after the "
        "person's death. The typed formula computes the two "
        "thirds payment from the chosen premium amount.",
        "shall pay to the Receiver General on or before December "
        "31 in each year, two thirds of the following amounts: "
        "(a) the premium required to be paid by the person for "
        "the year in respect of the person’s self-employed "
        "earnings, as estimated by the person; or (b) the premium "
        "required in respect of the person’s self-employed "
        "earnings for the preceding year",
        formula=rate("2/3", var("premiumAmount")),
        amounts=[("two thirds of the premium payable December 31 by farmers", 2, 3)],
        def_links=["EIA-152.01-BDD", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.25-3A", "152.25(3)", "152.25", "duty", SEP,
        "Quarterly instalments, first method: every other "
        "self-employed person shall pay to the Receiver General, "
        "on or before March 15, June 15, September 15 and "
        "December 15 in the year, one quarter of (i) the premium "
        "required for the year as estimated, or (ii) the premium "
        "required for the preceding year; and the remainder of "
        "the estimated premium on or before the balance-due day. "
        "The typed formula computes the quarterly amount from the "
        "chosen premium amount.",
        "shall pay to the Receiver General in respect of each "
        "year (a) on or before March 15, June 15, September 15 and "
        "December 15 in the year, an amount equal to one quarter "
        "of (i) the premium required to be paid by the person for "
        "the year in respect of the person’s self-employed "
        "earnings, as estimated by the person, or (ii) the "
        "premium required in respect of the person’s "
        "self-employed earnings for the preceding year",
        formula=rate("1/4", var("premiumAmount")),
        amounts=[("one quarter of the premium per quarterly instalment", 1, 4)],
        def_links=["EIA-152.01-BDD", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.25-3B", "152.25(3)", "152.25", "duty", SEP,
        "Quarterly instalments, second method: or the person "
        "shall pay (i) on or before March 15 and June 15, one "
        "quarter of the premium required for the second preceding "
        "year, and (ii) on or before September 15 and December "
        "15, one half of the amount, if any, by which the "
        "preceding year's premium exceeds one half of the second "
        "preceding year's premium; and the remainder of the "
        "estimated premium on or before the balance-due day. No "
        "amount is required that would become due after the "
        "person's death. The typed formula computes the "
        "September/December amount, floored at zero by the "
        "statute's “amount, if any” (an excess).",
        "an amount equal to one half of the amount, if any, by "
        "which (A) the premium required in respect of the "
        "person’s self-employed earnings for the preceding year "
        "exceeds (B) one half of the premium required in respect "
        "of the person’s self-employed earnings for the second "
        "preceding year",
        formula=rate("1/2", excess(var("precedingYearPremium"),
                                   rate("1/2", var("secondPrecedingYearPremium")))),
        amounts=[
            ("one quarter of the second preceding year premium for March and June", 1, 4),
            ("one half of the excess for September and December", 1, 2),
        ],
        def_links=["EIA-152.01-BDD", "EIA-152.01-SEP"],
    ),
    # =====================================================================
    # SECTION 152.26: INTEREST
    # =====================================================================
    rule(
        "EIA-152.26-1", "152.26(1)", "152.26", "duty", SEP,
        "Interest on unpaid premium: if the amount paid on or "
        "before the balance-due day on account of the premium is "
        "less than the premium required, the person shall pay "
        "interest, at the rate per year prescribed by regulation "
        "under subsection (5), on the difference, from the "
        "balance-due day to the day of payment. The rate is "
        "prescribed, not stated in the Part, so the interest "
        "computation stays in prose; the statement says so.",
        "the self-employed person shall pay to the Receiver "
        "General interest, at a rate per year prescribed by "
        "regulation made under subsection (5), on the difference "
        "between those amounts from the balance-due day for the "
        "year to the day of payment",
        def_links=["EIA-152.01-BDD", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.26-2", "152.26(2)", "152.26", "duty", SEP,
        "Interest on failed instalments: in addition to "
        "subsection (1) interest, a person required by section "
        "152.25 to pay a part or instalment who failed to pay it "
        "as required shall, on paying the missed amount, pay "
        "interest on it at the prescribed rate, from the day the "
        "payment was required to the day of payment or the start "
        "of the subsection (1) interest period, whichever is "
        "earlier.",
        "if a self-employed person, being required by section "
        "152.25 to pay a part or instalment of a premium, has "
        "failed to pay all or any part of a premium as required, "
        "the person shall, on payment of the amount the person "
        "failed so to pay, pay to the Receiver General interest "
        "on the amount, at a rate per year prescribed by "
        "regulation made under subsection (5)",
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.26-3", "152.26(3)", "152.26", "definition", ACT,
        "Deemed instalment liability (farmers): for subsection "
        "(2), a person required by subsection 152.25(2) to pay a "
        "part or instalment is deemed to have been liable to pay, "
        "by the day in that subsection, the part or instalment "
        "computed by reference to whichever of (a) the premium "
        "required for the year, (b) the premium required for the "
        "preceding year, or (c) the instalment amount in the "
        "Minister of National Revenue's notice, gives the least "
        "amount required by that day.",
        "the person is deemed to have been liable to pay on or "
        "before the day referred to in that subsection a part or "
        "instalment computed by reference to whichever of the "
        "following that gives rise to the least amount required "
        "to be paid by the person on or before that day: (a) the "
        "premium required to be paid by them for the year in "
        "respect of their self-employed earnings",
        overrides=[
            edge("deeming", "the farmer's instalment liability",
                 "the person is deemed to have been liable to pay "
                 "on or before the day referred to in that "
                 "subsection a part or instalment computed by "
                 "reference to whichever of the following that "
                 "gives rise to the least amount required to be "
                 "paid by the person on or before that day"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.26-4", "152.26(4)", "152.26", "definition", ACT,
        "Deemed instalment liability (other persons): for "
        "subsection (2), a person required by subsection "
        "152.25(3) is deemed to have been liable to pay, by each "
        "day in that subsection, a part or instalment computed by "
        "reference to whichever of (a) the premium required for "
        "the year, (b) the amounts determined under paragraph "
        "152.25(3)(b), (c) the instalment amounts in the "
        "Minister's notices, or (d) the premium required for the "
        "preceding year, gives the least total amount required by "
        "that day.",
        "the person is deemed to have been liable to pay on or "
        "before each day referred to in that subsection a part or "
        "instalment computed by reference to whichever of the "
        "following that gives rise to the least total amount of "
        "those parts or instalments required to be paid by them "
        "by that day: (a) the premium required to be paid by them "
        "for the year in respect of their self-employed earnings",
        overrides=[
            edge("deeming", "the person's instalment liability",
                 "the person is deemed to have been liable to pay "
                 "on or before each day referred to in that "
                 "subsection a part or instalment computed by "
                 "reference to whichever of the following that "
                 "gives rise to the least total amount of those "
                 "parts or instalments required to be paid by them "
                 "by that day"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.26-5", "152.26(5)", "152.26", "power",
        "the Minister of National Revenue",
        "Interest rate regulations: the Minister of National "
        "Revenue may, with the approval of the Governor in "
        "Council, make regulations prescribing a rate for each of "
        "subsections (1) and (2).",
        "The Minister of National Revenue may, with the approval "
        "of the Governor in Council, make regulations, "
        "prescribing a rate for the purposes of each of "
        "subsections (1) and (2)",
    ),
    # =====================================================================
    # SECTION 152.27: PENALTIES FOR FAILURE TO FILE
    # =====================================================================
    rule(
        "EIA-152.27-1", "152.27(1)", "152.27", "penalty", SEP,
        "Late-filing penalty: every self-employed person who "
        "fails to file a return as and when required by section "
        "152.22 is liable to a penalty of 5% of the part of the "
        "premium required for the year that remained unpaid when "
        "the filing time expired; but if the person is liable to "
        "a penalty under subsection 162(1) or (2) of the Income "
        "Tax Act for the year, the Minister of National Revenue "
        "may reduce or remit this penalty in whole or in part. "
        "The typed formula computes the 5% penalty on the unpaid "
        "premium.",
        "Every self-employed person who fails to file a return of "
        "their self-employed earnings for a year as and when "
        "required by section 152.22 is liable to a penalty of "
        "five per cent of the part of the amount of the premium "
        "required to be paid by them for the year that remained "
        "unpaid at the expiry of the time the return was required "
        "to be filed",
        formula=rate("5/100", var("unpaidPremium")),
        amounts=[("five per cent late-filing penalty on the unpaid premium", 5, 100)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.27-2", "152.27(2)", "152.27", "penalty",
        "a person required to file a return under subsection 152.22(3)",
        "Trustee return penalty: every person who fails to file a "
        "return as required by subsection 152.22(3) is liable to "
        "a penalty of $5 for each day of default, to a maximum of "
        "$50.",
        "Every person who fails to file a return as required by "
        "subsection 152.22(3) is liable to a penalty of $5 for "
        "each day of default, to a maximum of $50",
        amounts=[
            ("$5 penalty per day of default", 5, 1),
            ("$50 maximum penalty", 50, 1),
        ],
    ),
    # =====================================================================
    # SECTIONS 152.28 TO 152.3: APPLICATION OF THE INCOME TAX ACT,
    # PAYMENT PRIORITY, REFUNDS
    # =====================================================================
    rule(
        "EIA-152.28-1", "152.28(1)", "152.28", "applicationGate", ACT,
        "Application of the Income Tax Act: subject to this Part "
        "and except as otherwise provided by a subsection (2) "
        "regulation, Divisions I and J of Part I of the Income "
        "Tax Act (payment, assessments, objections, appeals, "
        "interest, penalties, excess refunds), Part XV of that "
        "Act except section 221, and subsections 248(7) and (11) "
        "apply, with any modifications the circumstances require, "
        "to amounts paid or payable as or on account of the "
        "premium as though the amount were tax under that Act. "
        "This is an application of another Act's machinery with "
        "modifications, stated here as prose and named edges, not "
        "new machinery.",
        "Subject to this Part and except as otherwise provided by "
        "regulation made under subsection (2), the provisions of "
        "Divisions I and J of Part I of the Income Tax Act with "
        "respect to payment of tax, assessments, objections to "
        "assessments, appeals, interest, penalties and excess "
        "refunds, and the provisions of Part XV of that Act "
        "(except section 221) and subsections 248(7) and (11) of "
        "that Act apply, with any modifications that the "
        "circumstances require",
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
            edge("exception", "152.28(2)",
                 "except as otherwise provided by regulation made "
                 "under subsection (2)"),
            edge("deeming", "the premium amount",
                 "as though that amount were an amount paid or "
                 "payable as or on account of tax under that Act",
                 "Premium amounts are treated as tax amounts for "
                 "the applied Income Tax Act machinery."),
        ],
    ),
    rule(
        "EIA-152.28-2", "152.28(2)", "152.28", "power",
        "the Minister of National Revenue",
        "Regulations on the application: the Minister of National "
        "Revenue may, with the approval of the Governor in "
        "Council, make regulations (a) exempting any provision of "
        "Divisions I and J of Part I of the Income Tax Act from "
        "subsection (1), or (b) specifying that provisions of "
        "either Division apply with the modifications the "
        "regulations specify.",
        "The Minister of National Revenue may, with the approval "
        "of the Governor in Council, make regulations (a) "
        "exempting any provision of Divisions I and J of Part I "
        "of the Income Tax Act from the application of subsection "
        "(1); or (b) specifying that any provisions of either of "
        "those Divisions apply with the modifications specified "
        "in the regulations",
    ),
    rule(
        "EIA-152.29", "152.29", "152.29", "definition", ACT,
        "Payment priority: if a payment is made to the Minister "
        "of National Revenue on account of both the taxes "
        "specified in section 228 of the Income Tax Act and a "
        "premium under this Part, then despite any direction by "
        "the payer on its application, the part that would be "
        "applied under that section to tax is, subject to section "
        "37 of the Canada Pension Plan, to be applied to the "
        "premium and is deemed a payment on account of the "
        "premium, discharging tax liability only for any amount "
        "then remaining, which is applied to the tax.",
        "despite any direction made by the person making the "
        "payment with respect to its application, the part of "
        "the payment that would be applied under that section in "
        "payment of tax under the Income Tax Act is, subject to "
        "section 37 of the Canada Pension Plan , to be applied "
        "in payment of a premium under this Part and is deemed "
        "to be a payment on account of the premium",
        overrides=[
            edge("notwithstanding", "the payer's direction",
                 "despite any direction made by the person making "
                 "the payment with respect to its application",
                 "The payer's own direction on application is "
                 "overridden."),
            edge("subjectTo", "section 37 of the Canada Pension Plan",
                 "subject to section 37 of the Canada Pension Plan"),
            edge("deeming", "the payment",
                 "is deemed to be a payment on account of the premium"),
        ],
    ),
    rule(
        "EIA-152.3-1", "152.3(1)", "152.3", "duty",
        "the Minister of National Revenue",
        "Refund of excess premium: if a self-employed person paid "
        "more than the premium required for a year, the Minister "
        "of National Revenue (a) may refund the excess on sending "
        "the notice of assessment, without any application, and "
        "(b) shall make the refund after sending the notice if "
        "the person applies in writing not later than three "
        "years after the end of the year.",
        "the Minister of National Revenue (a) may refund that "
        "part of the amount so paid in excess of the premium on "
        "sending the notice of assessment of the premium, without "
        "any application having been made for the refund; and "
        "(b) shall make the refund after sending the notice of "
        "assessment, if an application for the refund is made in "
        "writing by the self-employed person not later than three "
        "years after the end of the year",
        amounts=[("three years after the end of the year, refund application deadline", 3, 1)],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.3-2", "152.3(2)", "152.3", "applicationGate", ACT,
        "Refund machinery: subsections 96(11) to (13) of the "
        "Income Tax Act apply in respect of refunds under "
        "subsection (1).",
        "Subsections 96(11) to (13) apply in respect of refunds "
        "under subsection (1)",
    ),
    # =====================================================================
    # SECTIONS 152.31 TO 152.34: APPLICATION OF OTHER PROVISIONS,
    # DELEGATION, OFFENCE, REGULATIONS, REVIEW
    # =====================================================================
    rule(
        "EIA-152.31-1", "152.31(1)", "152.31", "applicationGate", ACT,
        "Application of the rest of the Act: subject to "
        "subsections (2) and (3), all provisions of this Act "
        "except sections 5 to 37, 48 and 56 to 65.2 that are not "
        "inconsistent with this Part apply, with any modifications "
        "the circumstances require, to this Part. The applied "
        "provisions keep their own encodings in their own blocks "
        "(ss. 49, 50 in ei-regular-benefits' named gaps; ss. 38, "
        "41.1, 69(1) and others unencoded); this rule states the "
        "application as prose and named edges, not new machinery.",
        "Subject to subsections (2) and (3), all the provisions "
        "of this Act, except sections 5 to 37, 48 and 56 to 65.2, "
        "that are not inconsistent with the provisions of this "
        "Part apply, with any modifications that the "
        "circumstances require, to this Part",
        overrides=[
            edge("subjectTo", "152.31(2)", "Subject to subsections (2) and (3)",
                 "Yields to the reading rules in subsection (2) "
                 "and the s. 102 application in subsection (3); "
                 "the full note sits on this first edge."),
            edge("subjectTo", "152.31(3)", "Subject to subsections (2) and (3)"),
            edge("exception", "sections 5 to 37, 48 and 56 to 65.2",
                 "except sections 5 to 37, 48 and 56 to 65.2",
                 "The named sections are carved out of the general "
                 "application."),
        ],
    ),
    rule(
        "EIA-152.31-2", "152.31(2)", "152.31", "definition", ACT,
        "Reading rules for applied provisions: for this Part, "
        "(a) subsection 86(1) applies as though “an employer” "
        "were “a self-employed person”, and (b) subsection 88(5) "
        "applies as though “this Part” (in that subsection) were "
        "“Part VII.1”. Sections 86 and 88 sit in Part IV and are "
        "named gaps.",
        "subsection 86(1) applies as though the reference to “an "
        "employer” in that subsection were a reference to “a "
        "self-employed person”; and (b) subsection 88(5) applies "
        "as though the reference to “this Part” were a reference "
        "to “Part VII.1”",
        overrides=[
            edge("deeming", "subsection 86(1)",
                 "subsection 86(1) applies as though the reference "
                 "to “an employer” in that subsection were a "
                 "reference to “a self-employed person”",
                 "The applied provision is read with the "
                 "substituted words."),
            edge("deeming", "subsection 88(5)",
                 "subsection 88(5) applies as though the reference "
                 "to “this Part” were a reference to “Part VII.1”"),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.31-3", "152.31(3)", "152.31", "applicationGate", ACT,
        "Application of section 102: section 102 applies, with "
        "any modifications the circumstances require, to "
        "(a) offences under paragraphs 106(4)(a), (d) and (e) in "
        "relation to this Part or regulations under sections "
        "152.26 and 152.28, (b) offences under section 152.32, "
        "and (c) any matter in sections 152.21 to 152.3 or "
        "relating to their application. Sections 102 and 106 sit "
        "outside this Part and are named gaps.",
        "Section 102 applies, with any modifications that the "
        "circumstances require, in respect of (a) offences under "
        "paragraphs 106(4)(a), (d) and (e) committed in relation "
        "to any provision of this Part or regulations made under "
        "sections 152.26 and 152.28; (b) offences under section "
        "152.32",
    ),
    rule(
        "EIA-152.31-4", "152.31(4)", "152.31", "applicationGate", ACT,
        "Application of section 125: section 125 applies to "
        "(a) offences under subsections 135(1) and 136(2) "
        "committed by self-employed persons and offences in "
        "relation to regulations under this Part (except under "
        "sections 152.26 and 152.28), and (b) any matter in this "
        "Part or relating to its application, other than matters "
        "in sections 152.21 to 152.3 or in regulations under "
        "sections 152.26 and 152.28. Section 125 sits outside "
        "this Part and is a named gap.",
        "Section 125 applies in respect of (a) offences under "
        "subsections 135(1) and 136(2) committed by self-employed "
        "persons and offences committed by them in relation to "
        "the contravention of any provision of regulations made "
        "under this Part, except regulations made under sections "
        "152.26 and 152.28; and (b) any matter referred to in "
        "this Part or that relates to the application of this "
        "Part, other than a matter referred to in any of "
        "sections 152.21 to 152.3",
        overrides=[
            edge("exception", "sections 152.21 to 152.3",
                 "other than a matter referred to in any of "
                 "sections 152.21 to 152.3 or in regulations made "
                 "under sections 152.26 and 152.28",
                 "Premium-machinery matters are carved out of the "
                 "s. 125 application; they fall under s. 102 by "
                 "subsection (3)."),
        ],
        def_links=["EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.311", "152.311", "152.311", "power",
        "the Minister of National Revenue",
        "Delegation: the Minister of National Revenue may "
        "authorize an officer or a class of officers to exercise "
        "powers or perform duties of that Minister under this Part.",
        "The Minister of National Revenue may authorize an "
        "officer or a class of officers to exercise powers or "
        "perform duties of that Minister under this Part",
    ),
    rule(
        "EIA-152.32", "152.32", "152.32", "penalty",
        "every person who contravenes section 152.22",
        "Offence for not filing: every person who contravenes "
        "section 152.22 is guilty of an offence and, in addition "
        "to any penalty otherwise provided, is liable on summary "
        "conviction to a fine of not less than $25 a day for each "
        "day the offence continues, to a maximum of $1,000.",
        "Every person who contravenes section 152.22 is guilty "
        "of an offence and, in addition to any penalty otherwise "
        "provided, is liable on summary conviction to a fine of "
        "not less than $25 a day for each day the offence "
        "continues, to a maximum of $1,000",
        amounts=[
            ("$25 minimum fine per day the offence continues", 25, 1),
            ("$1,000 maximum fine", 1000, 1),
        ],
    ),
    rule(
        "EIA-152.33", "152.33", "152.33", "power", COMM,
        "Regulation power: the Commission may, with the approval "
        "of the Governor in Council, make regulations (a) "
        "defining or determining a week of unemployment for a "
        "self-employed person, (b) setting out the circumstances "
        "under which s. 152.02(4) agreements are deemed "
        "terminated, (c) fixing for any year an amount for "
        "subparagraph 152.07(1)(d)(i), or a manner of determining "
        "it, not less than $6,000, (d) determining the average "
        "number of weeks of benefits for paragraph 152.07(3)(b), "
        "(e) specifying when self-employed persons are deemed not "
        "working for subsection 152.03(4), and (f) prescribing "
        "anything this Part requires to be prescribed. The "
        "regulations themselves are a named gap.",
        "The Commission may, with the approval of the Governor "
        "in Council, make regulations (a) defining or "
        "determining what is a week of unemployment for a "
        "self-employed person; (b) setting out the circumstances "
        "under which agreements referred to in subsection "
        "152.02(4) are deemed to be terminated; (c) fixing, for "
        "any year, an amount for the purposes of subparagraph "
        "152.07(1)(d)(i), or establishing a manner for "
        "determining that amount, which amount may not be less "
        "than $6,000",
        amounts=[("$6,000 floor for the regulation-fixed qualification amount", 6000, 1)],
        def_links=["EIA-152.01-4", "EIA-152.02-4", "EIA-152.01-SEP"],
    ),
    rule(
        "EIA-152.34", "152.34", "152.34", "duty",
        "the Minister",
        "Review of the Part: five years after the day this Part "
        "comes into force, the Minister must cause a review of "
        "this Part and its administration and operation to be "
        "conducted.",
        "Five years after the day on which this Part comes into "
        "force, the Minister must cause a review of this Part and "
        "its administration and operation to be conducted",
        amounts=[("five years after coming into force, review deadline", 5, 1)],
    ),
]

COMBOS = [
    ("EIA-152.03-3", "152.18(3)", "subjectTo"),
    ("EIA-152.04-2", "152.14(1)", "subjectTo"),
    ("EIA-152.02-2", "152.02(4)", "subjectTo"),
    ("EIA-152.02-7", "152.02(6)", "notwithstanding"),
    ("EIA-152.13", "152.14(1)", "subjectTo"),
    ("EIA-152.18-2", "152.18(3)", "subjectTo"),
    ("EIA-152.18-2", "152.03(3)", "subjectTo"),
    ("EIA-152.06-3-1", "152.06(3)", "subjectTo"),
    ("EIA-152.11-2", "152.11(11)", "exception"),
    ("EIA-152.11-16", "152.11(15)", "subjectTo"),
    ("EIA-152.28-1", "152.28(2)", "exception"),
    ("EIA-152.31-1", "152.31(2)", "subjectTo"),
    ("EIA-152.05-13S", "152.05(12)", "forGreaterCertainty"),
    ("EIA-152.07-3", "152.07(4)", "subjectTo"),
]

EVALUATOR = r"""
/-- Whole dollars as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))

/-- s. 152.16(1) standard weekly rate: `55% of the weekly earnings amount`. -/
def weeklyRate (weeklyEarningsAmount : Amount) : Amount :=
  evalExpr [("weeklyEarningsAmount", weeklyEarningsAmount)]
    (ruleFormula rule_EIA_152_16_1)

/-- s. 152.16(1) extended parental weekly rate: `33% of the weekly amount`. -/
def weeklyRateExt (weeklyEarningsAmount : Amount) : Amount :=
  evalExpr [("weeklyEarningsAmount", weeklyEarningsAmount)]
    (ruleFormula rule_EIA_152_16_1E)

/-- s. 152.17(4) maximum family supplement increase (no percentage prescribed). -/
def maxSupplementIncrease (weeklyEarningsAmount : Amount) : Amount :=
  evalExpr [("weeklyEarningsAmount", weeklyEarningsAmount)]
    (ruleFormula rule_EIA_152_17_4)

/-- s. 152.17(5) maximum weekly rate: `55% of (maximum yearly insurable earnings / 52)`. -/
def maxWeeklyRate (maxYearlyInsurableEarnings : Amount) : Amount :=
  evalExpr [("maxYearlyInsurableEarnings", maxYearlyInsurableEarnings)]
    (ruleFormula rule_EIA_152_17_5)

/-- s. 152.18(2) earnings deduction for a week of unemployment. -/
def earningsDeduction (weekEarnings weeklyEarningsAmount : Amount) : Amount :=
  evalExpr [("weekEarnings", weekEarnings),
            ("weeklyEarningsAmount", weeklyEarningsAmount)]
    (ruleFormula rule_EIA_152_18_2)

/-- s. 152.19(1) excluded-day deduction in the waiting period. -/
def excludedDayDeduction (excludedDays weeklyBenefitRate : Amount) : Amount :=
  evalExpr [("excludedDays", excludedDays),
            ("weeklyBenefitRate", weeklyBenefitRate)]
    (ruleFormula rule_EIA_152_19_1)

/-- s. 152.19(2) disentitled-day deduction in other weeks. -/
def disentitledDayDeduction (excludedDays weeklyBenefitRate : Amount) : Amount :=
  evalExpr [("excludedDays", excludedDays),
            ("weeklyBenefitRate", weeklyBenefitRate)]
    (ruleFormula rule_EIA_152_19_2)

/-- s. 152.21(2) premium base: `lesser(self-employed earnings, MYIE - insurable earnings)`. -/
def premiumBase (selfEmployedEarnings maxYearlyInsurableEarnings
    insurableEarnings : Amount) : Amount :=
  evalExpr [("selfEmployedEarnings", selfEmployedEarnings),
            ("maxYearlyInsurableEarnings", maxYearlyInsurableEarnings),
            ("insurableEarnings", insurableEarnings)]
    (ruleFormula rule_EIA_152_21_2)

/-- s. 152.25(2) farmer December 31 payment: `2/3 of the premium`. -/
def farmerPayment (premiumAmount : Amount) : Amount :=
  evalExpr [("premiumAmount", premiumAmount)] (ruleFormula rule_EIA_152_25_2)

/-- s. 152.25(3)(a) quarterly instalment: `1/4 of the premium`. -/
def quarterlyPayment (premiumAmount : Amount) : Amount :=
  evalExpr [("premiumAmount", premiumAmount)] (ruleFormula rule_EIA_152_25_3A)

/-- s. 152.25(3)(b) September/December amount: `1/2 of the excess of the
preceding year premium over 1/2 of the second preceding year premium`. -/
def secondMethodPayment (precedingYearPremium
    secondPrecedingYearPremium : Amount) : Amount :=
  evalExpr [("precedingYearPremium", precedingYearPremium),
            ("secondPrecedingYearPremium", secondPrecedingYearPremium)]
    (ruleFormula rule_EIA_152_25_3B)

/-- s. 152.27(1) late-filing penalty: `5% of the unpaid premium`. -/
def lateFilingPenalty (unpaidPremium : Amount) : Amount :=
  evalExpr [("unpaidPremium", unpaidPremium)] (ruleFormula rule_EIA_152_27_1)

/-- s. 152.05(13) combined divided parental weeks, standard election. -/
def combinedParentalStd (parent1Weeks parent2Weeks : Amount) : Amount :=
  evalExpr [("parent1Weeks", parent1Weeks),
            ("parent2Weeks", parent2Weeks)] (ruleFormula rule_EIA_152_05_13S)

/-- s. 152.05(13) combined divided parental weeks, extended election. -/
def combinedParentalExt (parent1Weeks parent2Weeks : Amount) : Amount :=
  evalExpr [("parent1Weeks", parent1Weeks),
            ("parent2Weeks", parent2Weeks)] (ruleFormula rule_EIA_152_05_13E)

/-- s. 152.06(8) combined divided compassionate care weeks. -/
def combinedCompassionate (claimant1Weeks claimant2Weeks : Amount) : Amount :=
  evalExpr [("claimant1Weeks", claimant1Weeks),
            ("claimant2Weeks", claimant2Weeks)] (ruleFormula rule_EIA_152_06_8)

/-- s. 152.061(9) combined divided critically ill child weeks. -/
def combinedChild (claimant1Weeks claimant2Weeks : Amount) : Amount :=
  evalExpr [("claimant1Weeks", claimant1Weeks),
            ("claimant2Weeks", claimant2Weeks)] (ruleFormula rule_EIA_152_061_9)

/-- s. 152.062(7) combined divided critically ill adult weeks. -/
def combinedAdult (claimant1Weeks claimant2Weeks : Amount) : Amount :=
  evalExpr [("claimant1Weeks", claimant1Weeks),
            ("claimant2Weeks", claimant2Weeks)] (ruleFormula rule_EIA_152_062_7)
"""

GOLDEN = [
    ("golden_fp1_weekly_rate_55_percent",
     "amountEq (weeklyRate (d 1000)) (d 550) = true"),
    ("golden_fp2_weekly_rate_zero",
     "amountEq (weeklyRate (d 0)) (d 0) = true"),
    ("golden_fp3_weekly_rate_extended_33_percent",
     "amountEq (weeklyRateExt (d 1000)) (d 330) = true"),
    ("golden_fp4_earnings_deduction_below_threshold",
     "amountEq (earningsDeduction (d 800) (d 1000)) (d 400) = true"),
    ("golden_fp5_earnings_deduction_above_threshold",
     "amountEq (earningsDeduction (d 1000) (d 1000)) (d 550) = true"),
    ("golden_fp6_earnings_deduction_zero",
     "amountEq (earningsDeduction (d 0) (d 1000)) (d 0) = true"),
    ("golden_fp7_excluded_days_deduction",
     "amountEq (excludedDayDeduction (d 2) (d 500)) (d 200) = true"),
    ("golden_fp8_excluded_days_none",
     "amountEq (excludedDayDeduction (d 0) (d 500)) (d 0) = true"),
    ("golden_fp9_premium_base_capped_by_myie",
     "amountEq (premiumBase (d 80000) (d 60000) (d 10000)) (d 50000) = true"),
    ("golden_fp10_premium_base_earnings_below_cap",
     "amountEq (premiumBase (d 30000) (d 60000) (d 10000)) (d 30000) = true"),
    ("golden_fp11_farmer_payment_two_thirds",
     "amountEq (farmerPayment (d 900)) (d 600) = true"),
    ("golden_fp12_quarterly_payment_one_quarter",
     "amountEq (quarterlyPayment (d 800)) (d 200) = true"),
    ("golden_fp13_second_method_payment",
     "amountEq (secondMethodPayment (d 1000) (d 600)) (d 350) = true"),
    ("golden_fp14_late_filing_penalty_five_percent",
     "amountEq (lateFilingPenalty (d 2000)) (d 100) = true"),
    ("golden_fp15_combined_parental_standard_cap",
     "amountEq (combinedParentalStd (d 35) (d 5)) (d 40) = true"),
    ("golden_fp16_combined_parental_standard_below_cap",
     "amountEq (combinedParentalStd (d 20) (d 10)) (d 30) = true"),
    ("golden_fp17_combined_parental_extended_cap",
     "amountEq (combinedParentalExt (d 61) (d 8)) (d 69) = true"),
    ("golden_fp18_combined_compassionate_cap",
     "amountEq (combinedCompassionate (d 20) (d 10)) (d 26) = true"),
    ("golden_fp19_combined_child_cap",
     "amountEq (combinedChild (d 30) (d 10)) (d 35) = true"),
    ("golden_fp20_combined_adult_cap",
     "amountEq (combinedAdult (d 10) (d 10)) (d 15) = true"),
    ("golden_fp21_max_supplement_increase",
     "amountEq (maxSupplementIncrease (d 800)) (d 200) = true"),
    ("golden_fp22_max_weekly_rate",
     "amountEq (maxWeeklyRate (d 52000)) (d 550) = true"),
]

INTERACTIONS = [
    ("combo_disentitled_day_deduction_same_shape",
     "amountEq (disentitledDayDeduction (d 3) (d 500)) (d 300) = true"),
    ("combo_weekly_rate_monotone",
     "amountLe (weeklyRate (d 1000)) (weeklyRate (d 2000)) = true"),
    ("combo_premium_base_never_above_earnings",
     "amountLe (premiumBase (d 80000) (d 60000) (d 10000)) (d 80000) = true"),
    ("combo_combined_parental_single_claimant_cap",
     "amountEq (combinedParentalStd (d 50) (d 0)) (d 35) = true"),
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
        "-- Employment Insurance Act (E-5.6): rules block ei-self-employed-benefits,",
        "-- Part VII.1: special benefits for self-employed persons who opt in.",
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
