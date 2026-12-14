#!/usr/bin/env python3
"""Rules layer: Canada Pension Plan (C-8), block cpp-post-retirement-sharing:
Part II machinery — the child-rearing and general drop-out provisions
(s. 48(2)-(5)), the child-rearing attribution for the additional tiers
(ss. 53.3-53.6), the division-year adjustments (ss. 54-54.2), credit
splitting on breakdown of a relationship (ss. 55-55.3), the
post-retirement benefit (s. 44(1)(g) and s. 59.1), and pension sharing
(s. 65.1).

Block id: cpp-post-retirement-sharing. Claim issue #1040
(Claim: cpp-adjustments-admin). Steward's split on that claim
approved this sub-block first; the remainder sub-block
cpp-admin-appeals (Part III, ss. 91 to the end of the Act) stays
unclaimed, and claim #1040 stays open.
Statement hash: stmt-e245908d (the parent claim's hash; this
sub-block has no brief page of its own, the accepted sibling
pattern for sub-blocks).

Drafter: Anthropic Claude, Muse Spark
Second reading: Anthropic Claude, Muse Spark (separate pass;
same family as the drafter, so this files as a second reading and
the block stays in the judgement queue).

Source: C-8.xml (EN and FR), laws-lois-xml snapshot 855cdfc
(2026-11-16), lims:pit-date 2024-12-17, lims:current-date
2026-10-19.

Golden expectations, fixed from the statute before the draft:
1. s. 55(4): unadjusted pensionable earnings of $30,000 and
   $10,000 for the cohabitation period divide to $20,000 each;
   $5,000 and $15,000 divide to $10,000 each; $0 and $0 to $0.
2. s. 55(5) (worked fact pattern): a $20,000 attribution under
   s. 55 plus a $5,000 provincial-plan attribution gives total
   unadjusted pensionable earnings of $25,000 for the year.
3. s. 48(3): 500 months remaining, basic number 420, and 10
   months after age 65 gives a deduction of 10 months; 100
   months after age 65 gives 80 months (the excess over basic).
4. s. 59.1(1): portions of $100, $50 and $25 give a
   post-retirement benefit of $175; three zero portions give $0.
5. s. 59.1(2): base unadjusted pensionable earnings of $60,000
   against a Year's Maximum Pensionable Earnings of $60,000 with
   6 months before the pension becomes payable gives an adjusted
   A of $30,000; with 12 months it gives $0; earnings of $20,000
   with 6 months give $0 (the zero floor).
6. s. 65.1(9): assignable portions of $100, $50 and $25 give an
   aggregate assignable portion of $175.
7. s. 53.3(3): a Year's Basic Exemption of $1,200 with 6 months
   before the retirement pension becomes payable gives a
   prorated basic exemption of $600.

Design Plan v2: the rules that compute amounts carry typed Expr
formulas (20 of them). Computations the Expr type cannot state
stay in prose and their statements say so: s. 48(2) (the deducted
months are the months that meet the provision's conditions, not a
closed formula), s. 48(4) (a percentage of months with fractions
counted as whole months — a ceiling the Expr type has no node
for — at a rate that varies by year), ss. 53.3(1) and 53.4(1)
(the attribution formulas divide by the variable R), s. 53.4(4)
(two parallel replacements in one provision), ss. 59.1(1.1),
(3) and (5) (the formulas divide by the variable B and take
F = G/H), and the per-paragraph computations of s. 65.1(9)
(each multiplies by a ratio of two month counts). All conditions
are prose, kept as marked debt beside the rules; no typed Cond
is claimed, so this block lands at stage prose-encoded and a
lift is a separate Lift claim.

Run: python3 tools/rules_cpp-post-retirement-sharing.py
Then: lake build CaLaw (the slice is imported by CaLaw.lean)
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "C-8.xml")
CHAPTER = "C-8"
BLOCK = "cpp-post-retirement-sharing"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CppPostRetirementSharing.lean")
NAMESPACE = "CaLaw.Rules.CppPostRetirementSharing"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    "monthsAfter65", "monthsRemaining", "basicContributoryMonths",
    "attributedAmountChildA", "attributedAmountChildB",
    "yearsBasicExemption", "monthsBeforePension",
    "attributedAmount533", "monthsInFirstAddPeriod",
    "ympeBeginYear", "attributedAmount534", "monthsInSecondAddPeriod",
    "upeFormerSpouseA", "upeFormerSpouseB",
    "attributedUnder55", "attributedProvincial",
    "baseUPEPersonA", "baseUPEPersonB",
    "firstAddUPEPersonA", "firstAddUPEPersonB",
    "secondAddUPEPersonA", "secondAddUPEPersonB",
    "baseAttributed551", "baseAttributedProvincial",
    "firstAddAttributed551", "firstAddAttributedProvincial",
    "secondAddAttributed551", "secondAddAttributedProvincial",
    "basePRBPortion", "firstAddPRBPortion", "secondAddPRBPortion",
    "baseUPE", "firstAddUPE", "secondAddUPE", "ympe", "yampe",
    "baseSharePortion", "firstAddSharePortion", "secondAddSharePortion",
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


def rule(rid, provision, section, kind, actor, statement, *,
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
        "quote": "",
        "formula": formula,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(def_links),
    }


MINISTER = "the Minister"
GIC = "the Governor in Council"
THE_ACT = "the Act"

DATA = [
    # =====================================================================
    # SECTION 48(2)-(5): CHILD-REARING AND GENERAL DROP-OUTS
    # =====================================================================
    rule(
        "CPP-48-2", "48(2)", "48", "permission", MINISTER,
        "Child-rearing drop-out (base CPP): in calculating average "
        "monthly pensionable earnings under s. 48(1) for benefits "
        "payable for a month commencing on or after January 1, 1978, "
        "there may be deducted (a) from the months in the contributory "
        "period, the months during which the contributor was a family "
        "allowance recipient and pensionable earnings were below the "
        "average monthly pensionable earnings calculated without "
        "regard to ss. 48(3)-(4), and (b) from total pensionable "
        "earnings, the earnings attributable to the deducted months. "
        "The deduction must not reduce the contributory period below "
        "the basic number of contributory months, except that for a "
        "post-1997 disability benefit the floor reads as 48 months, "
        "for a 1997 disability benefit as 24 months, and for a death "
        "benefit and survivor's pension as 36 months. The deducted "
        "months are the months that meet these conditions, so no "
        "closed typed formula is stated (prose conditions and prose "
        "computation marked debt). Section 48(1) itself is encoded "
        "in cpp-retirement.",
        conditions=[
            "Benefit is payable for a month commencing on or after January 1, 1978",
            "Contributor was a family allowance recipient in the deducted months",
            "Pensionable earnings in those months were below average monthly pensionable earnings calculated without regard to subsections 48(3) and (4)",
            "Deduction does not reduce the contributory period below the basic number of contributory months, subject to the 48, 24 and 36 month readings in subparagraphs (a)(i), (i.1) and (ii)",
        ],
        overrides=[
            edge("deeming",
                 "basic number of contributory months, read as 48 months for a post-1997 disability benefit",
                 'shall be read as "48 months"',
                 "Subparagraph (a)(i): for a disability benefit where the contributor is deemed to have become disabled after December 31, 1997."),
            edge("deeming",
                 "basic number of contributory months, read as 24 months for a 1997 disability benefit",
                 'shall be read as "24 months"',
                 "Subparagraph (a)(i.1)."),
            edge("deeming",
                 "basic number of contributory months, read as 36 months for a death benefit and a survivor's pension",
                 'shall be read as "thirty-six months"',
                 "Subparagraph (a)(ii)."),
        ],
        amounts=[
            ["48 months floor reading for post-1997 disability benefits", 48, 1],
            ["24 months floor reading for 1997 disability benefits", 24, 1],
            ["36 months floor reading for death benefits and survivor's pensions", 36, 1],
        ],
    ),
    rule(
        "CPP-48-3", "48(3)", "48", "definition", THE_ACT,
        "Post-65 drop-out: where the contributory period ends after "
        "the month preceding the month the contributor reaches 65 and "
        "the months remaining after the s. 48(2) deduction exceed the "
        "basic number of contributory months, there shall be deducted "
        "(a) from the months remaining, the lesser of the months after "
        "age 65 and the excess of the months remaining over the basic "
        "number, and (b) from the remaining total pensionable earnings, "
        "the aggregate pensionable earnings for that number of months "
        "chosen so the aggregate is the lowest for any like number of "
        "months (other than months already deducted under s. 48(2)). "
        "Typed formula computes the paragraph (a) month count; the "
        "lowest-aggregate selection in paragraph (b) is a selection "
        "over months, not an Expr computation, and stays in prose.",
        conditions=[
            "Contributory period ends after the month preceding the month in which the contributor reaches 65 years of age",
            "Months remaining after the subsection 48(2) deduction exceed the basic number of contributory months",
        ],
        formula=lesser(var("monthsAfter65"),
                       excess(var("monthsRemaining"),
                              var("basicContributoryMonths"))),
        amounts=[["65 age threshold for the post-65 drop-out", 65, 1]],
    ),
    rule(
        "CPP-48-4", "48(4)", "48", "definition", THE_ACT,
        "General drop-out: where the months remaining after any "
        "deduction under s. 48(2) or (3) exceed 120, there shall be "
        "deducted (a) from the months remaining, the lesser of (i) "
        "15 percent of the months remaining if the benefit becomes "
        "payable commencing with a month before January 2012, 16 "
        "percent commencing with a month after December 2011 and "
        "before January 2014, and 17 percent commencing with a month "
        "after December 2013 (a fraction of a month counts as a "
        "complete month), and (ii) the excess of the months remaining "
        "over 120, and (b) from the remaining total pensionable "
        "earnings, the aggregate pensionable earnings for that number "
        "of lowest-earning months (other than months already deducted "
        "under s. 48(2) or (3)). Prose formula debt: the percentage "
        "varies by commencement year and fractions of a month are "
        "rounded up to a complete month, a ceiling the Expr type "
        "cannot state (prose conditions marked debt).",
        conditions=[
            "Months remaining after deductions under subsections 48(2) and (3) exceed 120",
            "Percentage is 15 percent before January 2012, 16 percent for months after December 2011 and before January 2014, and 17 percent after December 2013, subject to subsection 48(5)",
        ],
        overrides=[
            edge("subjectTo", "48(5)", "subject to subsection (5)",
                 "The percentage in subparagraph (a)(i) is subject to the same-percentage rule of subsection 48(5)."),
        ],
        amounts=[
            ["120 months threshold for the general drop-out", 120, 1],
            ["15 percent general drop-out rate before January 2012", 15, 100],
            ["16 percent general drop-out rate for 2012 and 2013", 16, 100],
            ["17 percent general drop-out rate after December 2013", 17, 100],
        ],
        def_links=["CPP-48-3"],
    ),
    rule(
        "CPP-48-5", "48(5)", "48", "applicationGate", THE_ACT,
        "Same-percentage rule: the percentage used in calculating "
        "average monthly pensionable earnings under s. 48(4) is to be "
        "used in the calculation of the other benefits based on that "
        "amount, so one percentage governs every benefit computed "
        "from the same average.",
        conditions=[],
        def_links=["CPP-48-4"],
    ),
    # =====================================================================
    # SECTIONS 53.3-53.6: CHILD-REARING ATTRIBUTION, ADDITIONAL TIERS
    # =====================================================================
    rule(
        "CPP-53p3-1", "53.3(1)", "53.3", "definition", THE_ACT,
        "Attribution for the first additional contributory period, "
        "one child: an amount determined by the formula "
        "[[(M1 x A) + (M2 x B) + (M3 x C) + (M4 x D) + (M5 x E) + "
        "(M6 x F) + Q]/R] x T shall be attributed to a contributor "
        "for a year during which they were a family allowance "
        "recipient with respect to one child, if that amount is "
        "greater than their first additional unadjusted pensionable "
        "earnings for that year and greater than their basic "
        "exemption for the year. A to F are ratios of first "
        "additional unadjusted pensionable earnings to the Year's "
        "Maximum Pensionable Earnings for the five years before the "
        "year the contributor became a family allowance recipient "
        "(F with its own G/H sub-formula). Prose formula debt: the "
        "formula divides by the variable R, which the Expr type "
        "cannot state (prose conditions marked debt). The s. 53.1(1) "
        "amount it is compared against is a named gap (ss. 53-53.2 "
        "are not encoded in any block).",
        conditions=[
            "Contributor was a family allowance recipient with respect to one child in the year",
            "Attributed amount is greater than the contributor's first additional unadjusted pensionable earnings for the year",
            "Attributed amount is greater than the contributor's basic exemption for the year",
        ],
    ),
    rule(
        "CPP-53p3-2", "53.3(2)", "53.3", "definition", THE_ACT,
        "Attribution, more than one child (first additional): if the "
        "contributor is a family allowance recipient with respect to "
        "more than one child in a year, the amount attributed for "
        "that year is the greater of the amounts determined under "
        "s. 53.3(1) calculated with respect to each child without "
        "regard to the other children. Typed formula computes the "
        "greater of two per-child amounts; for more than two "
        "children the same greater-of selection applies over each "
        "child's amount in turn.",
        conditions=[
            "Contributor was a family allowance recipient with respect to more than one child in the year",
        ],
        formula=greater(var("attributedAmountChildA"),
                        var("attributedAmountChildB")),
        def_links=["CPP-53p3-1"],
    ),
    rule(
        "CPP-53p3-3", "53.3(3)", "53.3", "definition", THE_ACT,
        "Retirement-year basic exemption for the s. 53.3(1) "
        "attribution: for the year in which a retirement pension "
        "becomes payable, the contributor's basic exemption is that "
        "proportion of the Year's Basic Exemption that the number of "
        "months in the year before the retirement pension becomes "
        "payable is of 12. Typed formula computes Year's Basic "
        "Exemption x months / 12.",
        conditions=[
            "Year is the year in which a retirement pension becomes payable under the Act",
        ],
        formula=mul(var("yearsBasicExemption"),
                    rate("1/12", var("monthsBeforePension"))),
        def_links=["CPP-53p3-1"],
    ),
    rule(
        "CPP-53p3-4", "53.3(4)", "53.3", "definition", THE_ACT,
        "Part-year attribution (first additional): for a year in "
        "which the contributor's first additional contributory period "
        "begins or ends, the amount attributed is that proportion of "
        "the s. 53.3(1) amount that the number of months included in "
        "the first additional contributory period in that year is of "
        "12. Typed formula computes attributed amount x months / 12.",
        conditions=[
            "Year is a year in which the contributor's first additional contributory period begins or ends",
        ],
        formula=mul(var("attributedAmount533"),
                    rate("1/12", var("monthsInFirstAddPeriod"))),
        def_links=["CPP-53p3-1"],
    ),
    rule(
        "CPP-53p3-5", "53.3(5)", "53.3", "definition", THE_ACT,
        "Prorated Year's Maximum Pensionable Earnings where the "
        "first additional contributory period begins inside the "
        "five-year lookback: for the descriptions of A to E in "
        "s. 53.3(1), the Year's Maximum Pensionable Earnings for the "
        "year the period begins is replaced by the prorated portion "
        "A x (M / 12), where A is that Year's Maximum Pensionable "
        "Earnings and M is the number of months in that year included "
        "in the first additional contributory period. Typed formula "
        "computes the prorated portion.",
        conditions=[
            "Contributor's first additional contributory period begins in the five years before the year in which they became a family allowance recipient",
        ],
        formula=mul(var("ympeBeginYear"),
                    rate("1/12", var("monthsInFirstAddPeriod"))),
        def_links=["CPP-53p3-1"],
    ),
    rule(
        "CPP-53p4-1", "53.4(1)", "53.4", "definition", THE_ACT,
        "Attribution for the second additional contributory period, "
        "one child: an amount determined by the formula "
        "[[(M1 x A) + (M2 x B) + (M3 x C) + (M4 x D) + (M5 x E) + "
        "(M6 x F)]/R] x T shall be attributed to a contributor for a "
        "year during which they were a family allowance recipient "
        "with respect to one child, if that amount is greater than "
        "their second additional unadjusted pensionable earnings for "
        "that year. A to E are ratios of second additional "
        "unadjusted pensionable earnings to the difference between "
        "the Year's Additional Maximum Pensionable Earnings and the "
        "Year's Maximum Pensionable Earnings for the five years "
        "before the year the contributor became a family allowance "
        "recipient. Prose formula debt: the formula divides by the "
        "variable R, which the Expr type cannot state (prose "
        "conditions marked debt). The s. 53.2 amount it is compared "
        "against is a named gap (ss. 53-53.2 are not encoded in any "
        "block).",
        conditions=[
            "Contributor was a family allowance recipient with respect to one child in the year",
            "Attributed amount is greater than the contributor's second additional unadjusted pensionable earnings for the year",
        ],
    ),
    rule(
        "CPP-53p4-2", "53.4(2)", "53.4", "definition", THE_ACT,
        "Attribution, more than one child (second additional): if "
        "the contributor is a family allowance recipient with "
        "respect to more than one child in a year, the amount "
        "attributed for that year is the greater of the amounts "
        "determined under s. 53.4(1) calculated with respect to each "
        "child without regard to the other children. Typed formula "
        "computes the greater of two per-child amounts; for more "
        "than two children the same greater-of selection applies "
        "over each child's amount in turn.",
        conditions=[
            "Contributor was a family allowance recipient with respect to more than one child in the year",
        ],
        formula=greater(var("attributedAmountChildA"),
                        var("attributedAmountChildB")),
        def_links=["CPP-53p4-1"],
    ),
    rule(
        "CPP-53p4-3", "53.4(3)", "53.4", "definition", THE_ACT,
        "Part-year attribution (second additional): for a year in "
        "which the contributor's second additional contributory "
        "period begins or ends, the amount attributed is that "
        "proportion of the s. 53.4(1) amount that the number of "
        "months included in the second additional contributory "
        "period in that year is of 12. Typed formula computes "
        "attributed amount x months / 12.",
        conditions=[
            "Year is a year in which the contributor's second additional contributory period begins or ends",
        ],
        formula=mul(var("attributedAmount534"),
                    rate("1/12", var("monthsInSecondAddPeriod"))),
        def_links=["CPP-53p4-1"],
    ),
    rule(
        "CPP-53p4-4", "53.4(4)", "53.4", "definition", THE_ACT,
        "Prorated maximums where the second additional contributory "
        "period begins inside the five-year lookback: for the "
        "descriptions of A to E in s. 53.4(1), (a) the Year's "
        "Maximum Pensionable Earnings for the year the period begins "
        "is replaced by its prorated portion A x (M / 12), and (b) "
        "the Year's Additional Maximum Pensionable Earnings for that "
        "year is replaced by its prorated portion A x (M / 12), M "
        "being the months in that year included in the second "
        "additional contributory period in each case. Prose formula "
        "debt: the provision carries two parallel replacements, and "
        "one Expr formula cannot state both (prose conditions "
        "marked debt).",
        conditions=[
            "Contributor's second additional contributory period begins in the five years before the year in which they became a family allowance recipient",
        ],
        def_links=["CPP-53p4-1"],
    ),
    rule(
        "CPP-53p5", "53.5", "53.5", "definition", THE_ACT,
        "First additional unadjusted pensionable earnings for years "
        "of attribution: for each year in which an amount is "
        "attributed under s. 53.3, the amount of first additional "
        "unadjusted pensionable earnings determined under s. 53.1 is "
        "replaced by the attributed amount, and that amount is "
        "considered to be the contributor's first additional "
        "unadjusted pensionable earnings for that year.",
        conditions=[
            "There is an attribution of an amount under section 53.3 for the year",
        ],
        overrides=[
            edge("deeming",
                 "first additional unadjusted pensionable earnings for a year of attribution",
                 "that amount is considered to be the contributor's first additional unadjusted pensionable earnings for that year",
                 "The attributed amount replaces the s. 53.1 amount for the year; s. 53.1 is not encoded in this slice."),
        ],
        def_links=["CPP-53p3-1"],
    ),
    rule(
        "CPP-53p6", "53.6", "53.6", "definition", THE_ACT,
        "Second additional unadjusted pensionable earnings for "
        "years of attribution: for each year in which an amount is "
        "attributed under s. 53.4, the amount of second additional "
        "unadjusted pensionable earnings determined under s. 53.2 is "
        "replaced by the attributed amount, and that amount is "
        "considered to be the contributor's second additional "
        "unadjusted pensionable earnings for that year.",
        conditions=[
            "There is an attribution of an amount under section 53.4 for the year",
        ],
        overrides=[
            edge("deeming",
                 "second additional unadjusted pensionable earnings for a year of attribution",
                 "that amount is considered to be the contributor's second additional unadjusted pensionable earnings for that year",
                 "The attributed amount replaces the s. 53.2 amount for the year; s. 53.2 is not encoded in this slice."),
        ],
        def_links=["CPP-53p4-1"],
    ),
    # =====================================================================
    # SECTIONS 54-54.2: UNADJUSTED PENSIONABLE EARNINGS FOR DIVISION YEARS
    # =====================================================================
    rule(
        "CPP-54", "54", "54", "definition", THE_ACT,
        "Base unadjusted pensionable earnings for years of division: "
        "the amount of base unadjusted pensionable earnings "
        "determined under s. 53 is to be adjusted for each year in "
        "which there is a division of base unadjusted pensionable "
        "earnings under s. 55 or 55.1 and under a provincial pension "
        "plan. Section 53 itself is a named gap (not encoded in any "
        "block).",
        conditions=[
            "There is a division of base unadjusted pensionable earnings under section 55 or 55.1 and under a provincial pension plan for the year",
        ],
        def_links=["CPP-55-4"],
    ),
    rule(
        "CPP-54p1", "54.1", "54.1", "definition", THE_ACT,
        "First additional unadjusted pensionable earnings for years "
        "of division: the amount determined under s. 53.1 is to be "
        "adjusted for each year in which there is a division of "
        "those earnings under s. 55.1 and under a provincial pension "
        "plan. Section 53.1 itself is a named gap.",
        conditions=[
            "There is a division of first additional unadjusted pensionable earnings under section 55.1 and under a provincial pension plan for the year",
        ],
        def_links=["CPP-55p2-5p1"],
    ),
    rule(
        "CPP-54p2", "54.2", "54.2", "definition", THE_ACT,
        "Second additional unadjusted pensionable earnings for "
        "years of division: the amount determined under s. 53.2 is "
        "to be adjusted for each year in which there is a division "
        "of those earnings under s. 55.1 and under a provincial "
        "pension plan. Section 53.2 itself is a named gap.",
        conditions=[
            "There is a division of second additional unadjusted pensionable earnings under section 55.1 and under a provincial pension plan for the year",
        ],
        def_links=["CPP-55p2-5p2"],
    ),
]

DATA += [
    # =====================================================================
    # SECTION 55: DIVISION ON APPLICATION (PRE-1987 DIVORCES)
    # =====================================================================
    rule(
        "CPP-55-1", "55(1)", "55", "permission",
        "either former spouse, the estate or succession of either former spouse, or a prescribed person",
        "Application for division (former spouses): subject to this "
        "section, ss. 55.2(2), (3) and (4) and s. 55.3, an application "
        "for a division of the unadjusted pensionable earnings of "
        "former spouses may be made in writing to the Minister by or "
        "on behalf of either former spouse, by the estate or "
        "succession of either former spouse or by a prescribed "
        "person, within 36 months after a judgment granting a divorce "
        "or a judgment of nullity of the marriage rendered on or "
        "after January 1, 1978 and before January 1, 1987, or at any "
        "time after that date if both former spouses agree in "
        "writing (prose conditions marked debt).",
        conditions=[
            "Judgment granting a divorce or a judgment of nullity of the marriage was rendered on or after January 1, 1978 and before January 1, 1987",
            "Application is made in writing to the Minister within 36 months after the judgment date, or at any time after that date if both former spouses agree in writing",
        ],
        overrides=[
            edge("subjectTo", "55.2(2)",
                 "Subject to this section, subsections 55.2(2), (3) and (4) and section 55.3",
                 "Yields to the agreement and notification rules of s. 55.2 and the incapacity rules of s. 55.3."),
            edge("subjectTo", "55.2(3)",
                 "Subject to this section, subsections 55.2(2), (3) and (4) and section 55.3"),
            edge("subjectTo", "55.2(4)",
                 "Subject to this section, subsections 55.2(2), (3) and (4) and section 55.3"),
            edge("subjectTo", "55.3(1)",
                 "Subject to this section, subsections 55.2(2), (3) and (4) and section 55.3"),
        ],
        amounts=[["36 months application window after the judgment", 36, 1]],
        def_links=["CPP-55-2"],
    ),
    rule(
        "CPP-55-2", "55(2)", "55", "definition", THE_ACT,
        "Cohabitation and timing fictions for s. 55: (a) despite "
        "paragraphs (b) and (c), the former spouses must have "
        "cohabited for at least 36 consecutive months during the "
        "marriage before an application under s. 55(1) may be "
        "approved; (b) the marriage is deemed to have been solemnized "
        "or nullified, or a divorce deemed made final, on the last "
        "day of the year preceding the registered date of the "
        "marriage or the judgment; and (c) the former spouses are "
        "deemed to have cohabited throughout the year of the marriage "
        "and deemed not to have cohabited at any time during the year "
        "of divorce or annulment.",
        conditions=[
            "Former spouses cohabited for at least 36 consecutive months during the marriage",
        ],
        overrides=[
            edge("notwithstanding", "55(2)(b) and (c)",
                 "notwithstanding paragraphs (b) and (c)",
                 "Paragraph (a)'s 36-month requirement applies despite the paragraph (b) and (c) deeming rules in the same subsection; the target is inside the same provision, so the edge is marked unencoded."),
            edge("deeming",
                 "date of solemnization, nullity or divorce, moved to the last day of the preceding year",
                 "the marriage is deemed to have been solemnized or nullified or a divorce is deemed to have been made final on the last day of the year preceding"),
            edge("deeming",
                 "cohabitation throughout the year of the marriage and not at any time in the year of divorce or annulment",
                 "the former spouses shall be deemed to have cohabited throughout the year in which the marriage was solemnized"),
        ],
        amounts=[["36 consecutive months minimum cohabitation for approval", 36, 1]],
    ),
    rule(
        "CPP-55-3", "55(3)", "55", "definition", THE_ACT,
        "Period of cohabitation for a s. 55 division: in determining "
        "the period for which the unadjusted pensionable earnings of "
        "the former spouses are divided, only the months during which "
        "the former spouses cohabited during the marriage are "
        "considered, and months of cohabitation are determined in the "
        "prescribed manner (the Regulations are a named gap).",
        conditions=[],
    ),
    rule(
        "CPP-55-4", "55(4)", "55", "definition", THE_ACT,
        "Equal division under s. 55: on the Minister's approval of a "
        "s. 55(1) application, the unadjusted pensionable earnings of "
        "each former spouse for the period of cohabitation "
        "attributable to contributions under this Act (determined as "
        "total pensionable earnings are determined in s. 78, a named "
        "gap) are added and divided equally, and the amount so "
        "divided is attributed to each former spouse. Typed formula "
        "computes one half of the sum of the two spouses' "
        "unadjusted pensionable earnings.",
        conditions=[
            "Minister has approved an application under subsection 55(1)",
        ],
        formula=rate("1/2", add(var("upeFormerSpouseA"),
                                var("upeFormerSpouseB"))),
        def_links=["CPP-55-3"],
    ),
    rule(
        "CPP-55-5", "55(5)", "55", "definition", THE_ACT,
        "Total after a s. 55 division and a provincial-plan division: "
        "where there is a division under s. 55(4) and under a "
        "provincial pension plan, the total unadjusted pensionable "
        "earnings of a contributor for a year of division are the "
        "aggregate of the earnings attributed under s. 55(4) and the "
        "earnings attributed under the provincial pension plan. "
        "Typed formula computes the aggregate.",
        conditions=[
            "There is a division under subsection 55(4) and under a provincial pension plan",
        ],
        formula=add(var("attributedUnder55"), var("attributedProvincial")),
        def_links=["CPP-55-4"],
    ),
    rule(
        "CPP-55-6", "55(6)", "55", "prohibition", MINISTER,
        "No division under s. 55: no division of unadjusted "
        "pensionable earnings for a period of cohabitation shall be "
        "made (a) where the total unadjusted pensionable earnings of "
        "the former spouses in a year does not exceed twice the "
        "Year's Basic Exemption, (b) for the period before a former "
        "spouse reached 18 or after a former spouse reached 70, (c) "
        "for the period in which a former spouse was a beneficiary of "
        "a retirement pension under this Act or a provincial pension "
        "plan, or (d) for any month excluded from a former spouse's "
        "contributory period by reason of disability.",
        conditions=[],
        amounts=[
            ["18 minimum age for a divisible period", 18, 1],
            ["70 maximum age for a divisible period", 70, 1],
        ],
    ),
    rule(
        "CPP-55-7", "55(7)", "55", "duty", MINISTER,
        "Benefits in pay on a s. 55 division: where a s. 55(1) "
        "application has been approved and a benefit is payable to or "
        "in respect of either former spouse for a month commencing "
        "on or before the day the application is received, the basic "
        "amount of the benefit shall be calculated and adjusted in "
        "accordance with s. 45 (encoded in cpp-retirement) but "
        "subject to the division, and the adjusted benefit is paid "
        "effective the month following the month the application is "
        "received.",
        conditions=[
            "Application under subsection 55(1) has been approved",
            "Benefit is payable to or in respect of either former spouse for a month commencing on or before the day of receipt of the application",
        ],
        overrides=[
            edge("subjectTo", "55(4)",
                 "but subject to the division of unadjusted pensionable earnings made under this section",
                 "The recalculation is subject to the s. 55(4) division."),
        ],
    ),
    rule(
        "CPP-55-8", "55(8)", "55", "duty", MINISTER,
        "Notification of a s. 55 division: on the Minister's approval "
        "of an application for division, the applicant and the former "
        "spouse (or the former spouse's estate) shall be notified in "
        "the manner prescribed by regulation, and a person "
        "dissatisfied with the division or its result has the right "
        "of appeal set out in Part II (the appeal machinery itself "
        "belongs to cpp-admin-appeals, a named gap).",
        conditions=[
            "Minister has approved an application for division of unadjusted pensionable earnings",
        ],
    ),
    rule(
        "CPP-55-9", "55(9)", "55", "power", GIC,
        "Regulations for s. 55 divisions: the Governor in Council "
        "may make regulations prescribing the time, manner and form "
        "of applications for division (and their withdrawal), the "
        "procedures for dealing with and approving them, and the "
        "information and evidence to be furnished.",
        conditions=[],
    ),
    # =====================================================================
    # SECTION 55.1: MANDATORY DIVISION
    # =====================================================================
    rule(
        "CPP-55p1-1", "55.1(1)", "55.1", "duty", MINISTER,
        "Mandatory division: subject to this section and ss. 55.2 and "
        "55.3, a division of unadjusted pensionable earnings shall "
        "take place (a) for spouses, following a judgment granting a "
        "divorce or a judgment of nullity, on the Minister being "
        "informed of the judgment and receiving the prescribed "
        "information; (b) for spouses, following the Minister's "
        "approval of an application by or on behalf of either spouse, "
        "an estate or succession, or a prescribed person, if the "
        "spouses have lived separate and apart for one year or more "
        "(and, where a spouse died after that year, the application "
        "is made within three years after the death); and (c) for "
        "common-law partners, following approval of an application if "
        "the former partners lived separate and apart for one year or "
        "more (or one died in that period) and the application is "
        "made within four years after they began to live separate and "
        "apart, or at any time after that period if both agree in "
        "writing (prose conditions marked debt).",
        conditions=[
            "For paragraph (a): judgment granting a divorce or a judgment of nullity, and the Minister is informed of the judgment and receives the prescribed information",
            "For paragraph (b): spouses lived separate and apart for a period of one year or more, and any post-death application is made within three years after the death",
            "For paragraph (c): former common-law partners lived separate and apart for a period of one year or more, and the application is made within four years after they commenced to live separate and apart or at any time after that period with both partners' written agreement",
        ],
        overrides=[
            edge("subjectTo", "55.2(3)",
                 "Subject to this section and sections 55.2 and 55.3",
                 "Yields to the binding-agreement bar of s. 55.2(3) and the incapacity rules of s. 55.3."),
            edge("subjectTo", "55.3(1)",
                 "Subject to this section and sections 55.2 and 55.3"),
        ],
        def_links=["CPP-55p1-2", "CPP-55p1-4"],
    ),
    rule(
        "CPP-55p1-2", "55.1(2)", "55.1", "definition", THE_ACT,
        "Living separate and apart for s. 55.1: (a) persons subject "
        "to a division are deemed to have lived separate and apart "
        "for any period during which they lived apart and either of "
        "them had the intention to live separate and apart; and (b) a "
        "period of living separate and apart is not considered "
        "interrupted or terminated only because a person became "
        "incapable of forming or having that intention (if the "
        "Minister finds the separation would probably have continued) "
        "or only because the two persons resumed cohabitation for a "
        "period, or periods totalling, not more than 90 days with "
        "reconciliation as its primary purpose.",
        conditions=[],
        overrides=[
            edge("deeming",
                 "living separate and apart, where the persons lived apart with the intention to live separate and apart",
                 "shall be deemed to have lived separate and apart for any period during which they lived apart"),
            edge("deeming",
                 "continuity of a period of living separate and apart despite incapacity or a reconciliation resumption of not more than 90 days",
                 "shall not be considered to have been interrupted or terminated"),
        ],
        amounts=[["90 days maximum reconciliation resumption that does not interrupt separation", 90, 1]],
    ),
    rule(
        "CPP-55p1-3", "55.1(3)", "55.1", "applicationGate", THE_ACT,
        "One-year cohabitation gate for a s. 55.1 division: the "
        "persons subject to the division must have cohabited for a "
        "continuous period of at least one year in order for the "
        "division to take place; a continuous period of at least one "
        "year is determined in the manner prescribed by regulation "
        "(the Regulations are a named gap).",
        conditions=[
            "Persons subject to the division cohabited for a continuous period of at least one year",
        ],
        amounts=[["1 year minimum continuous cohabitation for a division", 1, 1]],
    ),
    rule(
        "CPP-55p1-4", "55.1(4)", "55.1", "definition", THE_ACT,
        "Period for a s. 55.1 division: in determining the period "
        "for which the unadjusted pensionable earnings of the persons "
        "subject to a division are divided, only the months during "
        "which the two persons cohabited are considered, and months "
        "of cohabitation are determined in the prescribed manner "
        "(the Regulations are a named gap).",
        conditions=[],
    ),
    rule(
        "CPP-55p1-5", "55.1(5)", "55.1", "power", MINISTER,
        "Minister's discretion to refuse or cancel a division: "
        "before a division under s. 55.1 is made, or within the "
        "prescribed period after it is made, the Minister may refuse "
        "to make the division or cancel it if satisfied that (a) "
        "benefits are payable to or in respect of both persons "
        "subject to the division, and (b) the amount of both "
        "benefits decreased when the division was made or would "
        "decrease when the division was proposed to be made.",
        conditions=[
            "Benefits are payable to or in respect of both persons subject to the division",
            "Amount of both benefits decreased at the time the division was made or would decrease at the time the division was proposed to be made",
        ],
    ),
]

DATA += [
    # =====================================================================
    # SECTION 55.2: AGREEMENTS, DIVISION MECHANICS, BARS, EFFECTS
    # (subsection (1) is repealed; no rule is carried for it)
    # =====================================================================
    rule(
        "CPP-55p2-2", "55.2(2)", "55.2", "definition", THE_ACT,
        "Agreements and court orders not binding on the Minister: "
        "except as provided in s. 55.2(3), where on or after June 4, "
        "1986 a written agreement between persons subject to a "
        "division under s. 55 or 55.1 was entered into, or a court "
        "order was made, the provisions of that agreement or order "
        "are not binding on the Minister for the purposes of a "
        "division under s. 55 or 55.1.",
        conditions=[
            "Written agreement was entered into, or court order was made, on or after June 4, 1986",
        ],
        overrides=[
            edge("exception", "55.2(3)", "Except as provided in subsection (3)",
                 "The binding-agreement rule of subsection 55.2(3) is the exception."),
        ],
    ),
    rule(
        "CPP-55p2-3", "55.2(3)", "55.2", "prohibition", MINISTER,
        "Agreement binding on the Minister: where a written "
        "agreement entered into on or after June 4, 1986 (a) contains "
        "a provision that expressly mentions this Act and indicates "
        "the intention that there be no division under s. 55 or "
        "55.1, (b) that provision is expressly permitted under the "
        "governing provincial law, (c) the agreement was entered into "
        "before the application day (for s. 55 and s. 55.1(1)(b)/(c) "
        "divisions) or before the divorce or nullity judgment (for "
        "s. 55.1(1)(a)), and (d) the provision has not been "
        "invalidated by a court order, the provision is binding on "
        "the Minister and the Minister shall not make a division "
        "under s. 55 or 55.1.",
        conditions=[
            "Agreement provision expressly mentions this Act and indicates the intention that there be no division",
            "Provision is expressly permitted under the provincial law that governs such agreements",
            "Agreement was entered into before the day of the application or before the judgment, as the case may be",
            "Provision has not been invalidated by a court order",
        ],
    ),
    rule(
        "CPP-55p2-4", "55.2(4)", "55.2", "duty", MINISTER,
        "Minister to notify the parties: the Minister shall, without "
        "delay after being informed of a judgment granting a divorce "
        "or a judgment of nullity of a marriage, or after receiving "
        "an application under s. 55 or s. 55.1(1)(b) or (c), notify "
        "each person subject to the division, in the prescribed "
        "manner, of the periods of unadjusted pensionable earnings "
        "to be divided and of any other information the Minister "
        "considers necessary.",
        conditions=[],
    ),
    rule(
        "CPP-55p2-5", "55.2(5)", "55.2", "definition", THE_ACT,
        "Division of base unadjusted pensionable earnings under "
        "s. 55.1: the base unadjusted pensionable earnings of each "
        "person for the period of cohabitation attributable to base "
        "contributions under this Act (determined as total "
        "pensionable earnings are determined in s. 78, a named gap) "
        "are added and divided equally, and the amount so divided is "
        "attributed to each person. Typed formula computes one half "
        "of the sum of the two persons' base unadjusted pensionable "
        "earnings.",
        conditions=[
            "There is a division under section 55.1",
        ],
        formula=rate("1/2", add(var("baseUPEPersonA"),
                                var("baseUPEPersonB"))),
        def_links=["CPP-55p1-4"],
    ),
    rule(
        "CPP-55p2-5p1", "55.2(5.1)", "55.2", "definition", THE_ACT,
        "Division of first additional unadjusted pensionable "
        "earnings under s. 55.1: the first additional unadjusted "
        "pensionable earnings of each person for the period of "
        "cohabitation attributable to first additional contributions "
        "under this Act (determined as total first additional "
        "pensionable earnings are determined in s. 78.1, a named "
        "gap) are added and divided equally, and the amount so "
        "divided is attributed to each person. Typed formula "
        "computes one half of the sum.",
        conditions=[
            "There is a division under section 55.1",
        ],
        formula=rate("1/2", add(var("firstAddUPEPersonA"),
                                var("firstAddUPEPersonB"))),
        def_links=["CPP-55p1-4"],
    ),
    rule(
        "CPP-55p2-5p2", "55.2(5.2)", "55.2", "definition", THE_ACT,
        "Division of second additional unadjusted pensionable "
        "earnings under s. 55.1: the second additional unadjusted "
        "pensionable earnings of each person for the period of "
        "cohabitation attributable to second additional "
        "contributions under this Act (determined as total second "
        "additional pensionable earnings are determined in s. 78.2, "
        "a named gap) are added and divided equally, and the amount "
        "so divided is attributed to each person. Typed formula "
        "computes one half of the sum.",
        conditions=[
            "There is a division under section 55.1",
        ],
        formula=rate("1/2", add(var("secondAddUPEPersonA"),
                                var("secondAddUPEPersonB"))),
        def_links=["CPP-55p1-4"],
    ),
    rule(
        "CPP-55p2-6", "55.2(6)", "55.2", "definition", THE_ACT,
        "Effect of a base division: if there is a division of base "
        "unadjusted pensionable earnings under s. 55.1 and under a "
        "provincial pension plan, the total base unadjusted "
        "pensionable earnings of a contributor for a year of "
        "division are the aggregate of the earnings attributed under "
        "s. 55.2(5) and the earnings attributed under the provincial "
        "pension plan. Typed formula computes the aggregate.",
        conditions=[
            "There is a division of base unadjusted pensionable earnings under section 55.1 and under a provincial pension plan",
        ],
        formula=add(var("baseAttributed551"), var("baseAttributedProvincial")),
        def_links=["CPP-55p2-5"],
    ),
    rule(
        "CPP-55p2-6p1", "55.2(6.1)", "55.2", "definition", THE_ACT,
        "Effect of a first additional division: if there is a "
        "division of first additional unadjusted pensionable "
        "earnings under s. 55.1 and under a provincial pension plan, "
        "the total first additional unadjusted pensionable earnings "
        "of a contributor for a year of division are the aggregate "
        "of the earnings attributed under s. 55.2(5.1) and the "
        "earnings attributed under the provincial pension plan. "
        "Typed formula computes the aggregate.",
        conditions=[
            "There is a division of first additional unadjusted pensionable earnings under section 55.1 and under a provincial pension plan",
        ],
        formula=add(var("firstAddAttributed551"),
                    var("firstAddAttributedProvincial")),
        def_links=["CPP-55p2-5p1"],
    ),
    rule(
        "CPP-55p2-6p2", "55.2(6.2)", "55.2", "definition", THE_ACT,
        "Effect of a second additional division: if there is a "
        "division of second additional unadjusted pensionable "
        "earnings under s. 55.1 and under a provincial pension plan, "
        "the total second additional unadjusted pensionable earnings "
        "of a contributor for a year of division are the aggregate "
        "of the earnings attributed under s. 55.2(5.2) and the "
        "earnings attributed under the provincial pension plan. "
        "Typed formula computes the aggregate.",
        conditions=[
            "There is a division of second additional unadjusted pensionable earnings under section 55.1 and under a provincial pension plan",
        ],
        formula=add(var("secondAddAttributed551"),
                    var("secondAddAttributedProvincial")),
        def_links=["CPP-55p2-5p2"],
    ),
    rule(
        "CPP-55p2-7", "55.2(7)", "55.2", "prohibition", MINISTER,
        "Provincial-plan months: no division under s. 55.1 is to be "
        "made for any month during which the persons subject to the "
        "division cohabited and for which either of them contributed "
        "to a provincial pension plan, unless the unadjusted "
        "pensionable earnings attributed under the provincial "
        "pension plan are divided for that month in a manner "
        "substantially similar to that described in s. 55.2 and "
        "s. 55.1 (months of cohabitation are determined in the "
        "prescribed manner, a named gap).",
        conditions=[],
    ),
    rule(
        "CPP-55p2-8", "55.2(8)", "55.2", "prohibition", MINISTER,
        "No division of base unadjusted pensionable earnings under "
        "s. 55.1 for a period of cohabitation: (a) for a year in "
        "which the total base unadjusted pensionable earnings of the "
        "persons do not exceed twice the Year's Basic Exemption, (b) "
        "for the period before a person reached 18 or after a person "
        "reached 70, (c) for the period in which a person was a "
        "beneficiary of a retirement pension under this Act or a "
        "provincial pension plan, or (d) for any month excluded from "
        "a person's contributory period by reason of disability.",
        conditions=[],
        amounts=[
            ["18 minimum age for a divisible period", 18, 1],
            ["70 maximum age for a divisible period", 70, 1],
        ],
    ),
    rule(
        "CPP-55p2-8p1", "55.2(8.1)", "55.2", "prohibition", MINISTER,
        "No division of first additional unadjusted pensionable "
        "earnings under s. 55.1 for a period of cohabitation: (a) "
        "for a year in which the total first additional unadjusted "
        "pensionable earnings of the persons do not exceed twice the "
        "Year's Basic Exemption, (b) for the period before a person "
        "reached 18 or after a person reached 70, or (c) for the "
        "period in which a person was a beneficiary of a retirement "
        "pension under this Act or a provincial pension plan.",
        conditions=[],
        amounts=[
            ["18 minimum age for a divisible period", 18, 1],
            ["70 maximum age for a divisible period", 70, 1],
        ],
    ),
    rule(
        "CPP-55p2-8p2", "55.2(8.2)", "55.2", "prohibition", MINISTER,
        "No division of second additional unadjusted pensionable "
        "earnings under s. 55.1 for a period of cohabitation: (a) "
        "for the period before a person reached 18 or after a person "
        "reached 70, or (b) for the period in which a person was a "
        "beneficiary of a retirement pension under this Act or a "
        "provincial pension plan. Unlike the base and first "
        "additional tiers, this tier carries no Year's Basic "
        "Exemption year bar.",
        conditions=[],
        amounts=[
            ["18 minimum age for a divisible period", 18, 1],
            ["70 maximum age for a divisible period", 70, 1],
        ],
    ),
    rule(
        "CPP-55p2-9", "55.2(9)", "55.2", "duty", MINISTER,
        "Payment of benefit after a s. 55.1 division: where there is "
        "a division under s. 55.1 and a benefit is or becomes payable "
        "to or in respect of either person for a month not later "
        "than the month following the month the division takes "
        "place, the basic amount of the benefit shall be calculated "
        "and adjusted in accordance with s. 46 and adjusted in "
        "accordance with s. 45(2) (both encoded in cpp-retirement) "
        "but subject to the division, and the adjusted benefit is "
        "paid effective the month following the month of the "
        "division; a benefit that was not payable without the "
        "division is not paid for the month of the division or any "
        "prior month.",
        conditions=[
            "There is a division under section 55.1",
            "Benefit is or becomes payable to or in respect of either person for a month not later than the month following the month in which the division takes place",
        ],
        overrides=[
            edge("subjectTo", "55.2(5)",
                 "but subject to the division",
                 "The recalculation is subject to the division effected by subsections 55.2(5) to (5.2)."),
        ],
    ),
    rule(
        "CPP-55p2-10", "55.2(10)", "55.2", "duty", MINISTER,
        "Notification of a s. 55.1 division: where there is a "
        "division under s. 55.1, both persons subject to the "
        "division, or their respective estates, shall be notified in "
        "the prescribed manner.",
        conditions=[
            "There is a division under section 55.1",
        ],
    ),
    rule(
        "CPP-55p2-11", "55.2(11)", "55.2", "power", GIC,
        "Regulations for s. 55.1 divisions: the Governor in Council "
        "may make regulations prescribing (a) the time, manner and "
        "form of applications for a division and their withdrawal, "
        "(b) the procedures for dealing with and approving "
        "applications and the information and evidence to be "
        "furnished, and (c) the effective dates of approval, of a "
        "division taking place, and of attribution of pensionable "
        "earnings following a division.",
        conditions=[],
    ),
    # =====================================================================
    # SECTION 55.3: INCAPACITY
    # =====================================================================
    rule(
        "CPP-55p3-1", "55.3(1)", "55.3", "power", MINISTER,
        "Incapacity deeming, person still incapable: where an "
        "application for a division is made under s. 55(1) or "
        "s. 55.1(1)(b) or (c), or the Minister receives the "
        "prescribed information under s. 55.1(1)(a), and the "
        "Minister is satisfied on evidence that the person subject "
        "to the division was incapable of forming or expressing an "
        "intention to apply or provide the information on the day "
        "the application was actually made or the information "
        "actually received, the Minister may deem the application to "
        "have been made (or the information received) in the first "
        "month in which a division could have taken place or in the "
        "month the Minister considers the person's last relevant "
        "period of incapacity to have commenced, whichever is later.",
        conditions=[
            "Application is made under subsection 55(1) or paragraph 55.1(1)(b) or (c), or prescribed information is received under paragraph 55.1(1)(a)",
            "Minister is satisfied on evidence that the person was incapable of forming or expressing an intention to make the application or provide the information on the day it was actually made or received",
        ],
        overrides=[
            edge("deeming",
                 "date an application for division is made or prescribed information is received, backdated for incapacity",
                 "the Minister may deem the application to have been made or the information to have been received in the first month in which a division could have taken place"),
        ],
    ),
    rule(
        "CPP-55p3-2", "55.3(2)", "55.3", "power", MINISTER,
        "Incapacity deeming, person who ceased to be incapable: "
        "where the Minister is satisfied on evidence that (a) the "
        "person was incapable before the day the application was "
        "actually made or the information actually received, (b) the "
        "person had ceased to be incapable before that day, and (c) "
        "the application was actually made or information received "
        "within the period beginning the day the person ceased to be "
        "incapable and comprising the same number of days as the "
        "period of incapacity (not exceeding twelve months), or, "
        "where that period is fewer than thirty days, not more than "
        "one month after the month the person ceased to be "
        "incapable, the Minister may deem the application to have "
        "been made (or the information received) in the first month "
        "in which a division could have taken place or in the month "
        "the last relevant period of incapacity commenced, whichever "
        "is later.",
        conditions=[
            "Person had been incapable of forming or expressing an intention before the day the application was actually made or the information actually received",
            "Person had ceased to be so incapable before that day",
            "Application was actually made or information actually received within the period of the same number of days as the period of incapacity (not exceeding twelve months), or within one month after the month of cessation where that period is fewer than thirty days",
        ],
        overrides=[
            edge("deeming",
                 "date an application for division is made or prescribed information is received, backdated for incapacity",
                 "the Minister may deem the application to have been made or the information to have been received in the first month in which a division could have taken place or in the month in which the Minister considers the person's last relevant period of incapacity to have commenced"),
        ],
        amounts=[
            ["12 months maximum incapacity period counted for the filing window", 12, 1],
            ["30 days threshold for the one-month filing window", 30, 1],
        ],
    ),
    rule(
        "CPP-55p3-3", "55.3(3)", "55.3", "definition", THE_ACT,
        "Period of incapacity: for the purposes of ss. 55.3(1) and "
        "(2), a period of incapacity must be a continuous period "
        "except as otherwise prescribed (the Regulations are a named "
        "gap).",
        conditions=[],
    ),
    rule(
        "CPP-55p3-4", "55.3(4)", "55.3", "applicationGate", THE_ACT,
        "Application of s. 55.3: the incapacity deeming rules apply "
        "only to individuals who were incapacitated on or after "
        "January 1, 1991.",
        conditions=[
            "Individual was incapacitated on or after January 1, 1991",
        ],
    ),
]

DATA += [
    # =====================================================================
    # POST-RETIREMENT BENEFIT: S. 44(1)(g) AND S. 59.1
    # =====================================================================
    rule(
        "CPP-44-1G", "44(1)", "44", "duty", MINISTER,
        "Post-retirement benefit entitlement: subject to Part II, a "
        "post-retirement benefit shall be paid to a beneficiary of a "
        "retirement pension under this Act or under a provincial "
        "pension plan who has made a contribution in respect of the "
        "post-retirement benefit (para. (g)). The other paragraphs "
        "of s. 44(1) belong to cpp-retirement, cpp-disability and "
        "the cpp-survivor-death blocks; the amount is s. 59.1 in "
        "this block (prose conditions marked debt).",
        conditions=[
            "Subject to Part II (including application and approval under s. 60(1), encoded in cpp-retirement)",
            "Person is a beneficiary of a retirement pension under this Act or under a provincial pension plan",
            "Person has made a contribution in respect of the post-retirement benefit",
        ],
        overrides=[
            edge("subjectTo", "60(1)", "Subject to this Part",
                 "Yields to Part II application, commencement and calculation rules; s. 60(1) is encoded in cpp-retirement, not in this slice."),
        ],
    ),
    rule(
        "CPP-59p1-1", "59.1(1)", "59.1", "definition", THE_ACT,
        "Amount of post-retirement benefit: a post-retirement "
        "benefit payable to a contributor is a basic monthly amount "
        "equal to the aggregate of the amounts calculated under "
        "ss. 59.1(1.1) (base portion), (3) (first additional "
        "portion) and (5) (second additional portion). Typed formula "
        "computes the aggregate of the three portions.",
        conditions=[],
        formula=add(add(var("basePRBPortion"), var("firstAddPRBPortion")),
                    var("secondAddPRBPortion")),
        def_links=["CPP-59p1-1p1", "CPP-59p1-3", "CPP-59p1-5"],
    ),
    rule(
        "CPP-59p1-1p1", "59.1(1.1)", "59.1", "definition", THE_ACT,
        "Base portion of the post-retirement benefit: subject to "
        "ss. 59.1(2) and (7), the amount used for s. 59.1(1) is "
        "[(A x F/B) x C x D x E]/12, where A is the amount "
        "determined under s. 53(1) (a named gap) for the year before "
        "the year the benefit commences, B is the Year's Maximum "
        "Pensionable Earnings for that year, C is 0.00625, D is the "
        "Maximum Pensionable Earnings Average for the commencement "
        "year, E is the s. 46(3) or (3.1) adjustment factor based on "
        "the contributor's age on January 1 of the commencement year "
        "(s. 46 is encoded in cpp-retirement), and F is G/H, the "
        "share of s. 53(1)(b) earnings made under this Act. Prose "
        "formula debt: the formula divides by the variable B and "
        "takes F as the quotient G/H, which the Expr type cannot "
        "state (prose conditions marked debt).",
        conditions=[
            "Subject to subsections 59.1(2) and (7)",
        ],
        overrides=[
            edge("subjectTo", "59.1(2)", "Subject to subsections (2) and (7)",
                 "Yields to the retirement-year adjustment of A in subsection 59.1(2) and the age-70 factor rule of subsection 59.1(7)."),
            edge("subjectTo", "59.1(7)", "Subject to subsections (2) and (7)"),
        ],
        amounts=[["0.00625 factor C for the base post-retirement benefit portion", 625, 100000]],
    ),
    rule(
        "CPP-59p1-2", "59.1(2)", "59.1", "definition", THE_ACT,
        "Adjusted A for the base portion in the retirement year: "
        "for the s. 59.1(1.1) calculation, if the contributor's base "
        "unadjusted pensionable earnings are earned in the year the "
        "contributory period ends under s. 49(b)(iii) (s. 49 is "
        "encoded in cpp-retirement), A is the greater of (a) zero "
        "and (b) the s. 53(1) amount minus the Year's Maximum "
        "Pensionable Earnings for that year multiplied by the months "
        "in the year before the retirement pension becomes payable "
        "and divided by 12. Typed formula computes that excess, "
        "floored at zero.",
        conditions=[
            "Base unadjusted pensionable earnings are earned in the year in which the contributory period ends under subparagraph 49(b)(iii)",
        ],
        formula=excess(var("baseUPE"),
                       mul(var("ympe"),
                           rate("1/12", var("monthsBeforePension")))),
        def_links=["CPP-59p1-1p1"],
    ),
    rule(
        "CPP-59p1-3", "59.1(3)", "59.1", "definition", THE_ACT,
        "First additional portion of the post-retirement benefit: "
        "subject to ss. 59.1(4) and (7), the amount used for "
        "s. 59.1(1) is [(A x F/B) x C x D x E]/12, where A is the "
        "amount determined under s. 53.1(1) (a named gap) for the "
        "year before the commencement year, phased in at 0.15 for a "
        "2020 commencement (2019 amount), 0.3 for 2021, 0.5 for 2022 "
        "and 0.75 for 2023, B is the Year's Maximum Pensionable "
        "Earnings for that year, C is 0.00208, D is the Maximum "
        "Pensionable Earnings Average for the commencement year, E "
        "is the s. 46(3.1) adjustment factor based on the "
        "contributor's age on January 1 of the commencement year, "
        "and F is G/H, the share of s. 53.1(1)(b) earnings made "
        "under this Act. Prose formula debt: variable division by B "
        "and the quotient F, which the Expr type cannot state "
        "(prose conditions marked debt).",
        conditions=[
            "Subject to subsections 59.1(4) and (7)",
            "Phase-in multiplier on A is 0.15 for a benefit commencing in 2020, 0.3 in 2021, 0.5 in 2022 and 0.75 in 2023",
        ],
        overrides=[
            edge("subjectTo", "59.1(4)", "Subject to subsections (4) and (7)",
                 "Yields to the retirement-year adjustment of A in subsection 59.1(4) and the age-70 factor rule of subsection 59.1(7)."),
            edge("subjectTo", "59.1(7)", "Subject to subsections (4) and (7)"),
        ],
        amounts=[
            ["0.00208 factor C for the first additional post-retirement benefit portion", 208, 100000],
            ["0.15 phase-in multiplier for a 2020 commencement", 15, 100],
            ["0.3 phase-in multiplier for a 2021 commencement", 3, 10],
            ["0.5 phase-in multiplier for a 2022 commencement", 1, 2],
            ["0.75 phase-in multiplier for a 2023 commencement", 3, 4],
        ],
    ),
    rule(
        "CPP-59p1-4", "59.1(4)", "59.1", "definition", THE_ACT,
        "Adjusted A for the first additional portion in the "
        "retirement year: for the s. 59.1(3) calculation, if the "
        "contributor's first additional unadjusted pensionable "
        "earnings are earned in the year the first additional "
        "contributory period ends under s. 49.1(c) (s. 49.1 is "
        "encoded in cpp-retirement), A is the greater of (a) zero "
        "and (b) the s. 53.1(1) amount minus the Year's Maximum "
        "Pensionable Earnings for that year multiplied by the months "
        "in the year before the retirement pension becomes payable "
        "and divided by 12. Typed formula computes that excess, "
        "floored at zero.",
        conditions=[
            "First additional unadjusted pensionable earnings are earned in the year in which the first additional contributory period ends under paragraph 49.1(c)",
        ],
        formula=excess(var("firstAddUPE"),
                       mul(var("ympe"),
                           rate("1/12", var("monthsBeforePension")))),
        def_links=["CPP-59p1-3"],
    ),
    rule(
        "CPP-59p1-5", "59.1(5)", "59.1", "definition", THE_ACT,
        "Second additional portion of the post-retirement benefit: "
        "subject to ss. 59.1(6) and (7), the amount used for "
        "s. 59.1(1) is [(A x F/B) x C x D x E]/12, where A is the "
        "amount determined under s. 53.2 (a named gap) for the year "
        "before the commencement year, B is the Year's Maximum "
        "Pensionable Earnings for that year, C is 0.00833, D is the "
        "Maximum Pensionable Earnings Average for the commencement "
        "year, E is the s. 46(3.1) adjustment factor based on the "
        "contributor's age on January 1 of the commencement year, "
        "and F is G/H, the share of s. 53.2(1)(b) earnings made "
        "under this Act. Prose formula debt: variable division by B "
        "and the quotient F, which the Expr type cannot state "
        "(prose conditions marked debt).",
        conditions=[
            "Subject to subsections 59.1(6) and (7)",
        ],
        overrides=[
            edge("subjectTo", "59.1(6)", "Subject to subsections (6) and (7)",
                 "Yields to the retirement-year adjustment of A in subsection 59.1(6) and the age-70 factor rule of subsection 59.1(7)."),
            edge("subjectTo", "59.1(7)", "Subject to subsections (6) and (7)"),
        ],
        amounts=[["0.00833 factor C for the second additional post-retirement benefit portion", 833, 100000]],
    ),
    rule(
        "CPP-59p1-6", "59.1(6)", "59.1", "definition", THE_ACT,
        "Adjusted A for the second additional portion in the "
        "retirement year: for the s. 59.1(5) calculation, if the "
        "contributor's second additional unadjusted pensionable "
        "earnings are earned in the year the second additional "
        "contributory period ends under s. 49.2(c) (s. 49.2 is "
        "encoded in cpp-retirement), A is the greater of (a) zero "
        "and (b) the s. 53.2 amount minus the Year's Additional "
        "Maximum Pensionable Earnings for that year multiplied by "
        "the months in the year before the retirement pension "
        "becomes payable and divided by 12. Typed formula computes "
        "that excess, floored at zero.",
        conditions=[
            "Second additional unadjusted pensionable earnings are earned in the year in which the second additional contributory period ends under paragraph 49.2(c)",
        ],
        formula=excess(var("secondAddUPE"),
                       mul(var("yampe"),
                           rate("1/12", var("monthsBeforePension")))),
        def_links=["CPP-59p1-5"],
    ),
    rule(
        "CPP-59p1-7", "59.1(7)", "59.1", "definition", THE_ACT,
        "Age-70 adjustment factor cap: for the calculations under "
        "ss. 59.1(1.1), (3) and (5), if the contributor is 70 years "
        "of age or older, the adjustment factor E in each of those "
        "subsections is that of a contributor who is 70 years of "
        "age, so no further late-commencement enhancement accrues "
        "past age 70.",
        conditions=[
            "Contributor is 70 years of age or older",
        ],
        overrides=[
            edge("deeming",
                 "adjustment factor E for a contributor aged 70 or older, taken as the age-70 factor",
                 "the adjustment factor referred to in E in each of those subsections is that of a contributor who is 70 years of age"),
        ],
        amounts=[["70 age at which the adjustment factor is capped", 70, 1]],
    ),
    # =====================================================================
    # SECTION 65.1: PENSION SHARING (ASSIGNMENT OF RETIREMENT PENSION)
    # (subsection (2) is repealed; no rule is carried for it)
    # =====================================================================
    rule(
        "CPP-65p1-1", "65.1(1)", "65.1", "power", MINISTER,
        "Approval of pension sharing: notwithstanding s. 65(1) "
        "(encoded in cpp-retirement) but subject to this section, "
        "the Minister may approve the assignment of a portion of a "
        "contributor's retirement pension to the contributor's "
        "spouse or common-law partner, on application in prescribed "
        "manner and form by the contributor or the spouse or "
        "common-law partner, if the circumstances of s. 65.1(6) "
        "(both spouses receiving pensions) or s. 65.1(7) (single "
        "contributor) exist.",
        conditions=[
            "Application is made in prescribed manner and form by the contributor or the spouse or common-law partner",
            "Circumstances described in subsection 65.1(6) or 65.1(7) exist",
        ],
        overrides=[
            edge("notwithstanding", "65(1)", "Notwithstanding subsection 65(1)",
                 "Pension sharing is an exception to the s. 65(1) non-assignability rule, which is encoded in cpp-retirement, not in this slice."),
            edge("subjectTo", "65.1(6)", "but subject to this section",
                 "Yields to the double and single assignment circumstances of subsections 65.1(6) and (7) and the rest of this section."),
            edge("subjectTo", "65.1(7)", "but subject to this section"),
        ],
    ),
    rule(
        "CPP-65p1-3", "65.1(3)", "65.1", "definition", THE_ACT,
        "Agreements and court orders not binding on the Minister "
        "(pension sharing): except as provided in s. 65.1(4), where "
        "on or after June 4, 1986 a written agreement between persons "
        "subject to an assignment under this section was entered "
        "into, or a court order was made, the provisions of that "
        "agreement or order are not binding on the Minister for the "
        "purposes of an assignment under this section.",
        conditions=[
            "Written agreement was entered into, or court order was made, on or after June 4, 1986",
        ],
        overrides=[
            edge("exception", "65.1(4)", "Except as provided in subsection (4)",
                 "The binding-agreement rule of subsection 65.1(4) is the exception."),
        ],
    ),
    rule(
        "CPP-65p1-4", "65.1(4)", "65.1", "prohibition", MINISTER,
        "Agreement binding on the Minister (pension sharing): where "
        "a written agreement entered into on or after June 4, 1986 "
        "(a) contains a provision that expressly mentions this Act "
        "and indicates the intention that there be no assignment "
        "under this section, (b) that provision is expressly "
        "permitted under the governing provincial law, (c) the "
        "agreement was entered into before the day of the "
        "application for the assignment, and (d) the provision has "
        "not been invalidated by a court order, the provision is "
        "binding on the Minister and the Minister shall not approve "
        "an assignment under this section.",
        conditions=[
            "Agreement provision expressly mentions this Act and indicates the intention that there be no assignment under this section",
            "Provision is expressly permitted under the provincial law that governs such agreements",
            "Agreement was entered into before the day of the application for the assignment",
            "Provision has not been invalidated by a court order",
        ],
    ),
    rule(
        "CPP-65p1-5", "65.1(5)", "65.1", "duty", MINISTER,
        "Minister to notify the other spouse: the Minister shall, "
        "forthwith after receiving an application from one spouse or "
        "one common-law partner for an assignment under this "
        "section, notify the other spouse or common-law partner, in "
        "prescribed manner, that the application has been made, and "
        "of such other information as the Minister deems necessary.",
        conditions=[],
    ),
    rule(
        "CPP-65p1-6", "65.1(6)", "65.1", "applicationGate", THE_ACT,
        "Double assignment: where (a) a retirement pension is "
        "payable to both spouses or both common-law partners under "
        "this Act, or (b) a retirement pension is payable to one "
        "spouse or partner under this Act and to the other under a "
        "provincial pension plan and a s. 80 agreement (a named gap) "
        "provides for an assignment in this circumstance, the "
        "assignment shall be made in respect of both retirement "
        "pensions and, in the paragraph (b) case, in accordance with "
        "the agreement.",
        conditions=[
            "Retirement pension is payable to both spouses or both common-law partners under this Act, or to one under this Act and the other under a provincial pension plan with a section 80 agreement providing for assignment",
        ],
    ),
    rule(
        "CPP-65p1-7", "65.1(7)", "65.1", "applicationGate", THE_ACT,
        "Single assignment: where (a) one spouse or common-law "
        "partner is a contributor under this Act and the other is "
        "not a contributor under either this Act or a provincial "
        "pension plan, (b) a retirement pension is payable under "
        "this Act to the contributor, and (c) the non-contributor "
        "has reached 60 years of age, the assignment shall be made "
        "only in respect of the retirement pension of the "
        "contributor.",
        conditions=[
            "One spouse or common-law partner is a contributor under this Act and the other is not a contributor under this Act or a provincial pension plan",
            "Retirement pension is payable under this Act to the contributor",
            "Non-contributor has reached 60 years of age",
        ],
        amounts=[["60 minimum age of the non-contributor for a single assignment", 60, 1]],
    ),
    rule(
        "CPP-65p1-8JCP", "65.1(8)", "65.1", "definition", THE_ACT,
        "Definition, joint contributory period: the period "
        "commencing on January 1, 1966 or with the month in which "
        "the elder of the two spouses or common-law partners reaches "
        "18 years of age, whichever is later, and ending (a) where "
        "both are contributors, with the month in which the later of "
        "their respective contributory periods ends, or (b) where "
        "only one is a contributor, with the later of the month the "
        "contributor's contributory period ends and the earlier of "
        "the month the non-contributor reaches 70 and the month an "
        "application for an assignment is approved, excluding, where "
        "s. 65.1(6) applies, any month excluded from both spouses' "
        "contributory periods under s. 49(c) or (d) (s. 49 is "
        "encoded in cpp-retirement).",
        conditions=[],
        amounts=[
            ["18 age of the elder spouse at the start of the joint contributory period", 18, 1],
            ["70 age of the non-contributor at the end of the joint contributory period", 70, 1],
        ],
    ),
    rule(
        "CPP-65p1-8FJCP", "65.1(8)", "65.1", "definition", THE_ACT,
        "Definition, first additional joint contributory period: the "
        "period commencing on January 1, 2019 or with the month in "
        "which the elder of the two spouses or common-law partners "
        "reaches 18 years of age, whichever is later, and ending (a) "
        "if both are contributors, with the month in which the later "
        "of their respective first additional contributory periods "
        "ends, or (b) if only one is a contributor, with the later of "
        "the month the contributor's first additional contributory "
        "period ends and the earlier of the month the non-contributor "
        "reaches 70 and the month an application for an assignment "
        "is approved.",
        conditions=[],
        amounts=[
            ["18 age of the elder spouse at the start of the first additional joint contributory period", 18, 1],
            ["70 age of the non-contributor at the end of the first additional joint contributory period", 70, 1],
        ],
    ),
    rule(
        "CPP-65p1-8SJCP", "65.1(8)", "65.1", "definition", THE_ACT,
        "Definition, second additional joint contributory period: "
        "the period commencing on January 1, 2024 or with the month "
        "in which the elder of the two spouses or common-law "
        "partners reaches 18 years of age, whichever is later, and "
        "ending (a) if both are contributors, with the month in "
        "which the later of their respective second additional "
        "contributory periods ends, or (b) if only one is a "
        "contributor, with the later of the month the contributor's "
        "second additional contributory period ends and the earlier "
        "of the month the non-contributor reaches 70 and the month "
        "an application for an assignment is approved.",
        conditions=[],
        amounts=[
            ["18 age of the elder spouse at the start of the second additional joint contributory period", 18, 1],
            ["70 age of the non-contributor at the end of the second additional joint contributory period", 70, 1],
        ],
    ),
    rule(
        "CPP-65p1-8COHAB", "65.1(8)", "65.1", "definition", THE_ACT,
        "Definition, period of cohabitation (for s. 65.1(9)): "
        "period of cohabitation has the prescribed meaning (the "
        "Regulations are a named gap), but in all cases is deemed to "
        "end with the month in which the joint contributory period "
        "ends.",
        conditions=[],
        overrides=[
            edge("deeming",
                 "end of the period of cohabitation, fixed at the end of the joint contributory period",
                 "shall be deemed to end with the month in which the joint contributory period ends"),
        ],
        def_links=["CPP-65p1-8JCP"],
    ),
    rule(
        "CPP-65p1-9", "65.1(9)", "65.1", "definition", THE_ACT,
        "Portion of pension assignable: the portion of a "
        "contributor's retirement pension to be assigned to the "
        "spouse or common-law partner is the aggregate of (a) the "
        "s. 46(1)(a) portion of the pension, adjusted under s. 45, "
        "multiplied by 50 percent of the ratio of cohabitation "
        "months to joint contributory period months, (b) the "
        "s. 46(1)(b) portion multiplied by 50 percent of the ratio "
        "of cohabitation months to first additional joint "
        "contributory period months, and (c) the s. 46(1)(c) portion "
        "multiplied by 50 percent of the ratio of cohabitation "
        "months to second additional joint contributory period "
        "months (ss. 45 and 46(1) are encoded in cpp-retirement). "
        "Typed formula computes the aggregate of the three "
        "paragraph amounts; each paragraph's own computation "
        "multiplies by a ratio of two month counts, a variable "
        "division the Expr type cannot state, so the paragraph "
        "computations stay in prose (prose conditions marked debt).",
        conditions=[],
        formula=add(add(var("baseSharePortion"),
                        var("firstAddSharePortion")),
                    var("secondAddSharePortion")),
        amounts=[["50 percent sharing fraction in each paragraph of subsection 65.1(9)", 1, 2]],
        def_links=["CPP-65p1-8JCP", "CPP-65p1-8FJCP",
                   "CPP-65p1-8SJCP", "CPP-65p1-8COHAB"],
    ),
    rule(
        "CPP-65p1-10", "65.1(10)", "65.1", "definition", THE_ACT,
        "When an assignment commences: an assignment under s. 65.1 "
        "commences with the month following the month in which the "
        "application for the assignment is approved.",
        conditions=[],
    ),
    rule(
        "CPP-65p1-11", "65.1(11)", "65.1", "definition", THE_ACT,
        "When an assignment ceases: an assignment under s. 65.1 "
        "ceases with the earliest of (a) the month in which either "
        "spouse or common-law partner dies, (b) the twelfth month "
        "following the month the spouses or partners commence to "
        "live separate and apart within the meaning of "
        "s. 55.1(2)(a) and (b) (with references there read as "
        "references to spouses or common-law partners), (c) where "
        "s. 65.1(7) applies, the month the non-contributor becomes a "
        "contributor, (d) the month a decree absolute of divorce, a "
        "Divorce Act divorce judgment or a judgment of nullity is "
        "issued, and (e) the month following the month the Minister "
        "approves a written cancellation request or requests from "
        "both spouses or partners.",
        conditions=[],
        amounts=[["12 twelfth month after living separate and apart at which an assignment ceases", 12, 1]],
        def_links=["CPP-55p1-2"],
    ),
    rule(
        "CPP-65p1-11p1", "65.1(11.1)", "65.1", "permission",
        "either spouse or either common-law partner",
        "Request for reinstatement: where an assignment ceased "
        "under s. 65.1(11)(e) (joint written cancellation), either "
        "spouse or either common-law partner may make a request in "
        "writing to the Minister to have the assignment reinstated.",
        conditions=[
            "Assignment ceased under paragraph 65.1(11)(e)",
        ],
    ),
    rule(
        "CPP-65p1-11p2", "65.1(11.2)", "65.1", "definition", THE_ACT,
        "When reinstatement is effective: an assignment is "
        "reinstated on the first day of the month following the "
        "month in which the Minister approves the request under "
        "s. 65.1(11.1).",
        conditions=[],
    ),
    rule(
        "CPP-65p1-12", "65.1(12)", "65.1", "duty", MINISTER,
        "Notification of assignment: on the Minister's approval of "
        "an assignment under s. 65.1, both spouses or both "
        "common-law partners shall be notified in the prescribed "
        "manner.",
        conditions=[
            "Minister has approved an assignment under section 65.1",
        ],
    ),
]

QUOTES = {
    "CPP-48-2":
        "In calculating the average monthly pensionable earnings of a "
        "contributor in accordance with subsection (1) for the purpose of "
        "calculating or recalculating benefits payable for a month "
        "commencing on or after January 1, 1978, there may be deducted",
    "CPP-48-3":
        "Where a contributor's contributory period ends after the month "
        "preceding the month in which he reaches sixty-five years of age",
    "CPP-48-4":
        "Where the number of months remaining after making any deduction "
        "under subsection (2) or (3) from the total number of months in "
        "the contributory period of a contributor exceeds one hundred "
        "and twenty",
    "CPP-48-5":
        "The percentage used in a calculation of the amount of average "
        "monthly pensionable earnings under subsection (4) is to be used "
        "in the calculation of other benefits based on that amount.",
    "CPP-53p3-1":
        "An amount, determined by the following formula, shall be "
        "attributed to a contributor for a year during which they were a "
        "family allowance recipient with respect to one child",
    "CPP-53p3-2":
        "If the contributor is a family allowance recipient with respect "
        "to more than one child in a year, an amount shall be attributed "
        "to the contributor for that year that is the greater of each "
        "amount determined under subsection (1)",
    "CPP-53p3-3":
        "for the year in which a retirement pension becomes payable "
        "under this Act, the contributor's basic exemption is equal to "
        "that proportion of the amount of the Year's Basic Exemption",
    "CPP-53p3-4":
        "for a year in which the contributor's first additional "
        "contributory period begins or ends, the amount to be attributed "
        "to the contributor is equal to that proportion of the amount "
        "determined in accordance with subsection (1)",
    "CPP-53p3-5":
        "the Year's Maximum Pensionable Earnings for the year in which "
        "their first additional contributory period begins is replaced "
        "by the prorated portion determined by the formula",
    "CPP-53p4-1":
        "An amount, determined by the following formula, shall be "
        "attributed to a contributor for a year during which they were a "
        "family allowance recipient with respect to one child",
    "CPP-53p4-2":
        "If the contributor is a family allowance recipient with respect "
        "to more than one child in a year, an amount shall be attributed "
        "to the contributor for that year that is the greater of each "
        "amount determined under subsection (1)",
    "CPP-53p4-3":
        "for a year in which the contributor's second additional "
        "contributory period begins or ends, the amount to be attributed "
        "to the contributor is equal to that proportion of the amount "
        "determined in accordance with subsection (1)",
    "CPP-53p4-4":
        "the Year's Maximum Pensionable Earnings for the year in which "
        "their second additional contributory period begins is replaced "
        "by the prorated portion determined by the formula",
    "CPP-53p5":
        "the amount of the first additional unadjusted pensionable "
        "earnings of a contributor for the year determined under section "
        "53.1 is to be replaced by that amount",
    "CPP-53p6":
        "the amount of the second additional unadjusted pensionable "
        "earnings of a contributor for the year determined under section "
        "53.2 is to be replaced by that amount",
    "CPP-54":
        "The amount of the base unadjusted pensionable earnings of a "
        "contributor for a year determined under section 53 is to be "
        "adjusted for each year in which there is a division of base "
        "unadjusted pensionable earnings under section 55 or 55.1 and "
        "under a provincial pension plan.",
    "CPP-54p1":
        "The amount of the first additional unadjusted pensionable "
        "earnings of a contributor for a year determined under section "
        "53.1 is to be adjusted for each year in which there is a "
        "division of those earnings under section 55.1 and under a "
        "provincial pension plan.",
    "CPP-54p2":
        "The amount of the second additional unadjusted pensionable "
        "earnings of a contributor for a year determined under section "
        "53.2 is to be adjusted for each year in which there is a "
        "division of those earnings under section 55.1 and under a "
        "provincial pension plan.",
    "CPP-55-1":
        "an application for a division of the unadjusted pensionable "
        "earnings of former spouses may be made in writing to the "
        "Minister by or on behalf of either former spouse",
    "CPP-55-2":
        "the former spouses must have cohabited for at least thirty-six "
        "consecutive months during the marriage before an application "
        "made under subsection (1) may be approved by the Minister",
    "CPP-55-3":
        "only those months during which the former spouses cohabited "
        "during the marriage shall be considered",
    "CPP-55-4":
        "shall be added and then divided equally and the unadjusted "
        "pensionable earnings so divided shall be attributed to each "
        "former spouse",
    "CPP-55-5":
        "the total unadjusted pensionable earnings of a contributor for "
        "a year of division shall be the aggregate of his unadjusted "
        "pensionable earnings attributed under subsection (4) and his "
        "unadjusted pensionable earnings attributed under a provincial "
        "pension plan",
    "CPP-55-6":
        "No division of unadjusted pensionable earnings for a period of "
        "cohabitation shall be made",
    "CPP-55-7":
        "the basic amount of the benefit shall be calculated and "
        "adjusted in accordance with section 45 but subject to the "
        "division of unadjusted pensionable earnings made under this "
        "section",
    "CPP-55-8":
        "an applicant and the former spouse or the former spouse's "
        "estate shall be notified in a manner prescribed by regulation",
    "CPP-55-9":
        "The Governor in Council may make regulations prescribing the "
        "time, manner and form of making applications for division of "
        "unadjusted pensionable earnings",
    "CPP-55p1-1":
        "a division of unadjusted pensionable earnings shall take place "
        "in the following circumstances",
    "CPP-55p1-2":
        "persons subject to a division of unadjusted pensionable "
        "earnings shall be deemed to have lived separate and apart for "
        "any period during which they lived apart",
    "CPP-55p1-3":
        "persons subject to a division of unadjusted pensionable "
        "earnings must have cohabited for a continuous period of at "
        "least one year in order for the division to take place",
    "CPP-55p1-4":
        "only those months during which the two persons cohabited shall "
        "be considered",
    "CPP-55p1-5":
        "the Minister may refuse to make the division or may cancel the "
        "division",
    "CPP-55p2-2":
        "the provisions of that agreement or court order are not binding "
        "on the Minister for the purposes of a division of unadjusted "
        "pensionable earnings under section 55 or 55.1",
    "CPP-55p2-3":
        "that provision of the agreement is binding on the Minister and, "
        "consequently, the Minister shall not make a division under "
        "section 55 or 55.1",
    "CPP-55p2-4":
        "The Minister shall, without delay after being informed of a "
        "judgment granting a divorce or a judgment of nullity of a "
        "marriage or after receiving an application under section 55 or "
        "paragraph 55.1(1)(b) or (c), notify each of the persons subject "
        "to the division",
    "CPP-55p2-5":
        "are to be added and then divided equally, and the base "
        "unadjusted pensionable earnings so divided are to be attributed "
        "to each person",
    "CPP-55p2-5p1":
        "are to be added and then divided equally, and the first "
        "additional unadjusted pensionable earnings so divided are to "
        "be attributed to each person",
    "CPP-55p2-5p2":
        "are to be added and then divided equally, and the second "
        "additional unadjusted pensionable earnings so divided are to "
        "be attributed to each person",
    "CPP-55p2-6":
        "the total base unadjusted pensionable earnings of a contributor "
        "for a year of division are the aggregate of their base "
        "unadjusted pensionable earnings attributed under subsection (5) "
        "and their base unadjusted pensionable earnings attributed under "
        "a provincial pension plan",
    "CPP-55p2-6p1":
        "the total first additional unadjusted pensionable earnings of a "
        "contributor for a year of division are the aggregate of their "
        "first additional unadjusted pensionable earnings attributed "
        "under subsection (5.1) and their first additional unadjusted "
        "pensionable earnings attributed under a provincial pension plan",
    "CPP-55p2-6p2":
        "the total second additional unadjusted pensionable earnings of "
        "a contributor for a year of division are the aggregate of their "
        "second additional unadjusted pensionable earnings attributed "
        "under subsection (5.2) and their second additional unadjusted "
        "pensionable earnings attributed under a provincial pension plan",
    "CPP-55p2-7":
        "No division of unadjusted pensionable earnings under section "
        "55.1 is to be made for any month during which the persons "
        "subject to the division cohabited and for which either of them "
        "contributed to a provincial pension plan",
    "CPP-55p2-8":
        "No division of base unadjusted pensionable earnings under "
        "section 55.1 for a period of cohabitation of the persons "
        "subject to the division is to be made",
    "CPP-55p2-8p1":
        "No division of first additional unadjusted pensionable earnings "
        "under section 55.1 for a period of cohabitation of the persons "
        "subject to the division is to be made",
    "CPP-55p2-8p2":
        "No division of second additional unadjusted pensionable "
        "earnings under section 55.1 for a period of cohabitation of "
        "the persons subject to the division is to be made",
    "CPP-55p2-9":
        "the basic amount of the benefit shall be calculated and "
        "adjusted in accordance with section 46 and adjusted in "
        "accordance with subsection 45(2) but subject to the division",
    "CPP-55p2-10":
        "both persons subject to the division, or their respective "
        "estates, shall be notified in the prescribed manner",
    "CPP-55p2-11":
        "The Governor in Council may make regulations prescribing",
    "CPP-55p3-1":
        "the Minister may deem the application to have been made or the "
        "information to have been received in the first month in which a "
        "division could have taken place",
    "CPP-55p3-2":
        "the Minister may deem the application to have been made or the "
        "information to have been received in the first month in which a "
        "division could have taken place or in the month in which the "
        "Minister considers the person's last relevant period of "
        "incapacity to have commenced",
    "CPP-55p3-3":
        "a period of incapacity must be a continuous period except as "
        "otherwise prescribed",
    "CPP-55p3-4":
        "This section applies only to individuals who were incapacitated "
        "on or after January 1, 1991.",
    "CPP-44-1G":
        "a post-retirement benefit shall be paid to a beneficiary of a "
        "retirement pension under this Act or under a provincial pension "
        "plan who has made a contribution in respect of the "
        "post-retirement benefit",
    "CPP-59p1-1":
        "A post-retirement benefit payable to a contributor is a basic "
        "monthly amount that is equal to the aggregate of the amounts "
        "calculated as provided in subsections (1.1), (3) and (5).",
    "CPP-59p1-1p1":
        "the amount that is to be used for the purpose of subsection (1) "
        "is determined by the formula",
    "CPP-59p1-2":
        "the amount determined for A in that subsection is the greater "
        "of (a) zero, and (b) the amount that is calculated by "
        "subtracting the Year's Maximum Pensionable Earnings for that "
        "year",
    "CPP-59p1-3":
        "if the post-retirement benefit commences in 2020, A is the "
        "amount for 2019, multiplied by 0.15",
    "CPP-59p1-4":
        "the amount determined for A in that subsection is the greater "
        "of (a) zero, and (b) the amount that is calculated by "
        "subtracting the Year's Maximum Pensionable Earnings for that "
        "year",
    "CPP-59p1-5":
        "the amount that is to be used for the purpose of subsection (1) "
        "is determined by the formula",
    "CPP-59p1-6":
        "the amount determined for A in that subsection is the greater "
        "of (a) zero, and (b) the amount that is calculated by "
        "subtracting the Year's Additional Maximum Pensionable Earnings "
        "for that year",
    "CPP-59p1-7":
        "if the contributor is 70 years of age or older, the adjustment "
        "factor referred to in E in each of those subsections is that of "
        "a contributor who is 70 years of age",
    "CPP-65p1-1":
        "the Minister may approve the assignment of a portion of a "
        "contributor's retirement pension to the contributor's spouse or "
        "common-law partner",
    "CPP-65p1-3":
        "the provisions of that agreement or court order are not binding "
        "on the Minister for the purposes of an assignment under this "
        "section",
    "CPP-65p1-4":
        "that provision of the agreement is binding on the Minister and, "
        "consequently, the Minister shall not approve an assignment "
        "under this section",
    "CPP-65p1-5":
        "The Minister shall, forthwith after receiving an application "
        "from one spouse or from one common-law partner for an "
        "assignment under this section, notify the other spouse or "
        "common-law partner",
    "CPP-65p1-6":
        "the assignment shall be made in respect of both retirement "
        "pensions",
    "CPP-65p1-7":
        "the assignment shall be made only in respect of the retirement "
        "pension of the contributor",
    "CPP-65p1-8JCP":
        "joint contributory period means the period commencing on "
        "January 1, 1966 or with the month in which the elder of the two "
        "spouses or of the two common-law partners reaches eighteen "
        "years of age, whichever is later",
    "CPP-65p1-8FJCP":
        "first additional joint contributory period means the period "
        "commencing on January 1, 2019 or with the month in which the "
        "elder of the two spouses or of the two common-law partners "
        "reaches 18 years of age, whichever is later",
    "CPP-65p1-8SJCP":
        "second additional joint contributory period means the period "
        "commencing on January 1, 2024 or with the month in which the "
        "elder of the two spouses or of the two common-law partners "
        "reaches 18 years of age, whichever is later",
    "CPP-65p1-8COHAB":
        "period of cohabitation has the prescribed meaning, but in all "
        "cases shall be deemed to end with the month in which the joint "
        "contributory period ends",
    "CPP-65p1-9":
        "The portion of a contributor's retirement pension to be "
        "assigned to the contributor's spouse or common-law partner "
        "under this section is an amount equal to the aggregate of",
    "CPP-65p1-10":
        "An assignment under this section commences with the month "
        "following the month in which the application for the assignment "
        "is approved.",
    "CPP-65p1-11":
        "An assignment under this section ceases with the earliest of",
    "CPP-65p1-11p1":
        "either spouse or either common-law partner may make a request "
        "in writing to the Minister to have the assignment reinstated",
    "CPP-65p1-11p2":
        "An assignment shall be reinstated on the first day of the month "
        "following the month in which the Minister approves the request "
        "referred to in subsection (11.1).",
    "CPP-65p1-12":
        "On approval by the Minister of an assignment under this "
        "section, both spouses or both common-law partners shall be "
        "notified in the prescribed manner.",
}

COMBOS = [
    ("CPP-48-4", "48(5)", "subjectTo"),
    ("CPP-55-1", "55.2(3)", "subjectTo"),
    ("CPP-55p1-1", "55.2(3)", "subjectTo"),
    ("CPP-55p2-2", "55.2(3)", "exception"),
    ("CPP-65p1-1", "65.1(6)", "subjectTo"),
    ("CPP-65p1-3", "65.1(4)", "exception"),
    ("CPP-59p1-1p1", "59.1(2)", "subjectTo"),
]

EVALUATOR = r"""
/-- Whole dollars (or whole months) as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))

/-- s. 48(3) paragraph (a) month count: lesser of months after 65
    and the excess of months remaining over the basic number. -/
def dropoutMonths48 (after65 remaining basic : Amount) : Amount :=
  evalExpr [("monthsAfter65", after65), ("monthsRemaining", remaining),
            ("basicContributoryMonths", basic)] (ruleFormula rule_CPP_48_3)

/-- s. 55(4) equal division: one half of the two former spouses'
    combined unadjusted pensionable earnings. -/
def equalDivision55 (a b : Amount) : Amount :=
  evalExpr [("upeFormerSpouseA", a), ("upeFormerSpouseB", b)]
    (ruleFormula rule_CPP_55_4)

/-- s. 55(5) total for a year of division: the s. 55 attribution
    plus the provincial-plan attribution. -/
def totalUPE55 (x y : Amount) : Amount :=
  evalExpr [("attributedUnder55", x), ("attributedProvincial", y)]
    (ruleFormula rule_CPP_55_5)

/-- s. 53.3(3) prorated basic exemption: Year's Basic Exemption
    scaled by months before the pension over 12. -/
def basicExemptionProp533 (ybe months : Amount) : Amount :=
  evalExpr [("yearsBasicExemption", ybe), ("monthsBeforePension", months)]
    (ruleFormula rule_CPP_53p3_3)

/-- s. 59.1(1) post-retirement benefit: the aggregate of the base,
    first additional and second additional portions. -/
def prbAmount (x y z : Amount) : Amount :=
  evalExpr [("basePRBPortion", x), ("firstAddPRBPortion", y),
            ("secondAddPRBPortion", z)] (ruleFormula rule_CPP_59p1_1)

/-- s. 59.1(2) adjusted A for the base portion: the excess of the
    base unadjusted pensionable earnings over the prorated Year's
    Maximum Pensionable Earnings, floored at zero. -/
def adjustedBaseUPE591 (upe ympe months : Amount) : Amount :=
  evalExpr [("baseUPE", upe), ("ympe", ympe),
            ("monthsBeforePension", months)] (ruleFormula rule_CPP_59p1_2)

/-- s. 65.1(9) assignable portion: the aggregate of the base,
    first additional and second additional paragraph amounts. -/
def assignablePortion (x y z : Amount) : Amount :=
  evalExpr [("baseSharePortion", x), ("firstAddSharePortion", y),
            ("secondAddSharePortion", z)] (ruleFormula rule_CPP_65p1_9)
"""

GOLDEN = [
    ("golden_fp1_division_30000_10000",
     "amountEq (equalDivision55 (d 30000) (d 10000)) (d 20000) = true"),
    ("golden_fp2_division_5000_15000",
     "amountEq (equalDivision55 (d 5000) (d 15000)) (d 10000) = true"),
    ("golden_fp3_division_zero",
     "amountEq (equalDivision55 (d 0) (d 0)) (d 0) = true"),
    ("golden_fp4_total_after_division",
     "amountEq (totalUPE55 (d 20000) (d 5000)) (d 25000) = true"),
    ("golden_fp5_dropout_below_excess",
     "amountEq (dropoutMonths48 (d 10) (d 500) (d 420)) (d 10) = true"),
    ("golden_fp6_dropout_capped_by_excess",
     "amountEq (dropoutMonths48 (d 100) (d 500) (d 420)) (d 80) = true"),
    ("golden_fp7_prb_aggregate",
     "amountEq (prbAmount (d 100) (d 50) (d 25)) (d 175) = true"),
    ("golden_fp8_prb_zero",
     "amountEq (prbAmount (d 0) (d 0) (d 0)) (d 0) = true"),
    ("golden_fp9_adjusted_a_six_months",
     "amountEq (adjustedBaseUPE591 (d 60000) (d 60000) (d 6)) (d 30000) = true"),
    ("golden_fp10_adjusted_a_twelve_months",
     "amountEq (adjustedBaseUPE591 (d 60000) (d 60000) (d 12)) (d 0) = true"),
    ("golden_fp11_adjusted_a_floor",
     "amountEq (adjustedBaseUPE591 (d 20000) (d 60000) (d 6)) (d 0) = true"),
    ("golden_fp12_assignable_aggregate",
     "amountEq (assignablePortion (d 100) (d 50) (d 25)) (d 175) = true"),
    ("golden_fp13_basic_exemption_prorated",
     "amountEq (basicExemptionProp533 (d 1200) (d 6)) (d 600) = true"),
]

INTERACTIONS = [
    ("combo_division_then_total",
     "amountEq (totalUPE55 (equalDivision55 (d 30000) (d 10000)) (d 5000)) (d 25000) = true"),
    ("combo_dropout_never_exceeds_months_after_65",
     "amountLe (dropoutMonths48 (d 100) (d 500) (d 420)) (d 100) = true"),
    ("combo_assignable_monotone_in_base_portion",
     "amountLe (assignablePortion (d 100) (d 50) (d 25)) (assignablePortion (d 200) (d 50) (d 25)) = true"),
]


def norm_text(s):
    s = s.replace("’", "'").replace("‘", "'")
    s = s.replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-")
    s = s.replace(" ", " ")
    s = re.sub(r"\s+([,.;:)])", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def load_xml_sections():
    tree = ET.parse(XML_PATH)
    body = tree.getroot().find("Body")
    secs = {}
    for sec in body.findall("Section"):
        lbl = sec.find("Label")
        if lbl is not None and lbl.text:
            k = lbl.text.strip()
            if k not in secs:
                parts = []
                for elem in sec.iter():
                    if elem.text:
                        parts.append(elem.text)
                    if elem.tail:
                        parts.append(elem.tail)
                secs[k] = norm_text(" ".join(parts))
    return secs


def lean_str(s):
    return json.dumps(s, ensure_ascii=False)


def lean_name(rid):
    return "rule_" + re.sub(r"[^A-Za-z0-9]", "_", rid)


def parse_rat(s):
    if "/" in s:
        n, d = s.split("/", 1)
        return int(n), int(d)
    return int(s), 1


def render_expr(e):
    (k, v), = e.items()
    if k == "lit":
        n, d = parse_rat(str(v))
        return f".lit ⟨{n}, {d}⟩"
    if k == "var":
        return f".var {lean_str(v)}"
    if k == "rate":
        n, d = parse_rat(v[0])
        return f".rate ⟨{n}, {d}⟩ ({render_expr(v[1])})"
    a, b = v
    return f".{k} ({render_expr(a)}) ({render_expr(b)})"


def check_expr(e, rid, failures):
    if not isinstance(e, dict) or len(e) != 1:
        failures.append(f"{rid}: malformed formula node {e!r}")
        return
    (k, v), = e.items()
    if k == "lit":
        try:
            parse_rat(str(v))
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
            parse_rat(v[0])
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
        "-- Canada Pension Plan (C-8): rules block cpp-post-retirement-sharing,",
        "-- Part II machinery: drop-outs, credit splitting, post-retirement",
        "-- benefit, pension sharing.",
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
    for r in DATA:
        r["quote"] = QUOTES[r["id"]]
    cache = json.load(open(CACHE, encoding="utf-8"))
    cpp_entry = next((a for a in cache.get("en-acts", [])
                      if a.get("chapter") == CHAPTER), None)
    if cpp_entry is None:
        sys.exit("C-8 missing from src-data/cache.json")
    labels = [s["label"] for s in cpp_entry["sections"]
              if s.get("ctx") == "body"]
    texts = load_xml_sections()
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
        if not (r["provision"] == r["section"]
                or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or norm_text(r["quote"]) not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if norm_text(o["words"]) not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming"
                                  and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(
                o["target"] == target and o["kind"] == kind
                for o in r["overrides"]) for r in rules):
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
    from collections import Counter
    kinds = Counter(r["kind"] for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules "
        f"({len(definition_ids)} definitions; kinds: "
        f"{dict(sorted(kinds.items()))}), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_formula} typed formulas, {n_conds} prose conditions, "
        f"{len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
