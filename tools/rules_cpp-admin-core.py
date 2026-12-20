#!/usr/bin/env python3
"""Rules layer: Canada Pension Plan (C-8), block cpp-admin-core:
Part III, ss. 91 to 107.1: the s. 91 definitions for Part III, the
administration machinery (ss. 92-94), the Record of Earnings
(ss. 95-97), Social Insurance Numbers (ss. 98-103), the s. 104
definitions and information sharing (ss. 104-104.1), agreements
for the exchange of records (s. 105), commissioners for oaths
(s. 106), reciprocal agreements with other countries (s. 107)
and donations (s. 107.1).

Block id: cpp-admin-core. Claim issue #1082
(cpp-admin-appeals). Steward's split decision on that claim
(Dec 13, 2026) split the 127-rule parent block in three:
cpp-admin-core (ss. 91 to 107.1, about 47 rules) drafted first
under claim #1082; cpp-admin-finance (ss. 108 to 113) and
cpp-admin-review (ss. 113.1 to 118) stay unclaimed. Claim issue
#1082 stays open.
Statement hash: stmt-2fe5df0d (the parent block
cpp-admin-appeals hash, carried per the accepted sibling
pattern; this sub-block has no brief page of its own).
Depends on cpp-post-retirement-sharing (PR #1057): its rules
and definitions are used by reference, not written again.

Counting unit, matching the sibling: one rule per operative
subsection; a multi-term definition subsection is split into
one rule per defined term. Repealed provisions carry no rule:
ss. 96(3), 104(3), 104.01 to 104.09, 104.101, 104.102, 104.11
and 107(2) are repealed.

Source: C-8.xml (EN and FR), laws-lois-xml snapshot in
src-data (lims:pit-date 2024-12-17 for the sibling snapshot).

Golden expectations, fixed from the statute before the draft:
1. The block carries exactly 47 rules and no rule for any
   repealed provision in the range.
2. Section 91 carries exactly 4 rules, all definitions.
3. s. 98(1) carries a 30-day amount and s. 99(2) a 60-day
   amount.
4. s. 102(3) carries the $100 fine amount and s. 103(1) the
   5-year limitation amount.
5. Worked fact pattern W1 (Record of Earnings chain): s. 95 is
   a duty, s. 97(2) a power, s. 97(4) a duty.
6. Worked fact pattern W2 (Social Insurance Number chain):
   s. 98(4) is a duty, ss. 102(1) and 102(2) are penalties.

Design Plan v2: no provision in this range computes an amount
by a closed formula, so the block carries no typed Expr
formulas; deadlines, the fine and the limitation period are
recorded as amounts. All conditions are prose, kept as marked
debt beside the rules; no typed Cond is claimed, so this block
lands at stage prose-encoded and a lift is a separate Lift
claim. Comparators, boundary suite and properties are
not-applicable (no typed formulas), as on the other
zero-formula blocks.

Run: python3 tools/rules_cpp-admin-core.py
Then: lake build CaLaw (the slice is imported by CaLaw.lean)

Drafter: Anthropic Claude, Muse Spark
Second reading: Anthropic Claude, Muse Spark (separate pass;
same family as the drafter, so this files as a second reading and
the block stays in the judgement queue).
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
BLOCK = "cpp-admin-core"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CppAdminCore.lean")
NAMESPACE = "CaLaw.Rules.CppAdminCore"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = set()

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
MNR = "the Minister of National Revenue"
GIC = "the Governor in Council"
THE_ACT = "the Act"

DATA = [
    # =====================================================================
    # SECTION 91: DEFINITIONS FOR PART III (one rule per defined term)
    # =====================================================================
    rule(
        "CPP-91-ADD", "91", "91", "definition", THE_ACT,
        "Definition for Part III, additional Canada Pension Plan: the part of the "
        "Canada Pension Plan relating to the portions of benefits "
        "referred to in paragraphs 46(1)(b) and (c), subparagraphs "
        "56(1)(b)(ii) and (iii), clauses 58(1)(a)(ii)(B) and (C) and "
        "(a.1)(ii)(B) and (C), subparagraphs 58(1)(b)(ii) and (iii) "
        "and subsections 59.1(3) and (5), and all contributions in "
        "respect of those portions of benefits. The benefit provisions "
        "named are encoded in the cpp-retirement, cpp-disability, "
        "cpp-survivor-death and cpp-post-retirement-sharing blocks, "
        "used here by reference.",
        conditions=[],
    ),
    rule(
        "CPP-91-BASE", "91", "91", "definition", THE_ACT,
        "Definition for Part III, base Canada Pension Plan: the part of the Canada "
        "Pension Plan relating to benefits and contributions under "
        "this Act, other than the portions of those benefits and "
        "contributions that are included in the additional Canada "
        "Pension Plan.",
        conditions=[],
        def_links=["CPP-91-ADD"],
    ),
    rule(
        "CPP-91-IB", "91", "91", "definition", THE_ACT,
        "Definition for Part III, Investment Board: the Canada Pension Plan "
        "Investment Board established by section 3 of the Canada "
        "Pension Plan Investment Board Act (that Act is a named gap, "
        "not encoded in any block).",
        conditions=[],
    ),
    rule(
        "CPP-91-MIN", "91", "91", "definition", THE_ACT,
        "Definition, Minister: in Part III, the Minister of "
        "Employment and Social Development.",
        conditions=[],
    ),
    # =====================================================================
    # SECTIONS 92-94: ADMINISTRATION
    # =====================================================================
    rule(
        "CPP-92-1", "92(1)", "92", "duty", MINISTER,
        "Administration of the Act: the Minister has the control and "
        "direction of the administration of this Act other than "
        "Part I (Part I is administered by the Minister of National "
        "Revenue under s. 92(2)).",
        conditions=[],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-92-2", "92(2)", "92", "duty", MNR,
        "Duties of the Minister of National Revenue: the Minister of "
        "National Revenue has the control and direction of the "
        "administration of Part I and shall from time to time each "
        "year report to the Minister (a) the information obtained "
        "under this Act on the earnings and contributions of any "
        "contributor that the Minister requires to calculate the "
        "unadjusted pensionable earnings to be shown in the Record "
        "of Earnings under s. 95 and to identify contributors' "
        "unadjusted pensionable earnings from Part I returns, (b) "
        "the information on any person's earnings that the Minister "
        "requires to determine a benefit amount or a financial "
        "adjustment under a s. 80(1) agreement (s. 80 agreements "
        "belong to cpp-admin-finance, a named gap for this block), "
        "and (c) the statistical and other general information "
        "necessary for the administration of this Act, including "
        "actuarial and other studies of its operation.",
        conditions=[],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-92-3", "92(3)", "92", "permission", MNR,
        "Information for policy work: despite any other Act or law, "
        "the Minister of National Revenue or a person they designate "
        "may make available to the Minister a report providing "
        "information that is necessary for the purpose of policy "
        "analysis, research or evaluation related to the "
        "administration of this Act.",
        conditions=[],
        overrides=[
            edge("notwithstanding", "any other Act or law",
                 "Despite any other Act or law",
                 "Priority over other Acts and law is express; the target is not an individual provision."),
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-93", "93", "93", "duty",
        "the Minister of Public Works and Government Services",
        "Assistance from Public Works: the Minister of Public Works "
        "and Government Services shall furnish the Minister with "
        "such assistance in the administration of this Act as the "
        "Governor in Council may direct.",
        conditions=[],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-94", "94", "94", "duty",
        "the Canada Employment Insurance Commission",
        "Assistance from the Commission: the Canada Employment "
        "Insurance Commission shall furnish the Minister and the "
        "Minister of National Revenue with such assistance in the "
        "administration of this Act as the Governor in Council may "
        "direct.",
        conditions=[],
        def_links=["CPP-91-MIN"],
    ),
    # =====================================================================
    # SECTIONS 95-97: RECORD OF EARNINGS
    # =====================================================================
    rule(
        "CPP-95", "95", "95", "duty", MINISTER,
        "Record of Earnings: the Minister shall cause to be "
        "established the records known as the Record of Earnings, of "
        "information obtained under this Act on contributors' "
        "earnings and contributions, including information obtained "
        "under a s. 105 agreement, as are necessary to permit (a) "
        "the determination of any benefit payable under this Act, "
        "(b) the calculation of any financial adjustment required "
        "under a s. 80(1) agreement (a named gap for this block), "
        "and (c) the identification of contributors' unadjusted "
        "pensionable earnings from Part I returns.",
        conditions=[],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-96-1", "96(1)", "96", "permission", "every contributor",
        "Statement of earnings and reconsideration: subject to the "
        "provisions of any agreement entered into under s. 105, "
        "every contributor may require the Minister, by application "
        "made in the prescribed manner, to furnish or make available "
        "a statement of the unadjusted pensionable earnings shown "
        "to the contributor's account in the Record of Earnings, "
        "and a contributor who is not satisfied with the statement "
        "may request that it be reconsidered by the Minister "
        "(prose conditions marked debt).",
        conditions=[
            "To obtain the statement, the contributor applies in the prescribed manner",
            "To request reconsideration, the contributor is dissatisfied with the statement",
        ],
        overrides=[
            edge("subjectTo", "105",
                 "Subject to the provisions of any agreement entered into under section 105",
                 "Yields to a s. 105 agreement with a province providing a comprehensive pension plan."),
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-96-2", "96(2)", "96", "applicationGate", THE_ACT,
        "Appeal machinery for a s. 96 request: sections 81 and 82 "
        "apply with any modifications that the circumstances require "
        "to a request made under s. 96(1) as though it were an "
        "application for a benefit. Sections 81 and 82 are outside "
        "the encoded scope of this block.",
        conditions=[],
    ),
    rule(
        "CPP-97-1", "97(1)", "97", "saving", THE_ACT,
        "Entry presumed accurate: notwithstanding s. 96, except as "
        "provided in s. 97, any entry in the Record of Earnings "
        "relating to a contributor's earnings or a contribution "
        "shall be conclusively presumed to be accurate and may not "
        "be called into question after four years have elapsed from "
        "the end of the year in which the entry was made "
        "(prose conditions marked debt).",
        conditions=[
            "Four years have elapsed from the end of the year in which the entry was made",
        ],
        overrides=[
            edge("notwithstanding", "96",
                 "Notwithstanding section 96",
                 "The presumption overrides the s. 96 statement and reconsideration route as a whole; the target is section 96 as a whole, not one encoded provision, so the edge is marked unencoded."),
            edge("exception", "97",
                 "except as provided in this section",
                 "The exception applies to section 97 as a whole; the edges below identify the in-block rectification powers."),
            edge("exception", "97(2)", "except as provided in this section",
                 "Section 97(2) permits rectification for understated earnings."),
            edge("exception", "97(2.1)", "except as provided in this section",
                 "Section 97(2.1) permits removal of a misattributed contribution."),
            edge("exception", "97(3)", "except as provided in this section",
                 "Section 97(3) permits the related reduction in another contributor's earnings."),
        ],
        amounts=[["4 years after which an entry may not be called into question", 4, 1]],
    ),
    rule(
        "CPP-97-2", "97(2)", "97", "power", MINISTER,
        "Rectification where earnings are understated: if, from "
        "information furnished by or obtained from the records of "
        "an employer, a former employer, an employee, a former "
        "employee or a person required to contribute on "
        "self-employed earnings after the s. 97(1) time, or for any "
        "other reason, it appears to the Minister that the "
        "unadjusted pensionable earnings shown in the Record of "
        "Earnings to a contributor's account are less than the "
        "amount that should be shown, the Minister may cause the "
        "Record of Earnings to be rectified to show the amount that "
        "should be shown.",
        conditions=[
            "It appears to the Minister that the unadjusted pensionable earnings shown to the contributor's account are less than the amount that should be shown",
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-97-2p1", "97(2.1)", "97", "power", MINISTER,
        "Removal of an entry that belongs to a provincial plan: if, "
        "from information furnished under an agreement referred to "
        "in paragraph 105(1)(a), it appears to the Minister that an "
        "amount shown in the Record of Earnings to a person's "
        "account as a contribution under this Act relates instead "
        "to a contribution under the provincial pension plan of "
        "that province, the Minister may, at any time after that "
        "information is furnished, authorize the removal of that "
        "entry from the Record of Earnings. Paragraph 105(1)(a) is "
        "inside the single s. 105 rule of this block.",
        conditions=[
            "Information furnished under a paragraph 105(1)(a) agreement shows the amount relates to a contribution under the provincial pension plan instead of this Act",
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-97-3", "97(3)", "97", "power", MINISTER,
        "Rectification of the other contributor's account: where "
        "unadjusted pensionable earnings shown to a contributor's "
        "account are increased under s. 97(2) and it appears to the "
        "Minister that the earnings and contributions were "
        "incorrectly shown in the Record to another contributor's "
        "account, the Minister may cause the Record to be rectified "
        "by reducing the amount shown to that other contributor's "
        "account by the part incorrectly shown there.",
        conditions=[
            "Unadjusted pensionable earnings have been increased under subsection 97(2)",
            "It appears to the Minister that the earnings and contributions were incorrectly shown to another contributor's account",
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-97-4", "97(4)", "97", "duty", MINISTER,
        "Notice of a reduction and reconsideration: whenever a "
        "reduction is made in the unadjusted pensionable earnings "
        "shown to a contributor's account, whether under s. 97(3) "
        "or otherwise, and it appears from the Record of Earnings "
        "that the contributor had been informed under s. 96 of the "
        "amount shown before the reduction, the Minister must notify "
        "the contributor in "
        "prescribed manner, and a contributor who is not satisfied "
        "with the reduction may request reconsideration, to which "
        "sections 81 and 82 must govern that request as though it "
        "were an application for a benefit, with the modifications "
        "the circumstances require. Sections 81 and 82 are outside this block's scope "
        "(prose conditions marked debt).",
        conditions=[
            "A reduction has been made in the unadjusted pensionable earnings shown to the contributor's account",
            "The contributor had been informed under section 96 of the amount shown to their account before the reduction",
        ],
        overrides=[
            edge("deeming", "application for a benefit under sections 81 and 82",
                 "as though it were an application for a benefit",
                 "The reconsideration request is treated as a benefit application under the modified ss. 81 and 82 procedure."),
        ],
        def_links=["CPP-91-MIN"],
    ),
]

DATA += [
    # =====================================================================
    # SECTIONS 98-103: SOCIAL INSURANCE NUMBERS AND OFFENCES
    # =====================================================================
    rule(
        "CPP-98-1", "98(1)", "98", "duty",
        "every individual who applies for a division under section 55 or 55.1",
        "Social Insurance Number application on a division: every "
        "individual who applies for a division under s. 55 or 55.1 "
        "(encoded in cpp-post-retirement-sharing) shall, within "
        "thirty days of the date of application for the division, "
        "if they have not earlier been assigned a Social Insurance "
        "Number, file an application with the Minister, in the "
        "prescribed form and manner, for the assignment of a Social "
        "Insurance Number.",
        conditions=[
            "Individual applies for a division under section 55 or 55.1",
            "Individual has not earlier been assigned a Social Insurance Number",
        ],
        amounts=[["30 days to apply for a Social Insurance Number after a division application", 30, 1]],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-98-2", "98(2)", "98", "duty",
        "every individual who reaches eighteen years of age and is or becomes employed in pensionable employment",
        "Social Insurance Number application at 18 or on pensionable "
        "employment: every individual who reaches eighteen years of "
        "age and is or becomes employed in pensionable employment "
        "on or after reaching that age shall, within thirty days "
        "after reaching eighteen or becoming so employed, if they "
        "have not earlier been assigned a Social Insurance Number, "
        "file an application with the Minister, in the prescribed "
        "form and manner, for the assignment of a Social Insurance "
        "Number.",
        conditions=[
            "Individual reaches eighteen years of age and is or becomes employed in pensionable employment on or after reaching that age",
            "Individual has not earlier been assigned a Social Insurance Number",
        ],
        amounts=[
            ["18 years of age at which the duty arises", 18, 1],
            ["30 days to apply for a Social Insurance Number", 30, 1],
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-98-3", "98(3)", "98", "duty",
        "every individual required by section 30 to file a return of self-employed earnings",
        "Social Insurance Number application by a self-employed "
        "individual: every individual who is required by s. 30 to "
        "file a return of self-employed earnings for a year, other "
        "than an individual to whom s. 98(1) or (2) applies, shall, "
        "on or before the first day on or before which they are "
        "required by s. 33 to pay any amount on account of the "
        "contributions for that year, if they have not earlier been "
        "assigned a Social Insurance Number, apply to the Minister, "
        "in the prescribed form and manner, for the assignment of a "
        "Social Insurance Number. Sections 30 and 33 are encoded in "
        "cpp-contributions, used by reference.",
        conditions=[
            "Individual is required by section 30 to file a return of self-employed earnings for a year",
            "Individual is not an individual to whom subsection 98(1) or (2) applies",
            "Individual has not earlier been assigned a Social Insurance Number",
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-98-4", "98(4)", "98", "duty", MINISTER,
        "Assignment of a number: the Minister shall, on application "
        "by an individual to whom a Social Insurance Number has not "
        "earlier been assigned, cause a Social Insurance Number to "
        "be assigned to the individual, and a Social Insurance "
        "Number Card may be issued to the individual.",
        conditions=[
            "Individual, to whom a Social Insurance Number has not earlier been assigned, applies",
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-98-5", "98(5)", "98", "duty", "every employer",
        "Employer to obtain and record the number: every employer "
        "who employs an employee in pensionable employment shall, "
        "for an employee to whom s. 98(2) applies, within 30 days "
        "after the day the employee reaches 18 years of age or "
        "becomes employed in pensionable employment, whichever is "
        "later, require the employee to inform the employer of "
        "their Social Insurance Number, and the employer shall "
        "maintain a record of the Social Insurance Number of each "
        "employee.",
        conditions=[
            "Employee is an employee to whom subsection 98(2) applies",
        ],
        amounts=[
            ["30 days for the employer to require the number", 30, 1],
            ["18 years of age in the employer deadline", 18, 1],
        ],
    ),
    rule(
        "CPP-98-6", "98(6)", "98", "duty", "every employee",
        "Employee to provide the number: every employee who is "
        "required under s. 98(5) to inform the employer of their "
        "Social Insurance Number shall do so within 30 days after "
        "the day on which they are required to do so by the "
        "employer (prose conditions marked debt).",
        conditions=["The employee is required under s. 98(5) to inform the employer of their Social Insurance Number"],
        amounts=[["30 days for the employee to provide the number", 30, 1]],
    ),
    rule(
        "CPP-99-1", "99(1)", "99", "duty", "the applicant",
        "Application to be signed: an application for a Social "
        "Insurance Number shall be signed by the applicant in their "
        "own hand, but where the applicant is unable to sign their "
        "own name, they may attest the application by making their "
        "mark in the presence of two witnesses whose names and "
        "signatures shall be shown on it.",
        conditions=[],
        amounts=[["2 witnesses where the applicant attests by mark", 2, 1]],
    ),
    rule(
        "CPP-99-2", "99(2)", "99", "duty",
        "an individual whose name changes",
        "Change of name: when the name of an individual to whom a "
        "Social Insurance Number has been assigned changes, by "
        "reason of marriage or otherwise, the individual shall "
        "inform the Minister of their new name, unless they have "
        "already informed another authority empowered to receive "
        "that information, (a) if employed in pensionable "
        "employment, within 60 days after the change becomes "
        "effective, or (b) if not then so employed, within 60 days "
        "after becoming so employed or after the first day for "
        "paying contributions on self-employed earnings, as the "
        "case may be.",
        conditions=[
            "Name of an individual to whom a Social Insurance Number has been assigned changes",
            "Individual has not already informed another authority empowered to receive that information",
        ],
        amounts=[["60 days to inform the Minister of a change of name", 60, 1]],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-100-1", "100(1)", "100", "power", MINISTER,
        "Agreement on assignment through a province: the Minister "
        "may, on behalf of the Government of Canada, enter into an "
        "agreement with the government of a province providing a "
        "comprehensive pension plan under which the Minister may "
        "cause Social Insurance Numbers to be assigned to persons "
        "not earlier assigned one, on the basis of applications "
        "made by those persons to the appropriate authority in "
        "that province.",
        conditions=[],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-100-2", "100(2)", "100", "definition", THE_ACT,
        "Numbers assigned under an agreement are deemed assigned "
        "under the Act: any Social Insurance Numbers caused to be "
        "assigned by the Minister under an agreement entered into "
        "under s. 100(1) shall be deemed for all purposes of this "
        "Act to have been assigned under this Act.",
        conditions=[],
        overrides=[
            edge("deeming",
                 "Social Insurance Numbers assigned under a section 100 agreement, treated as assigned under this Act",
                 "shall be deemed for all purposes of this Act to have been assigned under this Act"),
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-101-1", "101(1)", "101", "power", GIC,
        "Regulations for Social Insurance Numbers: the Governor in "
        "Council may make regulations (a) requiring employers to "
        "distribute applications and material on Social Insurance "
        "Numbers to their employees, (b) prescribing districts and "
        "places for filing applications, (c) prescribing the "
        "conditions and manner for replacing lost or destroyed "
        "Social Insurance Number Cards, (d) authorizing the "
        "Minister and the Minister of National Revenue to cause a "
        "number to be assigned and a card issued to an individual "
        "not earlier assigned one, (d.1) prescribing or defining "
        "anything that by this Part is to be prescribed or defined, "
        "and (e) generally for carrying out the purposes and "
        "provisions of this Part. Paragraphs (d.2) and (d.3) and "
        "subsection (2) are repealed and carry no rule.",
        conditions=[],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-102-1", "102(1)", "102", "penalty",
        "every person who knowingly furnishes false or misleading information in a Social Insurance Number application",
        "Offence, false information: every person who, in their "
        "application for a Social Insurance Number, knowingly "
        "furnishes any false or misleading information is guilty "
        "of an offence punishable on summary conviction.",
        conditions=[
            "Person knowingly furnishes false or misleading information in the application",
        ],
    ),
    rule(
        "CPP-102-2", "102(2)", "102", "penalty",
        "every person who has been assigned a Social Insurance Number and knowingly applies again",
        "Offence, second application: every person who has been "
        "assigned a Social Insurance Number and who knowingly "
        "makes application again to be assigned a Social Insurance "
        "Number, whether giving the same or different information "
        "and whether or not one is assigned again, is guilty of an "
        "offence punishable on summary conviction.",
        conditions=[
            "Person has been assigned a Social Insurance Number",
            "Person knowingly makes application again",
        ],
    ),
    rule(
        "CPP-102-3", "102(3)", "102", "penalty", "every employer",
        "Offence, employer default: every employer who fails to "
        "comply with s. 98(5) or any regulation made under "
        "paragraph 101(1)(a) is guilty of an offence and liable on "
        "summary conviction to a fine not exceeding one hundred "
        "dollars.",
        conditions=[
            "Employer fails to comply with subsection 98(5) or a regulation made under paragraph 101(1)(a)",
        ],
        amounts=[["100 dollars maximum fine for the employer offence", 100, 1]],
    ),
    rule(
        "CPP-103-1", "103(1)", "103", "applicationGate", THE_ACT,
        "Limitation period: a prosecution for an offence under "
        "this Act may be commenced at any time within, but not "
        "later than, five years after the time when the "
        "subject-matter of the prosecution arose.",
        conditions=[],
        amounts=[["5 years limitation period for a prosecution", 5, 1]],
    ),
    rule(
        "CPP-103-2", "103(2)", "103", "penalty",
        "every officer, director or agent of a corporation that commits an offence",
        "Officers of corporations: where a corporation commits an "
        "offence under this Act, every officer, director or agent "
        "of the corporation who directed, authorized, assented to, "
        "acquiesced in or participated in the commission of the "
        "offence is a party to and guilty of the offence and is "
        "liable on conviction to the punishment provided for the "
        "offence, whether or not the corporation has been "
        "prosecuted or convicted.",
        conditions=[
            "A corporation commits an offence under this Act",
            "The officer, director or agent directed, authorized, assented to, acquiesced in or participated in the commission of the offence",
        ],
    ),
    rule(
        "CPP-103-3", "103(3)", "103", "applicationGate", THE_ACT,
        "Informations and complaints: subsection 41(6) applies "
        "with respect to an information or complaint under any "
        "provision of this Act other than Part I, as though the "
        "references in it to the Canada Revenue Agency and its "
        "Minister were references to the Department of Employment "
        "and Social Development and the Minister. Section 41 "
        "belongs to Part I machinery encoded in cpp-contributions, "
        "used by reference.",
        conditions=[],
        overrides=[
            edge("deeming", "41(6)",
                 "as though for the reference therein to the Canada Revenue Agency and the Minister thereof there were substituted a reference to the Department of Employment and Social Development and the Minister",
                 "Applies s. 41(6) with the specified institutional substitution for non-Part I matters."),
        ],
        def_links=["CPP-91-MIN"],
    ),
    # =====================================================================
    # SECTIONS 104-104.1: DEFINITIONS AND INFORMATION SHARING
    # =====================================================================
    rule(
        "CPP-104-ADMIN", "104(1)", "104", "definition", THE_ACT,
        "Definition, administration (for s. 104, s. 104.1 and "
        "s. 105): administration includes the development, "
        "operation, evaluation and enforcement of policies and "
        "programs.",
        conditions=[],
    ),
    rule(
        "CPP-104-FED", "104(1)", "104", "definition", THE_ACT,
        "Definition, federal institution (for s. 104, s. 104.1 and "
        "s. 105): a department or any other body referred to in "
        "Schedule I, I.1, II or III to the Financial Administration "
        "Act (that Act is a named gap, not encoded in any block).",
        conditions=[],
    ),
    rule(
        "CPP-104-PO", "104(1)", "104", "definition", THE_ACT,
        "Definition, public officer (for s. 104, s. 104.1 and "
        "s. 105): an officer or employee of a federal institution, "
        "or a prescribed individual or a member of a prescribed "
        "class of individuals.",
        conditions=[],
        def_links=["CPP-104-FED"],
    ),
    rule(
        "CPP-104-2", "104(2)", "104", "definition", THE_ACT,
        "Interpretation limit for the s. 104 definitions: the "
        "definition of a word or expression in s. 104(1) does not "
        "affect its interpretation in any other provision of this "
        "Act, so the s. 104(1) terms govern only s. 104, s. 104.1 "
        "and s. 105, the scope s. 104(1) itself states. Subsection "
        "104(3) is repealed and carries no rule.",
        conditions=[],
        def_links=["CPP-104-ADMIN", "CPP-104-FED", "CPP-104-PO"],
    ),
    rule(
        "CPP-104p1-1", "104.1(1)", "104.1", "permission",
        "a public officer",
        "Availability of information within federal institutions: "
        "despite any other Act or law, any information obtained by "
        "a public officer of the Canada Revenue Agency, the "
        "Department of Finance, the Department of Public Works "
        "and Government Services or the Department of Citizenship "
        "and Immigration for the purpose of the administration of "
        "this Act may be made available to a public officer of the "
        "Department of Employment and Social Development, the "
        "Canada Revenue Agency, the Department of Finance, the "
        "Department of Public Works and Government Services, the "
        "Department of Citizenship and Immigration or the Office "
        "of the Superintendent of Financial Institutions for the "
        "purpose of the administration of this Act. The French text "
        "expresses making information available as rendering it "
        "accessible. Sections "
        "104.01 to 104.09, 104.101, 104.102 and 104.11 are "
        "repealed and carry no rule.",
        conditions=[
            "Information was obtained for the purpose of the administration of this Act",
            "Information is made available for the purpose of the administration of this Act",
        ],
        overrides=[
            edge("notwithstanding", "any other Act or law",
                 "Despite any other Act or law",
                 "Priority over other Acts and law is express; the target is not an individual provision."),
        ],
        def_links=["CPP-104-PO", "CPP-104-ADMIN"],
    ),
    rule(
        "CPP-104p1-2", "104.1(2)", "104.1", "prohibition", THE_ACT,
        "Secondary release of information: information obtained "
        "under s. 104.1 shall not be made available to any other "
        "person or body unless the information is made available "
        "only for the same purpose and on any conditions that the "
        "Minister may specify. The English text refers to information "
        "obtained under the section, and the French text expressly "
        "identifies subsection (1), the information-sharing authority "
        "in this section (prose conditions marked debt).",
        conditions=[
            "The information was obtained under s. 104.1 and would be released to another person or body",
        ],
        overrides=[
            edge("exception", "release only for the same purpose and on the Minister's conditions",
                 "unless the information is made available only for the same purpose and on any conditions that the Minister may specify",
                 "A secondary release escapes the prohibition only when both statutory requirements are met."),
        ],
        def_links=["CPP-104-PO", "CPP-91-MIN"],
    ),
    # =====================================================================
    # SECTIONS 105-107.1: AGREEMENTS, OATHS, RECIPROCITY, DONATIONS
    # =====================================================================
    rule(
        "CPP-105", "105", "105", "power", MINISTER,
        "Agreement with a province for exchange of records and "
        "information: the Minister may, on behalf of the Government "
        "of Canada, enter into an agreement with the government of "
        "a province providing a comprehensive pension plan (a) "
        "under which information obtained under this Act, including "
        "Record of Earnings amounts for individuals who contributed "
        "under both plans, may be made available under prescribed "
        "conditions to the appropriate provincial authority, and "
        "information obtained under the provincial pension plan "
        "may be made available on a reciprocal basis to the "
        "Minister, and (b) under which the Minister or the "
        "provincial authority may make available to such an "
        "individual a statement of the amounts shown to their "
        "account and may act on or give effect to the individual's "
        "request for reconsideration of a statement.",
        conditions=[],
        def_links=["CPP-104-ADMIN", "CPP-91-MIN"],
    ),
    rule(
        "CPP-106-1", "106(1)", "106", "power",
        "a person employed in the administration or enforcement of this Act and authorized for the purpose",
        "Commissioners for oaths: a person who (a) is employed in "
        "the administration or enforcement of Part I or its "
        "regulations and is authorized by the Minister of National "
        "Revenue for the purpose, or (b) is employed in the "
        "administration or enforcement of this Part and Part II or "
        "their regulations and is authorized by the Minister for "
        "the purpose, may, in the course of their employment and "
        "subject to any other Act of Parliament or any Act of the "
        "legislature of a province, administer oaths and take and "
        "receive affidavits, declarations and solemn affirmations, "
        "and every person so authorized has all the powers of a "
        "commissioner for taking affidavits with respect to those "
        "oaths, affidavits, declarations and solemn affirmations. "
        "The French text specifies that those acts are required for "
        "administering the Act or its regulations and identifies "
        "commissioner powers for that purpose (prose conditions marked debt).",
        conditions=[
            "Either the person administers or enforces Part I or its regulations and is authorized by the Minister of National Revenue, or the person administers or enforces this Part and Part II or their regulations and is authorized by the Minister",
            "The person acts in the course of their employment",
        ],
        overrides=[
            edge("subjectTo", "any other Act of Parliament or any Act of the legislature of a province",
                 "subject to any other Act of Parliament or any Act of the legislature of a province",
                 "The power is expressly subject to other applicable federal and provincial Acts."),
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-106-2", "106(2)", "106", "permission",
        "a person described in subsection 106(1)",
        "Acceptance of oaths: for the purposes of the "
        "administration of Part I or its regulations, a person "
        "described in paragraph 106(1)(a), and for the purposes of "
        "the administration of this Part or Part II or their "
        "regulations, a person described in paragraph 106(1)(b), "
        "may accept any oath administered or affidavit, declaration "
        "or solemn affirmation given by an officer or employee "
        "of a department or other portion of the federal public "
        "administration specified in Schedule I, IV or V to the "
        "Financial Administration Act, or of a provincial government "
        "department, who has all the powers of a commissioner for "
        "taking affidavits. The French identifies agents of the Crown "
        "or of a listed sector of the federal public administration "
        "and provincial ministry officials and employees "
        "(prose conditions marked debt).",
        conditions=[
            "Either the accepting person is described in s. 106(1)(a) and acts for Part I or its regulations, or the accepting person is described in s. 106(1)(b) and acts for this Part, Part II or regulations under either",
            "The officer or employee meets the statutory institutional requirement and has all the powers of a commissioner for taking affidavits",
        ],
    ),
    rule(
        "CPP-107-1", "107(1)", "107", "power", MINISTER,
        "Reciprocal arrangements on administration: where, under a "
        "law of a country other than Canada, provision is made for "
        "the payment of old age or other benefits including "
        "survivors' or disability benefits, the Minister may, on "
        "behalf of the Government of Canada, on terms and "
        "conditions approved by the Governor in Council, enter "
        "into an agreement with the government of that country for "
        "reciprocal arrangements relating to the administration or "
        "operation of that law and of this Act, including the "
        "exchange of information obtained under either law as needed "
        "to give effect to the arrangements. The arrangements may "
        "administer benefits under this Act for residents of the other "
        "country and benefits under that country's law for residents "
        "of Canada. In either country, they may extend benefits under "
        "either law and increase or decrease amounts payable to or in "
        "respect of people employed or resident in that country. Subject "
        "to s. 107(4), any such agreement may extend to similar "
        "arrangements for a provincial pension plan. Where the English "
        "text says foreign law provides for the payments, the French "
        "text describes funds allocated to those payments under that "
        "law. Any difference in the trigger remains for adjudication.",
        conditions=[
            "Law of a country other than Canada makes provision for the payment of old age or other benefits including survivors' or disability benefits",
            "Terms and conditions are approved by the Governor in Council",
        ],
        overrides=[
            edge("subjectTo", "107(4)",
                 "subject to subsection (4)",
                 "Extension of an agreement to a provincial pension plan is subject to the provincial-request rule of subsection 107(4)."),
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-107-3", "107(3)", "107", "power", GIC,
        "Regulations for giving effect to agreements: for the "
        "purpose of giving effect to an agreement entered into "
        "under s. 107(1), the Governor in Council may make "
        "regulations respecting the manner in which this Act is to "
        "apply to any case or class of cases affected by the "
        "agreement and for adapting this Act to such cases, where "
        "the Governor in Council considers the regulations necessary "
        "to give effect to the agreement. The regulations may provide "
        "for the financial adjustments "
        "required under the agreement and for crediting or "
        "charging their amounts to the Canada Pension Plan Account "
        "or the Additional Canada Pension Plan Account. Subsection "
        "107(2) is repealed and carries no rule.",
        conditions=[
            "An agreement has been entered into under subsection 107(1)",
            "The regulations appear necessary to the Governor in Council to give effect to that agreement",
        ],
        def_links=["CPP-91-ADD"],
    ),
    rule(
        "CPP-107-4", "107(4)", "107", "power", MINISTER,
        "Agreements for a provincial pension plan: where the "
        "government of a province providing a comprehensive pension "
        "plan requests the Government of Canada to enter into an "
        "agreement under s. 107 with the government of a country "
        "whose law provides for old age or other benefits, the "
        "Minister, with the approval of the Governor in Council, "
        "may enter into an agreement with that government for "
        "reciprocal arrangements on the matters referred to in "
        "s. 107(1) for that province's plan, if that plan makes "
        "provision for entering into such an agreement and for "
        "carrying it out, including any required financial "
        "adjustment credited or charged to the plan's accounts.",
        conditions=[
            "Government of a province providing a comprehensive pension plan requests the Government of Canada to enter into the agreement",
            "The other country's law provides for payment of old age or other benefits, including survivors' or disability benefits",
            "Minister acts with the approval of the Governor in Council",
            "Provincial pension plan makes provision for entering into such an agreement and for carrying out its provisions",
        ],
        def_links=["CPP-91-MIN"],
    ),
    rule(
        "CPP-107p1", "107.1", "107.1", "power", MINISTER,
        "Donations: the Minister may acquire money, securities or "
        "other property by gift, bequest or otherwise and shall "
        "dispose of such securities or other property subject to "
        "the terms, if any, on which the money, securities or "
        "other property is given, bequeathed or otherwise made "
        "available to the Minister. The English disposal duty expressly "
        "names securities and other property, while the French describes "
        "acquiring and using, managing or disposing of gifts, including "
        "money, subject to their conditions. The difference remains open "
        "for adjudication (prose conditions marked debt).",
        conditions=[
            "The disposition duty applies to securities or other property acquired by gift, bequest or otherwise under the English text",
            "Disposition is subject to any terms of the gift, bequest or other provision",
        ],
        def_links=["CPP-91-MIN"],
    ),
]

QUOTES = {
    "CPP-91-ADD": "additional Canada Pension Plan means the part of the Canada Pension Plan relating to the portions of benefits",
    "CPP-91-BASE": "base Canada Pension Plan means the part of the Canada Pension Plan relating to benefits and contributions under this Act",
    "CPP-91-IB": "Investment Board means the Canada Pension Plan Investment Board established by section 3 of the Canada Pension Plan Investment Board Act",
    "CPP-91-MIN": "Minister means the Minister of Employment and Social Development",
    "CPP-92-1": "The Minister has the control and direction of the administration of this Act other than Part I",
    "CPP-92-2": "The Minister of National Revenue has the control and direction of the administration of Part I",
    "CPP-92-3": "the Minister of National Revenue or any person that he or she designates may make available to the Minister a report",
    "CPP-93": "The Minister of Public Works and Government Services shall furnish the Minister with such assistance in the administration of this Act as the Governor in Council may direct",
    "CPP-94": "The Canada Employment Insurance Commission shall furnish the Minister and the Minister of National Revenue with such assistance",
    "CPP-95": "The Minister shall cause to be established such records, to be known as the Record of Earnings",
    "CPP-96-1": "every contributor may require the Minister, by application made in the prescribed manner, to furnish or make available to the contributor a statement of the unadjusted pensionable earnings",
    "CPP-96-2": "Sections 81 and 82 apply with any modifications that the circumstances require to any request made under subsection (1)",
    "CPP-97-1": "any entry in the Record of Earnings relating to the earnings or a contribution of a contributor shall be conclusively presumed to be accurate",
    "CPP-97-2": "the Minister may cause the Record of Earnings to be rectified in order to show the amount of the unadjusted pensionable earnings of the contributor that should be so shown therein",
    "CPP-97-2p1": "the Minister may, at any time after that information is furnished, authorize the removal of that entry from the Record of Earnings",
    "CPP-97-3": "the Minister may cause the Record of Earnings to be rectified by reducing the amount of the unadjusted pensionable earnings shown in the Record to the account of that other contributor",
    "CPP-97-4": "the Minister must notify the contributor in prescribed manner of his or her action",
    "CPP-98-1": "Every individual who applies for a division under section 55 or 55.1 shall, within thirty days of the date of application for such division",
    "CPP-98-2": "Every individual who reaches eighteen years of age and is or becomes employed in pensionable employment on or after reaching that age shall, within thirty days after he reaches eighteen years of age",
    "CPP-98-3": "Every individual who is required by section 30 to file a return of their self-employed earnings for a year",
    "CPP-98-4": "The Minister shall, on application by an individual to whom a Social Insurance Number has not earlier been assigned, cause a Social Insurance Number to be assigned to the individual",
    "CPP-98-5": "Every employer who employs an employee in pensionable employment shall, in the case of an employee to whom subsection (2) applies, within 30 days after the day on which the employee reaches 18 years of age",
    "CPP-98-6": "Every employee who is required under subsection (5) to inform the employer of their Social Insurance Number shall do so within 30 days",
    "CPP-99-1": "An application for a Social Insurance Number shall be signed by the applicant in his own hand",
    "CPP-99-2": "the individual shall inform the Minister of their new name",
    "CPP-100-1": "The Minister may, on behalf of the Government of Canada, enter into an agreement with the government of a province providing a comprehensive pension plan under which the Minister may cause Social Insurance Numbers to be assigned",
    "CPP-100-2": "Any Social Insurance Numbers caused to be assigned by the Minister under any agreement entered into under subsection (1) shall be deemed for all purposes of this Act to have been assigned under this Act",
    "CPP-101-1": "The Governor in Council may make regulations",
    "CPP-102-1": "Every person who, in his application for a Social Insurance Number, knowingly furnishes any false or misleading information is guilty of an offence punishable on summary conviction",
    "CPP-102-2": "Every person who has been assigned a Social Insurance Number and who knowingly makes application again to be assigned a Social Insurance Number",
    "CPP-102-3": "Every employer who fails to comply with subsection 98(5) or any regulation made under paragraph 101(1)(a) is guilty of an offence and liable on summary conviction to a fine not exceeding one hundred dollars",
    "CPP-103-1": "A prosecution for an offence under this Act may be commenced at any time within, but not later than, five years after the time when the subject-matter of the prosecution arose",
    "CPP-103-2": "every officer, director or agent of the corporation who directed, authorized, assented to, acquiesced in or participated in the commission of the offence is a party to and guilty of the offence",
    "CPP-103-3": "Subsection 41(6) applies with respect to an information or complaint under any of the provisions of this Act other than Part I",
    "CPP-104-ADMIN": "administration includes the development, operation, evaluation and enforcement of policies and programs",
    "CPP-104-FED": "federal institution means a department or any other body referred to in Schedule I, I.1, II or III to the Financial Administration Act",
    "CPP-104-PO": "public officer means an officer or employee of a federal institution, or a prescribed individual or a member of a prescribed class of individuals",
    "CPP-104-2": "The definition of a word or expression in subsection (1) does not affect its interpretation in any other provision of this Act",
    "CPP-104p1-1": "any information obtained by a public officer of the Canada Revenue Agency",
    "CPP-104p1-2": "Information obtained under this section shall not be made available to any other person or body unless the information is made available only for the same purpose",
    "CPP-105": "The Minister may, on behalf of the Government of Canada, enter into an agreement with the government of a province providing a comprehensive pension plan",
    "CPP-106-1": "may, in the course of their employment and subject to any other Act of Parliament or any Act of the legislature of a province, administer oaths",
    "CPP-106-2": "may accept any oath administered or affidavit, declaration or solemn affirmation given by any officer or employee of any department",
    "CPP-107-1": "the Minister may, on behalf of the Government of Canada, on such terms and conditions as may be approved by the Governor in Council, enter into an agreement with the government of that country",
    "CPP-107-3": "the Governor in Council may make any regulations respecting the manner in which this Act is to apply to any case or class of cases affected by the agreement",
    "CPP-107-4": "the Minister, with the approval of the Governor in Council, may enter into an agreement with the government of that country for the making of reciprocal arrangements relating to any of the matters referred to in subsection (1) with respect to the provincial pension plan of that province",
    "CPP-107p1": "The Minister may acquire money, securities or other property by gift, bequest or otherwise",
}

COMBOS = [
    ("CPP-96-1", "105", "subjectTo"),
    ("CPP-107-1", "107(4)", "subjectTo"),
]

EVALUATOR = r"""
/-- Whole numbers (days, years, dollars) as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))
"""

GOLDEN = [
    ("golden_rule_count_47",
     "rules.length = 47"),
    ("golden_no_repealed_provisions",
     '(!(rules.any (fun r => ["96(3)", "104(3)", "104.01", "104.02", "104.03", "104.04", "104.05", "104.06", "104.07", "104.08", "104.09", "104.101", "104.102", "104.11", "107(2)"].contains r.provision))) = true'),
    ("golden_section_91_definitions",
     '((rules.filter (fun r => r.sectionLabel == "91")).length == 4 && (rules.filter (fun r => r.sectionLabel == "91")).all (fun r => r.kind == .definition)) = true'),
    ("golden_sin_deadlines",
     "(rule_CPP_98_1.amounts.map (·.2) = [⟨30, 1⟩] && rule_CPP_99_2.amounts.map (·.2) = [⟨60, 1⟩]) = true"),
    ("golden_fine_and_limitation",
     "(rule_CPP_102_3.amounts.map (·.2) = [⟨100, 1⟩] && rule_CPP_103_1.amounts.map (·.2) = [⟨5, 1⟩]) = true"),
    ("golden_w1_record_chain",
     "(rule_CPP_95.kind == .duty && rule_CPP_97_2.kind == .power && rule_CPP_97_4.kind == .duty) = true"),
    ("golden_w2_sin_chain",
     "(rule_CPP_98_4.kind == .duty && rule_CPP_102_1.kind == .penalty && rule_CPP_102_2.kind == .penalty) = true"),
]

INTERACTIONS = [
    ("combo_agreement_then_statement",
     '(edgeExists rules "CPP-96-1" "105" .subjectTo && rule_CPP_105.kind == .power) = true'),
    ("combo_reciprocal_subject_to_provincial",
     '(edgeExists rules "CPP-107-1" "107(4)" .subjectTo && rule_CPP_107_4.kind == .power) = true'),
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
        "-- Canada Pension Plan (C-8): rules block cpp-admin-core,",
        "-- Part III, ss. 91 to 107.1: administration and records core.",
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
