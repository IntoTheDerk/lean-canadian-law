#!/usr/bin/env python3
# Drafter: Muse Spark (Meta family), Steward run under Richardson Dackam
# Reader: Muse Spark (Meta family), blind bilingual second reading
#   (separate run; sees only the draft data, the full provision text
#   EN and FR, and docs/rule-shape.md)
# Drafting family: Google Gemini 4 Neon (via Antigravity; Lift claim #989)
# Reading family: Anthropic Claude Fable 5.2 (via Claude Code CLI; cross-family second reading of lift)
"""Rules block csfa-loans-agreements: Canada Student Financial
Assistance Act (S-22.7), ss. 2 to 6.5 (the s. 2 definitions, the
designation of appropriate authorities and designated educational
institutions in s. 3, and the agreements in ss. 4 to 6.5: with
appropriate authorities, with lenders, with qualifying students, with
service providers, and with financial institutions, plus the mandatory
denial in s. 6.31 and the suspension and alignment powers in
ss. 6.4 and 6.5), split from csfa-loans per Steward's decision on
claim issue #882. The remainder of the parent block (s. 12 and
ss. 13-14) is registered as csfa-loans-certificates-limits.

Statement hash: stmt-0845483a. Claim issue: #882.

No provision in ss. 2 to 6.5 computes a numeric amount from inputs;
the amounts a s. 5 agreement may provide for are categories of
payment, not formulas, and the one deadline in the scope (the
two-business-day deposit rule in s. 6.2(2)) is a timing rule carried
in prose. No rule carries a typed formula (comparators, boundary,
properties: not-applicable). Prose conditions are recorded as marked
debt under Design Plan v2 until a later lift types them.

Definition closure: 20 terms encoded in-block (6 defined in s. 2(1);
12 whose meanings s. 2(2) assigns to the regulations and that
ss. 2 to 6.5 rely on; service provider, defined in s. 6.2(1) itself;
business day, defined in s. 6.2(3)). The regulatory text behind the
12 s. 2(2) assignments is a named gap on each of those rules. Named
external gaps: financial institution (Bank Act; the regulations for
s. 6.3), specified educational institution and guaranteed student
loan (Canada Student Loans Act), permanent resident and protected
person (Immigration and Refugee Protection Act), Indian (Indian
Act). The other 16 terms in the s. 2(2) list (family income, severe
permanent disability, underserved rural or remote community, and
the listed health and education professions) are not used by
ss. 2 to 6.5; they belong to the closures of csfa-repayment and
csfa-forgiveness-recovery.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links, and renders
CaLaw/Rules/CsfaLoansAgreements.lean and
results/csfa-loans-agreements-rules.json.

Run: python3 tools/rules_csfa-loans-agreements.py
Then: lake env lean CaLaw/Rules/CsfaLoansAgreements.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CsfaLoansAgreements.lean")
JSON_OUT = os.path.join(ROOT, "results", "csfa-loans-agreements-rules.json")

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


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def R(id, provision, section, kind, actor, statement, conditions, quote,
      overrides=(), amounts=(), defLinks=()):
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
        "formula": None,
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
        f"Subsection 2(2) also assigns meanings to 16 further terms "
        f"(dental hygienist, dentist, early childhood educator, "
        f"family income, family physician, midwife, nurse, nurse "
        f"practitioner, personal support worker, pharmacist, "
        f"physiotherapist, psychologist, severe permanent "
        f"disability, social worker, teacher and underserved rural "
        f"or remote community) that sections 2 to 6.5 do not use; "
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
    D2("borrower", "CSFA-D-BORROWER", "section 5"),
    D2("consolidated student loan agreement", "CSFA-D-CONSOLIDATED-AGREEMENT",
       "paragraph 5(a)(vii)"),
    D2("course", "CSFA-D-COURSE", "subsections 3(1) and section 6.31"),
    D2("financial assistance", "CSFA-D-FINANCIAL-ASSISTANCE",
       "sections 3 to 6.5 throughout"),
    D2("full-time student", "CSFA-D-FT-STUDENT",
       "subsection 2(1) (qualifying student) and paragraph 5(a)(viii)"),
    D2("loan year", "CSFA-D-LOAN-YEAR", "subsection 2(3)"),
    D2("part-time student", "CSFA-D-PT-STUDENT",
       "subsection 2(1) (qualifying student)"),
    D2("period of studies", "CSFA-D-PERIOD-OF-STUDIES",
       "subsection 2(1) (qualifying student)"),
    D2("post-secondary school level", "CSFA-D-POST-SECONDARY-LEVEL",
       "subsections 2(1) and 3(1) and section 6.31"),
    D2("program of studies", "CSFA-D-PROGRAM-OF-STUDIES", "section 6.5"),
    D2("student loan", "CSFA-D-STUDENT-LOAN", "sections 4 to 6.5 throughout"),
    D2("student loan agreement", "CSFA-D-STUDENT-LOAN-AGREEMENT",
       "paragraph 5(a)(vii)"),
    # ---------------- s. 2(3) and s. 2(4) ----------------
    R(
        "CSFA-2-3",
        "2(3)",
        "2",
        "definition",
        "the Act",
        "Words and expressions used in this Act have, when used in "
        "respect of a loan year before the loan year in which section "
        "2 comes into force, the meanings assigned to them by the "
        "Canada Student Loans Act. External gap: the Canada Student "
        "Loans Act meanings are not encoded in this block.",
        [
            "the words or expressions are used in respect of a loan year before the loan year in which section 2 comes into force"
        ],
        "Words and expressions used in this Act have, when used in "
        "respect of a loan year before the loan year in which this "
        "section comes into force, the meanings assigned to them by "
        "the Canada Student Loans Act .",
        defLinks=["CSFA-D-LOAN-YEAR"],
    ),
    R(
        "CSFA-2-4",
        "2(4)",
        "2",
        "definition",
        "the Act",
        "A document or other communication under this Act or the "
        "regulations may be in electronic form, and a reference in "
        "this Act or the regulations to a document includes a "
        "document in electronic form. The subsection is an "
        "interpretation rule for the whole Act; it is carried as a "
        "definition under the pilot convention for scope provisions, "
        "and its permission for electronic form is carried in the "
        "statement's own words.",
        [],
        "A document or other communication under this Act or the "
        "regulations may be in electronic form, and a reference in "
        "this Act or the regulations to a document includes a "
        "document in electronic form.",
    ),
    # ---------------- s. 3: designation ----------------
    R(
        "CSFA-3-1",
        "3(1)",
        "3",
        "power",
        "the Minister",
        "For the purposes of this Act, the Minister may, by order, "
        "designate for a province (a) an appropriate authority, which "
        "authority may designate as designated educational "
        "institutions any institutions of learning in Canada that "
        "offer courses at a post-secondary school level, or any class "
        "of such institutions, and (b) an appropriate authority, "
        "which authority may designate as designated educational "
        "institutions any institutions of learning outside Canada "
        "that offer courses at a post-secondary school level, or any "
        "class of such institutions. The authorities' own power to "
        "designate institutions, conferred by the same subsection, "
        "is encoded in CSFA-3-1A. Bilingual note: the French text "
        "of paragraph (b) reads 'la même autorité, ou une autre "
        "autorité compétente' (the same authority, or another "
        "appropriate authority); the English text does not say same "
        "or other. The shared meaning is encoded.",
        [],
        "For the purposes of this Act, the Minister may, by order, "
        "designate for a province (a) an appropriate authority, which "
        "authority may designate as designated educational "
        "institutions any institutions of learning in Canada that "
        "offer courses at a post-secondary school level, or any class "
        "of such institutions; and (b) an appropriate authority, "
        "which authority may designate as designated educational "
        "institutions any institutions of learning outside Canada "
        "that offer courses at a post-secondary school level, or any "
        "class of such institutions.",
        defLinks=[
            "CSFA-D-APPROPRIATE-AUTHORITY",
            "CSFA-D-DESIGNATED-INSTITUTION",
            "CSFA-D-MINISTER",
            "CSFA-D-COURSE",
            "CSFA-D-POST-SECONDARY-LEVEL",
        ],
    ),
    R(
        "CSFA-3-1A",
        "3(1)",
        "3",
        "power",
        "an appropriate authority",
        "An appropriate authority designated under subsection 3(1) "
        "may designate as designated educational institutions any "
        "institutions of learning in Canada that offer courses at a "
        "post-secondary school level, or any class of such "
        "institutions, and any institutions of learning outside "
        "Canada that offer courses at a post-secondary school level, "
        "or any class of such institutions.",
        [],
        "(a) an appropriate authority, which authority may designate "
        "as designated educational institutions any institutions of "
        "learning in Canada that offer courses at a post-secondary "
        "school level, or any class of such institutions; and "
        "(b) an appropriate authority, which authority may designate "
        "as designated educational institutions any institutions of "
        "learning outside Canada that offer courses at a "
        "post-secondary school level, or any class of such "
        "institutions.",
        defLinks=[
            "CSFA-D-APPROPRIATE-AUTHORITY",
            "CSFA-D-DESIGNATED-INSTITUTION",
            "CSFA-D-COURSE",
            "CSFA-D-POST-SECONDARY-LEVEL",
        ],
    ),
    R(
        "CSFA-3-2",
        "3(2)",
        "3",
        "power",
        "an appropriate authority",
        "An appropriate authority may revoke any designation made by "
        "it under subsection 3(1), and any designation made in "
        "respect of the province under the Canada Student Loans Act "
        "and, in the case of a designation of a class, may exclude "
        "any named institution from that designation. External gap: "
        "designations made under the Canada Student Loans Act are "
        "not encoded in this block.",
        [],
        "An appropriate authority may revoke any designation made by "
        "it under subsection (1), and any designation made in "
        "respect of the province under the Canada Student Loans Act "
        "and, in the case of a designation of a class, may exclude "
        "any named institution from that designation.",
        defLinks=[
            "CSFA-D-APPROPRIATE-AUTHORITY",
            "CSFA-D-DESIGNATED-INSTITUTION",
        ],
    ),
    # ---------------- s. 4: agreements with authorities ----------------
    R(
        "CSFA-4-1",
        "4(1)",
        "4",
        "power",
        "the Minister",
        "The Minister may enter into an agreement with an appropriate "
        "authority, or with an appropriate authority and the "
        "government of the province for which the authority was "
        "designated, respecting the exercise or performance of any "
        "of the authority’s powers, duties or functions under this "
        "Act or the regulations. Bilingual note: where the English "
        "text says 'the government of the province', the French text "
        "reads 'la province'; the shared meaning is encoded.",
        [],
        "The Minister may enter into an agreement with an appropriate "
        "authority, or with an appropriate authority and the "
        "government of the province for which the authority was "
        "designated, respecting the exercise or performance of any "
        "of the authority’s powers, duties or functions under this "
        "Act or the regulations.",
        defLinks=["CSFA-D-APPROPRIATE-AUTHORITY", "CSFA-D-MINISTER"],
    ),
    R(
        "CSFA-4-2",
        "4(2)",
        "4",
        "power",
        "the Minister",
        "The Minister may give directives to any appropriate "
        "authority respecting the exercise or performance of any of "
        "its powers, duties or functions under this Act or the "
        "regulations, and such directives are binding on the "
        "appropriate authority.",
        [],
        "The Minister may give directives to any appropriate "
        "authority respecting the exercise or performance of any of "
        "its powers, duties or functions under this Act or the "
        "regulations, and such directives are binding on the "
        "appropriate authority.",
        defLinks=["CSFA-D-APPROPRIATE-AUTHORITY", "CSFA-D-MINISTER"],
    ),
    R(
        "CSFA-4-3",
        "4(3)",
        "4",
        "applicationGate",
        "the Act",
        "The Statutory Instruments Act does not apply in respect of "
        "directives given under subsection 4(2). Carried as an "
        "application gate: the provision fixes the reach of the "
        "directives power in subsection 4(2) by disapplying another "
        "Act for those directives.",
        ["the directive is given under subsection 4(2)"],
        "The Statutory Instruments Act does not apply in respect of "
        "directives given under subsection (2).",
        overrides=[
            E(
                "exception",
                "Statutory Instruments Act",
                "The Statutory Instruments Act does not apply in "
                "respect of directives given under subsection (2)",
                "Disapplies the Statutory Instruments Act for "
                "directives given under s. 4(2); that Act is outside "
                "this block.",
            )
        ],
    ),
    # ---------------- s. 5: agreements with lenders ----------------
    R(
        "CSFA-5",
        "5",
        "5",
        "power",
        "the Minister",
        "The Minister may, if the Minister considers it appropriate, "
        "with the concurrence of the Minister of Finance, enter into "
        "an agreement with any lender respecting the making of "
        "student loans or the provision of other forms of financial "
        "assistance to students by the lender. Rules CSFA-5A to "
        "CSFA-5I encode what such an agreement may provide for under "
        "paragraphs 5(a) to (i); paragraph 5(d) was repealed in 2022 "
        "and carries no rule.",
        [
            "the Minister considers it appropriate",
            "the Minister of Finance concurs",
        ],
        "The Minister may, if the Minister considers it appropriate, "
        "with the concurrence of the Minister of Finance, enter into "
        "an agreement with any lender respecting the making of "
        "student loans or the provision of other forms of financial "
        "assistance to students by the lender, and such an agreement "
        "may, without limiting the generality of the foregoing, "
        "provide for",
        defLinks=[
            "CSFA-D-LENDER",
            "CSFA-D-MINISTER",
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-FINANCIAL-ASSISTANCE",
        ],
    ),
    R(
        "CSFA-5A",
        "5(a)",
        "5",
        "permission",
        "the Minister",
        "A section 5 agreement may provide for the payment by the "
        "Minister to the lender of all or a portion of the amounts "
        "listed in subparagraphs 5(a)(i) to (ix), carried in the "
        "conditions: interest equivalents for periods when no "
        "interest is payable by the borrower, principal and interest "
        "where the borrower's obligations are terminated under "
        "section 10 or 11, amounts paid under regulations, a risk "
        "premium, purchase amounts for a loan on which no payment "
        "has been made in at least one year, adjusted amounts for "
        "inadvertent errors, loss amounts where a full-time student "
        "borrower enters bankruptcy or a proposal, and any other "
        "amounts the Minister considers appropriate. The categories "
        "point at sections 7, 10, 11 and 15 and at the regulations; "
        "those provisions are encoded in other blocks or sit in the "
        "regulations.",
        [
            "amounts equivalent to interest on a student loan made by the lender in respect of the period before April 1, 2023 for which no interest is payable by the borrower under subsection 7(1), as it read from time to time before April 1, 2023",
            "amounts equivalent to interest on a student loan made by the lender in respect of any period for which no interest is payable by the borrower under regulations made under paragraph 15(1)(n), as that paragraph and those regulations read from time to time before April 1, 2023",
            "principal and interest on a student loan made by the lender to a borrower whose obligations in respect of the loan are terminated in the circumstances set out in section 10 or 11",
            "amounts in respect of a student loan made by the lender that are paid under regulations made under paragraph 15(1)(l)",
            "a risk premium for lending risks on a student loan made by the lender",
            "amounts necessary for the purchase of a student loan made by the lender that is payable and on which no payment has been made by the borrower in at least one year, and a percentage of amounts recovered by the Minister in respect of that loan",
            "adjusted amounts in respect of principal and interest on a student loan, where an inadvertent error concerning the rate of interest or the amount to be repaid is made by the lender in drawing up the consolidated student loan agreement or the student loan agreement",
            "amounts in respect of the loss suffered by the lender on a student loan made to a full-time student who, before the month following the month in which the borrower ceases to be a full-time student, (A) makes an assignment under the Bankruptcy and Insolvency Act that is filed and not cancelled, is deemed under that Act, by reason of circumstances occurring before that following month, to have made an assignment, or is the subject of a bankruptcy order made under that Act, (B) makes a proposal under Division I or II of Part III of that Act that is approved or deemed to be approved by a court under that Act, (C) is granted a consolidation order under Part X of that Act, or (D) is granted relief under a provincial law relating to the orderly payment of debts",
            "any other amounts that the Minister considers appropriate in respect of a student loan made, or other financial assistance provided, by the lender",
        ],
        "provide for (a) the payment by the Minister to the lender of "
        "all or a portion of (i) amounts equivalent to interest on a "
        "student loan made by the lender in respect of the period "
        "before April 1, 2023 for which no interest is payable by "
        "the borrower under subsection 7(1), as it read from time to "
        "time before April 1, 2023, (ii) amounts equivalent to "
        "interest on a student loan made by the lender in respect of "
        "any period for which no interest is payable by the borrower "
        "under regulations made under paragraph 15(1)(n), as that "
        "paragraph and those regulations read from time to time "
        "before April 1, 2023, (iii) principal and interest on a "
        "student loan made by the lender to a borrower whose "
        "obligations in respect of the loan are terminated in the "
        "circumstances set out in section 10 or 11, (iv) amounts in "
        "respect of a student loan made by the lender that are paid "
        "under regulations made under paragraph 15(1)(l), (v) a risk "
        "premium for lending risks on a student loan made by the "
        "lender, (vi) amounts necessary for the purchase of a "
        "student loan made by the lender that is payable and on "
        "which no payment has been made by the borrower in at least "
        "one year, and a percentage of amounts recovered by the "
        "Minister in respect of that loan, (vii) adjusted amounts "
        "in respect of principal and interest on a student loan, "
        "where an inadvertent error concerning the rate of interest "
        "or the amount to be repaid is made by the lender in drawing "
        "up the consolidated student loan agreement or the student "
        "loan agreement, (viii) amounts in respect of the loss "
        "suffered by the lender on a student loan made to a "
        "full-time student who, before the month following the month "
        "in which the borrower ceases to be a full-time student, "
        "(A) makes an assignment under the Bankruptcy and Insolvency "
        "Act that is filed and not cancelled, is deemed under that "
        "Act, by reason of circumstances occurring before that "
        "following month, to have made an assignment, or is the "
        "subject of a bankruptcy order made under that Act, "
        "(B) makes a proposal under Division I or II of Part III of "
        "that Act that is approved or deemed to be approved by a "
        "court under that Act, (C) is granted a consolidation order "
        "under Part X of that Act, or (D) is granted relief under a "
        "provincial law relating to the orderly payment of debts, "
        "and (ix) any other amounts that the Minister considers "
        "appropriate in respect of a student loan made, or other "
        "financial assistance provided, by the lender;",
        defLinks=[
            "CSFA-D-LENDER",
            "CSFA-D-MINISTER",
            "CSFA-D-BORROWER",
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-FINANCIAL-ASSISTANCE",
            "CSFA-D-FT-STUDENT",
            "CSFA-D-CONSOLIDATED-AGREEMENT",
            "CSFA-D-STUDENT-LOAN-AGREEMENT",
        ],
    ),
    R(
        "CSFA-5B",
        "5(b)",
        "5",
        "permission",
        "the Minister and the lender under a section 5 agreement",
        "A section 5 agreement may provide for audits and adjustments "
        "in respect of payments made to the lender by the Minister.",
        [],
        "(b) audits and adjustments in respect of payments made to "
        "the lender by the Minister;",
        defLinks=["CSFA-D-LENDER", "CSFA-D-MINISTER"],
    ),
    R(
        "CSFA-5C",
        "5(c)",
        "5",
        "permission",
        "a lender under a section 5 agreement",
        "A section 5 agreement may provide for, subject to the "
        "regulations, the circumstances in which the lender is, on "
        "application, required to provide financial assistance to a "
        "qualifying student in an amount not exceeding the maximum "
        "amount determined in accordance with section 12. Section "
        "12 is encoded in block csfa-loans-certificates-limits. "
        "Bilingual note: the French text reads 'jusqu'à concurrence "
        "du plafond ou du montant maximal' (ceiling or maximum "
        "amount) where the English text carries only 'the maximum "
        "amount'; the comparator is the same in both texts.",
        [
            "subject to the regulations",
            "the amount does not exceed the maximum amount determined in accordance with section 12",
        ],
        "(c) subject to the regulations, the circumstances in which "
        "the lender is, on application, required to provide "
        "financial assistance to a qualifying student in an amount "
        "not exceeding the maximum amount determined in accordance "
        "with section 12;",
        defLinks=[
            "CSFA-D-LENDER",
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-FINANCIAL-ASSISTANCE",
        ],
    ),
    R(
        "CSFA-5E",
        "5(e)",
        "5",
        "permission",
        "the Minister and the lender under a section 5 agreement",
        "A section 5 agreement may provide for the repayment of "
        "student loans by borrowers or classes of borrowers on an "
        "income-contingent basis.",
        [],
        "(e) the repayment of student loans by borrowers or classes "
        "of borrowers on an income-contingent basis;",
        defLinks=["CSFA-D-BORROWER", "CSFA-D-STUDENT-LOAN"],
    ),
    R(
        "CSFA-5F",
        "5(f)",
        "5",
        "permission",
        "the Minister and the lender under a section 5 agreement",
        "A section 5 agreement may provide for the provisions to be "
        "included in an agreement between a borrower and the lender "
        "relating to a student loan, the making of amendments to "
        "the agreement, and the conditions and consequences of "
        "making an amendment.",
        [],
        "(f) the provisions to be included in an agreement between "
        "a borrower and the lender relating to a student loan, the "
        "making of amendments to the agreement, and the conditions "
        "and consequences of making an amendment;",
        defLinks=[
            "CSFA-D-BORROWER",
            "CSFA-D-LENDER",
            "CSFA-D-STUDENT-LOAN",
        ],
    ),
    R(
        "CSFA-5G",
        "5(g)",
        "5",
        "permission",
        "the Minister and the lender under a section 5 agreement",
        "A section 5 agreement may provide for the procedures to be "
        "followed by the lender in making, collecting or otherwise "
        "dealing with a student loan.",
        [],
        "(g) the procedures to be followed by the lender in making, "
        "collecting or otherwise dealing with a student loan;",
        defLinks=["CSFA-D-LENDER", "CSFA-D-STUDENT-LOAN"],
    ),
    R(
        "CSFA-5H",
        "5(h)",
        "5",
        "permission",
        "the Minister and the lender under a section 5 agreement",
        "A section 5 agreement may provide for the making of reports "
        "to the Minister respecting student loans.",
        [],
        "(h) the making of reports to the Minister respecting "
        "student loans;",
        defLinks=["CSFA-D-MINISTER", "CSFA-D-STUDENT-LOAN"],
    ),
    R(
        "CSFA-5I",
        "5(i)",
        "5",
        "permission",
        "the Minister and the lender under a section 5 agreement",
        "A section 5 agreement may provide for the terms and "
        "conditions respecting the obligations of the Minister and "
        "the lender under the agreement.",
        [],
        "(i) the terms and conditions respecting the obligations of "
        "the Minister and the lender under the agreement.",
        defLinks=["CSFA-D-MINISTER", "CSFA-D-LENDER"],
    ),
    # ---------------- s. 6: payments under a s. 5 agreement ----------------
    R(
        "CSFA-6",
        "6",
        "6",
        "duty",
        "the Minister",
        "Subject to this Act and the regulations, the Minister shall "
        "pay to a lender, in accordance with any agreement entered "
        "into under section 5, any amount that is payable by the "
        "Minister to the lender under the agreement.",
        [],
        "Subject to this Act and the regulations, the Minister "
        "shall pay to a lender, in accordance with any agreement "
        "entered into under section 5, any amount that is payable "
        "by the Minister to the lender under the agreement.",
        overrides=[
            E(
                "subjectTo",
                "this Act and the regulations",
                "Subject to this Act and the regulations",
                "Fact-based subject-to edge (not a provision "
                "override): the payment duty in s. 6 is bounded by "
                "the Act and the regulations as a whole.",
            )
        ],
        defLinks=["CSFA-D-LENDER", "CSFA-D-MINISTER"],
    ),
    # ---------------- s. 6.1: agreements with qualifying students --------
    R(
        "CSFA-6.1-1",
        "6.1(1)",
        "6.1",
        "power",
        "the Minister",
        "Subject to subsection 6.1(2), the Minister, or any person "
        "authorized by order of the Minister to act on the "
        "Minister’s behalf, may enter into an agreement with any "
        "qualifying student for the purpose of making a student "
        "loan.",
        [],
        "Subject to subsection (2), the Minister, or any person "
        "authorized by order of the Minister to act on the "
        "Minister’s behalf, may enter into an agreement with any "
        "qualifying student for the purpose of making a student "
        "loan.",
        overrides=[
            E(
                "subjectTo",
                "6.1(2)",
                "Subject to subsection (2)",
                "The gating words sit in this subsection; the "
                "s. 6.1(1) agreement power is subject to the "
                "approval gate in subsection 6.1(2) for terms with "
                "a financial impact.",
            )
        ],
        defLinks=[
            "CSFA-D-MINISTER",
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-STUDENT-LOAN",
        ],
    ),
    R(
        "CSFA-6.1-2",
        "6.1(2)",
        "6.1",
        "applicationGate",
        "the Act",
        "Any terms and conditions in a section 6.1 agreement that "
        "could have a financial impact on Her Majesty in right of "
        "Canada are subject to approval by the Governor in Council, "
        "on the recommendation of the Minister with the concurrence "
        "of the Minister of Finance. Carried as an application "
        "gate: the provision fixes the reach of the agreement power "
        "in subsection 6.1(1) for terms with a financial impact.",
        [
            "the terms and conditions could have a financial impact on Her Majesty in right of Canada"
        ],
        "Any terms and conditions in the agreement that could have "
        "a financial impact on Her Majesty in right of Canada are "
        "subject to approval by the Governor in Council, on the "
        "recommendation of the Minister with the concurrence of the "
        "Minister of Finance.",
        defLinks=["CSFA-D-MINISTER"],
    ),
    # ---------------- s. 6.2: agreements with service providers ----------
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
    ),
    R(
        "CSFA-6.2-1",
        "6.2(1)",
        "6.2",
        "power",
        "the Minister",
        "The Minister may enter into an agreement with a service "
        "provider respecting the administration of student loans "
        "made, or other forms of financial assistance provided, by "
        "the Minister. The matters such an agreement may provide "
        "for are carried in the conditions; the list in the "
        "provision is not limiting. Bilingual note: the French "
        "text describes the assistance administered as assistance "
        "the Minister grants 'aux étudiants admissibles' (to "
        "qualifying students); the English chapeau carries no such "
        "qualifier. The shared meaning is encoded.",
        [
            "disbursing student loans or other forms of financial assistance on behalf of the Minister",
            "audits and adjustments in respect of payments made by the Minister under the agreement",
            "the manner of calculating the interest payable by the Minister to the service provider, including the amount on which interest is to be calculated and the rate of interest or the manner of determining the rate of interest",
            "the procedures to be followed by the service provider in making, collecting or otherwise dealing with a student loan and other forms of financial assistance",
            "the making of reports to the Minister respecting student loans and other forms of financial assistance",
            "the terms and conditions respecting the obligations of the Minister and the service provider under the agreement",
            "the payment of compensation by the Minister to the service provider for the administration of student loans and other forms of financial assistance",
        ],
        "The Minister may enter into an agreement with any "
        "corporation incorporated under the laws of Canada or a "
        "province and carrying on business in Canada (a “service "
        "provider”), respecting the administration of student loans "
        "made, or other forms of financial assistance provided, by "
        "the Minister.",
        defLinks=[
            "CSFA-D-SERVICE-PROVIDER",
            "CSFA-D-MINISTER",
            "CSFA-D-STUDENT-LOAN",
            "CSFA-D-FINANCIAL-ASSISTANCE",
        ],
    ),
    R(
        "CSFA-6.2-2",
        "6.2(2)",
        "6.2",
        "duty",
        "a service provider",
        "Despite section 3 of the Receipt and Deposit of Public "
        "Money Regulations, 1997, the portion of the money "
        "described in paragraphs 6.2(2)(a) and (b) that is public "
        "money and is collected or received electronically by a "
        "service provider under a subsection 6.2(1) agreement shall "
        "be paid to the credit of the Receiver General by "
        "depositing it, within two business days after the day of "
        "collection or receipt, in an account established under "
        "subsection 17(2) of the Financial Administration Act. The "
        "two-business-day deadline is carried in the conditions as "
        "prose; this block carries no typed formula.",
        [
            "the money is public money collected or received electronically by the service provider",
            "the money is repaid financial assistance, a repaid guaranteed student loan as defined in subsection 2(1) of the Canada Student Loans Act, interest owing on that assistance or loan, or interest received by the service provider on such money",
            "the deposit is made within two business days after the day of collection or receipt",
        ],
        "Despite section 3 of the Receipt and Deposit of Public "
        "Money Regulations, 1997 , the portion of the following "
        "money that is public money and is collected or received "
        "electronically by a service provider that has entered into "
        "an agreement under subsection (1) shall be paid to the "
        "credit of the Receiver General by depositing it, within "
        "two business days after the day of collection or receipt, "
        "in an account established under subsection 17(2) of the "
        "Financial Administration Act : (a) money collected or "
        "received as repayment of financial assistance, as repayment "
        "of a guaranteed student loan as defined in subsection 2(1) "
        "of the Canada Student Loans Act or as payment of interest "
        "owing on that assistance or loan; and (b) interest "
        "received by the service provider on the money referred to "
        "in paragraph (a).",
        overrides=[
            E(
                "notwithstanding",
                "section 3 of the Receipt and Deposit of Public Money Regulations, 1997",
                "Despite section 3 of the Receipt and Deposit of "
                "Public Money Regulations, 1997",
                "Displaces the deposit rule in s. 3 of those "
                "Regulations for electronically collected public "
                "money; the Regulations are outside this block.",
            )
        ],
        defLinks=[
            "CSFA-D-SERVICE-PROVIDER",
            "CSFA-D-FINANCIAL-ASSISTANCE",
            "CSFA-D-STUDENT-LOAN",
        ],
    ),
    R(
        "CSFA-6.2-3",
        "6.2(3)",
        "6.2",
        "definition",
        "the Act",
        "In section 6.2, business day means a day other than a "
        "Saturday or a holiday.",
        [],
        "business day means a day other than a Saturday or a holiday.",
    ),
    # ---------------- s. 6.3: agreements with financial institutions -----
    R(
        "CSFA-6.3",
        "6.3",
        "6.3",
        "power",
        "the Minister",
        "Despite subsection 41(1) of the Financial Administration "
        "Act, the Minister may enter into an agreement with any "
        "financial institution, as defined in the regulations, with "
        "respect to the disbursement of student loans. External "
        "gap: 'financial institution' in this section takes its "
        "meaning from the regulations, which are not encoded in "
        "this block.",
        [],
        "Despite subsection 41(1) of the Financial Administration "
        "Act , the Minister may enter into an agreement with any "
        "financial institution, as defined in the regulations, with "
        "respect to the disbursement of student loans.",
        overrides=[
            E(
                "notwithstanding",
                "subsection 41(1) of the Financial Administration Act",
                "Despite subsection 41(1) of the Financial "
                "Administration Act",
                "Displaces the Financial Administration Act rule in "
                "s. 41(1) for disbursement agreements; that Act is "
                "outside this block.",
            )
        ],
        defLinks=["CSFA-D-MINISTER", "CSFA-D-STUDENT-LOAN"],
    ),
    # ---------------- s. 6.31: mandatory denial ----------------
    R(
        "CSFA-6.31",
        "6.31",
        "6.31",
        "duty",
        "the Minister",
        "The Minister shall deny the provision of financial "
        "assistance to all those who are qualifying students in "
        "relation to a designated educational institution outside "
        "Canada that is private and for-profit and offers courses "
        "at a post-secondary school level.",
        [
            "the designated educational institution is outside Canada",
            "the institution is private and for-profit",
            "the institution offers courses at a post-secondary school level",
        ],
        "The Minister shall deny the provision of financial "
        "assistance to all those who are qualifying students in "
        "relation to a designated educational institution outside "
        "Canada that is private and for-profit and offers courses "
        "at a post-secondary school level.",
        defLinks=[
            "CSFA-D-MINISTER",
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-DESIGNATED-INSTITUTION",
            "CSFA-D-FINANCIAL-ASSISTANCE",
            "CSFA-D-COURSE",
            "CSFA-D-POST-SECONDARY-LEVEL",
        ],
    ),
    # ---------------- s. 6.4: suspension or denial ----------------
    R(
        "CSFA-6.4",
        "6.4",
        "6.4",
        "power",
        "the Minister",
        "The Minister may suspend or deny the provision of financial "
        "assistance to all those who are qualifying students in "
        "relation to a designated educational institution if the "
        "Minister is satisfied that there are compelling reasons to "
        "believe that the provision of the financial assistance "
        "would (a) facilitate the commission by the designated "
        "educational institution of an offence under this Act or "
        "any other Act of Parliament, or (b) expose the qualifying "
        "students or Her Majesty in right of Canada to significant "
        "financial risk.",
        [
            "the Minister is satisfied that there are compelling reasons to believe the provision of the financial assistance would facilitate the commission by the designated educational institution of an offence under this Act or any other Act of Parliament, or expose the qualifying students or Her Majesty in right of Canada to significant financial risk"
        ],
        "The Minister may suspend or deny the provision of "
        "financial assistance to all those who are qualifying "
        "students in relation to a designated educational "
        "institution if the Minister is satisfied that there are "
        "compelling reasons to believe that the provision of the "
        "financial assistance would (a) facilitate the commission "
        "by the designated educational institution of an offence "
        "under this Act or any other Act of Parliament; or "
        "(b) expose the qualifying students or Her Majesty in right "
        "of Canada to significant financial risk.",
        defLinks=[
            "CSFA-D-MINISTER",
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-DESIGNATED-INSTITUTION",
            "CSFA-D-FINANCIAL-ASSISTANCE",
        ],
    ),
    # ---------------- s. 6.5: alignment with a provincial decision -------
    R(
        "CSFA-6.5",
        "6.5",
        "6.5",
        "power",
        "the Minister",
        "If a province has suspended or denied the provision of "
        "financial assistance in relation to a class of qualifying "
        "students, of designated educational institutions or of "
        "programs of studies at designated educational "
        "institutions, the Minister may do the same in relation to "
        "that class if the Minister is satisfied that there are "
        "compelling reasons to believe that the provision of the "
        "financial assistance would (a) facilitate the commission "
        "by the qualifying students or designated educational "
        "institutions of an offence under this Act or any other Act "
        "of Parliament, (b) constitute a risk to the integrity of "
        "the provision of financial assistance under this Act, or "
        "(c) expose the qualifying students or His Majesty in right "
        "of Canada to financial risk.",
        [
            "a province has suspended or denied the provision of financial assistance in relation to the class",
            "the Minister is satisfied that there are compelling reasons to believe the provision of the financial assistance would facilitate an offence, constitute a risk to the integrity of the provision of financial assistance under this Act, or expose the qualifying students or His Majesty in right of Canada to financial risk",
        ],
        "If a province has suspended or denied the provision of "
        "financial assistance in relation to a class of qualifying "
        "students, of designated educational institutions or of "
        "programs of studies at designated educational institutions, "
        "the Minister may do the same in relation to that class if "
        "the Minister is satisfied that there are compelling "
        "reasons to believe that the provision of the financial "
        "assistance would (a) facilitate the commission by the "
        "qualifying students or designated educational institutions "
        "of an offence under this Act or any other Act of "
        "Parliament; (b) constitute a risk to the integrity of the "
        "provision of financial assistance under this Act; or "
        "(c) expose the qualifying students or His Majesty in right "
        "of Canada to financial risk.",
        defLinks=[
            "CSFA-D-MINISTER",
            "CSFA-D-QUALIFYING-STUDENT",
            "CSFA-D-DESIGNATED-INSTITUTION",
            "CSFA-D-FINANCIAL-ASSISTANCE",
            "CSFA-D-PROGRAM-OF-STUDIES",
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
    ("CSFA-4-3", "Statutory Instruments Act", "exception"),
    ("CSFA-6", "this Act and the regulations", "subjectTo"),
    ("CSFA-6.1-1", "6.1(2)", "subjectTo"),
    ("CSFA-6.2-2", "section 3 of the Receipt and Deposit of Public Money Regulations, 1997", "notwithstanding"),
    ("CSFA-6.3", "subsection 41(1) of the Financial Administration Act", "notwithstanding"),
]

# Golden cases fixed before drafting (no typed formulas in
# ss. 2 to 6.5; the block computes no amounts, so the golden cases
# are structural facts about the encoding, proved by decide).
GOLDEN = [
    (
        "golden_3_designation_chain",
        '(rule_CSFA_3_1.kind == .power && '
        'rule_CSFA_3_1A.kind == .power && '
        'rule_CSFA_3_2.kind == .power && '
        'rule_CSFA_3_1.defLinks.contains "CSFA-D-DESIGNATED-INSTITUTION" && '
        'rule_CSFA_3_1.defLinks.contains "CSFA-D-APPROPRIATE-AUTHORITY") = true',
    ),
    (
        "golden_6_1_approval_gate",
        '(rule_CSFA_6_1_2.kind == .applicationGate && '
        'rule_CSFA_6_1_1.kind == .power && '
        'edgeExists rules "CSFA-6.1-1" "6.1(2)" .subjectTo) = true',
    ),
    (
        "golden_6_payment_duty",
        '(rule_CSFA_6.kind == .duty && '
        'edgeExists rules "CSFA-6" "this Act and the regulations" '
        '.subjectTo) = true',
    ),
    (
        "golden_6_2_2_deposit_duty",
        '(rule_CSFA_6_2_2.kind == .duty && '
        'edgeExists rules "CSFA-6.2-2" "section 3 of the Receipt and '
        'Deposit of Public Money Regulations, 1997" .notwithstanding && '
        'rule_CSFA_6_2_2.conditions.contains "the deposit is made '
        'within two business days after the day of collection or '
        'receipt") = true',
    ),
    (
        "golden_6_31_mandatory_denial",
        '(rule_CSFA_6_31.kind == .duty && '
        'rule_CSFA_6_31.defLinks.contains "CSFA-D-QUALIFYING-STUDENT" && '
        'rule_CSFA_6_4.kind == .power && '
        'rule_CSFA_6_5.kind == .power) = true',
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


CSFA_LA_CONDS = {
    'CSFA-D-APPROPRIATE-AUTHORITY': '.fact .authorityDesignatedForProvinceUnderS3_1',
    'CSFA-D-DESIGNATED-INSTITUTION': '.or (.fact .institutionDesignatedUnderS3_1) (.fact .specifiedEducationalInstitutionUnderCSLA)',
    'CSFA-D-LENDER': '.and (.or (.fact .isBankActFinancialInstitution) (.fact .isOtherCorporation)) (.fact .isPartyToS5AgreementWithMinister)',
    'CSFA-D-MINISTER': '.and (.fact .isMemberOfPrivyCouncilForCanada) (.fact .designatedByGovernorInCouncilAsMinister)',
    'CSFA-D-PRESCRIBED': '.or (.and (.fact .isFormOrInfoGivenOnForm) (.fact .prescribedByMinister)) (.and (.not (.fact .isFormOrInfoGivenOnForm)) (.fact .prescribedByRegulations))',
    'CSFA-D-QUALIFYING-STUDENT': '.and (.or (.fact .isCanadianCitizen) (.or (.fact .isRegisteredIndianUnderIndianAct) (.or (.fact .isPermanentResidentUnderIRPA) (.fact .isProtectedPersonUnderIRPA)))) (.and (.or (.fact .qualifiedForEnrolmentAtDesignatedInstitution) (.fact .enrolledAtDesignatedInstitution)) (.and (.or (.fact .isFullTimeStudent) (.fact .isPartTimeStudent)) (.and (.fact .periodOfStudiesAtPostSecondaryLevel) (.fact .intendsToAttendDesignatedInstitutionIfFinanciallyPossible))))',
    'CSFA-D-BORROWER': '.fact .meaningAssignedByRegulations',
    'CSFA-D-CONSOLIDATED-AGREEMENT': '.fact .meaningAssignedByRegulations',
    'CSFA-D-COURSE': '.fact .meaningAssignedByRegulations',
    'CSFA-D-FINANCIAL-ASSISTANCE': '.fact .meaningAssignedByRegulations',
    'CSFA-D-FT-STUDENT': '.fact .meaningAssignedByRegulations',
    'CSFA-D-LOAN-YEAR': '.fact .meaningAssignedByRegulations',
    'CSFA-D-PT-STUDENT': '.fact .meaningAssignedByRegulations',
    'CSFA-D-PERIOD-OF-STUDIES': '.fact .meaningAssignedByRegulations',
    'CSFA-D-POST-SECONDARY-LEVEL': '.fact .meaningAssignedByRegulations',
    'CSFA-D-PROGRAM-OF-STUDIES': '.fact .meaningAssignedByRegulations',
    'CSFA-D-STUDENT-LOAN': '.fact .meaningAssignedByRegulations',
    'CSFA-D-STUDENT-LOAN-AGREEMENT': '.fact .meaningAssignedByRegulations',
    'CSFA-2-3': '.fact .usedInRespectOfLoanYearBeforeS2InForce',
    'CSFA-4-3': '.fact .directiveGivenUnderS4_2',
    'CSFA-5': '.and (.fact .ministerConsidersAgreementAppropriate) (.fact .ministerOfFinanceConcurs)',
    'CSFA-5A': '.or (.fact .isPreApr2023S7_1InterestEquivalent) (.or (.fact .isPreApr2023Reg15_1_nInterestEquivalent) (.or (.fact .isPrincipalAndInterestTerminatedUnderS10OrS11) (.or (.fact .isAmountPaidUnderReg15_1_l) (.or (.fact .isRiskPremiumForLendingRisks) (.or (.and (.fact .isPayableStudentLoanForPurchase) (.yearsWithoutPaymentAtLeast 1)) (.or (.fact .isAdjustedAmountForLenderInadvertentError) (.or (.and (.fact .isLossOnFullTimeStudentLoan) (.and (.fact .insolvencyEventBeforeMonthFollowingFtCessation) (.or (.fact .biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder) (.or (.fact .biaDiv1Or2ProposalApprovedOrDeemedApproved) (.or (.fact .biaPartXConsolidationOrderGranted) (.fact .provincialOrderlyPaymentOfDebtsReliefGranted)))))) (.fact .isOtherAmountMinisterConsidersAppropriate))))))))',
    'CSFA-5C': '.and (.fact .compliesWithRegulations) (.and (.fact .applicationMadeByQualifyingStudent) (.amountNotExceedingS12Max))',
    'CSFA-6.1-2': '.fact .termsCouldHaveFinancialImpactOnCrown',
    'CSFA-D-SERVICE-PROVIDER': '.and (.or (.fact .incorporatedUnderFederalLaw) (.fact .incorporatedUnderProvincialLaw)) (.fact .carriesOnBusinessInCanada)',
    'CSFA-6.2-1': '.and (.fact .counterpartyIsServiceProvider) (.fact .agreementRespectsAdministrationOfMinisterLoansOrAssistance)',
    'CSFA-6.2-2': '.and (.fact .isPublicMoney) (.and (.fact .collectedOrReceivedElectronicallyUnderS6_2_1Agreement) (.and (.or (.fact .isRepaidAssistanceOrCslaGuaranteedLoanOrInterest) (.fact .isInterestReceivedByServiceProviderOnSuchMoney)) (.businessDaysSinceCollectionAtMost 2)))',
    'CSFA-6.31': '.and (.fact .designatedInstitutionOutsideCanada) (.and (.fact .institutionIsPrivate) (.and (.fact .institutionIsForProfit) (.fact .institutionOffersPostSecondaryCourses)))',
    'CSFA-6.4': '.and (.fact .ministerSatisfiedCompellingReasonsExist) (.or (.fact .wouldFacilitateInstitutionOffenceUnderActOfParliament) (.fact .wouldExposeStudentsOrCrownToSignificantFinancialRisk))',
    'CSFA-6.5': '.and (.fact .provinceSuspendedOrDeniedForClass) (.and (.fact .ministerSatisfiedCompellingReasonsExist) (.or (.fact .wouldFacilitateStudentOrInstitutionOffenceUnderActOfParliament) (.or (.fact .wouldConstituteRiskToIntegrityOfAssistance) (.fact .wouldExposeStudentsOrCrownToFinancialRisk))))',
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
    ('lift_CSFA_D_CONSOLIDATED_AGREEMENT_pos_1', 'rule_CSFA_D_CONSOLIDATED_AGREEMENT', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_CONSOLIDATED_AGREEMENT_neg_2', 'rule_CSFA_D_CONSOLIDATED_AGREEMENT', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_COURSE_pos_1', 'rule_CSFA_D_COURSE', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_COURSE_neg_2', 'rule_CSFA_D_COURSE', '{ facts := [] }', 'false'),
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
    ('lift_CSFA_D_STUDENT_LOAN_AGREEMENT_pos_1', 'rule_CSFA_D_STUDENT_LOAN_AGREEMENT', '{ facts := [.meaningAssignedByRegulations] }', 'true'),
    ('lift_CSFA_D_STUDENT_LOAN_AGREEMENT_neg_2', 'rule_CSFA_D_STUDENT_LOAN_AGREEMENT', '{ facts := [] }', 'false'),
    ('lift_CSFA_2_3_pos_1', 'rule_CSFA_2_3', '{ facts := [.usedInRespectOfLoanYearBeforeS2InForce] }', 'true'),
    ('lift_CSFA_2_3_neg_2', 'rule_CSFA_2_3', '{ facts := [] }', 'false'),
    ('lift_CSFA_4_3_pos_1', 'rule_CSFA_4_3', '{ facts := [.directiveGivenUnderS4_2] }', 'true'),
    ('lift_CSFA_4_3_neg_2', 'rule_CSFA_4_3', '{ facts := [] }', 'false'),
    ('lift_CSFA_5_pos_1', 'rule_CSFA_5', '{ facts := [.ministerConsidersAgreementAppropriate, .ministerOfFinanceConcurs] }', 'true'),
    ('lift_CSFA_5_neg_2', 'rule_CSFA_5', '{ facts := [.ministerOfFinanceConcurs] }', 'false'),
    ('lift_CSFA_5_neg_3', 'rule_CSFA_5', '{ facts := [.ministerConsidersAgreementAppropriate] }', 'false'),
    ('lift_CSFA_5A_pos_1', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isPreApr2023S7_1InterestEquivalent] }', 'true'),
    ('lift_CSFA_5A_neg_2', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation] }', 'false'),
    ('lift_CSFA_5A_pos_3', 'rule_CSFA_5A', '{ facts := [.biaPartXConsolidationOrderGranted, .insolvencyEventBeforeMonthFollowingFtCessation, .isLossOnFullTimeStudentLoan], yearsWithoutBorrowerPayment := 1 }', 'true'),
    ('lift_CSFA_5A_neg_4', 'rule_CSFA_5A', '{ facts := [.insolvencyEventBeforeMonthFollowingFtCessation, .isLossOnFullTimeStudentLoan, .isPayableStudentLoanForPurchase] }', 'false'),
    ('lift_CSFA_5A_pos_5', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isPayableStudentLoanForPurchase], yearsWithoutBorrowerPayment := 1 }', 'true'),
    ('lift_CSFA_5A_pos_6', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isPreApr2023Reg15_1_nInterestEquivalent] }', 'true'),
    ('lift_CSFA_5A_pos_7', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isPrincipalAndInterestTerminatedUnderS10OrS11] }', 'true'),
    ('lift_CSFA_5A_pos_8', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isAmountPaidUnderReg15_1_l] }', 'true'),
    ('lift_CSFA_5A_pos_9', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isRiskPremiumForLendingRisks] }', 'true'),
    ('lift_CSFA_5A_pos_10', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isAdjustedAmountForLenderInadvertentError], yearsWithoutBorrowerPayment := 1 }', 'true'),
    ('lift_CSFA_5A_pos_11', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isLossOnFullTimeStudentLoan], yearsWithoutBorrowerPayment := 1 }', 'true'),
    ('lift_CSFA_5A_pos_12', 'rule_CSFA_5A', '{ facts := [.biaDiv1Or2ProposalApprovedOrDeemedApproved, .insolvencyEventBeforeMonthFollowingFtCessation, .isLossOnFullTimeStudentLoan], yearsWithoutBorrowerPayment := 1 }', 'true'),
    ('lift_CSFA_5A_pos_13', 'rule_CSFA_5A', '{ facts := [.insolvencyEventBeforeMonthFollowingFtCessation, .isLossOnFullTimeStudentLoan, .provincialOrderlyPaymentOfDebtsReliefGranted], yearsWithoutBorrowerPayment := 1 }', 'true'),
    ('lift_CSFA_5A_pos_14', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation, .isOtherAmountMinisterConsidersAppropriate], yearsWithoutBorrowerPayment := 1 }', 'true'),
    ('lift_CSFA_5A_neg_15', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .isLossOnFullTimeStudentLoan] }', 'false'),
    ('lift_CSFA_5A_neg_16', 'rule_CSFA_5A', '{ facts := [.biaAssignmentFiledNotCancelledOrDeemedOrBankruptcyOrder, .insolvencyEventBeforeMonthFollowingFtCessation], yearsWithoutBorrowerPayment := 1 }', 'false'),
    ('lift_CSFA_5C_pos_1', 'rule_CSFA_5C', '{ facts := [.applicationMadeByQualifyingStudent, .compliesWithRegulations], requestedAssistanceCents := 1000, s12MaximumCents := 1000 }', 'true'),
    ('lift_CSFA_5C_neg_2', 'rule_CSFA_5C', '{ facts := [.applicationMadeByQualifyingStudent], requestedAssistanceCents := 1000, s12MaximumCents := 1000 }', 'false'),
    ('lift_CSFA_5C_neg_3', 'rule_CSFA_5C', '{ facts := [.compliesWithRegulations], requestedAssistanceCents := 1000, s12MaximumCents := 1000 }', 'false'),
    ('lift_CSFA_5C_neg_4', 'rule_CSFA_5C', '{ facts := [.applicationMadeByQualifyingStudent, .compliesWithRegulations], requestedAssistanceCents := 1001, s12MaximumCents := 1000 }', 'false'),
    ('lift_CSFA_6_1_2_pos_1', 'rule_CSFA_6_1_2', '{ facts := [.termsCouldHaveFinancialImpactOnCrown] }', 'true'),
    ('lift_CSFA_6_1_2_neg_2', 'rule_CSFA_6_1_2', '{ facts := [] }', 'false'),
    ('lift_CSFA_D_SERVICE_PROVIDER_pos_1', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.carriesOnBusinessInCanada, .incorporatedUnderFederalLaw] }', 'true'),
    ('lift_CSFA_D_SERVICE_PROVIDER_neg_2', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.carriesOnBusinessInCanada] }', 'false'),
    ('lift_CSFA_D_SERVICE_PROVIDER_pos_3', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.carriesOnBusinessInCanada, .incorporatedUnderProvincialLaw] }', 'true'),
    ('lift_CSFA_D_SERVICE_PROVIDER_neg_4', 'rule_CSFA_D_SERVICE_PROVIDER', '{ facts := [.incorporatedUnderFederalLaw] }', 'false'),
    ('lift_CSFA_6_2_1_pos_1', 'rule_CSFA_6_2_1', '{ facts := [.agreementRespectsAdministrationOfMinisterLoansOrAssistance, .counterpartyIsServiceProvider] }', 'true'),
    ('lift_CSFA_6_2_1_neg_2', 'rule_CSFA_6_2_1', '{ facts := [.agreementRespectsAdministrationOfMinisterLoansOrAssistance] }', 'false'),
    ('lift_CSFA_6_2_1_neg_3', 'rule_CSFA_6_2_1', '{ facts := [.counterpartyIsServiceProvider] }', 'false'),
    ('lift_CSFA_6_2_2_pos_1', 'rule_CSFA_6_2_2', '{ facts := [.collectedOrReceivedElectronicallyUnderS6_2_1Agreement, .isPublicMoney, .isRepaidAssistanceOrCslaGuaranteedLoanOrInterest], businessDaysSinceCollection := 2 }', 'true'),
    ('lift_CSFA_6_2_2_neg_2', 'rule_CSFA_6_2_2', '{ facts := [.collectedOrReceivedElectronicallyUnderS6_2_1Agreement, .isRepaidAssistanceOrCslaGuaranteedLoanOrInterest], businessDaysSinceCollection := 2 }', 'false'),
    ('lift_CSFA_6_2_2_neg_3', 'rule_CSFA_6_2_2', '{ facts := [.collectedOrReceivedElectronicallyUnderS6_2_1Agreement, .isPublicMoney], businessDaysSinceCollection := 2 }', 'false'),
    ('lift_CSFA_6_2_2_neg_4', 'rule_CSFA_6_2_2', '{ facts := [.collectedOrReceivedElectronicallyUnderS6_2_1Agreement, .isPublicMoney, .isRepaidAssistanceOrCslaGuaranteedLoanOrInterest], businessDaysSinceCollection := 3 }', 'false'),
    ('lift_CSFA_6_2_2_pos_5', 'rule_CSFA_6_2_2', '{ facts := [.collectedOrReceivedElectronicallyUnderS6_2_1Agreement, .isInterestReceivedByServiceProviderOnSuchMoney, .isPublicMoney], businessDaysSinceCollection := 2 }', 'true'),
    ('lift_CSFA_6_2_2_neg_6', 'rule_CSFA_6_2_2', '{ facts := [.isPublicMoney, .isRepaidAssistanceOrCslaGuaranteedLoanOrInterest], businessDaysSinceCollection := 2 }', 'false'),
    ('lift_CSFA_6_31_pos_1', 'rule_CSFA_6_31', '{ facts := [.designatedInstitutionOutsideCanada, .institutionIsForProfit, .institutionIsPrivate, .institutionOffersPostSecondaryCourses] }', 'true'),
    ('lift_CSFA_6_31_neg_2', 'rule_CSFA_6_31', '{ facts := [.institutionIsForProfit, .institutionIsPrivate, .institutionOffersPostSecondaryCourses] }', 'false'),
    ('lift_CSFA_6_31_neg_3', 'rule_CSFA_6_31', '{ facts := [.designatedInstitutionOutsideCanada, .institutionIsPrivate, .institutionOffersPostSecondaryCourses] }', 'false'),
    ('lift_CSFA_6_31_neg_4', 'rule_CSFA_6_31', '{ facts := [.designatedInstitutionOutsideCanada, .institutionIsForProfit, .institutionOffersPostSecondaryCourses] }', 'false'),
    ('lift_CSFA_6_31_neg_5', 'rule_CSFA_6_31', '{ facts := [.designatedInstitutionOutsideCanada, .institutionIsForProfit, .institutionIsPrivate] }', 'false'),
    ('lift_CSFA_6_4_pos_1', 'rule_CSFA_6_4', '{ facts := [.ministerSatisfiedCompellingReasonsExist, .wouldFacilitateInstitutionOffenceUnderActOfParliament] }', 'true'),
    ('lift_CSFA_6_4_neg_2', 'rule_CSFA_6_4', '{ facts := [.wouldFacilitateInstitutionOffenceUnderActOfParliament] }', 'false'),
    ('lift_CSFA_6_4_pos_3', 'rule_CSFA_6_4', '{ facts := [.ministerSatisfiedCompellingReasonsExist, .wouldExposeStudentsOrCrownToSignificantFinancialRisk] }', 'true'),
    ('lift_CSFA_6_4_neg_4', 'rule_CSFA_6_4', '{ facts := [.ministerSatisfiedCompellingReasonsExist] }', 'false'),
    ('lift_CSFA_6_5_pos_1', 'rule_CSFA_6_5', '{ facts := [.ministerSatisfiedCompellingReasonsExist, .provinceSuspendedOrDeniedForClass, .wouldFacilitateStudentOrInstitutionOffenceUnderActOfParliament] }', 'true'),
    ('lift_CSFA_6_5_neg_2', 'rule_CSFA_6_5', '{ facts := [.ministerSatisfiedCompellingReasonsExist, .wouldFacilitateStudentOrInstitutionOffenceUnderActOfParliament] }', 'false'),
    ('lift_CSFA_6_5_neg_3', 'rule_CSFA_6_5', '{ facts := [.ministerSatisfiedCompellingReasonsExist, .provinceSuspendedOrDeniedForClass] }', 'false'),
    ('lift_CSFA_6_5_pos_4', 'rule_CSFA_6_5', '{ facts := [.ministerSatisfiedCompellingReasonsExist, .provinceSuspendedOrDeniedForClass, .wouldConstituteRiskToIntegrityOfAssistance] }', 'true'),
    ('lift_CSFA_6_5_pos_5', 'rule_CSFA_6_5', '{ facts := [.ministerSatisfiedCompellingReasonsExist, .provinceSuspendedOrDeniedForClass, .wouldExposeStudentsOrCrownToFinancialRisk] }', 'true'),
    ('lift_CSFA_6_5_neg_6', 'rule_CSFA_6_5', '{ facts := [.provinceSuspendedOrDeniedForClass, .wouldFacilitateStudentOrInstitutionOffenceUnderActOfParliament] }', 'false'),
]

STRUCTURAL_THEOREMS = [
    (
        "all_conditional_rules_lifted",
        "(rules.filter (fun r => !r.conditions.isEmpty && r.csfaLaCond.isNone)).isEmpty = true",
        "by decide",
    ),
    (
        "s2_1_prescribed_branches_mutually_exclusive_on_form",
        "evalRuleCsfaLaCond rule_CSFA_D_PRESCRIBED { facts := [.isFormOrInfoGivenOnForm, .prescribedByRegulations] } = false ∧ evalRuleCsfaLaCond rule_CSFA_D_PRESCRIBED { facts := [.isFormOrInfoGivenOnForm, .prescribedByMinister] } = true ∧ evalRuleCsfaLaCond rule_CSFA_D_PRESCRIBED { facts := [.prescribedByMinister] } = false ∧ evalRuleCsfaLaCond rule_CSFA_D_PRESCRIBED { facts := [.prescribedByRegulations] } = true",
        "by decide",
    ),
    (
        "s5_a_vi_one_year_nonpayment_boundary",
        "evalRuleCsfaLaCond rule_CSFA_5A { facts := [.isPayableStudentLoanForPurchase], yearsWithoutBorrowerPayment := 0 } = false ∧ evalRuleCsfaLaCond rule_CSFA_5A { facts := [.isPayableStudentLoanForPurchase], yearsWithoutBorrowerPayment := 1 } = true",
        "by decide",
    ),
    (
        "s5_c_maximum_amount_exact_boundary",
        "evalRuleCsfaLaCond rule_CSFA_5C { facts := [.compliesWithRegulations, .applicationMadeByQualifyingStudent], requestedAssistanceCents := 1000, s12MaximumCents := 1000 } = true ∧ evalRuleCsfaLaCond rule_CSFA_5C { facts := [.compliesWithRegulations, .applicationMadeByQualifyingStudent], requestedAssistanceCents := 1001, s12MaximumCents := 1000 } = false",
        "by decide",
    ),
    (
        "s6_2_2_two_business_days_deposit_boundary",
        "evalRuleCsfaLaCond rule_CSFA_6_2_2 { facts := [.isPublicMoney, .collectedOrReceivedElectronicallyUnderS6_2_1Agreement, .isRepaidAssistanceOrCslaGuaranteedLoanOrInterest], businessDaysSinceCollection := 2 } = true ∧ evalRuleCsfaLaCond rule_CSFA_6_2_2 { facts := [.isPublicMoney, .collectedOrReceivedElectronicallyUnderS6_2_1Agreement, .isRepaidAssistanceOrCslaGuaranteedLoanOrInterest], businessDaysSinceCollection := 3 } = false",
        "by decide",
    ),
    (
        "s6_31_requires_outside_canada",
        "∀ c : CsfaLaCase, c.facts.contains .designatedInstitutionOutsideCanada = false → evalRuleCsfaLaCond rule_CSFA_6_31 c = false",
        "by intro c h; dsimp only [evalRuleCsfaLaCond, rule_CSFA_6_31, evalCsfaLaCond]; rw [h]; rfl",
    ),
    (
        "s6_5_requires_prior_provincial_suspension_unlike_s6_4",
        "evalRuleCsfaLaCond rule_CSFA_6_4 { facts := [.ministerSatisfiedCompellingReasonsExist, .wouldExposeStudentsOrCrownToSignificantFinancialRisk] } = true ∧ evalRuleCsfaLaCond rule_CSFA_6_4 { facts := [.ministerSatisfiedCompellingReasonsExist, .wouldExposeStudentsOrCrownToFinancialRisk] } = false ∧ evalRuleCsfaLaCond rule_CSFA_6_5 { facts := [.ministerSatisfiedCompellingReasonsExist, .wouldExposeStudentsOrCrownToFinancialRisk] } = false ∧ evalRuleCsfaLaCond rule_CSFA_6_5 { facts := [.provinceSuspendedOrDeniedForClass, .ministerSatisfiedCompellingReasonsExist, .wouldExposeStudentsOrCrownToFinancialRisk] } = true",
        "by decide",
    ),
]


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_csfa-loans-agreements.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Canada Student Financial Assistance Act (S-22.7): rules "
        "block csfa-loans-agreements (ss. 2 to 6.5)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.CsfaLoansAgreements")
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
        lines.append("    formula := none,")
        lines.append("    amounts := [],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        if r["id"] in CSFA_LA_CONDS:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    csfaLaCond := some ({CSFA_LA_CONDS[r['id']]}) }}")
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
            f"theorem {tname} : evalRuleCsfaLaCond {rname} {case_lean} = {exp_lean} := by decide"
        )
    lines.append("")
    for tname, stmt, proof in STRUCTURAL_THEOREMS:
        lines.append(f"theorem {tname} : {stmt} := {proof}")
    lines.append("")
    lines.append("end CaLaw.Rules.CsfaLoansAgreements")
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
    print(
        f"{CHAPTER} csfa-loans-agreements: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{n_conditions} prose conditions on {n_conditional} rules, "
        f"rendered CsfaLoansAgreements.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, and defLink checks pass"
    )


if __name__ == "__main__":
    main()
