#!/usr/bin/env python3
# Drafter: Google Gemini (Antigravity, Gemini 4 Neon)
# Reader: Google Gemini (fresh isolated same-family second reading; same
# family as the drafter, so the reading stands as a second reading and
# earns no cross-family credit)
"""Rules block eta-admin-general: Excise Tax Act (E-15), Part IX,
Division VIII, Subdivision A (ss. 275 to 277.1): Minister's duty and
Commissioner's powers, appointment of officers, delegation and oaths
(s. 275); inquiries, hearing officer appointment, powers, punishment
certification limit, witness and subject rights (s. 276); regulation-
making powers and retroactive effect rules (s. 277); and new harmonized
value-added tax system definition, transition/flexibility/general
regulations, and conflict supremacy (s. 277.1). Split from
eta-imports-admin per Steward's decision on claim issue #883; claimed
whole as issue #1091 (untriggered: 4 sections, 19 rules, 15 closure
terms).

Statement hash: stmt-4f0fd5bf (the eta-imports-admin brief hash, from
claim issue #883, carried by its sibling sub-blocks).
Claim issue: #1091.

No provision computes a numeric formula from inputs; no rule carries a
typed formula (comparators, boundary, properties: not-applicable). The
twenty-four-hour notice period in s. 276(4) is recorded in `amounts`.
Prose conditions in `conditions` are recorded as marked debt under
Design Plan v2 until a later lift types them.

Definition closure (15 terms):
- Encoded in-block (1 definition rule + inline "provincial tax policy
  flexibility"): new harmonized value-added tax system (s. 277.1(1)).
- Relied on by reference outside this block (9): Minister, Commissioner,
  prescribed, Tax Court, participating province, residential complex,
  real property, basic tax content (s. 123(1)), and Inquiries Act
  ss. 4, 5, 11.
- Named gaps (4): for any purpose related to the administration or
  enforcement of this Part, prejudicial to the effective conduct of the
  inquiry, relieving effect only, ambiguous or deficient enactment.

Run: python3 tools/rules_eta-admin-general.py
Then: lake env lean CaLaw/Rules/EtaAdminGeneral.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminGeneral.lean")
JSON_OUT = os.path.join(ROOT, "results", "eta-admin-general-rules.json")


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
    # ===== Section 275 =====
    R(
        "ETA-275-1-A",
        "275(1)",
        "275",
        "duty",
        "the Minister",
        "The Minister shall administer and enforce Part IX of the Excise Tax "
        "Act (Minister defined in s. 123(1), outside this block).",
        [],
        "The Minister shall administer and enforce this Part and the "
        "Commissioner may exercise all the powers and perform the duties of "
        "the Minister under this Part.",
    ),
    R(
        "ETA-275-1-B",
        "275(1)",
        "275",
        "power",
        "the Commissioner",
        "The Commissioner may exercise all the powers and perform the duties "
        "of the Minister under Part IX (Commissioner and Minister defined in "
        "s. 123(1), outside this block).",
        [],
        "the Commissioner may exercise all the powers and perform the duties "
        "of the Minister under this Part.",
    ),
    R(
        "ETA-275-2",
        "275(2)",
        "275",
        "duty",
        "the appointing authority authorized by law",
        "Officers, agents and employees necessary to administer and enforce "
        "Part IX shall be appointed or employed in the manner authorized by "
        "law.",
        [],
        "Such officers, agents and employees as are necessary to administer "
        "and enforce this Part shall be appointed or employed in the manner "
        "authorized by law.",
    ),
    R(
        "ETA-275-3",
        "275(3)",
        "275",
        "power",
        "the Minister",
        "The Minister may authorize a designated officer or agent, or a "
        "class of officers or agents, to exercise powers or perform duties "
        "of the Minister under Part IX.",
        [],
        "The Minister may authorize a designated officer or agent or a class "
        "of officers or agents to exercise powers or perform duties of the "
        "Minister under this Part.",
    ),
    R(
        "ETA-275-4",
        "275(4)",
        "275",
        "power",
        "an officer or employee designated by the Minister",
        "An officer or employee employed in connection with administering or "
        "enforcing Part IX, if designated by the Minister, may administer "
        "oaths and take affidavits, declarations and affirmations for "
        "purposes of or incidental to Part IX or its regulations, with all "
        "powers of a commissioner for administering oaths or taking "
        "affidavits." + DEBT,
        [
            "the officer or employee is employed in connection with the administration or enforcement of Part IX",
            "the officer or employee is designated by the Minister for the purpose",
            "the oath, affidavit, declaration or affirmation is for purposes of or incidental to the administration or enforcement of Part IX or its regulations",
        ],
        "Any officer or employee employed in connection with the "
        "administration or enforcement of this Part, if designated by the "
        "Minister for the purpose, may administer oaths and take and receive "
        "affidavits, declarations and affirmations for the purposes of or "
        "incidental to the administration or enforcement of this Part or "
        "regulations made under this Part, and every officer or employee so "
        "designated has for those purposes all the powers of a commissioner "
        "for administering oaths or taking affidavits.",
    ),

    # ===== Section 276 =====
    R(
        "ETA-276-1",
        "276(1)",
        "276",
        "power",
        "the Minister",
        "For any purpose related to the administration or enforcement of "
        "Part IX, the Minister may authorize any person (whether or not a "
        "CRA officer) to make such inquiry as the Minister deems necessary "
        "regarding anything relating to the administration or enforcement of "
        "Part IX. For any purpose related to the administration or "
        "enforcement of this Part is a named gap." + DEBT,
        [
            "the authorization is for a purpose related to the administration or enforcement of Part IX",
            "the Minister deems the inquiry necessary with reference to anything relating to the administration or enforcement of Part IX",
        ],
        "The Minister may, for any purpose related to the administration or "
        "enforcement of this Part, authorize any person, whether or not the "
        "person is an officer of the Canada Revenue Agency, to make such "
        "inquiry as the Minister may deem necessary with reference to "
        "anything relating to the administration or enforcement of this Part.",
    ),
    R(
        "ETA-276-2",
        "276(2)",
        "276",
        "duty",
        "the Minister",
        "Where the Minister authorizes a person under subsection 276(1) to "
        "make an inquiry, the Minister shall forthwith apply to the Tax "
        "Court for an order appointing a hearing officer before whom the "
        "inquiry will be held." + DEBT,
        [
            "the Minister has authorized a person under subsection 276(1) to make an inquiry",
        ],
        "Where the Minister, under subsection (1), authorizes a person to "
        "make an inquiry, the Minister shall forthwith apply to the Tax "
        "Court for an order appointing a hearing officer before whom the "
        "inquiry will be held.",
    ),
    R(
        "ETA-276-3",
        "276(3)",
        "276",
        "power",
        "a hearing officer appointed under subsection 276(2)",
        "For an inquiry authorized under subsection 276(1), the hearing "
        "officer appointed under subsection 276(2) has all powers conferred "
        "on a commissioner by sections 4 and 5 of the Inquiries Act and "
        "conferrable under section 11 of that Act (Inquiries Act provisions "
        "outside this block)." + DEBT,
        [
            "an inquiry has been authorized under subsection 276(1)",
            "the hearing officer has been appointed under subsection 276(2) in relation to the inquiry",
        ],
        "For the purposes of an inquiry authorized under subsection (1), a "
        "hearing officer appointed under subsection (2) in relation thereto "
        "has all the powers conferred on a commissioner by sections 4 and 5 "
        "of the Inquiries Act and that may be conferred on a commissioner "
        "under section 11 of that Act.",
    ),
    R(
        "ETA-276-4-A",
        "276(4)",
        "276",
        "duty",
        "a hearing officer appointed under subsection 276(2)",
        "A hearing officer appointed under subsection 276(2) shall exercise "
        "Inquiries Act section 4 powers in relation to such persons as the "
        "person authorized to make the inquiry considers appropriate for its "
        "conduct." + DEBT,
        [
            "the hearing officer is appointed under subsection 276(2) in relation to an inquiry",
            "the person authorized to make the inquiry considers the exercise appropriate in relation to those persons for conducting the inquiry",
        ],
        "A hearing officer appointed under subsection (2) in relation to an "
        "inquiry shall exercise the powers conferred on a commissioner by "
        "section 4 of the Inquiries Act in relation to such persons as the "
        "person authorized to make the inquiry considers appropriate for the "
        "conduct thereof,",
    ),
    R(
        "ETA-276-4-B",
        "276(4)",
        "276",
        "prohibition",
        "a hearing officer appointed under subsection 276(2)",
        "A hearing officer shall not exercise the power to punish any person "
        "unless, on application by the hearing officer, a judge of a "
        "superior or county court certifies that the power may be exercised "
        "in the matter disclosed and the applicant gave the person twenty-"
        "four hours notice of the hearing (or such shorter notice as the "
        "judge considers reasonable)." + DEBT,
        [
            "no judge of a superior or county court has certified on application by the hearing officer that the punishment power may be exercised, or the applicant has not given twenty-four hours notice (or such shorter notice as the judge considers reasonable) to the person",
        ],
        "but the hearing officer shall not exercise the power to punish any "
        "person unless, on application by the hearing officer, a judge of a "
        "superior or county court certifies that the power may be exercised "
        "in the matter disclosed in the application and the applicant has "
        "given to the person in respect of whom the power is proposed to be "
        "exercised twenty-four hours notice of the hearing of the "
        "application, or such shorter notice as the judge considers "
        "reasonable.",
        overrides=[
            E(
                "exception",
                "276(3)",
                "but the hearing officer shall not exercise the power to punish any person unless",
                "Limits the Inquiries Act punishment power conferred via s. 276(3) to cases with judicial certification and 24-hour (or judge-shortened) notice.",
            ),
        ],
        amounts=[
            ("notice period before hearing on punishment-power certification, hours", 24, 1),
        ],
    ),
    R(
        "ETA-276-5",
        "276(5)",
        "276",
        "permission",
        "any person who gives evidence in an inquiry under subsection 276(1)",
        "A person giving evidence in an inquiry authorized under subsection "
        "276(1) is entitled to be represented by counsel and, on request to "
        "the Minister, to receive a transcript of that evidence." + DEBT,
        [
            "the person gives evidence in an inquiry authorized under subsection 276(1)",
            "for a transcript, the person makes a request to the Minister",
        ],
        "Any person who gives evidence in an inquiry authorized under "
        "subsection (1) is entitled to be represented by counsel and, on "
        "request made by the person to the Minister, to receive a transcript "
        "of that evidence.",
    ),
    R(
        "ETA-276-6",
        "276(6)",
        "276",
        "permission",
        "any person whose affairs are investigated in an inquiry under subsection 276(1)",
        "A person whose affairs are investigated in a subsection 276(1) "
        "inquiry is entitled to be present and represented by counsel "
        "throughout, unless the hearing officer appointed under subsection "
        "276(2), on application by the Minister or a witness, orders "
        "otherwise for all or part of the inquiry on the ground that their "
        "or counsel's presence would be prejudicial to the effective conduct "
        "of the inquiry. Prejudicial to effective conduct is a named gap."
        + DEBT,
        [
            "the person's affairs are investigated in an inquiry authorized under subsection 276(1)",
            "the hearing officer has not ordered otherwise on application by the Minister or a person giving evidence on the ground that presence of the person and/or counsel would be prejudicial to the effective conduct of the inquiry",
        ],
        "Any person whose affairs are investigated in the course of an "
        "inquiry authorized under subsection (1) is entitled to be present "
        "and to be represented by counsel throughout the inquiry unless the "
        "hearing officer appointed under subsection (2), on application by "
        "the Minister or a person giving evidence, orders otherwise in "
        "relation to the whole or any part of the inquiry, on the ground "
        "that the presence of the person and the person’s counsel, or either "
        "of them, would be prejudicial to the effective conduct of the "
        "inquiry.",
    ),

    # ===== Section 277 =====
    R(
        "ETA-277-1",
        "277(1)",
        "277",
        "power",
        "the Governor in Council",
        "The Governor in Council may make regulations (a) prescribing "
        "prescribed/regulated matters under Part IX, (b) requiring "
        "information returns, (c) requiring persons to provide any "
        "information (including name, address and registration number) to "
        "return filers, (d) requiring Social Insurance "
        "Numbers for the Minister, (e) requiring copies of returns to "
        "subjects, (f) providing for set-off/deduction of Part IX "
        "indebtedness from federal Crown salary or wages, and (g) generally "
        "to carry out the purposes and provisions of Part IX.",
        [],
        "The Governor in Council may make regulations (a) prescribing "
        "anything that, by this Part, is to be prescribed or is to be "
        "determined or regulated by regulation; (b) requiring any class of "
        "persons to make returns respecting any class of information "
        "required in connection with the administration of this Part; (c) "
        "requiring any person to provide any information, including the "
        "person’s name, address and registration number, to any class of "
        "persons required to make a return containing that information; (d) "
        "requiring any person to provide the Minister with the person’s "
        "Social Insurance Number; (e) requiring a person who is, by a "
        "regulation made under paragraph (b), required to make a return to "
        "supply a copy of the return or of a prescribed part thereof to the "
        "person to whom the return or part relates; (f) providing for the "
        "retention by way of deduction or set-off of the amount of a "
        "person’s indebtedness under this Part out of any amount or amounts "
        "that may be or become payable by Her Majesty in right of Canada to "
        "the person in respect of salary or wages; and (g) generally to "
        "carry out the purposes and provisions of this Part.",
    ),
    R(
        "ETA-277-2",
        "277(2)",
        "277",
        "applicationGate",
        "the Act",
        "A regulation made under Part IX takes effect from its publication "
        "date in the Canada Gazette (or a later specified date), unless it "
        "provides otherwise and (a) has a relieving effect only, (b) "
        "corrects an ambiguous or deficient enactment contrary to the "
        "objects of Part IX or its regulations, (c) is consequential on a "
        "prior-applicable amendment to Part IX, or (d) gives effect to a "
        "budgetary or other public announcement (in which case it cannot "
        "take effect before the announcement date unless (a), (b) or (c) "
        "applies). Relieving effect only and ambiguous or deficient "
        "enactment are named gaps." + DEBT,
        [
            "for retroactive effect before Canada Gazette publication, the regulation provides otherwise and satisfies paragraph (a), (b), (c) or (d)",
            "where only paragraph (d) applies, the effective date is not before the date the budgetary or other public announcement was made",
        ],
        "A regulation made under this Part shall have effect from the date "
        "it is published in the Canada Gazette or at such time thereafter as "
        "may be specified in the regulation, unless the regulation provides "
        "otherwise and (a) has a relieving effect only; (b) corrects an "
        "ambiguous or deficient enactment that was not in accordance with "
        "the objects of this Part or the regulations made under this Part; "
        "(c) is consequential on an amendment to this Part that is "
        "applicable before the date the regulation is published in the "
        "Canada Gazette ; or (d) gives effect to a budgetary or other public "
        "announcement, in which case the regulation shall not, except where "
        "paragraph (a), (b) or (c) applies, have effect before the date the "
        "announcement was made.",
    ),

    # ===== Section 277.1 =====
    R(
        "ETA-277.1-1",
        "277.1(1)",
        "277.1",
        "definition",
        "the Act",
        "For section 277.1, new harmonized value-added tax system means the "
        "system under Part IX and Schedules V to X for payment, collection "
        "and remittance of tax under s. 165(2), s. 212.1, s. 218.1 and "
        "ss. 220.05 to 220.08 (and amounts on account of that tax), together "
        "with Part IX provisions relating to that tax or to input tax "
        "credits, rebates or refunds in respect of it.",
        [],
        "In this section, new harmonized value-added tax system means the "
        "system under this Part and Schedules V to X providing for the "
        "payment, collection and remittance of tax imposed under any of "
        "subsection 165(2) and sections 212.1, 218.1 and 220.05 to 220.08 "
        "and of amounts paid as or on account of that tax and the provisions "
        "of this Part relating to tax under those provisions or to input tax "
        "credits, rebates or refunds in respect of any such tax, or any such "
        "amounts, paid or deemed to be paid.",
    ),
    R(
        "ETA-277.1-2",
        "277.1(2)",
        "277.1",
        "power",
        "the Governor in Council",
        "In relation to a province's transition to the new harmonized "
        "value-added tax system, the Governor in Council may make "
        "regulations (a) prescribing application, instalment (s. 237), "
        "earlier election/revocation, and deeming rules, (b) requiring real "
        "property supply disclosures and prescribing tax consequences and "
        "penalties, (c) deeming tax collected/paid on residential complex "
        "sales, (d) requiring specified real property recipients to report "
        "s. 165(2) tax, (e) prescribing compliance and anti-avoidance "
        "measures, and (f) generally effecting transition and "
        "implementation.",
        [],
        "The Governor in Council may make regulations, in relation to the "
        "transition by a province to the new harmonized value-added tax "
        "system, (a) prescribing rules in respect of whether, how and when "
        "that system applies and rules in respect of other aspects relating "
        "to the application of that system in relation to the province, "
        "including (i) rules that apply for the purpose of determining the "
        "amount of instalment payments under section 237, (ii) circumstances "
        "in which an election under this Part may be made or revoked at an "
        "earlier time than would otherwise be permitted under this Part, and "
        "(iii) rules deeming, in specified circumstances and for specified "
        "purposes, the status of anything to be different than what it would "
        "otherwise be, including when tax or consideration became due or was "
        "paid or collected, when property was delivered or made available, "
        "when a service was performed and when tax is required to be "
        "reported and accounted for; (b) respecting information that must be "
        "included by a specified person in a written agreement or other "
        "document in respect of a specified supply of real property and "
        "prescribing tax consequences in respect of such a supply, and "
        "penalties, for failing to do so or for providing incorrect "
        "information; (c) deeming, in specified circumstances, a specified "
        "person to have collected a specified amount of tax, or to have paid "
        "a specified amount of tax, for specified purposes, as a consequence "
        "of making a supply by way of sale in respect of a residential "
        "complex; (d) prescribing rules under which a person of a specified "
        "class that is the recipient of a specified supply in respect of "
        "real property is required to report and account for tax that is "
        "payable under subsection 165(2) in respect of that supply; (e) "
        "prescribing compliance measures, including anti-avoidance rules; "
        "and (f) generally to effect the transition to, and implementation "
        "of, that system in relation to the province.",
        defLinks=["ETA-277.1-1"],
    ),
    R(
        "ETA-277.1-3",
        "277.1(3)",
        "277.1",
        "power",
        "the Governor in Council",
        "The Governor in Council may make regulations (a) prescribing "
        "application, instalment (s. 237), earlier election/revocation, and "
        "deeming rules for provincial tax policy flexibility (changes in "
        "participating-province tax rates or other parameters affecting the "
        "new harmonized value-added tax system), (b) specifying conditions "
        "for prescribed-manner amounts under that system, (c)-(d) providing "
        "for and setting conditions on rebates, refunds, adjustments or "
        "credits relating to provincial tax policy flexibility, (e) "
        "prescribing amounts, rates, exclusions and non-payment "
        "circumstances for rebates, refunds, adjustments or credits relating "
        "to or affected by that system, (f) amending the s. 123(1) "
        "definition of basic tax content for provincial tax policy "
        "flexibility or adding a province to that system, and (g) "
        "prescribing compliance and anti-avoidance measures for provincial "
        "tax policy flexibility.",
        [],
        "The Governor in Council may make regulations (a) prescribing rules "
        "in respect of whether, how and when a change in the tax rate for a "
        "participating province applies and rules in respect of a change to "
        "another parameter affecting the application of the new harmonized "
        "value-added tax system in relation to a participating province (in "
        "this subsection any such change in the tax rate or to another "
        "parameter is referred to as the “provincial tax policy "
        "flexibility”), including (i) rules that apply for the purpose of "
        "determining the amount of instalment payments under section 237, "
        "(ii) circumstances in which an election under this Part may be made "
        "or revoked at an earlier time than would otherwise be permitted "
        "under this Part, and (iii) rules deeming, in specified "
        "circumstances and for specified purposes, the status of anything to "
        "be different than what it would otherwise be, including when tax or "
        "consideration became due or was paid or collected, when property "
        "was delivered or made available, when a service was performed and "
        "when tax is required to be reported and accounted for; (b) if an "
        "amount is to be determined in prescribed manner in relation to the "
        "new harmonized value-added tax system, specifying the circumstances "
        "or conditions under which the manner applies; (c) providing for "
        "rebates, refunds, adjustments or credits relating to the provincial "
        "tax policy flexibility; (d) specifying circumstances and any terms "
        "or conditions that must be met for the payment of rebates in "
        "respect of the provincial tax policy flexibility; (e) prescribing "
        "amounts and rates to be used to determine any rebate, refund, "
        "adjustment or credit that relates to, or is affected by, the new "
        "harmonized value-added tax system, excluding amounts that would "
        "otherwise be included in determining any such rebate, refund, "
        "adjustment or credit, and specifying circumstances under which any "
        "such rebate, refund, adjustment or credit shall not be paid or "
        "made; (f) amending the definition basic tax content in subsection "
        "123(1) to take into account the provincial tax policy flexibility "
        "or the addition of a province to the new harmonized value-added tax "
        "system; and (g) prescribing compliance measures, including "
        "anti-avoidance rules, in respect of the provincial tax policy "
        "flexibility.",
        defLinks=["ETA-277.1-1"],
    ),
    R(
        "ETA-277.1-4",
        "277.1(4)",
        "277.1",
        "power",
        "the Governor in Council",
        "To facilitate implementation, application, administration and "
        "enforcement of the new harmonized value-added tax system or "
        "provincial transition to it, the Governor in Council may make "
        "regulations (a) adapting or modifying Part IX, Schedules V to X or "
        "regulations, (b) defining terms for that system, and (c) providing "
        "that a provision or part of a provision does not apply to that "
        "system.",
        [],
        "For the purpose of facilitating the implementation, application, "
        "administration and enforcement of the new harmonized value-added "
        "tax system or the transition by a province to the new harmonized "
        "value-added tax system, the Governor in Council may make "
        "regulations (a) adapting any provision of this Part, of Schedules V "
        "to X or of the regulations made under this Part to the new "
        "harmonized value-added tax system or modifying any provision of "
        "this Part, Schedules V to X or those regulations to adapt it to the "
        "new harmonized value-added tax system; (b) defining, for the "
        "purposes of this Part, Schedules V to X or the regulations made "
        "under this Part, or any provision of this Part, Schedules V to X or "
        "those regulations, in its application to the new harmonized "
        "value-added tax system, words or expressions used in this Part, "
        "Schedules V to X or those regulations including words or "
        "expressions defined in a provision of this Part, Schedules V to X "
        "or those regulations; and (c) providing that a provision of this "
        "Part, of Schedules V to X or of the regulations made under this "
        "Part, or a part of such a provision, does not apply to the new "
        "harmonized value-added tax system.",
        defLinks=["ETA-277.1-1"],
    ),
    R(
        "ETA-277.1-5",
        "277.1(5)",
        "277.1",
        "applicationGate",
        "the Act",
        "If a Part IX regulation respecting the new harmonized value-added "
        "tax system states that it applies despite any provision of Part IX, "
        "the regulation prevails over Part IX to the extent of any conflict."
        + DEBT,
        [
            "the regulation is made under Part IX in respect of the new harmonized value-added tax system",
            "the regulation states that it applies despite any provision of Part IX",
            "there is a conflict between the regulation and Part IX",
        ],
        "If a regulation made under this Part in respect of the new "
        "harmonized value-added tax system states that it applies despite "
        "any provision of this Part, in the event of a conflict between the "
        "regulation and this Part, the regulation prevails to the extent of "
        "the conflict.",
        overrides=[
            E(
                "notwithstanding",
                "any provision of Part IX",
                "despite any provision of this Part",
                "Grants overriding supremacy to a harmonized-VAT regulation that expressly declares it applies despite Part IX, to the extent of conflict.",
            ),
        ],
        defLinks=["ETA-277.1-1"],
    ),
]

COMBOS = [
    ("ETA-276-4-B", "276(3)", "exception"),
    ("ETA-277.1-5", "any provision of Part IX", "notwithstanding"),
]

GOLDEN = [
    (
        "golden_275_1_minister_and_commissioner",
        '(rule_ETA_275_1_A.kind == .duty && rule_ETA_275_1_B.kind == .power) = true',
    ),
    (
        "golden_276_4_punishment_bar_and_notice",
        '(rule_ETA_276_3.kind == .power && '
        'rule_ETA_276_4_B.kind == .prohibition && '
        'edgeExists rules "ETA-276-4-B" "276(3)" .exception && '
        'rule_ETA_276_4_B.amounts.map (·.2) == [⟨24, 1⟩]) = true',
    ),
    (
        "golden_277_1_hvat_definition_and_conflict",
        '(rule_ETA_277_1_1.kind == .definition && '
        'rule_ETA_277_1_5.kind == .applicationGate && '
        'rule_ETA_277_1_5.defLinks == ["ETA-277.1-1"] && '
        'edgeExists rules "ETA-277.1-5" "any provision of Part IX" .notwithstanding) = true',
    ),
]

NUMBER_WORDS = {24: "twenty-four"}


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
        "-- Generated by tools/rules_eta-admin-general.py from its encoded rule data. Do not edit by hand.",
        "-- Excise Tax Act (E-15): rules block eta-admin-general (ss. 275 to 277.1).",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        "namespace CaLaw.Rules.EtaAdminGeneral",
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
    lines.append("end CaLaw.Rules.EtaAdminGeneral")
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
        f"{CHAPTER} eta-admin-general: {len(rules)} rules, {total_edges} override edges "
        f"({enc} encoded, {total_edges - enc} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, rendered EtaAdminGeneral.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
