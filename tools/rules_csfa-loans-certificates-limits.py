#!/usr/bin/env python3
# Drafter: Muse Spark (Meta family), Steward run under Richardson Dackam
# Reader: Muse Spark (Meta family), blind bilingual second reading
#   (separate run; sees only the draft data, the full provision text
#   EN and FR, and docs/rule-shape.md)
# Drafting family: Google Gemini 4 Neon (via Antigravity; Lift claim #1029)
# Reading family: Anthropic Claude Fable 5.2 (via Claude Code CLI; cross-family second reading of lift)
"""Rules block csfa-loans-certificates-limits: Canada Student
Financial Assistance Act (S-22.7), s. 12 (certificates of
eligibility and their maximum amounts), s. 13 (the maximum amount
of outstanding student loans), and s. 14 (alternative payments to
non-participating provinces, with the net costs definitions and
the escalator), split from csfa-loans per Steward's decision on
claim issue #882. The first sub-block under that claim,
csfa-loans-agreements (ss. 2 to 6.5), has landed; this is the
second and last sub-block under the claim.

Statement hash: stmt-5795a388. Claim issue: #882.

The block carries four typed formulas. Section 12(4) caps a
full-time student's loan at the lesser of the prescribed amount
and the determined need multiplied by the prescribed percentage.
The two s. 14(6) definitions, net costs and total program net
costs, are each the formula (A + B) - (C + D) over their four
component aggregates; subsection 14(8) deems the determined
amount to be zero when the formula would give a negative amount,
so the encoded shape is the excess (the difference floored at
zero), and the statements and CSFA-14-8 record that floor.
Section 14(4) computes the alternative amount as the 1990 net
per capita costs multiplied by the province's estimated
population aged 18 to 24 and by the product of the escalators,
less the province's net costs for the current loan year; the
text states no floor for that difference, so the shape is a
bare subtraction. The dollar amounts and percentages the
formulas consume are prescribed by the regulations; the Act
names the pointers, not the numbers, and the formulas' variables
carry them.

Two computations in the scope are not typed, and the gap is
named on their rules: the s. 14(5) escalator and the s. 14(6)
net per capita costs are each a quotient of two computed
amounts, and the core expression language has no division of
one computed amount by another. The s. 12(5) escalator is
determined by a formula the regulations prescribe.

Definition closure: 19 terms encoded in-block (6 defined in
s. 2(1); 9 whose meanings s. 2(2) assigns to the regulations
and that ss. 12 to 14 rely on; service provider, defined in
s. 6.2(1) itself; and the 3 terms s. 14(6) defines). The
regulatory text behind the 9 s. 2(2) assignments is a named
gap on each of those rules. Named external gaps: financial
institution (Bank Act; the regulations for s. 6.3), specified
educational institution and guaranteed student loan (Canada
Student Loans Act), permanent resident and protected person
(Immigration and Refugee Protection Act), Indian (Indian Act).
The other 19 terms in the s. 2(2) list are not used by
ss. 12 to 14; they belong to the closures of the sibling
blocks.

This tool is the checker and renderer. It checks sections,
verbatim quotes, override words, definition links, and formula
well-formedness, and renders
CaLaw/Rules/CsfaLoansCertificatesLimits.lean and
results/csfa-loans-certificates-limits-rules.json.

Run: python3 tools/rules_csfa-loans-certificates-limits.py
Then: lake env lean CaLaw/Rules/CsfaLoansCertificatesLimits.lean
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "S-22.7"
SLICE = os.path.join(ROOT, "CaLaw", "Rules",
                     "CsfaLoansCertificatesLimits.lean")
JSON_OUT = os.path.join(ROOT, "results",
                        "csfa-loans-certificates-limits-rules.json")

LIST_2_2 = (
    "In this Act, the words and expressions “borrower”, “consolidated "
    "student loan agreement”, “course”, “dental hygienist”, “dentist”, "
    "“early childhood educator”, “family income”, “family physician”, "
    "“financial assistance”, “full-time student”, “loan year”, “midwife”, "
    "“nurse”, “nurse practitioner”, “part-time student”, “period of "
    "studies”, “personal support worker”, “pharmacist”, “physiotherapist”, "
    "“post-secondary school level”, “program of studies”, “psychologist”, "
    "“severe permanent disability”, “social worker”, “student loan”, "
    "“student loan agreement”, “teacher” and “underserved rural or remote "
    "community” have the meanings assigned by the regulations."
)

REG_CONDITIONS = [
    "The meaning is the meaning assigned by the regulations",
    "The regulatory text itself is a named gap",
]

UNUSED_2_2 = (
    "consolidated student loan agreement, course, dental hygienist, "
    "dentist, early childhood educator, family income, family "
    "physician, midwife, nurse, nurse practitioner, personal "
    "support worker, pharmacist, physiotherapist, "
    "psychologist, severe permanent disability, "
    "social worker, student loan agreement, teacher and "
    "underserved rural or remote community"
)


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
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


def lesser(a, b):
    return {"lesser": [a, b]}


def greater(a, b):
    return {"greater": [a, b]}


def excess(a, b):
    return {"excess": [a, b]}


VARS = {
    "prescribedMaxFullTime",
    "amountNeeded",
    "prescribedPercentage",
    "netCostsA",
    "netCostsB",
    "netCostsC",
    "netCostsD",
    "progCostsA",
    "progCostsB",
    "progCostsC",
    "progCostsD",
    "npcBase1990",
    "popProvince1824",
    "escalatorProduct",
    "netCostsProvince",
}


def R(id, provision, section, kind, actor, statement, conditions, quote,
      overrides=(), amounts=(), defLinks=(), formula=None):
    return {
        "id": id,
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
        "defLinks": list(defLinks),
    }


def D2(term, id, used_by):
    """A s. 2(2) term whose meaning the regulations assign."""
    return R(
        id,
        "2(2)",
        "2",
        "definition",
        "the Act",
        f"{term} has the meaning assigned by the regulations. The "
        f"regulatory text is not encoded in this block; this rule "
        f"records only the Act's assigning words. Used by {used_by}. "
        f"Subsection 2(2) also assigns meanings to 19 further terms "
        f"({UNUSED_2_2}) that sections 12 to 14 do not use; "
        f"they are not encoded in this block.",
        REG_CONDITIONS,
        LIST_2_2,
    )


DATA = [
    # ---------------- s. 2(1): definitions in the Act ----------------
    R(
        "CSFA-D-APPROPRIATE-AUTHORITY",
        "2(1)",
        "2",
        "definition",
        "the Act",
        "Appropriate authority, in respect of a province, means an "
        "appropriate authority designated for the province pursuant to "
        "subsection 3(1).",
        ["the authority is designated for the province pursuant to subsection 3(1)"],
        "appropriate authority , in respect of a province, means an "
        "appropriate authority designated for the province pursuant to "
        "subsection 3(1);",
    ),
    R(
        "CSFA-D-DESIGNATED-INSTITUTION",
        "2(1)",
        "2",
        "definition",
        "the Act",
        "Designated educational institution means an institution of "
        "learning designated pursuant to subsection 3(1), and includes "
        "a specified educational institution within the meaning of the "
        "Canada Student Loans Act. External gap: 'specified educational "
        "institution' takes its meaning from the Canada Student Loans "
        "Act, which is not encoded in this block. Bilingual note: the "
        "French text structures the Canada Student Loans Act branch "
        "as an alternative ('agréé conformément au paragraphe 3(1) ou "
        "au sens de la Loi fédérale sur les prêts aux étudiants'); "
        "the English text, encoded here, carries it as an inclusion. "
        "The point is marked contestable pending the bilingual layer.",
        [
            "the institution of learning is designated pursuant to subsection 3(1)",
            "a specified educational institution within the meaning of the Canada Student Loans Act is included",
        ],
        "designated educational institution means an institution of "
        "learning designated pursuant to subsection 3(1), and includes "
        "a specified educational institution within the meaning of the "
        "Canada Student Loans Act ;",
    ),
    R(
        "CSFA-D-LENDER",
        "2(1)",
        "2",
        "definition",
        "the Act",
        "Lender means a financial institution within the meaning of the "
        "Bank Act, or another corporation, that is a party to an "
        "agreement with the Minister entered into under section 5. "
        "External gap: 'financial institution' takes its meaning from "
        "the Bank Act, which is not encoded in this block.",
        [
            "the person is a financial institution within the meaning of the Bank Act, or another corporation",
            "the person is a party to an agreement with the Minister entered into under section 5",
        ],
        "lender means a financial institution within the meaning of the "
        "Bank Act or other corporation that is a party to an agreement "
        "with the Minister entered into under section 5;",
        defLinks=["CSFA-D-MINISTER"],
    ),
    R(
        "CSFA-D-MINISTER",
        "2(1)",
        "2",
        "definition",
        "the Act",
        "Minister means such member of the Queen’s Privy Council for "
        "Canada as may be designated by the Governor in Council as the "
        "Minister for the purposes of this Act.",
        [
            "the person is a member of the Queen’s Privy Council for Canada",
            "the Governor in Council designates that member as the Minister for the purposes of this Act",
        ],
        "Minister means such member of the Queen’s Privy Council for "
        "Canada as may be designated by the Governor in Council as the "
        "Minister for the purposes of this Act;",
    ),
    R(
        "CSFA-D-PRESCRIBED",
        "2(1)",
        "2",
        "definition",
        "the Act",
        "Prescribed, in the case of a form or the information to be "
        "given on a form, means prescribed by the Minister, and in any "
        "other case means prescribed by the regulations. The "
        "regulations that do the prescribing are not encoded in this "
        "block. Bilingual gap: the English text marks this "
        "definition '(Version anglaise seulement)'; the French text "
        "of subsection 2(1) has no counterpart term, so this rule is "
        "English-only.",
        [
            "for a form, or for information to be given on a form, prescribed means prescribed by the Minister",
            "in any other case, prescribed means prescribed by the regulations",
        ],
        "prescribed , in the case of a form or the information to be "
        "given on a form, means prescribed by the Minister and, in any "
        "other case, means prescribed by the regulations;",
        defLinks=["CSFA-D-MINISTER"],
    ),
    R(
        "CSFA-D-QUALIFYING-STUDENT",
        "2(1)",
        "2",
        "definition",
        "the Act",
        "Qualifying student means a person who (a) is a Canadian "
        "citizen, a person registered as an Indian under the Indian "
        "Act, a permanent resident as defined in subsection 2(1) of "
        "the Immigration and Refugee Protection Act, or a protected "
        "person within the meaning of subsection 95(2) of that Act, "
        "(b) is qualified for enrolment or is enrolled at a designated "
        "educational institution as a full-time student or part-time "
        "student for a period of studies at a post-secondary school "
        "level, and (c) intends to attend a designated educational "
        "institution as a full-time student or part-time student for "
        "a period of studies described in paragraph (b) if it is "
        "financially possible for that person to do so. External "
        "gaps: 'permanent resident' and 'protected person' take their "
        "meanings from the Immigration and Refugee Protection Act, "
        "and registration as an Indian from the Indian Act; neither "
        "Act is encoded in this block.",
        [
            "the person is a Canadian citizen, a person registered as an Indian under the Indian Act, a permanent resident as defined in subsection 2(1) of the Immigration and Refugee Protection Act, or a protected person within the meaning of subsection 95(2) of that Act",
            "the person is qualified for enrolment or is enrolled at a designated educational institution as a full-time student or part-time student for a period of studies at a post-secondary school level",
            "the person intends to attend a designated educational institution as a full-time student or part-time student for that period of studies if it is financially possible for the person to do so",
        ],
        "qualifying student means a person (a) who is a Canadian "
        "citizen, a person registered as an Indian under the Indian "
        "Act , a permanent resident as defined in subsection 2(1) of "
        "the Immigration and Refugee Protection Act or a protected "
        "person within the meaning of subsection 95(2) of that Act, "
        "(b) who is qualified for enrolment or is enrolled at a "
        "designated educational institution as a full-time student or "
        "part-time student for a period of studies at a post-secondary "
        "school level, and (c) who intends to attend a designated "
        "educational institution as a full-time student or part-time "
        "student for a period of studies described in paragraph (b) "
        "if it is financially possible for that person to do so.",
        defLinks=[
            "CSFA-D-DESIGNATED-INSTITUTION",
            "CSFA-D-FT-STUDENT",
            "CSFA-D-PT-STUDENT",
            "CSFA-D-PERIOD-OF-STUDIES",
            "CSFA-D-POST-SECONDARY-LEVEL",
        ],
    ),
    # ---------------- s. 2(2): meanings assigned by the regulations ----
    D2("borrower", "CSFA-D-BORROWER",
       "the descriptions of B, C and D in the definitions in subsection 14(6)"),
    D2("financial assistance", "CSFA-D-FINANCIAL-ASSISTANCE",
       "subsections 12(1), 12(3), 12(7) and 12(8)"),
    D2("full-time student", "CSFA-D-FT-STUDENT", "subsection 12(4)"),
    D2("loan year", "CSFA-D-LOAN-YEAR", "section 14 throughout"),
    D2("part-time student", "CSFA-D-PT-STUDENT", "subsection 12(6)"),
    D2("period of studies", "CSFA-D-PERIOD-OF-STUDIES", "subsection 12(1)"),
    D2("post-secondary school level", "CSFA-D-POST-SECONDARY-LEVEL",
       "subsection 2(1) (qualifying student)"),
    D2("program of studies", "CSFA-D-PROGRAM-OF-STUDIES",
       "paragraph 12(2)(a)"),
    D2("student loan", "CSFA-D-STUDENT-LOAN",
       "subsections 12(4) and 12(6), section 13, and the definitions in subsection 14(6)"),
    # ---------------- s. 6.2(1): service provider ----------------
    R(
        "CSFA-D-SERVICE-PROVIDER",
        "6.2(1)",
        "6.2",
        "definition",
        "the Act",
        "Service provider means a corporation incorporated under the "
        "laws of Canada or a province and carrying on business in "
        "Canada, for the purposes of section 6.2.",
        [
            "the corporation is incorporated under the laws of Canada or a province",
            "the corporation carries on business in Canada",
        ],
        "any corporation incorporated under the laws of Canada or a "
        "province and carrying on business in Canada (a “service "
        "provider”)",
        defLinks=["CSFA-D-MINISTER"],
    ),
    # ---------------- s. 12: certificates of eligibility ----------------
    R(
        "CSFA-12-1",
        "12(1)",
        "12",
        "power",
        "the appropriate authority for a province designated under paragraph 3(1)(a)",
        "Subject to the regulations, the appropriate authority for a "
        "province designated under paragraph 3(1)(a) may, on "
        "application of a qualifying student, issue or cause to be "
        "issued a certificate of eligibility in the prescribed form, "
        "for a period of studies at a designated educational "
        "institution in or outside Canada, to or in respect of the "
        "student if that authority considers the student (a) to have "
        "attained a satisfactory scholastic standard and (b) to be in "
        "need of financial assistance.",
        [
            "the certificate is issued on the application of a qualifying student",
            "the certificate is for a period of studies at a designated educational institution in or outside Canada",
            "the authority considers the student to have attained a satisfactory scholastic standard",
            "the authority considers the student to be in need of financial assistance",
        ],
        "Subject to the regulations, the appropriate authority for a "
        "province designated under paragraph 3(1)(a) may, on "
        "application of a qualifying student, issue or cause to be "
        "issued a certificate of eligibility in the prescribed form, "
        "for a period of studies at a designated educational "
        "institution in or outside Canada, to or in respect of the "
        "student if that authority considers the student (a) to have "
        "attained a satisfactory scholastic standard; and (b) to be "
        "in need of financial assistance.",
        overrides=[
            E("subjectTo", "the regulations", "Subject to the regulations"),
        ],
        defLinks=[
            "CSFA-D-APPROPRIATE-AUTHORITY",
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-DESIGNATED-INSTITUTION",
            "CSFA-D-PERIOD-OF-STUDIES",
            "CSFA-D-PRESCRIBED",
            "CSFA-D-FINANCIAL-ASSISTANCE",
        ],
    ),
    R(
        "CSFA-12-2",
        "12(2)",
        "12",
        "duty",
        "the appropriate authority for a province designated under paragraph 3(1)(a)",
        "Where the appropriate authority considers that a qualifying "
        "student meets the criteria set out in paragraphs 12(1)(a) "
        "and (b), it shall determine the amount the student needs, "
        "taking into consideration (a) the program of studies in "
        "which the qualifying student is registered, (b) the cost of "
        "books and other course-related supplies, and (c) whether "
        "the qualifying student is enrolled in an institution "
        "outside the province of residence of the student.",
        [
            "the authority considers that the qualifying student has attained a satisfactory scholastic standard and is in need of financial assistance",
            "the determination takes into consideration the program of studies in which the qualifying student is registered",
            "the determination takes into consideration the cost of books and other course-related supplies",
            "the determination takes into consideration whether the qualifying student is enrolled in an institution outside the student's province of residence",
        ],
        "Where the appropriate authority considers that a qualifying "
        "student meets the criteria set out in paragraphs (1)(a) and "
        "(b), it shall determine the amount the student needs, taking "
        "into consideration (a) the program of studies in which the "
        "qualifying student is registered; (b) the cost of books and "
        "other course-related supplies; and (c) whether the "
        "qualifying student is enrolled in an institution outside "
        "the province of residence of the student.",
        defLinks=[
            "CSFA-D-APPROPRIATE-AUTHORITY",
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-PROGRAM-OF-STUDIES",
        ],
    ),
    R(
        "CSFA-12-3",
        "12(3)",
        "12",
        "duty",
        "the appropriate authority for a province designated under paragraph 3(1)(a)",
        "A certificate of eligibility must set out the social "
        "insurance number of the qualifying student and the maximum "
        "amount of the financial assistance that may be given to "
        "the student.",
        [],
        "A certificate of eligibility must set out the social "
        "insurance number of the qualifying student and the maximum "
        "amount of the financial assistance that may be given to "
        "the student.",
        defLinks=[
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-FINANCIAL-ASSISTANCE",
        ],
    ),
    R(
        "CSFA-12-4",
        "12(4)",
        "12",
        "definition",
        "the Act",
        "In the case of a full-time student, the maximum amount, "
        "for a province, of a student loan prescribed by regulations "
        "made under paragraph 15(1)(j), and in respect of which a "
        "certificate of eligibility is issued, is the lesser of "
        "(a) the amount prescribed for that province, and (b) the "
        "product obtained by multiplying (i) the amount determined "
        "under subsection 12(2) for the student by (ii) the "
        "percentage prescribed for that province. The prescribed "
        "amount and the prescribed percentage are set by the "
        "regulations, which are not encoded in this block; the "
        "formula's variables carry them.",
        [
            "the student is a full-time student",
            "a certificate of eligibility is issued in respect of the loan",
        ],
        "In the case of a full-time student, the maximum amount, "
        "for a province, of a student loan prescribed by regulations "
        "made under paragraph 15(1)(j), and in respect of which a "
        "certificate of eligibility is issued, is the lesser of "
        "(a) the amount prescribed for that province, and (b) the "
        "product obtained by multiplying (i) the amount determined "
        "under subsection (2) for the student by (ii) the percentage "
        "prescribed for that province.",
        formula=lesser(
            var("prescribedMaxFullTime"),
            mul(var("amountNeeded"), var("prescribedPercentage")),
        ),
        defLinks=[
            "CSFA-D-FT-STUDENT",
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-PRESCRIBED",
        ],
    ),
    R(
        "CSFA-12-5",
        "12(5)",
        "12",
        "definition",
        "the Act",
        "The amount referred to in paragraph 12(4)(a) may be "
        "adjusted annually by an escalator determined in accordance "
        "with the prescribed formula. The prescribed formula sits "
        "in the regulations and is not encoded in this block.",
        [],
        "The amount referred to in paragraph (4)(a) may be adjusted "
        "annually by an escalator determined in accordance with the "
        "prescribed formula.",
        defLinks=["CSFA-D-PRESCRIBED"],
    ),
    R(
        "CSFA-12-6",
        "12(6)",
        "12",
        "definition",
        "the Act",
        "In the case of a part-time student, the maximum amount, "
        "for a province, of a student loan in respect of which a "
        "certificate of eligibility is issued is the prescribed "
        "amount. The amount itself is set by the regulations and "
        "is not encoded in this block.",
        [
            "the student is a part-time student",
            "a certificate of eligibility is issued in respect of the loan",
        ],
        "In the case of a part-time student, the maximum amount, "
        "for a province, of a student loan in respect of which a "
        "certificate of eligibility is issued is the prescribed "
        "amount.",
        defLinks=[
            "CSFA-D-PT-STUDENT",
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-PRESCRIBED",
        ],
    ),
    R(
        "CSFA-12-7",
        "12(7)",
        "12",
        "definition",
        "the Act",
        "The maximum amount of financial assistance in respect of "
        "which a certificate of eligibility is issued, other than a "
        "loan to which subsection 12(4) or 12(6) applies, is the "
        "prescribed amount, or the amount calculated in accordance "
        "with the prescribed formulas. The amounts and formulas "
        "sit in the regulations and are not encoded in this block.",
        [],
        "The maximum amount of financial assistance in respect of "
        "which a certificate of eligibility is issued, other than a "
        "loan to which subsection (4) or (6) applies, is the "
        "prescribed amount, or the amount calculated in accordance "
        "with the prescribed formulas.",
        defLinks=[
            "CSFA-D-FINANCIAL-ASSISTANCE",
            "CSFA-D-PRESCRIBED",
        ],
    ),
    R(
        "CSFA-12-8",
        "12(8)",
        "12",
        "definition",
        "the Act",
        "The maximum amount of financial assistance in respect of "
        "which a certificate of eligibility is not required is the "
        "prescribed amount, or the amount calculated in accordance "
        "with the prescribed formulas. The amounts and formulas "
        "sit in the regulations and are not encoded in this block.",
        [],
        "The maximum amount of financial assistance in respect of "
        "which a certificate of eligibility is not required is the "
        "prescribed amount, or the amount calculated in accordance "
        "with the prescribed formulas.",
        defLinks=[
            "CSFA-D-FINANCIAL-ASSISTANCE",
            "CSFA-D-PRESCRIBED",
        ],
    ),
    # ---------------- s. 13: the aggregate maximum ----------------
    R(
        "CSFA-13",
        "13",
        "13",
        "prohibition",
        "the aggregate of student loans made under this Act",
        "The aggregate amount of student loans made under this Act "
        "that are outstanding may not exceed the prescribed amount. "
        "The amount itself is set by the regulations and is not "
        "encoded in this block.",
        [],
        "The aggregate amount of student loans made under this Act "
        "that are outstanding may not exceed the prescribed amount.",
        defLinks=[
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-PRESCRIBED",
        ],
    ),
    # ---------------- s. 14: alternative payments ----------------
    R(
        "CSFA-14-1",
        "14(1)",
        "14",
        "duty",
        "the Minister",
        "Where the government of a province has, at least twelve "
        "months before the beginning of a loan year, notified the "
        "Minister in writing that a provincial student financial "
        "assistance plan will be in operation in that province in "
        "that loan year and that it does not wish, or no longer "
        "wishes, to participate in the plan established by this Act "
        "and the regulations, the Minister shall pay to the "
        "province, not later than six months after the end of that "
        "loan year and each following loan year in which it does "
        "not participate in the plan, an alternative amount for "
        "the loan year, calculated as provided in section 14. The "
        "alternative amount is computed by CSFA-14-4.",
        [
            "the government of the province notified the Minister in writing at least twelve months before the beginning of the loan year",
            "a provincial student financial assistance plan will be in operation in the province in that loan year",
            "the province does not wish, or no longer wishes, to participate in the plan established by this Act and the regulations",
            "the payment is made not later than six months after the end of the loan year, and likewise for each following loan year in which the province does not participate",
        ],
        "Where the government of a province has, at least twelve "
        "months before the beginning of a loan year, notified the "
        "Minister in writing that a provincial student financial "
        "assistance plan will be in operation in that province in "
        "that loan year and that it does not wish, or no longer "
        "wishes, to participate in the plan established by this Act "
        "and the regulations, the Minister shall pay to the "
        "province, not later than six months after the end of that "
        "loan year and each following loan year in which it does "
        "not participate in the plan, an alternative amount for "
        "the loan year, calculated as provided in this section.",
        defLinks=[
            "CSFA-D-MINISTER",
            "CSFA-D-LOAN-YEAR",
        ],
    ),
    R(
        "CSFA-14-2",
        "14(2)",
        "14",
        "definition",
        "the Act",
        "The government of a province that, on the coming into "
        "force of section 14, is not participating in the student "
        "loan plan established by the Canada Student Loans Act is "
        "deemed to have notified the Minister as described in "
        "subsection 14(1) in respect of the loan year in which "
        "section 14 comes into force. External gap: the Canada "
        "Student Loans Act plan is not encoded in this block.",
        [
            "on the coming into force of section 14, the province is not participating in the student loan plan established by the Canada Student Loans Act",
        ],
        "The government of a province that, on the coming into "
        "force of this section, is not participating in the student "
        "loan plan established by the Canada Student Loans Act is "
        "deemed to have notified the Minister as described in "
        "subsection (1) in respect of the loan year in which this "
        "section comes into force.",
        overrides=[
            E(
                "deeming",
                "14(1)",
                "is deemed to have notified the Minister as described in subsection (1)",
                "The notice subsection 14(1) requires is supplied by "
                "this deeming for provinces outside the Canada Student "
                "Loans Act plan when section 14 came into force.",
            ),
        ],
        defLinks=[
            "CSFA-D-MINISTER",
            "CSFA-D-LOAN-YEAR",
        ],
    ),
    R(
        "CSFA-14-3",
        "14(3)",
        "14",
        "permission",
        "the government of a province",
        "The government of a province that is not participating in "
        "the plan established by this Act and the regulations but "
        "later wishes to participate may do so by notifying the "
        "Minister in writing at least six months, or such shorter "
        "period as the Minister may fix, before the beginning of "
        "the loan year in which it wishes to participate.",
        [
            "the province is not participating in the plan established by this Act and the regulations",
            "the province notifies the Minister in writing at least six months, or such shorter period as the Minister may fix, before the beginning of the loan year in which it wishes to participate",
        ],
        "The government of a province that is not participating in "
        "the plan established by this Act and the regulations but "
        "later wishes to participate may do so by so notifying the "
        "Minister in writing at least six months, or such shorter "
        "period as the Minister may fix, before the beginning of "
        "the loan year in which it wishes to participate.",
        defLinks=[
            "CSFA-D-MINISTER",
            "CSFA-D-LOAN-YEAR",
        ],
    ),
    R(
        "CSFA-14-4",
        "14(4)",
        "14",
        "definition",
        "the Minister",
        "The alternative amount for a province for a loan year (in "
        "subsection 14(4) referred to as the current loan year) is "
        "the amount, as determined by the Minister after "
        "consultation with the Chief Statistician of Canada, "
        "obtained by (a) multiplying (i) the net per capita costs "
        "for participating provinces for the loan year beginning on "
        "August 1, 1990 by (ii) the product obtained by multiplying "
        "the estimated number of persons in that province who, on "
        "the first day of the current loan year, have attained "
        "eighteen years of age and have not attained twenty-five "
        "years of age by the escalator determined under subsection "
        "14(5), for each loan year in the period beginning on "
        "August 1, 1991 and ending on July 31 of the current loan "
        "year; and (b) subtracting from the product obtained under "
        "paragraph (a) the net costs for that province for the "
        "current loan year. The formula is a bare difference: "
        "section 14 states no floor for the alternative amount.",
        [
            "the amount is determined by the Minister after consultation with the Chief Statistician of Canada",
        ],
        "The alternative amount for a province for a loan year (in "
        "this subsection referred to as the “current loan year”) is "
        "the amount, as determined by the Minister after "
        "consultation with the Chief Statistician of Canada, "
        "obtained by (a) multiplying (i) the net per capita costs "
        "for participating provinces for the loan year beginning on "
        "August 1, 1990, by (ii) the product obtained by multiplying "
        "the estimated number of persons in that province who, on "
        "the first day of the current loan year, have attained "
        "eighteen years of age and have not attained twenty-five "
        "years of age by the escalator determined under subsection "
        "(5), for each loan year in the period beginning on "
        "August 1, 1991 and ending on July 31 of the current loan "
        "year; and (b) subtracting from the product obtained under "
        "paragraph (a) the net costs for that province for the "
        "current loan year.",
        amounts=[
            ["lower age bound for the population count, years", 18, 1],
            ["upper age bound for the population count, years", 25, 1],
        ],
        formula=sub(
            mul(
                var("npcBase1990"),
                mul(var("popProvince1824"), var("escalatorProduct")),
            ),
            var("netCostsProvince"),
        ),
        defLinks=[
            "CSFA-D-NET-COSTS",
            "CSFA-D-NET-PER-CAPITA-COSTS",
            "CSFA-D-LOAN-YEAR",
            "CSFA-D-MINISTER",
        ],
    ),
    R(
        "CSFA-14-5",
        "14(5)",
        "14",
        "definition",
        "the Act",
        "For the purposes of subparagraph 14(4)(a)(ii), (a) subject "
        "to paragraph (b), the escalator for a loan year is a "
        "fraction of which (i) the numerator is the net per capita "
        "costs for participating provinces for that loan year, and "
        "(ii) the denominator is the net per capita costs for "
        "participating provinces for the previous loan year; and "
        "(b) the escalator for the first loan year in which a "
        "provincial student financial assistance plan will be in "
        "operation in the province, as stated in the notice under "
        "subsection 14(1), is a fraction of which (i) the numerator "
        "is the net per capita costs for participating provinces "
        "for that first loan year, and (ii) the denominator is the "
        "net per capita costs for the previous loan year for "
        "provinces that are participating provinces in that first "
        "loan year. The escalator is a quotient of two computed "
        "amounts; the core expression language has no division of "
        "one computed amount by another, so the fraction is carried "
        "in prose and named here as a machinery gap.",
        [],
        "For the purposes of subparagraph (4)(a)(ii), (a) subject "
        "to paragraph (b), the escalator for a loan year is a "
        "fraction of which (i) the numerator is the net per capita "
        "costs for participating provinces for that loan year, and "
        "(ii) the denominator is the net per capita costs for "
        "participating provinces for the previous loan year",
        overrides=[
            E(
                "subjectTo",
                "14(5)(b)",
                "subject to paragraph (b)",
                "Paragraph (b) is the first-loan-year branch of "
                "the same subsection; it is carried inside this "
                "rule's statement, so the edge's target is marked "
                "unencoded by the generator's provision test.",
            ),
        ],
        defLinks=[
            "CSFA-D-NET-PER-CAPITA-COSTS",
            "CSFA-D-LOAN-YEAR",
        ],
    ),
    # ---------------- s. 14(6): the cost definitions ----------------
    R(
        "CSFA-D-NET-COSTS",
        "14(6)",
        "14",
        "definition",
        "the Act",
        "Net costs, for a province for a loan year, means the amount "
        "determined by the formula (A + B) - (C + D), where A is the "
        "estimated aggregate of all amounts paid by the Minister in "
        "that loan year (a) to lenders, service providers or "
        "financial institutions under this Act, the regulations or "
        "an agreement entered into under section 5, 6.2 or 6.3, to "
        "lenders under the Canada Student Loans Act or the "
        "regulations made under that Act, and to collection "
        "agencies, in respect of student loans or guaranteed "
        "student loans made pursuant to certificates of eligibility "
        "issued or caused to be issued in any loan year by the "
        "appropriate authority for that province, and (b) to "
        "persons pursuant to regulations made under paragraph "
        "15(1)(p), excluding (c) any amounts paid pursuant to "
        "paragraph 5(e) or pursuant to regulations made under "
        "paragraph 15(1)(o) that provide for the repayment of "
        "student loans by borrowers on an income-contingent basis, "
        "and (d) any provincial share paid pursuant to an agreement "
        "or arrangement made under subparagraph 18(b)(ii); B is the "
        "estimated aggregate of (a) the amount of interest "
        "calculated in that loan year in respect of outstanding "
        "loans referred to in the description of A made under an "
        "agreement entered into under section 6.1, at the rate of "
        "interest fixed or determined in accordance with subsection "
        "20(2), (b) the amount by which the outstanding principal "
        "in respect of all loans referred to in paragraph (a) has "
        "been reduced in that loan year in accordance with the "
        "regulations, (c) the amount of the outstanding principal "
        "and interest in respect of all loans referred to in "
        "paragraph (a) for which the borrower's obligations have "
        "terminated in that loan year as a result of the death or "
        "disability of the borrower, and (d) the amount of the "
        "outstanding principal and interest in respect of all loans "
        "referred to in paragraph (a) for which the Minister has "
        "commenced collection action in that loan year, minus the "
        "amount of the outstanding principal and interest in respect "
        "of loans referred to in that paragraph for which the "
        "Minister has ended collection action in that loan year due "
        "to the occurrence of an event set out in the regulations "
        "that resulted in the removal of restrictions to financial "
        "assistance; C is the estimated aggregate of all amounts "
        "received by or on behalf of Her Majesty in right of Canada "
        "in that loan year, including any amount received pursuant "
        "to the Financial Administration Act, in respect of loans "
        "referred to in the description of A, other than loans made "
        "under an agreement entered into under section 6.1, "
        "excluding (a) any amounts received pursuant to paragraph "
        "5(e) or pursuant to regulations made under paragraph "
        "15(1)(o) that provide for the repayment of student loans by "
        "borrowers on an income-contingent basis, and (b) any "
        "amounts received by or on behalf of Her Majesty in right "
        "of Canada in respect of a provincial share paid pursuant "
        "to an agreement or arrangement made under subparagraph "
        "18(b)(ii); and D is the estimated aggregate of (a) the "
        "amount of interest received by or on behalf of Her Majesty "
        "in right of Canada in that loan year in respect of loans "
        "referred to in the description of A that were made under "
        "an agreement entered into under section 6.1, and (b) any "
        "amounts received in that loan year pursuant to collection "
        "action taken by the Minister in respect of loans referred "
        "to in paragraph (a). Subsection 14(8) deems the amount "
        "determined by this formula to be zero if it would be a "
        "negative amount; the encoded formula carries that floor "
        "in its shape (the excess of (A + B) over (C + D)). "
        "External gap: 'guaranteed student loan' and the Canada "
        "Student Loans Act take their meanings from that Act, which "
        "is not encoded in this block; 'financial institution' "
        "takes its meaning from the Bank Act and, for section 6.3, "
        "the regulations.",
        [],
        "net costs , for a province for a loan year, means the "
        "amount determined by the formula (A + B) - (C + D) where "
        "A is the estimated aggregate of all amounts paid by the "
        "Minister in that loan year",
        formula=excess(
            add(var("netCostsA"), var("netCostsB")),
            add(var("netCostsC"), var("netCostsD")),
        ),
        defLinks=[
            "CSFA-D-LENDER",
            "CSFA-D-SERVICE-PROVIDER",
            "CSFA-D-MINISTER",
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-LOAN-YEAR",
            "CSFA-D-BORROWER",
            "CSFA-D-APPROPRIATE-AUTHORITY",
        ],
    ),
    R(
        "CSFA-D-NET-PER-CAPITA-COSTS",
        "14(6)",
        "14",
        "definition",
        "the Act",
        "Net per capita costs, for participating provinces for a "
        "loan year, means a fraction of which (a) the numerator is "
        "the amount by which the total program net costs for that "
        "loan year exceed the aggregate of the net costs for that "
        "loan year for all provinces that are not participating "
        "provinces in that loan year, and (b) the denominator is "
        "the estimated number of persons in the participating "
        "provinces who, on the first day of the loan year, have "
        "attained eighteen years of age and have not attained "
        "twenty-five years of age. The value is a quotient of two "
        "computed amounts; the core expression language has no "
        "division of one computed amount by another, so the "
        "fraction is carried in prose and named here as a "
        "machinery gap.",
        [],
        "net per capita costs , for participating provinces for a "
        "loan year, means a fraction of which (a) the numerator is "
        "the amount by which the total program net costs for that "
        "loan year exceed the aggregate of the net costs for that "
        "loan year for all provinces that are not participating "
        "provinces in that loan year, and (b) the denominator is "
        "the estimated number of persons in the participating "
        "provinces who, on the first day of the loan year, have "
        "attained eighteen years of age and have not attained "
        "twenty-five years of age",
        amounts=[
            ["lower age bound for the population count, years", 18, 1],
            ["upper age bound for the population count, years", 25, 1],
        ],
        defLinks=[
            "CSFA-D-NET-COSTS",
            "CSFA-D-TOTAL-PROG-NET-COSTS",
            "CSFA-D-LOAN-YEAR",
        ],
    ),
    R(
        "CSFA-D-TOTAL-PROG-NET-COSTS",
        "14(6)",
        "14",
        "definition",
        "the Act",
        "Total program net costs, for a loan year, means the amount "
        "determined by the formula (A + B) - (C + D), where A is "
        "the aggregate of all amounts paid by the Minister in that "
        "loan year (a) to lenders, service providers or financial "
        "institutions under this Act, the regulations or an "
        "agreement entered into under section 5, 6.2 or 6.3, to "
        "lenders under the Canada Student Loans Act or the "
        "regulations made under that Act, and to collection "
        "agencies, in respect of student loans or guaranteed "
        "student loans made pursuant to certificates of eligibility "
        "issued or caused to be issued in any loan year by the "
        "appropriate authorities for participating provinces, and "
        "(b) to persons pursuant to regulations made under "
        "paragraph 15(1)(p), excluding (c) any amounts paid "
        "pursuant to paragraph 5(e) or pursuant to regulations made "
        "under paragraph 15(1)(o) that provide for the repayment of "
        "student loans by borrowers on an income-contingent basis, "
        "and (d) any provincial share paid pursuant to an agreement "
        "or arrangement made under subparagraph 18(b)(ii); B is the "
        "aggregate of (a) the estimated amount of interest "
        "calculated in that loan year in respect of outstanding "
        "loans referred to in the description of A made under an "
        "agreement entered into under section 6.1, at the rate of "
        "interest fixed or determined in accordance with subsection "
        "20(2), (b) the amount by which the outstanding principal "
        "in respect of all loans referred to in paragraph (a) has "
        "been reduced in that loan year in accordance with the "
        "regulations, (c) the amount of the outstanding principal "
        "and interest in respect of all loans referred to in "
        "paragraph (a) for which the borrower's obligations have "
        "terminated in that loan year as a result of the death or "
        "disability of the borrower, and (d) the amount of the "
        "outstanding principal and interest in respect of all loans "
        "referred to in paragraph (a) for which the Minister has "
        "commenced collection action in that loan year, minus the "
        "amount of the outstanding principal and interest in respect "
        "of loans referred to in that paragraph for which the "
        "Minister has ended collection action in that loan year due "
        "to the occurrence of an event set out in the regulations "
        "that resulted in the removal of restrictions to financial "
        "assistance; C is the aggregate of all amounts received by "
        "or on behalf of Her Majesty in right of Canada in that "
        "loan year, including any amount received pursuant to the "
        "Financial Administration Act, in respect of loans referred "
        "to in the description of A, other than loans made under an "
        "agreement entered into under section 6.1, excluding "
        "(a) any amounts received pursuant to paragraph 5(e) or "
        "pursuant to regulations made under paragraph 15(1)(o) that "
        "provide for the repayment of student loans by borrowers on "
        "an income-contingent basis, and (b) any amounts received "
        "by or on behalf of Her Majesty in right of Canada in "
        "respect of a provincial share paid pursuant to an "
        "agreement or arrangement made under subparagraph "
        "18(b)(ii); and D is the aggregate of (a) the amount of "
        "interest received by or on behalf of Her Majesty in right "
        "of Canada in that loan year in respect of loans referred "
        "to in the description of A that were made under an "
        "agreement entered into under section 6.1, and (b) any "
        "amounts received in that loan year pursuant to collection "
        "action taken by the Minister in respect of loans referred "
        "to in paragraph (a). The descriptions of A, B, C and D are "
        "the program-wide counterparts of the descriptions in the "
        "definition of net costs, over the participating provinces "
        "rather than one province. Subsection 14(8) deems the "
        "amount determined by this formula to be zero if it would "
        "be a negative amount; the encoded formula carries that "
        "floor in its shape (the excess of (A + B) over (C + D)). "
        "External gap: 'guaranteed student loan' and the Canada "
        "Student Loans Act take their meanings from that Act, which "
        "is not encoded in this block; 'financial institution' "
        "takes its meaning from the Bank Act and, for section 6.3, "
        "the regulations.",
        [],
        "total program net costs , for a loan year, means the "
        "amount determined by the formula (A + B) - (C + D) where "
        "A is the aggregate of all amounts paid by the Minister in "
        "that loan year",
        formula=excess(
            add(var("progCostsA"), var("progCostsB")),
            add(var("progCostsC"), var("progCostsD")),
        ),
        defLinks=[
            "CSFA-D-LENDER",
            "CSFA-D-SERVICE-PROVIDER",
            "CSFA-D-MINISTER",
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-LOAN-YEAR",
            "CSFA-D-BORROWER",
            "CSFA-D-APPROPRIATE-AUTHORITY",
        ],
    ),
    # ---------------- s. 14(7) and (8): inclusion gate, floor ----------------
    R(
        "CSFA-14-7",
        "14(7)",
        "14",
        "applicationGate",
        "the government of a province",
        "The following amounts are included in the calculations "
        "described in the definitions of net costs and total "
        "program net costs in subsection 14(6) only if the "
        "government of the province satisfies the Minister, by "
        "written notice received by the Minister before the "
        "beginning of the loan year in question, that, in relation "
        "to the matter in question, the provincial student "
        "financial assistance plan has substantially the same "
        "effect as the plan established by this Act and the "
        "regulations: (a) amounts that are determined as a result "
        "of the application of subparagraph 5(a)(viii), section 7 "
        "as that section read from time to time before April 1, "
        "2023, or section 10 or 11; (b) amounts in relation to "
        "programs established by regulations made under paragraph "
        "15(1)(l), (m) or (p); and (c) in respect of loans made "
        "under an agreement entered into under section 6.1, "
        "amounts in relation to a termination of a borrower's "
        "obligations under section 10.1 or 11.1 or to a reduction "
        "in the outstanding principal resulting from the operation "
        "of regulations made under paragraph 15(1)(o), other than "
        "regulations that provide for the repayment of student "
        "loans by borrowers on an income-contingent basis.",
        [
            "the government of the province satisfies the Minister, by written notice received by the Minister before the beginning of the loan year in question, that, in relation to the matter in question, the provincial student financial assistance plan has substantially the same effect as the plan established by this Act and the regulations",
        ],
        "The following amounts shall be included in the "
        "calculations described in the definitions net costs and "
        "total program net costs in subsection (6) only if the "
        "government of the province satisfies the Minister, by "
        "written notice received by the Minister before the "
        "beginning of the loan year in question, that, in relation "
        "to the matter in question, the provincial student "
        "financial assistance plan has substantially the same "
        "effect as the plan established by this Act and the "
        "regulations",
        overrides=[
            E(
                "exception",
                "14(6)",
                "shall be included in the calculations described in "
                "the definitions net costs and total program net "
                "costs in subsection (6) only if",
                "The listed amounts enter the subsection 14(6) "
                "calculations only through this gate; all other "
                "amounts in the descriptions of A, B, C and D are "
                "included without it.",
            ),
        ],
        defLinks=[
            "CSFA-D-NET-COSTS",
            "CSFA-D-TOTAL-PROG-NET-COSTS",
            "CSFA-D-MINISTER",
            "CSFA-D-BORROWER",
            "CSFA-D-LOAN-YEAR",
        ],
    ),
    R(
        "CSFA-14-8",
        "14(8)",
        "14",
        "definition",
        "the Act",
        "If the amount determined by the formula (A + B) - (C + D) "
        "in subsection 14(6) would, but for subsection 14(8), be a "
        "negative amount, it is deemed to be zero. The two "
        "definitions that carry the formula, net costs and total "
        "program net costs, encode the determined amount with "
        "this floor in the formula's shape.",
        [
            "the amount determined by the formula in subsection 14(6) would, but for this subsection, be a negative amount",
        ],
        "If the amount determined by the formula “(A + B) - "
        "(C + D)” in subsection (6) would, but for this subsection, "
        "be a negative amount, it is deemed to be zero.",
        overrides=[
            E(
                "deeming",
                "14(6)",
                "it is deemed to be zero",
                "The floor this subsection states is carried in "
                "the shape of the two subsection 14(6) formulas "
                "(the excess of (A + B) over (C + D)).",
            ),
        ],
        defLinks=[
            "CSFA-D-NET-COSTS",
            "CSFA-D-TOTAL-PROG-NET-COSTS",
        ],
    ),
]


KINDS = {
    "duty",
    "prohibition",
    "permission",
    "power",
    "definition",
    "penalty",
    "exemption",
    "applicationGate",
    "saving",
}
OKINDS = {
    "subjectTo",
    "notwithstanding",
    "forGreaterCertainty",
    "exception",
    "deeming",
}

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CSFA-12-1", "the regulations", "subjectTo"),
    ("CSFA-14-2", "14(1)", "deeming"),
    ("CSFA-14-5", "14(5)(b)", "subjectTo"),
    ("CSFA-14-7", "14(6)", "exception"),
    ("CSFA-14-8", "14(6)", "deeming"),
]

# Golden cases fixed before drafting. The structural cases check
# kinds, links, and edges; the formula cases evaluate the encoded
# formulas on fixed environments, by decide.
GOLDEN = [
    (
        "golden_12_certificate_chain",
        '(rule_CSFA_12_1.kind == .power && '
        'rule_CSFA_12_2.kind == .duty && '
        'rule_CSFA_12_3.kind == .duty && '
        'rule_CSFA_12_1.defLinks.contains "CSFA-D-QUALIFYING-STUDENT" && '
        'edgeExists rules "CSFA-12-1" "the regulations" .subjectTo) = true',
    ),
    (
        "golden_13_aggregate_cap",
        '(rule_CSFA_13.kind == .prohibition && '
        'rule_CSFA_13.defLinks.contains "CSFA-D-STUDENT-LOAN") = true',
    ),
    (
        "golden_14_payment_chain",
        '(rule_CSFA_14_1.kind == .duty && '
        'rule_CSFA_14_3.kind == .permission && '
        'rule_CSFA_14_7.kind == .applicationGate && '
        'edgeExists rules "CSFA-14-7" "14(6)" .exception && '
        'edgeExists rules "CSFA-14-8" "14(6)" .deeming) = true',
    ),
    (
        "golden_12_4_prescribed_cap_binds",
        'amountEq (evalExpr [("prescribedMaxFullTime", ⟨4000, 1⟩), '
        '("amountNeeded", ⟨10000, 1⟩), '
        '("prescribedPercentage", ⟨1, 2⟩)] '
        '(ruleFormula rule_CSFA_12_4)) ⟨4000, 1⟩ = true',
    ),
    (
        "golden_12_4_need_binds",
        'amountEq (evalExpr [("prescribedMaxFullTime", ⟨9000, 1⟩), '
        '("amountNeeded", ⟨10000, 1⟩), '
        '("prescribedPercentage", ⟨1, 2⟩)] '
        '(ruleFormula rule_CSFA_12_4)) ⟨5000, 1⟩ = true',
    ),
    (
        "golden_14_6_net_costs_positive",
        'amountEq (evalExpr [("netCostsA", ⟨1000, 1⟩), '
        '("netCostsB", ⟨200, 1⟩), ("netCostsC", ⟨300, 1⟩), '
        '("netCostsD", ⟨100, 1⟩)] '
        '(ruleFormula rule_CSFA_D_NET_COSTS)) ⟨800, 1⟩ = true',
    ),
    (
        "golden_14_6_net_costs_floored",
        'amountEq (evalExpr [("netCostsA", ⟨100, 1⟩), '
        '("netCostsB", ⟨50, 1⟩), ("netCostsC", ⟨200, 1⟩), '
        '("netCostsD", ⟨0, 1⟩)] '
        '(ruleFormula rule_CSFA_D_NET_COSTS)) ⟨0, 1⟩ = true',
    ),
    (
        "golden_14_6_program_costs_positive",
        'amountEq (evalExpr [("progCostsA", ⟨5000, 1⟩), '
        '("progCostsB", ⟨1000, 1⟩), ("progCostsC", ⟨2000, 1⟩), '
        '("progCostsD", ⟨500, 1⟩)] '
        '(ruleFormula rule_CSFA_D_TOTAL_PROG_NET_COSTS)) ⟨3500, 1⟩ = true',
    ),
    (
        "golden_14_4_alternative_amount",
        'amountEq (evalExpr [("npcBase1990", ⟨10, 1⟩), '
        '("popProvince1824", ⟨100000, 1⟩), '
        '("escalatorProduct", ⟨2, 1⟩), '
        '("netCostsProvince", ⟨500000, 1⟩)] '
        '(ruleFormula rule_CSFA_14_4)) ⟨1500000, 1⟩ = true',
    ),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First Section element per label, in document order (the
    body section; schedules come later in the file)."""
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


CSFA_CL_CONDS = {
    'CSFA-D-APPROPRIATE-AUTHORITY': '.fact .authorityDesignatedForProvinceUnderS3_1',
    'CSFA-D-DESIGNATED-INSTITUTION': '.or (.fact .institutionDesignatedUnderS3_1) (.fact .specifiedEducationalInstitutionUnderCSLA)',
    'CSFA-D-LENDER': '.and (.or (.fact .isBankActFinancialInstitution) (.fact .isOtherCorporation)) (.fact .isPartyToS5AgreementWithMinister)',
    'CSFA-D-MINISTER': '.and (.fact .isMemberOfPrivyCouncilForCanada) (.fact .designatedByGovernorInCouncilAsMinister)',
    'CSFA-D-PRESCRIBED': '.or (.and (.fact .isFormOrInfoGivenOnForm) (.fact .prescribedByMinister)) (.and (.not (.fact .isFormOrInfoGivenOnForm)) (.fact .prescribedByRegulations))',
    'CSFA-D-QUALIFYING-STUDENT': '.and (.or (.fact .isCanadianCitizen) (.or (.fact .isRegisteredIndianUnderIndianAct) (.or (.fact .isPermanentResidentUnderIRPA) (.fact .isProtectedPersonUnderIRPA)))) (.and (.or (.fact .qualifiedForEnrolmentAtDesignatedInstitution) (.fact .enrolledAtDesignatedInstitution)) (.and (.or (.fact .isFullTimeStudent) (.fact .isPartTimeStudent)) (.and (.fact .periodOfStudiesAtPostSecondaryLevel) (.fact .intendsToAttendDesignatedInstitutionIfFinanciallyPossible))))',
    'CSFA-D-BORROWER': '.fact .meaningAssignedByRegulations',
    'CSFA-D-FINANCIAL-ASSISTANCE': '.fact .meaningAssignedByRegulations',
    'CSFA-D-FT-STUDENT': '.fact .meaningAssignedByRegulations',
    'CSFA-D-LOAN-YEAR': '.fact .meaningAssignedByRegulations',
    'CSFA-D-PT-STUDENT': '.fact .meaningAssignedByRegulations',
    'CSFA-D-PERIOD-OF-STUDIES': '.fact .meaningAssignedByRegulations',
    'CSFA-D-POST-SECONDARY-LEVEL': '.fact .meaningAssignedByRegulations',
    'CSFA-D-PROGRAM-OF-STUDIES': '.fact .meaningAssignedByRegulations',
    'CSFA-D-STUDENT-LOAN': '.fact .meaningAssignedByRegulations',
    'CSFA-D-SERVICE-PROVIDER': '.and (.or (.fact .incorporatedUnderFederalLaw) (.fact .incorporatedUnderProvincialLaw)) (.fact .carriesOnBusinessInCanada)',
    'CSFA-12-1': '.and (.fact .compliesWithRegulations) (.and (.fact .applicationMadeByQualifyingStudent) (.and (.fact .periodOfStudiesAtDesignatedInstitution) (.and (.fact .authorityConsidersSatisfactoryScholasticStandard) (.fact .authorityConsidersInNeedOfFinancialAssistance))))',
    'CSFA-12-2': '.and (.fact .authorityConsidersSatisfactoryScholasticStandard) (.and (.fact .authorityConsidersInNeedOfFinancialAssistance) (.and (.fact .consideredRegisteredProgramOfStudies) (.and (.fact .consideredBooksAndCourseSuppliesCost) (.fact .consideredEnrolmentOutsideProvinceOfResidence))))',
    'CSFA-12-4': '.and (.fact .isFullTimeStudent) (.and (.fact .loanPrescribedByReg15_1_j) (.fact .certificateOfEligibilityIssuedForLoan))',
    'CSFA-12-6': '.and (.fact .isPartTimeStudent) (.fact .certificateOfEligibilityIssuedForLoan)',
    'CSFA-14-1': '.and (.fact .provinceNotifiedMinisterInWriting) (.and (.optOutNoticeMonthsAtLeast 12) (.and (.fact .provincialPlanWillBeInOperationInLoanYear) (.and (.fact .provinceDoesNotWishToParticipateInFederalPlan) (.paymentMonthsAfterLoanYearAtMost 6))))',
    'CSFA-14-2': '.fact .provinceNotParticipatingInCslaPlanAtS14Commencement',
    'CSFA-14-3': '.and (.fact .provinceCurrentlyNotParticipatingInFederalPlan) (.and (.fact .provinceNotifiedMinisterInWritingToParticipate) (.or (.optInNoticeMonthsAtLeast 6) (.fact .optInNoticeGivenWithinMinisterFixedShorterPeriod)))',
    'CSFA-14-4': '.fact .ministerConsultedChiefStatisticianOfCanada',
    'CSFA-14-7': '.and (.fact .writtenNoticeReceivedByMinisterBeforeLoanYear) (.and (.fact .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect) (.or (.fact .isS14_7_a_Subpara5aViiiOrPre2023S7OrS10OrS11Amount) (.or (.fact .isS14_7_b_Reg15_1_l_m_p_ProgramAmount) (.or (.fact .isS14_7_c_S10_1OrS11_1TerminationAmount) (.and (.fact .isS14_7_c_Reg15_1_oReductionAmount) (.not (.fact .isIncomeContingentRepaymentReg15_1_o)))))))',
    'CSFA-14-8': '.netFormulaAmountNegative',
}

LIFT_WITNESSES = [
    ('lift_CSFA_D_APPROPRIATE_AUTHORITY_pos_1', 'rule_CSFA_D_APPROPRIATE_AUTHORITY', '{ facts := [.authorityDesignatedForProvinceUnderS3_1] }', 'true'),
    ('lift_CSFA_D_APPROPRIATE_AUTHORITY_neg_2', 'rule_CSFA_D_APPROPRIATE_AUTHORITY', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_DESIGNATED_INSTITUTION_pos_1', 'rule_CSFA_D_DESIGNATED_INSTITUTION', '{ facts := [.institutionDesignatedUnderS3_1] }', 'true'),
    ('lift_CSFA_D_DESIGNATED_INSTITUTION_neg_2', 'rule_CSFA_D_DESIGNATED_INSTITUTION', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_DESIGNATED_INSTITUTION_pos_3', 'rule_CSFA_D_DESIGNATED_INSTITUTION', '{ facts := [.specifiedEducationalInstitutionUnderCSLA] }', 'true'),
    ('lift_CSFA_D_LENDER_pos_1', 'rule_CSFA_D_LENDER', '{ facts := [.isBankActFinancialInstitution, .isPartyToS5AgreementWithMinister] }', 'true'),
    ('lift_CSFA_D_LENDER_neg_2', 'rule_CSFA_D_LENDER', '{ facts := [.isPartyToS5AgreementWithMinister] }', 'false'),
    ('lift_CSFA_D_LENDER_pos_3', 'rule_CSFA_D_LENDER', '{ facts := [.isOtherCorporation, .isPartyToS5AgreementWithMinister] }', 'true'),
    ('lift_CSFA_D_LENDER_neg_4', 'rule_CSFA_D_LENDER', '{ facts := [.isBankActFinancialInstitution] }', 'false'),
    ('lift_CSFA_D_MINISTER_pos_1', 'rule_CSFA_D_MINISTER', '{ facts := [.designatedByGovernorInCouncilAsMinister, .isMemberOfPrivyCouncilForCanada] }', 'true'),
    ('lift_CSFA_D_MINISTER_neg_2', 'rule_CSFA_D_MINISTER', '{ facts := [.designatedByGovernorInCouncilAsMinister] }', 'false'),
    ('lift_CSFA_D_MINISTER_neg_3', 'rule_CSFA_D_MINISTER', '{ facts := [.isMemberOfPrivyCouncilForCanada] }', 'false'),
    ('lift_CSFA_D_PRESCRIBED_pos_1', 'rule_CSFA_D_PRESCRIBED', '{ facts := [.isFormOrInfoGivenOnForm, .prescribedByMinister, .prescribedByRegulations] }', 'true'),
    ('lift_CSFA_D_PRESCRIBED_neg_2', 'rule_CSFA_D_PRESCRIBED', '{ facts := [.prescribedByMinister] }', 'false'),
    ('lift_CSFA_D_PRESCRIBED_neg_3', 'rule_CSFA_D_PRESCRIBED', '{ facts := [.isFormOrInfoGivenOnForm, .prescribedByRegulations] }', 'false'),
    ('lift_CSFA_D_PRESCRIBED_pos_4', 'rule_CSFA_D_PRESCRIBED', '{ facts := [.prescribedByMinister, .prescribedByRegulations] }', 'true'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_pos_1', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isCanadianCitizen, .isFullTimeStudent, .periodOfStudiesAtPostSecondaryLevel, .qualifiedForEnrolmentAtDesignatedInstitution] }', 'true'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_neg_2', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isFullTimeStudent, .periodOfStudiesAtPostSecondaryLevel, .qualifiedForEnrolmentAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_pos_3', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.enrolledAtDesignatedInstitution, .intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isPartTimeStudent, .isPermanentResidentUnderIRPA, .periodOfStudiesAtPostSecondaryLevel] }', 'true'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_neg_4', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isCanadianCitizen, .isFullTimeStudent, .qualifiedForEnrolmentAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_pos_5', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isFullTimeStudent, .isRegisteredIndianUnderIndianAct, .periodOfStudiesAtPostSecondaryLevel, .qualifiedForEnrolmentAtDesignatedInstitution] }', 'true'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_pos_6', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isFullTimeStudent, .isProtectedPersonUnderIRPA, .periodOfStudiesAtPostSecondaryLevel, .qualifiedForEnrolmentAtDesignatedInstitution] }', 'true'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_neg_7', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isCanadianCitizen, .isFullTimeStudent, .periodOfStudiesAtPostSecondaryLevel] }', 'false'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_neg_8', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.intendsToAttendDesignatedInstitutionIfFinanciallyPossible, .isCanadianCitizen, .periodOfStudiesAtPostSecondaryLevel, .qualifiedForEnrolmentAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_D_QUALIFYING_STUDENT_neg_9', 'rule_CSFA_D_QUALIFYING_STUDENT', '{ facts := [.isCanadianCitizen, .isFullTimeStudent, .periodOfStudiesAtPostSecondaryLevel, .qualifiedForEnrolmentAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_D_BORROWER_pos_1', 'rule_CSFA_D_BORROWER', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_BORROWER_neg_2', 'rule_CSFA_D_BORROWER', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_FINANCIAL_ASSISTANCE_pos_1', 'rule_CSFA_D_FINANCIAL_ASSISTANCE', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_FINANCIAL_ASSISTANCE_neg_2', 'rule_CSFA_D_FINANCIAL_ASSISTANCE', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_FT_STUDENT_pos_1', 'rule_CSFA_D_FT_STUDENT', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_FT_STUDENT_neg_2', 'rule_CSFA_D_FT_STUDENT', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_LOAN_YEAR_pos_1', 'rule_CSFA_D_LOAN_YEAR', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_LOAN_YEAR_neg_2', 'rule_CSFA_D_LOAN_YEAR', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_PT_STUDENT_pos_1', 'rule_CSFA_D_PT_STUDENT', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_PT_STUDENT_neg_2', 'rule_CSFA_D_PT_STUDENT', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_PERIOD_OF_STUDIES_pos_1', 'rule_CSFA_D_PERIOD_OF_STUDIES', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_PERIOD_OF_STUDIES_neg_2', 'rule_CSFA_D_PERIOD_OF_STUDIES', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_POST_SECONDARY_LEVEL_pos_1', 'rule_CSFA_D_POST_SECONDARY_LEVEL', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_POST_SECONDARY_LEVEL_neg_2', 'rule_CSFA_D_POST_SECONDARY_LEVEL', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_PROGRAM_OF_STUDIES_pos_1', 'rule_CSFA_D_PROGRAM_OF_STUDIES', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_PROGRAM_OF_STUDIES_neg_2', 'rule_CSFA_D_PROGRAM_OF_STUDIES', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_STUDENT_LOAN_pos_1', 'rule_CSFA_D_STUDENT_LOAN', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_STUDENT_LOAN_neg_2', 'rule_CSFA_D_STUDENT_LOAN', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_SERVICE_PROVIDER_pos_1', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.carriesOnBusinessInCanada, .incorporatedUnderFederalLaw] }', 'true'),
    ('lift_CSFA_D_SERVICE_PROVIDER_neg_2', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.carriesOnBusinessInCanada] }', 'false'),
    ('lift_CSFA_D_SERVICE_PROVIDER_pos_3', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.carriesOnBusinessInCanada, .incorporatedUnderProvincialLaw] }', 'true'),
    ('lift_CSFA_D_SERVICE_PROVIDER_neg_4', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.incorporatedUnderFederalLaw] }', 'false'),
    ('lift_CSFA_12_1_pos_1', 'rule_CSFA_12_1', '{ facts := [.applicationMadeByQualifyingStudent, .authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .compliesWithRegulations, .periodOfStudiesAtDesignatedInstitution] }', 'true'),
    ('lift_CSFA_12_1_neg_2', 'rule_CSFA_12_1', '{ facts := [.applicationMadeByQualifyingStudent, .authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .periodOfStudiesAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_12_1_neg_3', 'rule_CSFA_12_1', '{ facts := [.applicationMadeByQualifyingStudent, .authorityConsidersInNeedOfFinancialAssistance, .compliesWithRegulations, .periodOfStudiesAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_12_1_neg_4', 'rule_CSFA_12_1', '{ facts := [.authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .compliesWithRegulations, .periodOfStudiesAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_12_1_neg_5', 'rule_CSFA_12_1', '{ facts := [.applicationMadeByQualifyingStudent, .authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .compliesWithRegulations] }', 'false'),
    ('lift_CSFA_12_1_neg_6', 'rule_CSFA_12_1', '{ facts := [.applicationMadeByQualifyingStudent, .authorityConsidersSatisfactoryScholasticStandard, .compliesWithRegulations, .periodOfStudiesAtDesignatedInstitution] }', 'false'),
    ('lift_CSFA_12_2_pos_1', 'rule_CSFA_12_2', '{ facts := [.authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .consideredBooksAndCourseSuppliesCost, .consideredEnrolmentOutsideProvinceOfResidence, .consideredRegisteredProgramOfStudies] }', 'true'),
    ('lift_CSFA_12_2_neg_2', 'rule_CSFA_12_2', '{ facts := [.authorityConsidersInNeedOfFinancialAssistance, .consideredBooksAndCourseSuppliesCost, .consideredEnrolmentOutsideProvinceOfResidence, .consideredRegisteredProgramOfStudies] }', 'false'),
    ('lift_CSFA_12_2_neg_3', 'rule_CSFA_12_2', '{ facts := [.authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .consideredEnrolmentOutsideProvinceOfResidence, .consideredRegisteredProgramOfStudies] }', 'false'),
    ('lift_CSFA_12_2_neg_4', 'rule_CSFA_12_2', '{ facts := [.authorityConsidersSatisfactoryScholasticStandard, .consideredBooksAndCourseSuppliesCost, .consideredEnrolmentOutsideProvinceOfResidence, .consideredRegisteredProgramOfStudies] }', 'false'),
    ('lift_CSFA_12_2_neg_5', 'rule_CSFA_12_2', '{ facts := [.authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .consideredBooksAndCourseSuppliesCost, .consideredEnrolmentOutsideProvinceOfResidence] }', 'false'),
    ('lift_CSFA_12_2_neg_6', 'rule_CSFA_12_2', '{ facts := [.authorityConsidersInNeedOfFinancialAssistance, .authorityConsidersSatisfactoryScholasticStandard, .consideredBooksAndCourseSuppliesCost, .consideredRegisteredProgramOfStudies] }', 'false'),
    ('lift_CSFA_12_4_pos_1', 'rule_CSFA_12_4', '{ facts := [.certificateOfEligibilityIssuedForLoan, .isFullTimeStudent, .loanPrescribedByReg15_1_j] }', 'true'),
    ('lift_CSFA_12_4_neg_2', 'rule_CSFA_12_4', '{ facts := [.certificateOfEligibilityIssuedForLoan, .loanPrescribedByReg15_1_j] }', 'false'),
    ('lift_CSFA_12_4_neg_3', 'rule_CSFA_12_4', '{ facts := [.certificateOfEligibilityIssuedForLoan, .isFullTimeStudent] }', 'false'),
    ('lift_CSFA_12_4_neg_4', 'rule_CSFA_12_4', '{ facts := [.isFullTimeStudent, .loanPrescribedByReg15_1_j] }', 'false'),
    ('lift_CSFA_12_6_pos_1', 'rule_CSFA_12_6', '{ facts := [.certificateOfEligibilityIssuedForLoan, .isPartTimeStudent] }', 'true'),
    ('lift_CSFA_12_6_neg_2', 'rule_CSFA_12_6', '{ facts := [.certificateOfEligibilityIssuedForLoan] }', 'false'),
    ('lift_CSFA_12_6_neg_3', 'rule_CSFA_12_6', '{ facts := [.isPartTimeStudent] }', 'false'),
    ('lift_CSFA_14_1_pos_1', 'rule_CSFA_14_1', '{ facts := [.provinceDoesNotWishToParticipateInFederalPlan, .provinceNotifiedMinisterInWriting, .provincialPlanWillBeInOperationInLoanYear], optOutNoticeMonths := 12, paymentMonthsAfterLoanYear := 6 }', 'true'),
    ('lift_CSFA_14_1_neg_2', 'rule_CSFA_14_1', '{ facts := [.provinceDoesNotWishToParticipateInFederalPlan, .provincialPlanWillBeInOperationInLoanYear], optOutNoticeMonths := 12, paymentMonthsAfterLoanYear := 6 }', 'false'),
    ('lift_CSFA_14_1_neg_3', 'rule_CSFA_14_1', '{ facts := [.provinceDoesNotWishToParticipateInFederalPlan, .provinceNotifiedMinisterInWriting, .provincialPlanWillBeInOperationInLoanYear], optOutNoticeMonths := 12, paymentMonthsAfterLoanYear := 7 }', 'false'),
    ('lift_CSFA_14_1_neg_4', 'rule_CSFA_14_1', '{ facts := [.provinceDoesNotWishToParticipateInFederalPlan, .provinceNotifiedMinisterInWriting, .provincialPlanWillBeInOperationInLoanYear], optOutNoticeMonths := 11, paymentMonthsAfterLoanYear := 6 }', 'false'),
    ('lift_CSFA_14_1_neg_5', 'rule_CSFA_14_1', '{ facts := [.provinceNotifiedMinisterInWriting, .provincialPlanWillBeInOperationInLoanYear], optOutNoticeMonths := 12, paymentMonthsAfterLoanYear := 6 }', 'false'),
    ('lift_CSFA_14_1_neg_6', 'rule_CSFA_14_1', '{ facts := [.provinceDoesNotWishToParticipateInFederalPlan, .provinceNotifiedMinisterInWriting], optOutNoticeMonths := 12, paymentMonthsAfterLoanYear := 6 }', 'false'),
    ('lift_CSFA_14_2_pos_1', 'rule_CSFA_14_2', '{ facts := [.provinceNotParticipatingInCslaPlanAtS14Commencement] }', 'true'),
    ('lift_CSFA_14_2_neg_2', 'rule_CSFA_14_2', '{ facts := [] }', 'false'),
    ('lift_CSFA_14_3_pos_1', 'rule_CSFA_14_3', '{ facts := [.provinceCurrentlyNotParticipatingInFederalPlan, .provinceNotifiedMinisterInWritingToParticipate], optInNoticeMonths := 6 }', 'true'),
    ('lift_CSFA_14_3_neg_2', 'rule_CSFA_14_3', '{ facts := [.provinceNotifiedMinisterInWritingToParticipate], optInNoticeMonths := 6 }', 'false'),
    ('lift_CSFA_14_3_neg_3', 'rule_CSFA_14_3', '{ facts := [.provinceCurrentlyNotParticipatingInFederalPlan, .provinceNotifiedMinisterInWritingToParticipate], optInNoticeMonths := 5 }', 'false'),
    ('lift_CSFA_14_3_pos_4', 'rule_CSFA_14_3', '{ facts := [.optInNoticeGivenWithinMinisterFixedShorterPeriod, .provinceCurrentlyNotParticipatingInFederalPlan, .provinceNotifiedMinisterInWritingToParticipate], optInNoticeMonths := 5 }', 'true'),
    ('lift_CSFA_14_3_neg_5', 'rule_CSFA_14_3', '{ facts := [.provinceCurrentlyNotParticipatingInFederalPlan], optInNoticeMonths := 6 }', 'false'),
    ('lift_CSFA_14_4_pos_1', 'rule_CSFA_14_4', '{ facts := [.ministerConsultedChiefStatisticianOfCanada] }', 'true'),
    ('lift_CSFA_14_4_neg_2', 'rule_CSFA_14_4', '{ facts := [] }', 'false'),
    ('lift_CSFA_14_7_pos_1', 'rule_CSFA_14_7', '{ facts := [.isS14_7_a_Subpara5aViiiOrPre2023S7OrS10OrS11Amount, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .writtenNoticeReceivedByMinisterBeforeLoanYear] }', 'true'),
    ('lift_CSFA_14_7_neg_2', 'rule_CSFA_14_7', '{ facts := [.isS14_7_a_Subpara5aViiiOrPre2023S7OrS10OrS11Amount, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect] }', 'false'),
    ('lift_CSFA_14_7_neg_3', 'rule_CSFA_14_7', '{ facts := [.isIncomeContingentRepaymentReg15_1_o, .isS14_7_c_Reg15_1_oReductionAmount, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .writtenNoticeReceivedByMinisterBeforeLoanYear] }', 'false'),
    ('lift_CSFA_14_7_pos_4', 'rule_CSFA_14_7', '{ facts := [.isS14_7_c_Reg15_1_oReductionAmount, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .writtenNoticeReceivedByMinisterBeforeLoanYear] }', 'true'),
    ('lift_CSFA_14_7_pos_5', 'rule_CSFA_14_7', '{ facts := [.isS14_7_b_Reg15_1_l_m_p_ProgramAmount, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .writtenNoticeReceivedByMinisterBeforeLoanYear] }', 'true'),
    ('lift_CSFA_14_7_pos_6', 'rule_CSFA_14_7', '{ facts := [.isS14_7_c_S10_1OrS11_1TerminationAmount, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .writtenNoticeReceivedByMinisterBeforeLoanYear] }', 'true'),
    ('lift_CSFA_14_7_neg_7', 'rule_CSFA_14_7', '{ facts := [.isS14_7_a_Subpara5aViiiOrPre2023S7OrS10OrS11Amount, .writtenNoticeReceivedByMinisterBeforeLoanYear] }', 'false'),
    ('lift_CSFA_14_7_neg_8', 'rule_CSFA_14_7', '{ facts := [.provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .writtenNoticeReceivedByMinisterBeforeLoanYear] }', 'false'),
    ('lift_CSFA_14_8_pos_1', 'rule_CSFA_14_8', '{ facts := [], netFormulaAmountCents := -1 }', 'true'),
    ('lift_CSFA_14_8_neg_2', 'rule_CSFA_14_8', '{ facts := [], netFormulaAmountCents := 0 }', 'false'),
]

STRUCTURAL_THEOREMS = [
    (
        "all_conditional_rules_lifted",
        "(rules.filter (fun r => !r.conditions.isEmpty && r.csfaClCond.isNone)).isEmpty = true",
        "by decide",
    ),
    (
        "s14_1_twelve_month_notice_and_six_month_payment_boundaries",
        "evalRuleCsfaClCond rule_CSFA_14_1 { facts := [.provinceNotifiedMinisterInWriting, .provincialPlanWillBeInOperationInLoanYear, .provinceDoesNotWishToParticipateInFederalPlan], optOutNoticeMonths := 11, paymentMonthsAfterLoanYear := 6 } = false ∧ evalRuleCsfaClCond rule_CSFA_14_1 { facts := [.provinceNotifiedMinisterInWriting, .provincialPlanWillBeInOperationInLoanYear, .provinceDoesNotWishToParticipateInFederalPlan], optOutNoticeMonths := 12, paymentMonthsAfterLoanYear := 6 } = true ∧ evalRuleCsfaClCond rule_CSFA_14_1 { facts := [.provinceNotifiedMinisterInWriting, .provincialPlanWillBeInOperationInLoanYear, .provinceDoesNotWishToParticipateInFederalPlan], optOutNoticeMonths := 12, paymentMonthsAfterLoanYear := 7 } = false",
        "by decide",
    ),
    (
        "s14_3_six_month_opt_in_boundary_and_minister_shortening",
        "evalRuleCsfaClCond rule_CSFA_14_3 { facts := [.provinceCurrentlyNotParticipatingInFederalPlan, .provinceNotifiedMinisterInWritingToParticipate], optInNoticeMonths := 5 } = false ∧ evalRuleCsfaClCond rule_CSFA_14_3 { facts := [.provinceCurrentlyNotParticipatingInFederalPlan, .provinceNotifiedMinisterInWritingToParticipate], optInNoticeMonths := 6 } = true ∧ evalRuleCsfaClCond rule_CSFA_14_3 { facts := [.provinceCurrentlyNotParticipatingInFederalPlan, .provinceNotifiedMinisterInWritingToParticipate, .optInNoticeGivenWithinMinisterFixedShorterPeriod], optInNoticeMonths := 2 } = true",
        "by decide",
    ),
    (
        "s14_7_c_excludes_income_contingent_repayment_regs",
        "evalRuleCsfaClCond rule_CSFA_14_7 { facts := [.writtenNoticeReceivedByMinisterBeforeLoanYear, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .isS14_7_c_Reg15_1_oReductionAmount] } = true ∧ evalRuleCsfaClCond rule_CSFA_14_7 { facts := [.writtenNoticeReceivedByMinisterBeforeLoanYear, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .isS14_7_c_Reg15_1_oReductionAmount, .isIncomeContingentRepaymentReg15_1_o] } = false ∧ evalRuleCsfaClCond rule_CSFA_14_7 { facts := [.writtenNoticeReceivedByMinisterBeforeLoanYear, .provinceSatisfiesMinisterPlanHasSubstantiallySameEffect, .isS14_7_c_S10_1OrS11_1TerminationAmount, .isIncomeContingentRepaymentReg15_1_o] } = true",
        "by decide",
    ),
    (
        "s14_8_negative_amount_strict_zero_boundary",
        "evalRuleCsfaClCond rule_CSFA_14_8 { netFormulaAmountCents := -1 } = true ∧ evalRuleCsfaClCond rule_CSFA_14_8 { netFormulaAmountCents := 0 } = false ∧ evalRuleCsfaClCond rule_CSFA_14_8 { netFormulaAmountCents := 1 } = false",
        "by decide",
    ),
    (
        "s12_1_requires_both_scholastic_standard_and_need",
        "∀ c : CsfaClCase, (c.facts.contains .authorityConsidersSatisfactoryScholasticStandard = false ∨ c.facts.contains .authorityConsidersInNeedOfFinancialAssistance = false) → evalRuleCsfaClCond rule_CSFA_12_1 c = false",
        "by intro c h; dsimp only [evalRuleCsfaClCond, rule_CSFA_12_1, evalCsfaClCond]; rcases h with h | h <;> rw [h] <;> simp",
    ),
]


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parse_rate(s):
    """'27/100' or '7.5/100' -> (num, den) as integers."""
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
        try:
            parse_rate(v[0])
        except Exception:
            failures.append(f"{rid}: bad rate {v[0]!r}")
        check_expr(v[1], rid, failures)
    elif k in ("add", "sub", "mul", "lesser", "greater", "excess"):
        check_expr(v[0], rid, failures)
        check_expr(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown formula node {k!r}")


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_csfa-loans-certificates-limits.py "
        "from its encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Canada Student Financial Assistance Act (S-22.7): rules "
        "block csfa-loans-certificates-limits (s. 12, s. 13, s. 14)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.CsfaLoansCertificatesLimits")
    lines.append("")
    lines.append("open CaLaw.Rules")
    lines.append("")
    lines.append(
        f"def sectionLabels : List String := "
        f"[{', '.join(lean_str(x) for x in labels)}]"
    )
    lines.append("")
    lines.append(
        f"def definitionIds : List String := "
        f"[{', '.join(lean_str(x) for x in definition_ids)}]"
    )
    lines.append("")
    lines.append(
        "/-- A rule's formula, or zero where the rule does not compute. -/"
    )
    lines.append(
        "def ruleFormula (r : Rule) : Expr := "
        "r.formula.getD (Expr.lit ⟨0, 1⟩)"
    )
    lines.append("")
    names = []
    for r in rules:
        name = "rule_" + r["id"].replace("-", "_").replace(".", "_")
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
                    f"targetEncoded := "
                    f"{'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},"
                )
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        if r["formula"] is not None:
            lines.append(
                f"    formula := some ({render_expr(r['formula'])}),"
            )
        else:
            lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"]
        )
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        if r["id"] in CSFA_CL_CONDS:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    csfaClCond := some ({CSFA_CL_CONDS[r['id']]}) }}")
        else:
            lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append(
        "theorem sections_exist : sectionsExist sectionLabels rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem provisions_match_sections : provisionsMatchSections rules "
        "= true := by decide"
    )
    lines.append(
        "theorem quotes_present : quotesPresent rules = true := by decide"
    )
    lines.append(
        "theorem overrides_resolve : overridesResolve rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem def_links_resolve : defLinksResolve definitionIds rules "
        "= true := by decide"
    )
    for i, (rid, target, kind) in enumerate(COMBOS):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules "
            f"{lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    for tname, rname, case_lean, exp_lean in LIFT_WITNESSES:
        lines.append(
            f"theorem {tname} : evalRuleCsfaClCond {rname} {case_lean} = {exp_lean} := by decide"
        )
    lines.append("")
    for tname, stmt, proof in STRUCTURAL_THEOREMS:
        lines.append(f"theorem {tname} : {stmt} := {proof}")
    lines.append("")
    lines.append("end CaLaw.Rules.CsfaLoansCertificatesLimits")
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines)


def main():
    cache = json.load(open(CACHE))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    lean_names = [
        "rule_" + r["id"].replace("-", "_").replace(".", "_") for r in rules
    ]
    if len(lean_names) != len(set(lean_names)):
        failures.append("duplicate generated Lean rule names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(
                f"{r['id']}: section {r['section']} not in the "
                f"structural layer for {CHAPTER}"
            )
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if r["quote"] not in text:
            failures.append(
                f"{r['id']}: quote is not a verbatim substring of "
                f"s. {r['section']} text"
            )
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(
                    f"{r['id']}: override words for target {o['target']} "
                    f"not a verbatim substring of s. {r['section']} text"
                )
            o["targetEncoded"] = (
                o["kind"] != "deeming" and o["target"] in provisions
            )
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(
                    f"{r['id']}: defLink {link} is not an encoded "
                    f"definition rule"
                )
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, SLICE)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
    total_edges = sum(len(r["overrides"]) for r in rules)
    encoded_edges = sum(
        1 for r in rules for o in r["overrides"] if o["targetEncoded"]
    )
    unencoded_edges = total_edges - encoded_edges
    n_conditions = sum(len(r["conditions"]) for r in rules)
    n_conditional = sum(1 for r in rules if r["conditions"])
    n_formulas = sum(1 for r in rules if r["formula"] is not None)
    print(
        f"{CHAPTER} csfa-loans-certificates-limits: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{n_formulas} typed formulas, "
        f"{n_conditions} prose conditions on {n_conditional} rules, "
        f"rendered CsfaLoansCertificatesLimits.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, and formula "
        "checks pass"
    )


if __name__ == "__main__":
    main()
