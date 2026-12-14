#!/usr/bin/env python3
# Drafter: Google Gemini (Antigravity, Gemini 4 Neon)
# Reader: Google Gemini (fresh isolated same-family second reading; same
# family as the drafter, so the reading stands as a second reading and
# earns no cross-family credit)
"""Rules block eta-admin-collection-liability: Excise Tax Act (E-15), Part IX,
Division VIII, Subdivision E (ss. 321 to 325): seizure and sale of chattels
(s. 321); immediate payment demand and seizure for person leaving Canada
(s. 322); jeopardy assessment and collection authorization, deemed effects,
service, judicial review, setting aside, and appeal bar (s. 322.1); joint and
several / solidary liability of corporate directors, prerequisites, due
diligence defence, assessment, two-year limitation, recoverable amount,
Crown preference and certificate assignment, and contribution (s. 323);
compliance liability and assessment of unincorporated bodies (s. 324); and
non-arm's length property transfer liability, undivided interests, assessment,
discharge of liability, marriage or common-law partnership breakdown transfers,
and anti-avoidance rules (s. 325). Split from eta-imports-admin per Steward's
decision on claim issue #883; claimed whole as issue #1095 (untriggered:
6 sections, 52 rules, 27 closure terms).

Statement hash: stmt-4f0fd5bf (the eta-imports-admin brief hash, from
claim issue #883, carried by its sibling sub-blocks).
Claim issue: #1095.

No rule carries a typed formula (comparators, boundary, properties:
not-applicable): the A - B transfer-liability formulas in s. 325(1)(d) and
s. 325(5)(c)(ii) depend on open-ended fair market value, ITA s. 160(2)
assessment, and multi-period tax liability inputs outside this block and
remain prose; verbatim statutory time periods and the age-18 threshold are
carried in `amounts`. Prose conditions in `conditions` are recorded as marked
debt under Design Plan v2 until a later lift types them.

Definition closure (27 terms):
- Encoded in-block (6 definition rules): assessed period, assessment date,
  hearing date, judge (s. 322.1(1)); property, transaction (s. 325(0.1)).
- Relied on by reference outside this block (15): Minister, person, reporting
  period, fiscal year, fiscal quarter, net tax, input tax credit, fair market
  value, arm's length (ETA s. 123(1) / s. 126), common-law partner / common-law
  partnership (ITA s. 248(1)), Receiver General, Federal Court, Bankruptcy and
  Insolvency Act, Income Tax Act s. 160(2), plus referenced ETA sections
  ss. 228(2)/(2.3), 230.1, 237, 247, 248(3), 280, 280.1, 284, 296-311, 316-321.
- Named gaps (6): reasonable grounds to believe / jeopardized, degree of care,
  diligence and skill / reasonably prudent person, grossly negligent, perishable
  goods, series of transactions, and provincial writ-of-execution exemptions.

Run: python3 tools/rules_eta-admin-collection-liability.py
Then: lake env lean CaLaw/Rules/EtaAdminCollectionLiability.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminCollectionLiability.lean")
JSON_OUT = os.path.join(ROOT, "results", "eta-admin-collection-liability-rules.json")


def E(kind, target, words, note=""):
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


KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}
DEBT = " Prose conditions marked debt (Design Plan v2)."

DATA = [
    # ===== Section 321 =====
    R(
        "ETA-321-1",
        "321(1)",
        "321",
        "power",
        "the Minister",
        "Where a person fails to pay an amount required under Part IX, the "
        "Minister may give 30 days' notice by registered or certified mail to "
        "the person's latest known address of intention to direct seizure and "
        "sale of goods and chattels, and if unpaid before the 30 days expire, "
        "may issue a certificate of failure and direct seizure." + DEBT,
        [
            "a person fails to pay an amount as required under Part IX",
            "to issue the certificate of failure and direct seizure, the Minister has given thirty days notice by registered or certified mail to the person's latest known address and the person fails to make the payment before the expiration of the thirty days",
        ],
        "Where a person fails to pay an amount as required under this Part, "
        "the Minister may give thirty days notice to the person by registered "
        "or certified mail addressed to the person’s latest known address of "
        "the Minister’s intention to direct that the person’s goods and "
        "chattels be seized and sold, and, if the person fails to make the "
        "payment before the expiration of the thirty days, the Minister may "
        "issue a certificate of the failure and direct that the person’s "
        "goods and chattels be seized.",
        amounts=[
            ("notice period before directing seizure of goods and chattels, days", 30, 1),
        ],
    ),
    R(
        "ETA-321-2",
        "321(2)",
        "321",
        "duty",
        "the Minister",
        "Property seized under section 321 must be kept for 10 days at the "
        "owner's expense and risk and, if the owner does not pay the amount "
        "due and all expenses within those 10 days, must be sold by public "
        "auction." + DEBT,
        [
            "property has been seized under section 321",
            "for sale by public auction, the owner does not pay the amount due together with all expenses within the ten days",
        ],
        "Property seized under this section shall be kept for ten days at the "
        "expense and risk of the owner and, if the owner does not pay the "
        "amount due together with all expenses within the ten days, the "
        "property seized shall be sold by public auction.",
        amounts=[
            ("retention period for seized property before public auction, days", 10, 1),
        ],
    ),
    R(
        "ETA-321-3",
        "321(3)",
        "321",
        "duty",
        "the Minister",
        "Except for perishable goods, notice of a public auction sale under "
        "subsection 321(2) setting out its time, place, and a general "
        "description of the property must be published at least once in one "
        "or more newspapers of general local circulation a reasonable time "
        "before the sale." + DEBT,
        [
            "a sale of seized property is to occur under subsection 321(2)",
            "the property does not consist of perishable goods",
        ],
        "Except in the case of perishable goods, notice of a sale referred to "
        "in subsection (2) setting out the time and place thereof, together "
        "with a general description of the property to be sold shall, a "
        "reasonable time before the goods are sold, be published at least "
        "once in one or more newspapers of general local circulation.",
        overrides=[
            E(
                "exception",
                "perishable goods",
                "Except in the case of perishable goods",
                "Carves perishable goods out of the newspaper publication requirement.",
            ),
        ],
    ),
    R(
        "ETA-321-4",
        "321(4)",
        "321",
        "duty",
        "the Minister",
        "Any surplus from a sale under subsection 321(2), after deducting the "
        "amount owing and all expenses, must be paid or returned to the owner "
        "of the seized property." + DEBT,
        [
            "a surplus results from a sale referred to in subsection 321(2) after deduction of the amount owing and all expenses",
        ],
        "Any surplus resulting from a sale referred to in subsection (2), "
        "after deduction of the amount owing and all expenses, shall be paid "
        "or returned to the owner of the property seized.",
    ),
    R(
        "ETA-321-5",
        "321(5)",
        "321",
        "exemption",
        "any person in default",
        "Goods and chattels of a person in default that would be exempt from "
        "seizure under a writ of execution issued by a superior court of the "
        "province of seizure are exempt from seizure under section 321." + DEBT,
        [
            "the goods and chattels of the person in default would be exempt from seizure under a writ of execution issued out of a superior court of the province in which the seizure is made",
        ],
        "Such goods and chattels of any person in default as would be exempt "
        "from seizure under a writ of execution issued out of a superior "
        "court of the province in which the seizure is made are exempt from "
        "seizure under this section.",
        overrides=[
            E(
                "exception",
                "321",
                "are exempt from seizure under this section",
                "Exempts provincially execution-exempt chattels from seizure under s. 321.",
            ),
        ],
    ),
    # ===== Section 322 =====
    R(
        "ETA-322-1",
        "322(1)",
        "322",
        "power",
        "the Minister (and the person demanded to pay)",
        "If the Minister suspects a person has left or is about to leave "
        "Canada, the Minister may before the day otherwise fixed for payment, "
        "by personal service or registered mail to the latest known address, "
        "demand payment of any amount for which the person is liable under "
        "Part IX or would be so liable if the time for payment had arrived, "
        "and that amount must be paid without delay despite any other "
        "provision of Part IX." + DEBT,
        [
            "the Minister suspects that a person has left or is about to leave Canada",
            "notice of demand is served personally or sent by registered mail addressed to the person's latest known address before the day otherwise fixed for payment",
        ],
        "If the Minister suspects that a person has left or is about to leave "
        "Canada, the Minister may, before the day otherwise fixed for "
        "payment, by notice to the person served personally or sent by "
        "registered mail addressed to the person’s latest known address, "
        "demand payment of any amount for which the person is liable under "
        "this Part or would be so liable if the time for payment of the "
        "amount had arrived, and that amount shall be paid without delay "
        "despite any other provision of this Part.",
        overrides=[
            E(
                "notwithstanding",
                "any other provision of this Part",
                "despite any other provision of this Part",
                "Overrides all other payment-timing provisions of Part IX.",
            ),
        ],
    ),
    R(
        "ETA-322-2",
        "322(2)",
        "322",
        "power",
        "the Minister",
        "If a person fails to pay an amount as required under subsection "
        "322(1), the Minister may direct seizure of the person's goods and "
        "chattels, and subsections 321(2) to (5) apply with any necessary "
        "modifications." + DEBT,
        [
            "a person fails to pay an amount as required under subsection 322(1)",
        ],
        "If a person fails to pay an amount as required under subsection (1), "
        "the Minister may direct that goods and chattels of the person be "
        "seized, and subsections 321(2) to (5) apply with any modifications "
        "that the circumstances require.",
    ),
    # ===== Section 322.1 =====
    R(
        "ETA-322.1-1-AP",
        "322.1(1)",
        "322.1",
        "definition",
        "the Act",
        "For section 322.1, 'assessed period' in respect of a subsection "
        "322.1(2) authorization relating to a particular reporting period "
        "means: (a) if the hearing date is before the last day of the "
        "particular reporting period, the period from its first day to the "
        "assessment date; and (b) otherwise, the particular reporting period.",
        [],
        "assessed period of a person, in respect of an authorization under "
        "subsection (2) relating to a particular reporting period of the "
        "person, means (a) if the hearing date is before the last day of the "
        "particular reporting period, the period beginning on the first day "
        "of the particular reporting period and ending on the assessment "
        "date; and (b) in any other case, the particular reporting period. "
        "( période visée )",
        defLinks=["ETA-322.1-1-HD", "ETA-322.1-1-AD"],
    ),
    R(
        "ETA-322.1-1-AD",
        "322.1(1)",
        "322.1",
        "definition",
        "the Act",
        "For section 322.1, 'assessment date' in respect of a subsection "
        "322.1(2) authorization means the day immediately before the hearing "
        "date.",
        [],
        "assessment date , in respect of an authorization under subsection "
        "(2), means the day immediately before the hearing date. "
        "( date de cotisation )",
        defLinks=["ETA-322.1-1-HD"],
    ),
    R(
        "ETA-322.1-1-HD",
        "322.1(1)",
        "322.1",
        "definition",
        "the Act",
        "For section 322.1, 'hearing date' in respect of a subsection "
        "322.1(2) authorization means the day on which a judge hears the "
        "application for the authorization.",
        [],
        "hearing date , in respect of an authorization under subsection (2), "
        "means the day on which a judge hears the application for the "
        "authorization. ( date d’audience )",
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-1-J",
        "322.1(1)",
        "322.1",
        "definition",
        "the Act",
        "For section 322.1, 'judge' means a judge of a superior court of a "
        "province or a judge of the Federal Court.",
        [],
        "judge means a judge of a superior court of a province or a judge of "
        "the Federal Court. ( juge )",
    ),
    R(
        "ETA-322.1-2",
        "322.1(2)",
        "322.1",
        "duty",
        "a judge",
        "On ex parte application by the Minister relating to a person's "
        "particular reporting period, if satisfied there are reasonable "
        "grounds to believe net tax for the period (determined without "
        "reference to s. 322.1) would be positive and delay would jeopardize "
        "collection of all or part of it, the judge must on reasonable terms "
        "authorize the Minister without delay to assess net tax for the "
        "assessed period under s. 322.1(3) and take any action under ss. 316 "
        "to 321." + DEBT,
        [
            "the Minister makes an ex parte application relating to a particular reporting period of a person",
            "the judge is satisfied that there are reasonable grounds to believe that the net tax for the period, determined without reference to section 322.1, would be a positive amount and that collection of all or any part of that net tax would be jeopardized by a delay in its collection",
        ],
        "If, on ex parte application by the Minister relating to a particular "
        "reporting period of a person, a judge is satisfied that there are "
        "reasonable grounds to believe that the net tax for the period, "
        "determined without reference to this section, would be a positive "
        "amount and that the collection of all or any part of that net tax "
        "would be jeopardized by a delay in its collection, the judge shall, "
        "on such terms as the judge considers reasonable in the circumstances, "
        "authorize the Minister to, without delay, (a) assess the net tax for "
        "the assessed period, determined in accordance with subsection (3); "
        "and (b) take any of the actions described in sections 316 to 321 in "
        "respect of that amount.",
        defLinks=["ETA-322.1-1-J", "ETA-322.1-1-AP"],
    ),
    R(
        "ETA-322.1-3A",
        "322.1(3)(a)",
        "322.1",
        "definition",
        "the Act",
        "Where a subsection 322.1(2) authorization is granted and the hearing "
        "date precedes the last day of the particular reporting period: "
        "(i) the assessed period and the period from the hearing date to the "
        "end of the fiscal quarter (if a fiscal year) or the end of the "
        "particular period are each deemed a separate reporting period; and "
        "(ii) if the particular period is a fiscal year, the person is deemed "
        "to have made a s. 247 quarterly reporting election effective the next "
        "fiscal quarter, and s. 237 applies to the assessed period as if it "
        "were determined under s. 248(3)." + DEBT,
        [
            "an authorization is granted under subsection 322.1(2) in respect of an application relating to a particular reporting period of a person",
            "the hearing date is before the last day of the particular reporting period",
            "for subparagraph (ii), the particular reporting period is a fiscal year",
        ],
        "(a) if the hearing date is before the last day of the particular "
        "period, (i) the following periods are each deemed to be a separate "
        "reporting period of the person: (A) the assessed period, and (B) the "
        "period beginning on the hearing date and ending (I) where the "
        "particular period is a fiscal year, on the last day of the fiscal "
        "quarter of the person that includes the hearing date, and (II) in "
        "any other case, on the last day of the particular period, and "
        "(ii) where the particular period is a fiscal year, (A) the person is "
        "deemed to have made an election under section 247 to have reporting "
        "periods that are fiscal quarters of the person that takes effect at "
        "the beginning of the first fiscal quarter of the person beginning "
        "after the hearing date, and (B) section 237 applies in respect of "
        "the assessed period as if that period were a reporting period "
        "determined under subsection 248(3);",
        overrides=[
            E(
                "deeming",
                "the assessed period and the post-hearing remainder period, each deemed a separate reporting period",
                "the following periods are each deemed to be a separate reporting period of the person",
                "Splits the particular reporting period at the hearing date.",
            ),
            E(
                "deeming",
                "a person whose particular reporting period is a fiscal year, deemed to have made a section 247 quarterly reporting election",
                "the person is deemed to have made an election under section 247 to have reporting periods that are fiscal quarters of the person",
                "Effective at the beginning of the first fiscal quarter beginning after the hearing date.",
            ),
            E(
                "deeming",
                "the assessed period, treated under section 237 as if it were a reporting period determined under subsection 248(3)",
                "section 237 applies in respect of the assessed period as if that period were a reporting period determined under subsection 248(3)",
                "Applies s. 237 instalment rules to the truncated assessed period.",
            ),
        ],
        defLinks=["ETA-322.1-1-HD", "ETA-322.1-1-AP"],
    ),
    R(
        "ETA-322.1-3B",
        "322.1(3)(b)",
        "322.1",
        "definition",
        "the Act",
        "Where a subsection 322.1(2) authorization is granted, the day on or "
        "before which the person must file a Division V return for the "
        "assessed period is deemed to be the hearing date." + DEBT,
        [
            "an authorization is granted under subsection 322.1(2) in respect of an application relating to a particular reporting period of a person",
        ],
        "(b) the day on or before which the person is required to file a "
        "return under Division V for the assessed period is deemed to be the "
        "hearing date;",
        overrides=[
            E(
                "deeming",
                "Division V return filing deadline for the assessed period, deemed to be the hearing date",
                "deemed to be the hearing date",
            ),
        ],
        defLinks=["ETA-322.1-1-AP", "ETA-322.1-1-HD"],
    ),
    R(
        "ETA-322.1-3C",
        "322.1(3)(c)",
        "322.1",
        "definition",
        "the Act",
        "Where a subsection 322.1(2) authorization is granted, the net tax "
        "for the assessed period is deemed equal to what it would be if on "
        "the assessment date the person claimed in a Division V return all "
        "input tax credits and net tax deductions the person would be "
        "entitled to claim on that day." + DEBT,
        [
            "an authorization is granted under subsection 322.1(2) in respect of an application relating to a particular reporting period of a person",
        ],
        "(c) the net tax for the assessed period is deemed to be equal to the "
        "amount that would be the net tax for the period if, on the "
        "assessment date, the person were to claim in a return under Division "
        "V filed for the period all amounts, each of which is an amount that "
        "the person would be entitled on that day to claim as an input tax "
        "credit for the period or as a deduction in determining the net tax "
        "for the period;",
        overrides=[
            E(
                "deeming",
                "net tax for the assessed period, deemed computed as if all eligible input tax credits and deductions were claimed on the assessment date",
                "deemed to be equal to the amount that would be the net tax for the period",
            ),
        ],
        defLinks=["ETA-322.1-1-AP", "ETA-322.1-1-AD"],
    ),
    R(
        "ETA-322.1-3D",
        "322.1(3)(d)",
        "322.1",
        "definition",
        "the Act",
        "Where a subsection 322.1(2) authorization is granted, the net tax "
        "for the assessed period is deemed to have become due to the Receiver "
        "General on the hearing date." + DEBT,
        [
            "an authorization is granted under subsection 322.1(2) in respect of an application relating to a particular reporting period of a person",
        ],
        "(d) the net tax for the assessed period is deemed to have become due "
        "to the Receiver General on the hearing date;",
        overrides=[
            E(
                "deeming",
                "net tax for the assessed period, deemed to have become due to the Receiver General on the hearing date",
                "deemed to have become due to the Receiver General on the hearing date",
            ),
        ],
        defLinks=["ETA-322.1-1-AP", "ETA-322.1-1-HD"],
    ),
    R(
        "ETA-322.1-3E",
        "322.1(3)(e)",
        "322.1",
        "definition",
        "the Act",
        "Where a subsection 322.1(2) authorization is granted and in "
        "assessing net tax for the assessed period the Minister takes into "
        "account an eligible input tax credit or net tax deduction, the "
        "person is deemed to have claimed that amount in a Division V return "
        "for the assessed period." + DEBT,
        [
            "an authorization is granted under subsection 322.1(2) in respect of an application relating to a particular reporting period of a person",
            "in assessing the net tax for the assessed period, the Minister takes into account an amount that the person would be entitled to claim as an input tax credit or a deduction in determining the net tax",
        ],
        "(e) if, in assessing the net tax for the assessed period, the "
        "Minister takes into account an amount that the person would be "
        "entitled to claim as an input tax credit or a deduction in "
        "determining the net tax, the person is deemed to have claimed the "
        "amount in a return filed under Division V for the assessed period; "
        "and",
        overrides=[
            E(
                "deeming",
                "eligible input tax credit or deduction taken into account by the Minister, deemed claimed by the person in a Division V return",
                "the person is deemed to have claimed the amount in a return filed under Division V for the assessed period",
            ),
        ],
        defLinks=["ETA-322.1-1-AP"],
    ),
    R(
        "ETA-322.1-3F",
        "322.1(3)(f)",
        "322.1",
        "definition",
        "the Act",
        "Where a subsection 322.1(2) authorization is granted, sections 280, "
        "280.1 and 284 apply as if the net tax for the assessed period were "
        "not required to be remitted, and the return were not required to be "
        "filed, until the last day of the subsection 322.1(9) review period."
        + DEBT,
        [
            "an authorization is granted under subsection 322.1(2) in respect of an application relating to a particular reporting period of a person",
        ],
        "(f) sections 280, 280.1 and 284 apply as if the net tax for the "
        "assessed period were not required to be remitted, and the return for "
        "that period were not required to be filed, until the last day of the "
        "period described in subsection (9).",
        overrides=[
            E(
                "deeming",
                "remittance and filing due date for sections 280, 280.1 and 284, treated as the last day of the subsection 322.1(9) period",
                "sections 280, 280.1 and 284 apply as if the net tax for the assessed period were not required to be remitted, and the return for that period were not required to be filed, until the last day of the period described in subsection (9)",
                "Delays interest and failure-to-file/remit penalties until the review window closes.",
            ),
        ],
        defLinks=["ETA-322.1-1-AP"],
    ),
    R(
        "ETA-322.1-4",
        "322.1(4)",
        "322.1",
        "permission",
        "a deponent or applicant",
        "Statements in an affidavit filed in a section 322.1 application may "
        "be based on belief, provided the affidavit includes the grounds for "
        "that belief." + DEBT,
        [
            "the affidavit is filed in the context of an application under section 322.1",
            "where statements are based on belief, the affidavit includes the grounds for that belief",
        ],
        "Statements contained in an affidavit filed in the context of an "
        "application under this section may be based on belief in which case "
        "it must include the grounds for that belief.",
    ),
    R(
        "ETA-322.1-5",
        "322.1(5)",
        "322.1",
        "duty",
        "the Minister",
        "The Minister must serve a subsection 322.1(2) authorization on the "
        "person within 72 hours after it is granted, except if the judge "
        "orders service at another time specified in the authorization, and "
        "must serve a notice of assessment for the assessed period together "
        "with the authorization." + DEBT,
        [
            "an authorization is granted under subsection 322.1(2) in respect of a person",
            "the 72-hour deadline applies unless the judge orders service at some other time specified in the authorization",
        ],
        "An authorization granted under subsection (2) in respect of a person "
        "shall be served by the Minister on the person within 72 hours after "
        "it is granted, except if the judge orders the authorization to be "
        "served at some other time specified in the authorization, and a "
        "notice of assessment for the assessed period shall be served on the "
        "person together with the authorization.",
        overrides=[
            E(
                "exception",
                "a judge's order specifying another service time in the authorization",
                "except if the judge orders the authorization to be served at some other time specified in the authorization",
                "Allows a judge to displace the default 72-hour service window.",
            ),
        ],
        amounts=[
            ("service period for jeopardy authorization after grant, hours", 72, 1),
        ],
        defLinks=["ETA-322.1-1-J", "ETA-322.1-1-AP"],
    ),
    R(
        "ETA-322.1-6",
        "322.1(6)",
        "322.1",
        "duty",
        "the Minister",
        "For subsection 322.1(5), service on a person must be effected by "
        "personal service or in accordance with the directions of a judge."
        + DEBT,
        [
            "service is being effected for the purpose of subsection 322.1(5)",
        ],
        "For the purpose of subsection (5), service on a person shall be "
        "effected by personal service on the person or service in accordance "
        "with the directions of a judge.",
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-7",
        "322.1(7)",
        "322.1",
        "permission",
        "the Minister",
        "If service cannot reasonably be effected as and when required under "
        "section 322.1, the Minister may, as soon as practicable, apply to a "
        "judge for further direction." + DEBT,
        [
            "service cannot reasonably be effected as and when required under section 322.1",
        ],
        "If service cannot reasonably be effected as and when required under "
        "this section, the Minister may, as soon as practicable, apply to a "
        "judge for further direction.",
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-8",
        "322.1(8)",
        "322.1",
        "permission",
        "the person in respect of whom an authorization is granted",
        "Where a judge of a court has granted a subsection 322.1(2) "
        "authorization, the person may, on six clear days' notice to the "
        "Deputy Attorney General of Canada, apply to a judge of the court to "
        "review the authorization." + DEBT,
        [
            "a judge of a court has granted an authorization under subsection 322.1(2) in respect of the person",
            "the person gives six clear days notice to the Deputy Attorney General of Canada",
        ],
        "If a judge of a court has granted an authorization under subsection "
        "(2) in respect of a person, the person may, on six clear days notice "
        "to the Deputy Attorney General of Canada, apply to a judge of the "
        "court to review the authorization.",
        amounts=[
            ("notice period to Deputy Attorney General for review application, clear days", 6, 1),
        ],
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-9",
        "322.1(9)",
        "322.1",
        "applicationGate",
        "a person applying under subsection 322.1(8)",
        "An application under subsection 322.1(8) to review an authorization "
        "must be made within 30 days after the day the authorization was "
        "served under section 322.1, or within such further time as a judge "
        "allows on being satisfied it was made as soon as practicable." + DEBT,
        [
            "the application is made within 30 days after the day on which the authorization was served in accordance with section 322.1, or within such further time as a judge allows on being satisfied that the application was made as soon as practicable",
        ],
        "An application by a person under subsection (8) to review an "
        "authorization shall be made (a) within 30 days after the day on "
        "which the authorization was served on the person in accordance with "
        "this section; or (b) within such further time as a judge may allow, "
        "on being satisfied that the application was made as soon as "
        "practicable.",
        amounts=[
            ("limitation period to apply for review of jeopardy authorization, days", 30, 1),
        ],
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-10",
        "322.1(10)",
        "322.1",
        "permission",
        "a judge",
        "A review application under subsection 322.1(8) may, on the person's "
        "application, be heard in private if the person establishes to the "
        "judge's satisfaction that the circumstances justify it." + DEBT,
        [
            "the person applies for the review application under subsection 322.1(8) to be heard in private",
            "the person establishes to the satisfaction of the judge that the circumstances of the case justify proceedings heard in private",
        ],
        "An application by a person under subsection (8) may, on the "
        "application of the person, be heard in private, if the person "
        "establishes to the satisfaction of the judge that the circumstances "
        "of the case justify proceedings heard in private.",
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-11",
        "322.1(11)",
        "322.1",
        "duty",
        "a judge",
        "On a review application under subsection 322.1(8), the judge must "
        "determine the question summarily and may confirm, vary or set aside "
        "the authorization and make any other appropriate order." + DEBT,
        [
            "a review application under subsection 322.1(8) is before the judge",
        ],
        "On an application under subsection (8), the judge shall determine "
        "the question summarily and may confirm, vary or set aside the "
        "authorization and make such other order as the judge considers "
        "appropriate.",
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-12",
        "322.1(12)",
        "322.1",
        "applicationGate",
        "the Act",
        "If an authorization is set aside under subsection 322.1(11), "
        "subsection 322.1(3) does not apply in respect of the authorization "
        "and any assessment made as a result of it is deemed void." + DEBT,
        [
            "an authorization is set aside under subsection 322.1(11)",
        ],
        "If an authorization is set aside under subsection (11), subsection "
        "(3) does not apply in respect of the authorization and any "
        "assessment made as a result of the authorization is deemed to be "
        "void.",
        overrides=[
            E(
                "exception",
                "322.1(3)",
                "subsection (3) does not apply in respect of the authorization",
                "Disapplies all deemed effects in s. 322.1(3)(a)-(f) when the authorization is set aside.",
            ),
            E(
                "deeming",
                "any assessment made as a result of a set-aside authorization, deemed to be void",
                "any assessment made as a result of the authorization is deemed to be void",
            ),
        ],
    ),
    R(
        "ETA-322.1-13",
        "322.1(13)",
        "322.1",
        "power",
        "a judge",
        "Where any question arises as to the course to be followed under "
        "section 322.1 and there is no relevant direction in the section, a "
        "judge may give such direction as the judge considers appropriate."
        + DEBT,
        [
            "a question arises as to the course to be followed in connection with anything done or being done under section 322.1",
            "there is no relevant direction in section 322.1",
        ],
        "If any question arises as to the course to be followed in connection "
        "with anything done or being done under this section and there is no "
        "relevant direction in this section, a judge may give such direction "
        "with regard to the course to be followed as, in the opinion of the "
        "judge, is appropriate.",
        defLinks=["ETA-322.1-1-J"],
    ),
    R(
        "ETA-322.1-14",
        "322.1(14)",
        "322.1",
        "prohibition",
        "any party",
        "No appeal lies from an order of a judge made under subsection "
        "322.1(11).",
        [],
        "No appeal lies from an order of a judge made under subsection (11).",
        defLinks=["ETA-322.1-1-J"],
    ),
    # ===== Section 323 =====
    R(
        "ETA-323-1",
        "323(1)",
        "323",
        "duty",
        "the directors of a corporation",
        "If a corporation fails to remit net tax under subsection 228(2) or "
        "(2.3) or to pay an amount under section 230.1 paid or applied as a "
        "net tax refund, the directors at the time the corporation was "
        "required to remit or pay are jointly and severally, or solidarily, "
        "liable with the corporation to pay the amount and any related "
        "interest or penalties." + DEBT,
        [
            "a corporation fails to remit an amount of net tax as required under subsection 228(2) or (2.3) or fails to pay an amount as required under section 230.1 that was paid to, or applied to the liability of, the corporation as a net tax refund",
            "the person was a director of the corporation at the time the corporation was required to remit or pay the amount",
        ],
        "If a corporation fails to remit an amount of net tax as required "
        "under subsection 228(2) or (2.3) or to pay an amount as required "
        "under section 230.1 that was paid to, or was applied to the "
        "liability of, the corporation as a net tax refund, the directors of "
        "the corporation at the time the corporation was required to remit or "
        "pay, as the case may be, the amount are jointly and severally, or "
        "solidarily, liable, together with the corporation, to pay the amount "
        "and any interest on, or penalties relating to, the amount.",
    ),
    R(
        "ETA-323-2",
        "323(2)",
        "323",
        "applicationGate",
        "a director of a corporation",
        "A director is not liable under subsection 323(1) unless: (a) a "
        "section 316 Federal Court certificate is registered and execution is "
        "returned unsatisfied in whole or in part; (b) the corporation has "
        "commenced liquidation or dissolution or been dissolved and a claim "
        "is proved within 6 months after the earlier of commencement or "
        "dissolution; or (c) the corporation made an assignment or a "
        "bankruptcy order was made under the Bankruptcy and Insolvency Act "
        "and a claim is proved within 6 months." + DEBT,
        [
            "one of paragraphs 323(2)(a) (unsatisfied Federal Court execution under s. 316), 323(2)(b) (claim proved within six months of liquidation/dissolution), or 323(2)(c) (claim proved within six months of BIA assignment or bankruptcy order) is satisfied",
        ],
        "A director of a corporation is not liable under subsection (1) "
        "unless (a) a certificate for the amount of the corporation’s "
        "liability referred to in that subsection has been registered in the "
        "Federal Court under section 316 and execution for that amount has "
        "been returned unsatisfied in whole or in part; (b) the corporation "
        "has commenced liquidation or dissolution proceedings or has been "
        "dissolved and a claim for the amount of the corporation’s liability "
        "referred to in subsection (1) has been proved within six months "
        "after the earlier of the date of commencement of the proceedings and "
        "the date of dissolution; or (c) the corporation has made an "
        "assignment or a bankruptcy order has been made against it under the "
        "Bankruptcy and Insolvency Act and a claim for the amount of the "
        "corporation’s liability referred to in subsection (1) has been proved "
        "within six months after the date of the assignment or bankruptcy "
        "order.",
        overrides=[
            E(
                "exception",
                "323(1)",
                "A director of a corporation is not liable under subsection (1) unless",
                "Preconditions that must be met before s. 323(1) director liability attaches.",
            ),
        ],
        amounts=[
            ("limitation period to prove claim in liquidation, dissolution or bankruptcy, months", 6, 1),
        ],
    ),
    R(
        "ETA-323-3",
        "323(3)",
        "323",
        "exemption",
        "a director of a corporation",
        "A director is not liable for a failure under subsection 323(1) where "
        "the director exercised the degree of care, diligence and skill to "
        "prevent the failure that a reasonably prudent person would have "
        "exercised in comparable circumstances." + DEBT,
        [
            "the director exercised the degree of care, diligence and skill to prevent the failure that a reasonably prudent person would have exercised in comparable circumstances",
        ],
        "A director of a corporation is not liable for a failure under "
        "subsection (1) where the director exercised the degree of care, "
        "diligence and skill to prevent the failure that a reasonably prudent "
        "person would have exercised in comparable circumstances.",
        overrides=[
            E(
                "exception",
                "323(1)",
                "A director of a corporation is not liable for a failure under subsection (1) where",
                "Due diligence defence exempting a director from s. 323(1) liability.",
            ),
        ],
    ),
    R(
        "ETA-323-4",
        "323(4)",
        "323",
        "power",
        "the Minister",
        "The Minister may assess any person for any amount payable under "
        "section 323, and where the Minister sends a notice of assessment, "
        "sections 296 to 311 apply with necessary modifications." + DEBT,
        [
            "the person has an amount payable under section 323",
            "for sections 296 to 311 to apply, the Minister sends a notice of assessment",
        ],
        "The Minister may assess any person for any amount payable by the "
        "person under this section and, where the Minister sends a notice of "
        "assessment, sections 296 to 311 apply, with such modifications as "
        "the circumstances require.",
    ),
    R(
        "ETA-323-5",
        "323(5)",
        "323",
        "prohibition",
        "the Minister",
        "An assessment under subsection 323(4) of an amount payable by a "
        "director must not be made more than two years after the person last "
        "ceased to be a director of the corporation." + DEBT,
        [
            "more than two years have elapsed since the person last ceased to be a director of the corporation",
        ],
        "An assessment under subsection (4) of any amount payable by a person "
        "who is a director of a corporation shall not be made more than two "
        "years after the person last ceased to be a director of the "
        "corporation.",
        amounts=[
            ("limitation period to assess former director after ceasing to be director, years", 2, 1),
        ],
    ),
    R(
        "ETA-323-6",
        "323(6)",
        "323",
        "definition",
        "the Act",
        "Where execution under paragraph 323(2)(a) has issued, the amount "
        "recoverable from a director is the amount remaining unsatisfied "
        "after execution." + DEBT,
        [
            "execution referred to in paragraph 323(2)(a) has issued",
        ],
        "Where execution referred to in paragraph (2)(a) has issued, the "
        "amount recoverable from a director is the amount remaining "
        "unsatisfied after execution.",
    ),
    R(
        "ETA-323-7",
        "323(7)",
        "323",
        "permission",
        "a director of a corporation (and the Minister)",
        "A director who pays an amount in respect of a corporation's "
        "subsection 323(1) liability proved in liquidation, dissolution or "
        "bankruptcy proceedings is entitled to any preference Her Majesty "
        "would have had, and where a certificate is registered, to an "
        "assignment of the certificate to the extent of the payment, which "
        "the Minister is empowered to make." + DEBT,
        [
            "a director of a corporation pays an amount in respect of a corporation's subsection 323(1) liability that is proved in liquidation, dissolution or bankruptcy proceedings",
            "for assignment of a certificate, a certificate relating to the amount has been registered",
        ],
        "Where a director of a corporation pays an amount in respect of a "
        "corporation’s liability referred to in subsection (1) that is proved "
        "in liquidation, dissolution or bankruptcy proceedings, the director "
        "is entitled to any preference that Her Majesty in right of Canada "
        "would have been entitled to had the amount not been so paid and, "
        "where a certificate that relates to the amount has been registered, "
        "the director is entitled to an assignment of the certificate to the "
        "extent of the director’s payment, which assignment the Minister is "
        "empowered to make.",
    ),
    R(
        "ETA-323-8",
        "323(8)",
        "323",
        "permission",
        "a director who satisfies a claim under section 323",
        "A director who satisfies a claim under section 323 is entitled to "
        "contribution from the other directors who were liable for the claim."
        + DEBT,
        [
            "the director satisfies a claim under section 323",
        ],
        "A director who satisfies a claim under this section is entitled to "
        "contribution from the other directors who were liable for the claim.",
    ),
    # ===== Section 324 =====
    R(
        "ETA-324-1",
        "324(1)",
        "324",
        "duty",
        "officers, management committee members, or members of an unincorporated body",
        "Where an unincorporated body (not an individual, corporation, "
        "partnership, trust or estate) is required to pay, remit, or do any "
        "other thing under Part IX or its regulations, it is the joint and "
        "several, or solidary, liability and responsibility of (a) every "
        "member of the body holding office as president, chairperson, "
        "treasurer, secretary or similar officer, (b) if none, every member "
        "of a management committee, or (c) if neither, every member; "
        "fulfillment by any such person constitutes compliance." + DEBT,
        [
            "a person that is not an individual, corporation, partnership, trust or estate (a 'body') is required to pay or remit an amount or do any other thing by or under Part IX or regulations made under Part IX",
            "the tier of liable persons cascades from member-officers (a) to management committee members if there are no such officers (b) to all members if there are neither such officers nor a management committee (c)",
        ],
        "If any amount is required to be paid or remitted or any other thing "
        "is required to be done by or under this Part or the regulations made "
        "under this Part by a person (in this section referred to as the "
        "“body”) that is not an individual, corporation, partnership, trust or "
        "estate, it shall be the joint and several, or solidary, liability "
        "and responsibility of (a) every member of the body holding office as "
        "president, chairperson, treasurer, secretary or similar officer of "
        "the body, (b) where there are no such officers of the body, every "
        "member of any committee having management of the affairs of the "
        "body, and (c) where there are no such officers of the body and no "
        "such committee, every member of the body, to pay or remit that "
        "amount or to comply with the requirement, and if the amount is paid "
        "or remitted or the requirement is fulfilled by an officer of the "
        "body, a member of such a committee or a member of the body, it shall "
        "be considered as compliance with the requirement.",
    ),
    R(
        "ETA-324-2",
        "324(2)",
        "324",
        "power",
        "the Minister",
        "The Minister may assess any person for any amount for which the "
        "person is liable under section 324, and where the Minister sends a "
        "notice of assessment, sections 296 to 311 apply with necessary "
        "modifications." + DEBT,
        [
            "the person is liable for an amount under section 324",
            "for sections 296 to 311 to apply, the Minister sends a notice of assessment",
        ],
        "The Minister may assess any person for any amount for which the "
        "person is liable under this section and, where the Minister sends a "
        "notice of assessment, sections 296 to 311 are applicable, with such "
        "modifications as the circumstances require.",
    ),
    R(
        "ETA-324-3",
        "324(3)",
        "324",
        "prohibition",
        "the Minister",
        "An assessment under subsection 324(2) must not (a) include any "
        "amount the body was liable for before the person became jointly and "
        "severally, or solidarily, liable, (b) include any amount the body "
        "became liable for after the person ceased to be so liable, or "
        "(c) be made more than two years after the person ceased to be so "
        "liable unless the person was grossly negligent or made, participated "
        "in, assented to, or acquiesced in a false statement or omission."
        + DEBT,
        [
            "the assessment is made under subsection 324(2)",
            "for the two-year bar in paragraph 324(3)(c), the person was not grossly negligent in carrying out a Part IX duty of the body and did not make, participate in, assent to or acquiesce in a false statement or omission in a return, application, form, certificate, statement, invoice or answer of the body",
        ],
        "An assessment of a person under subsection (2) shall not (a) include "
        "any amount that the body was liable to pay or remit before the day "
        "the person became jointly and severally, or solidarily, liable; "
        "(b) include any amount that the body became liable to pay or remit "
        "after the day the person ceased to be jointly and severally, or "
        "solidarily, liable; or (c) be made more than two years after the day "
        "the person ceased to be jointly and severally, or solidarily, liable "
        "unless the person was grossly negligent in the carrying out of any "
        "duty or obligation imposed on the body by or under this Part or "
        "made, or participated in, assented to or acquiesced in the making "
        "of, a false statement or omission in a return, application, form, "
        "certificate, statement, invoice or answer made by the body.",
        overrides=[
            E(
                "exception",
                "the two-year assessment limitation in paragraph 324(3)(c)",
                "unless the person was grossly negligent in the carrying out of any duty or obligation imposed on the body by or under this Part or made, or participated in, assented to or acquiesced in the making of, a false statement or omission",
                "Lifts the two-year limitation in cases of gross negligence or false statement/omission.",
            ),
        ],
        amounts=[
            ("limitation period to assess person after ceasing solidary liability for unincorporated body, years", 2, 1),
        ],
    ),
    # ===== Section 325 =====
    R(
        "ETA-325-0.1-P",
        "325(0.1)",
        "325",
        "definition",
        "the Act",
        "For section 325, 'property' includes money.",
        [],
        "property includes money. ( bien )",
    ),
    R(
        "ETA-325-0.1-T",
        "325(0.1)",
        "325",
        "definition",
        "the Act",
        "For section 325, 'transaction' includes an arrangement or event.",
        [],
        "transaction includes an arrangement or event. ( opération )",
    ),
    R(
        "ETA-325-1",
        "325(1)",
        "325",
        "duty",
        "the transferee and transferor",
        "Where a person transfers property directly or indirectly to a spouse "
        "or common-law partner (or someone who has since become one), an "
        "individual under 18 years of age, or a non-arm's length person, "
        "the transferee and transferor are jointly and severally, or "
        "solidarily, liable under Part IX for the lesser of (d) A - B (excess "
        "of property FMV over consideration FMV, less net ITA s. 160(2) "
        "assessment) and (e) the transferor's Part IX liabilities for the "
        "transfer reporting period and preceding periods plus interest and "
        "penalties as of transfer time." + DEBT,
        [
            "a person transfers property, directly or indirectly, by means of a trust or by any other means, to (a) the transferor's spouse or common-law partner (or an individual who has since become one), (b) an individual under eighteen years of age, or (c) another person with whom the transferor was not dealing at arm's length",
        ],
        "Where at any time a person transfers property, either directly or "
        "indirectly, by means of a trust or by any other means, to (a) the "
        "transferor’s spouse or common-law partner or an individual who has "
        "since become the transferor’s spouse or common-law partner, (b) an "
        "individual who was under eighteen years of age, or (c) another "
        "person with whom the transferor was not dealing at arm’s length, "
        "the transferee and transferor are jointly and severally, or "
        "solidarily, liable to pay under this Part an amount equal to the "
        "lesser of (d) the amount determined by the formula A - B where A is "
        "the amount, if any, by which the fair market value of the property "
        "at that time exceeds the fair market value at that time of the "
        "consideration given by the transferee for the transfer of the "
        "property, and B is the amount, if any, by which the amount assessed "
        "the transferee under subsection 160(2) of the Income Tax Act in "
        "respect of the property exceeds the amount paid by the transferor in "
        "respect of the amount so assessed, and (e) the total of all amounts "
        "each of which is (i) an amount that the transferor is liable to pay "
        "or remit under this Part for the reporting period of the transferor "
        "that includes that time or any preceding reporting period of the "
        "transferor, or (ii) interest or penalty for which the transferor is "
        "liable as of that time,",
        amounts=[
            ("age threshold for non-arm's length transfer to minor individual, years", 18, 1),
        ],
        defLinks=["ETA-325-0.1-P"],
    ),
    R(
        "ETA-325-1-S",
        "325(1)",
        "325",
        "saving",
        "the Act",
        "Nothing in subsection 325(1) limits the liability of the transferor "
        "under any provision of Part IX.",
        [],
        "but nothing in this subsection limits the liability of the "
        "transferor under any provision of this Part.",
        overrides=[
            E(
                "exception",
                "the liability of the transferor under any provision of this Part",
                "but nothing in this subsection limits the liability of the transferor under any provision of this Part",
                "Saving clause preserving the transferor's own liability under Part IX.",
            ),
        ],
    ),
    R(
        "ETA-325-1.1",
        "325(1.1)",
        "325",
        "definition",
        "the Act",
        "For section 325, the fair market value at any time of an undivided "
        "interest in a property, expressed as a proportionate interest, is "
        "subject to subsection 325(4) deemed equal to the same proportion of "
        "the property's fair market value at that time.",
        [],
        "For the purpose of this section, the fair market value at any time "
        "of an undivided interest in a property, expressed as a proportionate "
        "interest in that property, is, subject to subsection (4), deemed to "
        "be equal to the same proportion of the fair market value of that "
        "property at that time.",
        overrides=[
            E(
                "subjectTo",
                "325(4)",
                "subject to subsection (4)",
                "Yields to the nil-FMV deeming rule for marriage/common-law breakdown transfers.",
            ),
            E(
                "deeming",
                "fair market value of an undivided interest in property, deemed equal to the proportionate share of the property's fair market value",
                "deemed to be equal to the same proportion of the fair market value of that property at that time",
            ),
        ],
        defLinks=["ETA-325-0.1-P"],
    ),
    R(
        "ETA-325-2",
        "325(2)",
        "325",
        "power",
        "the Minister",
        "The Minister may at any time assess a transferee in respect of any "
        "amount payable by reason of section 325, and sections 296 to 311 "
        "apply with necessary modifications." + DEBT,
        [
            "an amount is payable by a transferee by reason of section 325",
        ],
        "The Minister may at any time assess a transferee in respect of any "
        "amount payable by reason of this section, and the provisions of "
        "sections 296 to 311 apply, with such modifications as the "
        "circumstances require.",
    ),
    R(
        "ETA-325-3",
        "325(3)",
        "325",
        "definition",
        "the Act",
        "Where a transferor and transferee are jointly and severally, or "
        "solidarily, liable under subsection 325(1): (a) a payment by the "
        "transferee on account of the transferee's liability discharges "
        "their joint liability to the extent of the payment; and (b) a "
        "payment by the transferor on account of the transferor's liability "
        "discharges the transferee's liability only to the extent it reduces "
        "the transferor's liability below the transferee's subsection 325(1) "
        "joint liability." + DEBT,
        [
            "a transferor and transferee have become jointly and severally, or solidarily, liable by reason of subsection 325(1) in respect of part or all of the transferor's liability under Part IX",
        ],
        "If a transferor and transferee have, by reason of subsection (1), "
        "become jointly and severally, or solidarily, liable in respect of "
        "part or all of the liability of the transferor under this Part, the "
        "following rules apply: (a) a payment by the transferee on account of "
        "the transferee’s liability shall, to the extent of the payment, "
        "discharge their liability; and (b) a payment by the transferor on "
        "account of the transferor’s liability only discharges the "
        "transferee’s liability to the extent that the payment operates to "
        "reduce the transferor’s liability to an amount less than the amount "
        "in respect of which the transferee was, by subsection (1), made "
        "jointly and severally, or solidarily, liable.",
    ),
    R(
        "ETA-325-4",
        "325(4)",
        "325",
        "definition",
        "the Act",
        "Despite subsection 325(1), where an individual transfers property "
        "to a spouse or common-law partner under a decree, order or judgment "
        "of a competent tribunal or a written separation agreement while "
        "separated and living apart due to marriage or common-law partnership "
        "breakdown (ITA s. 248(1)), the property's fair market value at that "
        "time is deemed nil for paragraph 325(1)(d)." + DEBT,
        [
            "an individual transfers property to the individual's spouse or common-law partner under a decree, order or judgment of a competent tribunal or under a written separation agreement",
            "at the time of transfer, the individual and spouse or common-law partner were separated and living apart as a result of the breakdown of their marriage or common-law partnership (as defined in subsection 248(1) of the Income Tax Act)",
        ],
        "Despite subsection (1), if at any time an individual transfers "
        "property to the individual’s spouse or common-law partner under a "
        "decree, order or judgment of a competent tribunal or under a written "
        "separation agreement and, at that time, the individual and the "
        "individual’s spouse or common-law partner were separated and living "
        "apart as a result of the breakdown of their marriage or common-law "
        "partnership (as defined in subsection 248(1) of the Income Tax Act ), "
        "for the purposes of paragraph (1)(d), the fair market value at that "
        "time of the property so transferred is deemed to be nil,",
        overrides=[
            E(
                "notwithstanding",
                "325(1)",
                "Despite subsection (1)",
                "Overrides the general FMV valuation in s. 325(1)(d).",
            ),
            E(
                "deeming",
                "fair market value of property transferred on marriage or common-law partnership breakdown, deemed to be nil for paragraph 325(1)(d)",
                "the fair market value at that time of the property so transferred is deemed to be nil",
            ),
        ],
        defLinks=["ETA-325-0.1-P"],
    ),
    R(
        "ETA-325-4-S",
        "325(4)",
        "325",
        "saving",
        "the Act",
        "Nothing in subsection 325(4) limits the liability of the "
        "transferring individual under any provision of Part IX.",
        [],
        "but nothing in this subsection limits the liability of the "
        "individual under any provision of this Part.",
        overrides=[
            E(
                "exception",
                "the liability of the individual under any provision of this Part",
                "but nothing in this subsection limits the liability of the individual under any provision of this Part",
                "Saving clause preserving the transferring individual's own liability under Part IX.",
            ),
        ],
    ),
    R(
        "ETA-325-5A",
        "325(5)(a)",
        "325",
        "definition",
        "the Act",
        "For section 325, where a person transfers property as part of a "
        "transaction or series of transactions, the transferor is deemed not "
        "to deal at arm's length with the transferee at transfer time if they "
        "do not deal at arm's length at any time from immediately prior to "
        "immediately after the transaction or series and it is reasonable to "
        "conclude one purpose was avoiding section 325 joint liability." + DEBT,
        [
            "a person transfers property to another person as part of a transaction or series of transactions",
            "the transferor and transferee do not deal at arm's length at any time during the period beginning immediately prior to and ending immediately after the transaction or series of transactions",
            "it is reasonable to conclude that one of the purposes of undertaking or arranging the transaction or series of transactions is to avoid joint and several, or solidary, liability under section 325 for an amount payable or remittable under Part IX",
        ],
        "(a) the transferor is deemed to not be dealing at arm’s length with "
        "the transferee at the time of the transfer of the property if "
        "(i) the transferor and the transferee do not deal at arm’s length at "
        "any time during the period beginning immediately prior to the "
        "transaction or series of transactions and ending immediately after "
        "the transaction or series of transactions, and (ii) it is reasonable "
        "to conclude that one of the purposes of undertaking or arranging the "
        "transaction or series of transactions is to avoid joint and several, "
        "or solidary, liability of the transferee and the transferor under "
        "this section for an amount payable or remittable under this Part;",
        overrides=[
            E(
                "deeming",
                "transferor and transferee in an avoidance transaction or series, deemed not dealing at arm's length at the time of transfer",
                "the transferor is deemed to not be dealing at arm’s length with the transferee at the time of the transfer of the property",
            ),
        ],
        defLinks=["ETA-325-0.1-P", "ETA-325-0.1-T"],
    ),
    R(
        "ETA-325-5B",
        "325(5)(b)",
        "325",
        "definition",
        "the Act",
        "For section 325, where a person transfers property as part of a "
        "transaction or series of transactions, an amount the transferor is "
        "liable to pay or remit under Part IX (including, for greater "
        "certainty, a section 325 liability whether or not assessed under "
        "subsection 325(2)) is deemed to have become payable or remittable "
        "in the transfer reporting period if it is reasonable to conclude "
        "one purpose of the transfer is avoiding payment of a future Part IX "
        "amount." + DEBT,
        [
            "a person transfers property to another person as part of a transaction or series of transactions",
            "it is reasonable to conclude that one of the purposes of the transfer of the property is to avoid the payment of a future amount payable under Part IX by the transferor or transferee",
        ],
        "(b) an amount that the transferor is liable to pay or remit under "
        "this Part (including, for greater certainty, an amount that the "
        "transferor is liable to pay under this section, regardless of "
        "whether the Minister has made an assessment under subsection (2) in "
        "respect of that amount) is deemed to have become payable or "
        "remittable, as the case may be, in the reporting period of the "
        "transferor in which the property was transferred, if it is "
        "reasonable to conclude that one of the purposes of the transfer of "
        "the property is to avoid the payment of a future amount payable "
        "under this Part by the transferor or transferee; and",
        overrides=[
            E(
                "forGreaterCertainty",
                "325",
                "including, for greater certainty, an amount that the transferor is liable to pay under this section, regardless of whether the Minister has made an assessment under subsection (2) in respect of that amount",
                "Clarifies that unassessed s. 325 liabilities are included.",
            ),
            E(
                "deeming",
                "a future Part IX liability of the transferor, deemed payable or remittable in the reporting period in which the property was transferred",
                "is deemed to have become payable or remittable, as the case may be, in the reporting period of the transferor in which the property was transferred",
            ),
        ],
        defLinks=["ETA-325-0.1-P", "ETA-325-0.1-T"],
    ),
    R(
        "ETA-325-5C",
        "325(5)(c)",
        "325",
        "definition",
        "the Act",
        "For section 325, where a person transfers property as part of a "
        "transaction or series of transactions, element A in paragraph "
        "325(1)(d) is deemed the greater of (i) A without reference to "
        "paragraph 325(5)(c) and (ii) property FMV at transfer minus the "
        "lowest FMV during the transaction or series period of the "
        "consideration given by the transferee (excluding cancelled or "
        "extinguished unreplaced consideration) provided held by the "
        "transferor at that time." + DEBT,
        [
            "a person transfers property to another person as part of a transaction or series of transactions",
            "for element B in subparagraph (ii), the consideration is held by the transferor at the relevant lowest-value time and excludes any part cancelled or extinguished during the period without non-cancelled, non-extinguished property substituted",
        ],
        "(c) the amount determined for A in paragraph (1)(d) is deemed to be "
        "the greater of (i) the amount otherwise determined for A in "
        "paragraph (1)(d) without reference to this paragraph, and (ii) the "
        "amount determined by the formula A − B where A is the fair market "
        "value of the property at the time of the transfer, and B is the fair "
        "market value, at its lowest at any time during the period beginning "
        "immediately prior to the transaction or series of transactions and "
        "ending immediately after the transaction or series of transactions, "
        "of the consideration given by the transferee for the transfer of the "
        "property (other than any part of the consideration that is in a form "
        "that is cancelled or extinguished during that period and for which "
        "no property that is neither cancelled nor extinguished during that "
        "period is substituted) provided that the consideration is held by "
        "the transferor at that time.",
        overrides=[
            E(
                "deeming",
                "element A in paragraph 325(1)(d), deemed to be the greater of the standard value and property FMV less lowest-value consideration",
                "the amount determined for A in paragraph (1)(d) is deemed to be the greater of",
            ),
            E(
                "exception",
                "consideration cancelled or extinguished during the transaction or series period without non-cancelled substitution",
                "other than any part of the consideration that is in a form that is cancelled or extinguished during that period and for which no property that is neither cancelled nor extinguished during that period is substituted",
                "Excludes vanished consideration from reducing element A.",
            ),
        ],
        defLinks=["ETA-325-0.1-P", "ETA-325-0.1-T"],
    ),
]

COMBOS = [
    ("ETA-322-1", "any other provision of this Part", "notwithstanding"),
    ("ETA-322.1-12", "322.1(3)", "exception"),
    ("ETA-323-2", "323(1)", "exception"),
    ("ETA-323-3", "323(1)", "exception"),
    ("ETA-325-1.1", "325(4)", "subjectTo"),
    ("ETA-325-4", "325(1)", "notwithstanding"),
]

GOLDEN = [
    (
        "golden_321_322_seizure_and_leaving_canada",
        '(rule_ETA_321_1.kind == .power && '
        'rule_ETA_321_1.amounts.map (·.2) == [⟨30, 1⟩] && '
        'rule_ETA_321_5.kind == .exemption && '
        'edgeExists rules "ETA-321-5" "321" .exception && '
        'rule_ETA_322_1.kind == .power && '
        'edgeExists rules "ETA-322-1" "any other provision of this Part" .notwithstanding) = true',
    ),
    (
        "golden_322_1_jeopardy_authorization_and_review",
        '(rule_ETA_322_1_2.kind == .duty && '
        'rule_ETA_322_1_2.defLinks == ["ETA-322.1-1-J", "ETA-322.1-1-AP"] && '
        'rule_ETA_322_1_5.kind == .duty && '
        'rule_ETA_322_1_5.amounts.map (·.2) == [⟨72, 1⟩] && '
        'edgeExists rules "ETA-322.1-12" "322.1(3)" .exception && '
        'rule_ETA_322_1_14.kind == .prohibition) = true',
    ),
    (
        "golden_323_324_directors_and_unincorporated_bodies",
        '(rule_ETA_323_1.kind == .duty && '
        'rule_ETA_323_2.kind == .applicationGate && '
        'rule_ETA_323_2.amounts.map (·.2) == [⟨6, 1⟩] && '
        'rule_ETA_323_3.kind == .exemption && '
        'rule_ETA_323_5.kind == .prohibition && '
        'rule_ETA_323_5.amounts.map (·.2) == [⟨2, 1⟩] && '
        'rule_ETA_324_3.kind == .prohibition && '
        'rule_ETA_324_3.amounts.map (·.2) == [⟨2, 1⟩]) = true',
    ),
    (
        "golden_325_non_arms_length_transfer_and_anti_avoidance",
        '(rule_ETA_325_1.kind == .duty && '
        'rule_ETA_325_1.defLinks == ["ETA-325-0.1-P"] && '
        'rule_ETA_325_1.amounts.map (·.2) == [⟨18, 1⟩] && '
        'edgeExists rules "ETA-325-4" "325(1)" .notwithstanding && '
        'edgeExists rules "ETA-325-5B" "325" .forGreaterCertainty) = true',
    ),
]

NUMBER_WORDS = {2: "two", 6: "six", 10: "ten", 18: "eighteen", 30: "thirty"}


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


def render(rules, labels, definition_ids, path):
    lines = [
        "-- Generated by tools/rules_eta-admin-collection-liability.py from its encoded rule data. Do not edit by hand.",
        "-- Excise Tax Act (E-15): rules block eta-admin-collection-liability (ss. 321 to 325).",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        "namespace CaLaw.Rules.EtaAdminCollectionLiability",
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
                    f"      {{ kind := .{o['kind']}, target := {lean_str(o['target'])}, "
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, note := {lean_str(o['note'])} }},"
                )
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append("    formula := none,")
        amts = ", ".join(f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    for i, (rid, target, kind) in enumerate(COMBOS):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules "
            f"{lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.EtaAdminCollectionLiability")
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    cache = json.load(open(CACHE))
    inst = {i["chapter"]: i for i in cache["en-acts"]}[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer")
        text = texts.get(r["section"], "")
        if r["quote"] not in text:
            failures.append(f"{r['id']}: quote not verbatim in s. {r['section']}")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words not verbatim in s. {r['section']}")
            o["targetEncoded"] = o["kind"] != "deeming" and o["target"] in provisions
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: bad defLink {link}")
        for a in r["amounts"]:
            unit = a[0].rsplit(", ", 1)[-1]
            forms = [f"{a[1]:,} {unit}"]
            if a[1] in NUMBER_WORDS:
                forms.append(NUMBER_WORDS[a[1]] + " " + unit)
            if a[2] != 1 or not any(f in r["quote"] for f in forms):
                failures.append(f"{r['id']}: amount {a} not in quote")
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, SLICE)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
    total_edges = sum(len(r["overrides"]) for r in rules)
    enc = sum(1 for r in rules for o in r["overrides"] if o["targetEncoded"])
    print(
        f"{CHAPTER} eta-admin-collection-liability: {len(rules)} rules, {total_edges} override edges "
        f"({enc} encoded, {total_edges - enc} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, rendered EtaAdminCollectionLiability.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
