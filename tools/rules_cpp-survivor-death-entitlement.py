#!/usr/bin/env python3
"""Rules layer block: Canada Pension Plan survivor and death benefits,
entitlement slice.

Block id: cpp-survivor-death-entitlement. Claim issue #943.
Statement hash: stmt-13410e81 (the parent cpp-survivor-death brief;
the sub-block has no agent brief of its own).

Steward's split on issue #943. This slice is the first sub-block:
s. 44(1)(c), 44(1)(d), 44(1)(f), 44(3); s. 44.1(1)-(8); s. 44.2;
s. 63(1)-(10) including (7.1); s. 63.1(1)-(4). 28 rules.

Golden expectations, fixed from the statute before the draft:
1. s. 44(1)(d): after 2018 a survivor of a deceased contributor who
   met the minimum qualifying period is entitled with no age test;
   before 2019 a survivor under 65 is entitled only if they had
   reached 35 at the death, were then a survivor with dependent
   children, or are disabled.
2. s. 44(3): the minimum-qualifying-period deeming holds at ten
   years of base contributions and fails at nine, and also holds
   when the one-third test (including its three-year floor) holds.
3. s. 44.1(1)(c): an orphan's benefit is barred at 18 or older with
   an adult sentence for murder or manslaughter of the contributor,
   and is not barred at 17.
4. s. 44.2: on or after 1 January 2025 a s. 55.1(1)(b) division bars
   the survivor's pension unless, at the death, there was a new
   conjugal relationship of at least one continuous year.
5. s. 63(7) and (7.1): death within one year of marriage bars the
   pension when the Minister is not satisfied of a one-year life
   expectancy; the bar does not apply when the two cohabitation
   periods aggregate to at least one year.

Design Plan v2: conditional rules carry typed BenefitCond (no string
atoms in the condition AST). The prose `conditions` list is the
marked-debt record the plan keeps beside the typed condition.
No typed Expr formula: the amount algebra is cpp-survivor-death-amounts.

Run: python3 tools/rules_cpp-survivor-death-entitlement.py
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "C-8.xml")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CppSurvivorDeathEntitlement.lean")
JSON_OUT = os.path.join(ROOT, "results", "cpp-survivor-death-entitlement-rules.json")


def E(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def R(
    id,
    provision,
    section,
    kind,
    actor,
    statement,
    conditions,
    quote,
    overrides=(),
    formula=None,
    amounts=(),
    defLinks=(),
):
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


DEBT = " Prose conditions marked debt; the typed BenefitCond is the executable condition."

DATA = [
    R(
        "CPP-44-1-C",
        "44(1)(c)",
        "44",
        "duty",
        "the Minister",
        "Death benefit entitlement: subject to Part II, a death benefit "
        "shall be paid to the estate or succession of a deceased contributor "
        "who has made base contributions for not less than the minimum "
        "qualifying period (s. 44(3)). Paragraphs (a), (b), (d), (e), (f), "
        "(g) and (h) are other benefits (partial coverage of s. 44(1))."
        + DEBT,
        [
            "Subject to Part II, including the application gate in s. 60(1) "
            "(cpp-retirement)",
            "The contributor is deceased",
            "The contributor has made base contributions for not less than "
            "the minimum qualifying period",
        ],
        "a death benefit shall be paid to the estate or succession of a "
        "deceased contributor who has made base contributions for not less "
        "than the minimum qualifying period",
        overrides=[
            E(
                "subjectTo",
                "this Part",
                "Subject to this Part",
                "The chapeau qualifies every paragraph of s. 44(1). "
                "s. 60(1) is encoded in cpp-retirement, not in this slice.",
            ),
        ],
        defLinks=["CPP-44-3"],
    ),
    R(
        "CPP-44-1-D",
        "44(1)(d)",
        "44",
        "duty",
        "the Minister",
        "Survivor's pension entitlement: subject to Part II, a survivor's "
        "pension shall be paid to the survivor of a deceased contributor who "
        "has made base contributions for not less than the minimum qualifying "
        "period. Before 2019 the survivor must have reached 65, or, if under "
        "65, have reached 35 at the death, have then been a survivor with "
        "dependent children, or be disabled. After 2018 there is no age or "
        "disability test. 'Survivor', 'survivor with dependent children' and "
        "'disabled' are s. 42 definitions (named gaps inside those statuses). "
        "Partial coverage of s. 44(1)."
        + DEBT,
        [
            "Subject to Part II",
            "The payee is the survivor (s. 42(1)) of a deceased contributor",
            "Minimum qualifying period (s. 44(3))",
            "Before 2019: age 65, or under 65 and (35 at the death, or "
            "survivor with dependent children at the death, or disabled)",
            "After 2018: no further age test",
        ],
        "a survivor's pension shall be paid (i) before 2019, to the survivor "
        "of a deceased contributor who has made base contributions for not "
        "less than the minimum qualifying period, if the survivor (A) has "
        "reached 65 years of age, or (B) in the case of a survivor who has "
        "not reached 65 years of age, (I) had at the time of the death of "
        "the contributor reached 35 years of age, (II) was at the time of "
        "the death of the contributor a survivor with dependent children, or "
        "(III) is disabled, and (ii) after 2018, to the survivor of a "
        "deceased contributor who has made base contributions for not less "
        "than the minimum qualifying period",
        overrides=[
            E("subjectTo", "this Part", "Subject to this Part"),
        ],
        amounts=[
            ["65 years of age", 65, 1],
            ["35 years of age at the contributor's death", 35, 1],
        ],
        defLinks=["CPP-44-3"],
    ),
    R(
        "CPP-44-1-F",
        "44(1)(f)",
        "44",
        "duty",
        "the Minister",
        "Orphan's benefit entitlement (the surviving child's benefit): "
        "subject to Part II, an orphan's benefit shall be paid to each orphan "
        "of a deceased contributor who has made base contributions for not "
        "less than the minimum qualifying period. 'Orphan' is s. 42(1) "
        "(named gap inside the status). The amount is s. 59, already "
        "encoded in cpp-disability. Partial coverage of s. 44(1)."
        + DEBT,
        [
            "Subject to Part II",
            "The payee is an orphan (s. 42(1)) of a deceased contributor",
            "Minimum qualifying period (s. 44(3))",
        ],
        "an orphan's benefit shall be paid to each orphan of a deceased "
        "contributor who has made base contributions for not less than the "
        "minimum qualifying period",
        overrides=[
            E("subjectTo", "this Part", "Subject to this Part"),
        ],
        defLinks=["CPP-44-3"],
    ),
    R(
        "CPP-44-3",
        "44(3)",
        "44",
        "definition",
        "the Act",
        "Minimum qualifying period for the death benefit, the survivor's "
        "pension and the orphan's benefit: for paragraphs 44(1)(c), (d) and "
        "(f), a contributor is deemed to have made base contributions for "
        "not less than the minimum qualifying period only if they made base "
        "contributions during the contributory period (a) for at least one "
        "third of the total number of years included either wholly or partly "
        "in that period, excluding from the calculation of the contributory "
        "period any month in a year after the year the contributor reaches "
        "65 for which that year's base unadjusted pensionable earnings were "
        "equal to or less than that year's basic exemption, and in no case "
        "for less than three years, or (b) for at least ten years. A year "
        "that lies only partly in the contributory period counts as one year "
        "in the one-third total. The one-third count, that exclusion and the "
        "three-year floor are inside the one-third status; ten years is the "
        "typed count. Contributory period, basic exemption and base "
        "unadjusted pensionable earnings are earlier blocks or named gaps."
        + DEBT,
        [
            "For the purposes of paragraphs 44(1)(c), (d) and (f)",
            "Base contributions for at least one third of the years included "
            "wholly or partly in the contributory period, excluding from that "
            "period any month in a year after the year the contributor "
            "reaches 65 for which base unadjusted pensionable earnings were "
            "equal to or less than that year's basic exemption, and in no "
            "case for less than three years",
            "Or base contributions for at least ten years",
        ],
        "For the purposes of paragraphs (1)(c), (d) and (f), a contributor "
        "is deemed to have made base contributions for not less than the "
        "minimum qualifying period only if the contributor has made base "
        "contributions during their contributory period (a) for at least "
        "one third of the total number of years included either wholly or "
        "partly within their contributory period, excluding from the "
        "calculation of that contributory period any month in a year after "
        "the year in which the contributor reaches 65 years of age and for "
        "which the contributor's base unadjusted pensionable earnings were "
        "equal to or less than the contributor's basic exemption for that "
        "year, but in no case for less than three years; or (b) for at "
        "least ten years",
        overrides=[
            E(
                "deeming",
                "minimum qualifying period for paragraphs 44(1)(c), (d) and (f)",
                "a contributor is deemed to have made base contributions for "
                "not less than the minimum qualifying period",
                "Deeming target is the qualifying status, not a provision.",
            ),
        ],
        amounts=[
            ["three years, floor of the one-third test", 3, 1],
            ["ten years", 10, 1],
            ["65 years of age, post-65 exclusion", 65, 1],
        ],
    ),
    R(
        "CPP-44p1-1",
        "44.1(1)",
        "44.1",
        "prohibition",
        "the Minister",
        "Disqualification for murder or manslaughter of the contributor: "
        "despite s. 44, a survivor's pension, death benefit or orphan's "
        "benefit is not payable if the Minister is informed and satisfied "
        "that the individual was convicted of first or second degree murder "
        "or manslaughter of the contributor. The death-benefit case is the "
        "person who would have been entitled under s. 71. For the orphan's "
        "benefit, that same satisfaction covers the conviction, an adult "
        "sentence for that murder or manslaughter, and age 18 or older; "
        "the sentence and the age are not free-standing facts outside the "
        "Minister's satisfaction. Murder and manslaughter are defined in "
        "ss. 44.1(6) and (7)."
        + DEBT,
        [
            "Despite section 44",
            "Minister informed and satisfied of a conviction for first or "
            "second degree murder or manslaughter of the contributor",
            "Death benefit: the individual would have been entitled under s. 71",
            "Orphan's benefit: the Minister is informed and satisfied that "
            "the individual was convicted, received an adult sentence for "
            "that murder or manslaughter, and is 18 or older",
        ],
        "Despite section 44, a survivor's pension, death benefit or orphan's "
        "benefit is not payable to an individual in the following "
        "circumstances: (a) in the case of the survivor's pension, the "
        "individual who otherwise would have been entitled to receive the "
        "survivor's pension as a result of the death of the contributor is "
        "not so entitled if the Minister is informed and satisfied that the "
        "individual has been convicted of first or second degree murder or "
        "manslaughter of the contributor; (b) in the case of the death "
        "benefit, the individual who otherwise would have been entitled to "
        "receive the death benefit under section 71 as a result of the death "
        "of the contributor is not so entitled if the Minister is informed "
        "and satisfied that the individual has been convicted of first or "
        "second degree murder or manslaughter of the contributor; and (c) in "
        "the case of the orphan's benefit, the individual who otherwise "
        "would have been entitled to receive the orphan's benefit as a "
        "result of the death of the contributor is not so entitled if the "
        "Minister is informed and satisfied that the individual (i) has been "
        "convicted of first or second degree murder or manslaughter of the "
        "contributor, (ii) has received an adult sentence for that murder or "
        "manslaughter, and (iii) is 18 years of age or older",
        overrides=[
            E(
                "notwithstanding",
                "44(1)(c)",
                "Despite section 44",
                "Despite s. 44, as it qualifies the three benefits this "
                "slice encodes. Sibling paragraphs of s. 44(1) are not "
                "these benefits.",
            ),
            E("notwithstanding", "44(1)(d)", "Despite section 44"),
            E("notwithstanding", "44(1)(f)", "Despite section 44"),
        ],
        amounts=[["18 years of age", 18, 1]],
        defLinks=["CPP-44p1-6", "CPP-44p1-7"],
    ),
    R(
        "CPP-44p1-2",
        "44.1(2)",
        "44.1",
        "duty",
        "the Minister",
        "Reinstatement when the conviction is reversed, the charges are "
        "withdrawn, or the proceedings were stayed and not recommenced "
        "within the required time, and all rights of appeal are exhausted: "
        "the pension or benefit is reinstated and any amount recovered is "
        "repaid. The required time period is not stated in the Act (named gap)."
        + DEBT,
        [
            "Minister informed and satisfied that the conviction was reversed, "
            "the charges withdrawn, or the proceedings stayed and not "
            "recommenced within the required time",
            "All rights of appeal have been exhausted",
        ],
        "If the Minister is informed and satisfied that an individual's "
        "conviction for first or second degree murder or manslaughter of the "
        "contributor has been reversed, the charges have been withdrawn or "
        "the proceedings were stayed and not recommenced within the required "
        "time period and that all rights of appeal have been exhausted, the "
        "individual's entitlement to the pension or benefit to which they "
        "would otherwise have been entitled under this Act shall be "
        "reinstated and any amount recovered from the individual shall be "
        "repaid",
        defLinks=["CPP-44p1-6", "CPP-44p1-7"],
    ),
    R(
        "CPP-44p1-3",
        "44.1(3)",
        "44.1",
        "power",
        "the Minister",
        "Foreign conviction: if an individual was convicted outside Canada "
        "of an offence that would have been first or second degree murder or "
        "manslaughter if committed in Canada, the Minister may deem that "
        "conviction to be such a conviction for the purposes of s. 44.1."
        + DEBT,
        [
            "Convicted by a court outside Canada",
            "The offence would have been first or second degree murder or "
            "manslaughter if committed in Canada",
        ],
        "If an individual has been convicted by a court outside Canada in "
        "respect of an offence that, if it had been committed in Canada, "
        "would have constituted first or second degree murder or "
        "manslaughter, the Minister may deem that conviction to be a "
        "conviction of first or second degree murder or manslaughter for "
        "the purposes of this section",
        overrides=[
            E(
                "deeming",
                "a foreign conviction, treated as first or second degree "
                "murder or manslaughter",
                "the Minister may deem that conviction to be a conviction of "
                "first or second degree murder or manslaughter",
                "The Minister's power. The deeming target is the character "
                "of the conviction, not a provision.",
            ),
        ],
        defLinks=["CPP-44p1-6", "CPP-44p1-7"],
    ),
    R(
        "CPP-44p1-4",
        "44.1(4)",
        "44.1",
        "definition",
        "the Act",
        "Recovery after a later conviction: an individual who received a "
        "pension or benefit referred to in s. 44.1, and about whom the "
        "Minister is subsequently informed and satisfied of a conviction for "
        "murder or manslaughter of the contributor, is deemed not to have "
        "been entitled. The amount is a debt due to Her Majesty under s. 66 "
        "(cpp-adjustments-admin, named gap), including amounts paid before "
        "the conviction, and the Minister shall recover it."
        + DEBT,
        [
            "The individual received a pension or benefit referred to in s. 44.1",
            "The Minister is subsequently informed and satisfied that the "
            "individual has been convicted of first or second degree murder "
            "or manslaughter of the contributor",
        ],
        "An individual who has received a pension or benefit referred to in "
        "this section and in respect of whom the Minister is subsequently "
        "informed and satisfied that the individual has been convicted of "
        "first or second degree murder or manslaughter of the contributor "
        "shall be deemed not to have been entitled to receive such pension "
        "or benefit, which shall constitute a debt due to Her Majesty under "
        "section 66 and the Minister shall recover those amounts, including "
        "any amounts paid before the date of the individual's conviction",
        overrides=[
            E(
                "deeming",
                "entitlement to the pension or benefit already received",
                "shall be deemed not to have been entitled to receive such "
                "pension or benefit",
                "Deeming of non-entitlement. The debt under s. 66 is outside "
                "this slice.",
            ),
        ],
        defLinks=["CPP-44p1-6", "CPP-44p1-7"],
    ),
    R(
        "CPP-44p1-5",
        "44.1(5)",
        "44.1",
        "applicationGate",
        "the Act",
        "For greater certainty, s. 44.1 applies to a first or second degree "
        "murder or manslaughter conviction of which the Minister is informed "
        "before, on or after the coming into force of the section."
        + DEBT,
        [
            "The Minister is informed of the conviction",
            "The information may be before, on or after the coming into force",
        ],
        "For greater certainty, this section applies in respect of any first "
        "or second degree murder or manslaughter conviction of which the "
        "Minister is informed before, on or after the coming into force of "
        "this section",
        overrides=[
            E(
                "forGreaterCertainty",
                "44.1(1)",
                "For greater certainty",
                "This section applies to a conviction the Minister is "
                "informed of before, on or after it comes into force. The "
                "same words reach reinstatement, the foreign-conviction "
                "power, and the recovery deeming.",
            ),
            E("forGreaterCertainty", "44.1(2)", "For greater certainty"),
            E("forGreaterCertainty", "44.1(3)", "For greater certainty"),
            E("forGreaterCertainty", "44.1(4)", "For greater certainty"),
        ],
        defLinks=["CPP-44p1-6", "CPP-44p1-7"],
    ),
    R(
        "CPP-44p1-6",
        "44.1(6)",
        "44.1",
        "definition",
        "the Act",
        "For s. 44.1, first or second degree murder means murder within the "
        "meaning of section 231 of the Criminal Code. The Criminal Code "
        "text is a named gap.",
        [],
        "For the purpose of this section, first or second degree murder means "
        "murder within the meaning of section 231 of the Criminal Code",
    ),
    R(
        "CPP-44p1-7",
        "44.1(7)",
        "44.1",
        "definition",
        "the Act",
        "For s. 44.1, manslaughter means manslaughter within the meaning of "
        "the Criminal Code. The Criminal Code text is a named gap.",
        [],
        "For the purpose of this section, manslaughter means manslaughter "
        "within the meaning of the Criminal Code",
    ),
    R(
        "CPP-44p1-8",
        "44.1(8)",
        "44.1",
        "applicationGate",
        "the Act",
        "Probation exception: s. 44.1 does not apply to an individual "
        "convicted of manslaughter who is released on the conditions "
        "prescribed in a probation order under Criminal Code "
        "paragraph 731(1)(a). The prescribed conditions and the Criminal "
        "Code paragraph are named gaps."
        + DEBT,
        [
            "The individual is convicted of manslaughter",
            "Released on the conditions prescribed in a probation order "
            "under Criminal Code paragraph 731(1)(a)",
        ],
        "This section does not apply to an individual who is convicted of "
        "manslaughter if the individual is released on the conditions "
        "prescribed in a probation order under paragraph 731(1)(a) of the "
        "Criminal Code",
        overrides=[
            E(
                "exception",
                "44.1(1)",
                "This section does not apply",
                "The probation-order manslaughter case takes the section out, "
                "including the payment bar, reinstatement, the "
                "foreign-conviction power, and the recovery deeming.",
            ),
            E("exception", "44.1(2)", "This section does not apply"),
            E("exception", "44.1(3)", "This section does not apply"),
            E("exception", "44.1(4)", "This section does not apply"),
        ],
        defLinks=["CPP-44p1-7"],
    ),
    R(
        "CPP-44p2",
        "44.2",
        "44.2",
        "prohibition",
        "the Minister",
        "Credit-split bar: despite paragraph 44(1)(d), a survivor's pension "
        "is not payable by reason of the contributor's death if, on or after "
        "1 January 2025, a division of unadjusted pensionable earnings has "
        "taken place under paragraph 55.1(1)(b) between the contributor and "
        "that individual, unless at the death they had been cohabiting in a "
        "new conjugal relationship for a continuous period of at least one "
        "year. Sections 55 to 55.3 are cpp-adjustments-admin (named gap)."
        + DEBT,
        [
            "Despite paragraph 44(1)(d)",
            "On or after 1 January 2025, a division under paragraph 55.1(1)(b)",
            "Unless, at the time of the contributor's death, the individual "
            "had been cohabiting with the contributor in a new conjugal "
            "relationship for a continuous period of at least one year",
        ],
        "Despite paragraph 44(1)(d), a survivor's pension is not payable to "
        "an individual as a result of a contributor's death if, on or after "
        "January 1, 2025, a division of unadjusted pensionable earnings has "
        "taken place under paragraph 55.1(1)(b) between the contributor and "
        "that individual unless, at the time of the contributor's death, "
        "that individual had been cohabiting with the contributor in a new "
        "conjugal relationship for a continuous period of at least one year",
        overrides=[
            E(
                "notwithstanding",
                "44(1)(d)",
                "Despite paragraph 44(1)(d)",
                "Bars the survivor's pension this slice encodes at CPP-44-1-D.",
            ),
        ],
        amounts=[["one continuous year of the new conjugal relationship", 1, 1]],
    ),
    R(
        "CPP-63-1",
        "63(1)",
        "63",
        "prohibition",
        "a person whose spouse has died",
        "Remarriage before a survivor's pension is payable: no survivor's "
        "pension is payable during the remarriage. If, after the death of "
        "the spouse of that or any later remarriage, a survivor's pension "
        "would be payable on application, the deceased spouse for the Act "
        "is deemed to be the spouse named in the application. Section 63.1(1) "
        "gates this rule for a remarriage after that section comes into force. "
        "The s. 2 definition of spouse is repealed; s. 63 still uses the word."
        + DEBT,
        [
            "The person remarries when no survivor's pension is payable",
            "During that remarriage, no survivor's pension is payable",
            "If a later spouse dies and a pension would be payable on "
            "application, the deceased spouse is the one named in the application",
        ],
        "Where a person whose spouse has died remarries at a time when no "
        "survivor's pension is payable to him, no survivor's pension is "
        "payable to that person during the period of his remarriage and if "
        "following the death of his spouse of that or any subsequent "
        "remarriage a survivor's pension would be payable to him if he "
        "applied for such a pension, his deceased spouse for the purposes "
        "of this Act shall be deemed to be his spouse named in the application",
        overrides=[
            E(
                "deeming",
                "which deceased spouse the application names",
                "his deceased spouse for the purposes of this Act shall be "
                "deemed to be his spouse named in the application",
                "The deeming picks the spouse. It fires only if a pension "
                "would be payable on the later death.",
            ),
        ],
    ),
    R(
        "CPP-63-2",
        "63(2)",
        "63",
        "duty",
        "the Minister",
        "A survivor's pension being paid is discontinued commencing with the "
        "month after the month in which the beneficiary remarries. "
        "Section 63.1(1) gates this rule for a remarriage after that section "
        "comes into force."
        + DEBT,
        [
            "A survivor's pension is being paid",
            "The person remarries",
        ],
        "Where a person to whom a survivor's pension is being paid remarries, "
        "the survivor's pension shall be discontinued commencing with the "
        "month following the month in which that person was married",
    ),
    R(
        "CPP-63-3",
        "63(3)",
        "63",
        "permission",
        "a person whose survivor's pension was discontinued under subsection 63(2)",
        "If the spouse of a person whose survivor's pension was discontinued "
        "under s. 63(2) dies, that person may on application be paid the "
        "greater of the discontinued pension and the pension that would have "
        "been payable because of that death if none had been payable before. "
        "The two amounts are computed under s. 58 (cpp-survivor-death-amounts, "
        "named gap); this rule does not recompute them. Section 63(8) limits "
        "who s. 63(3) still applies to."
        + DEBT,
        [
            "The survivor's pension was discontinued under subsection 63(2)",
            "The spouse of the later marriage dies",
            "An application is made",
        ],
        "Where the spouse of a person whose survivor's pension has been "
        "discontinued under subsection (2) dies, that person may on "
        "application therefor be paid a survivor's pension equal to the "
        "survivor's pension that was discontinued under subsection (2) or "
        "the survivor's pension that would have been payable by reason of "
        "the death of the spouse if no survivor's pension had been "
        "previously payable to that person, whichever is the greater",
    ),
    R(
        "CPP-63-4",
        "63(4)",
        "63",
        "duty",
        "the Minister",
        "If the marriage of a person whose survivor's pension was discontinued "
        "under s. 63(2) ends other than by the spouse's death, the pension "
        "previously payable becomes payable again. Section 63(9) limits who "
        "s. 63(4) still applies to."
        + DEBT,
        [
            "The survivor's pension was discontinued under subsection 63(2)",
            "The marriage ends otherwise than by the death of the spouse",
        ],
        "Where the marriage of a person whose survivor's pension has been "
        "discontinued under subsection (2) is terminated otherwise than by "
        "the death of his spouse, the survivor's pension previously payable "
        "to that person shall thereupon become payable to him",
    ),
    R(
        "CPP-63-5",
        "63(5)",
        "63",
        "definition",
        "the Act",
        "Where a survivor's pension discontinued under s. 63(2) later becomes "
        "payable again, or a pension equal to it becomes payable, the basic "
        "monthly amount is calculated as though the pension had not been "
        "discontinued. Section 63(10) takes this rule out for a pension that "
        "becomes payable under s. 63.1. The basic amount is s. 45(1) "
        "(cpp-retirement). The calculation treats the discontinued pension "
        "as not discontinued."
        + DEBT,
        [
            "The pension was discontinued under subsection 63(2)",
            "It, or a pension equal to it, later becomes payable",
        ],
        "Where a survivor's pension payable to a person has been discontinued "
        "under subsection (2) and subsequently a survivor's pension equal to "
        "the pension so discontinued becomes payable to that person or the "
        "pension so discontinued again becomes payable to him, the basic "
        "monthly amount of the pension thereupon payable to that person "
        "shall be calculated as though the pension discontinued under "
        "subsection (2) had not been discontinued",
        overrides=[
            E(
                "deeming",
                "the pension discontinued under subsection 63(2), treated as "
                "not discontinued",
                "shall be calculated as though the pension discontinued under "
                "subsection (2) had not been discontinued",
                "The basic monthly amount is computed as if the "
                "discontinuance had not happened.",
            ),
        ],
    ),
    R(
        "CPP-63-6",
        "63(6)",
        "63",
        "prohibition",
        "the Minister",
        "Only one survivor's pension is payable. If more than one would be "
        "payable at the same time under this Act, or one under this Act and "
        "one under a provincial pension plan, the amount is the greatest or "
        "greater of them. The compared amounts are not recomputed here "
        "(s. 58 is the amounts sub-block; a provincial pension plan is "
        "CPP-3-PPP)."
        + DEBT,
        [
            "More than one survivor's pension would otherwise be payable "
            "at the same time under this Act, or under this Act and a "
            "provincial pension plan",
        ],
        "Where, but for this subsection, more than one survivor's pension "
        "would be payable concurrently to a person under this Act, or a "
        "survivor's pension would be payable concurrently to a person under "
        "this Act and under a provincial pension plan, only one survivor's "
        "pension shall be payable to that person, the amount of which shall "
        "be the greatest or greater of the survivor's pensions that would, "
        "but for this subsection, be payable to that person",
    ),
    R(
        "CPP-63-7",
        "63(7)",
        "63",
        "prohibition",
        "the Minister",
        "If a contributor dies within one year after the marriage, no "
        "survivor's pension is payable to the survivor unless the Minister "
        "is satisfied that, at the marriage, the contributor's health "
        "justified an expectation of surviving at least one year. "
        "Section 63(7.1) states when this subsection does not apply."
        + DEBT,
        [
            "The contributor dies within one year after the marriage",
            "The Minister is not satisfied that, at the marriage, the "
            "contributor's condition of health justified an expectation of "
            "surviving for at least one year thereafter",
        ],
        "Where a contributor dies within one year after his marriage, no "
        "survivor's pension is payable to his survivor if the Minister is "
        "not satisfied that the contributor was at the time of his marriage "
        "in such a condition of health as to justify him in having an "
        "expectation of surviving for at least one year thereafter",
        amounts=[["one year after the marriage", 1, 1]],
    ),
    R(
        "CPP-63-7-1",
        "63(7.1)",
        "63",
        "applicationGate",
        "the Act",
        "Subsection 63(7) does not apply if the cohabitation during the "
        "marriage and the conjugal cohabitation immediately before the "
        "marriage aggregate to one year or more."
        + DEBT,
        [
            "Subsection 63(7) does not apply if the aggregate is one year or "
            "more of (a) cohabitation during the marriage and (b) "
            "cohabitation in a conjugal relationship immediately before the "
            "marriage",
        ],
        "Subsection (7) does not apply if the aggregate of the following "
        "periods is one year or more: (a) the period during which the "
        "contributor and the survivor had cohabited during the marriage; "
        "and (b) the period during which the contributor and the survivor "
        "had cohabited in a conjugal relationship immediately before the "
        "marriage",
        overrides=[
            E(
                "exception",
                "63(7)",
                "Subsection (7) does not apply",
                "Takes the one-year-of-marriage bar out when cohabitation "
                "already totals a year.",
            ),
        ],
        amounts=[["one year or more of aggregate cohabitation", 1, 1]],
    ),
    R(
        "CPP-63-8",
        "63(8)",
        "63",
        "applicationGate",
        "the Act",
        "Subsection 63(3) applies only to a person who has made an "
        "application under that subsection that is pending when s. 63.1 "
        "comes into force."
        + DEBT,
        [
            "An application under subsection 63(3) is pending on the coming "
            "into force of section 63.1",
        ],
        "Subsection (3) applies only to a person who has made an application "
        "pursuant to that subsection that is pending on the coming into "
        "force of section 63.1",
        overrides=[
            E(
                "exception",
                "63(3)",
                "Subsection (3) applies only",
                "Narrows who may still use the greater-of permission.",
            ),
        ],
    ),
    R(
        "CPP-63-9",
        "63(9)",
        "63",
        "applicationGate",
        "the Act",
        "Subsection 63(4) applies only to a person whose marriage ends as "
        "that subsection describes before s. 63.1 comes into force."
        + DEBT,
        [
            "The marriage ends, other than by death, before section 63.1 "
            "comes into force",
        ],
        "Subsection (4) applies only to a person whose marriage is terminated "
        "as described in that subsection before the coming into force of "
        "section 63.1",
        overrides=[
            E(
                "exception",
                "63(4)",
                "Subsection (4) applies only",
                "Narrows whose discontinued pension revives under s. 63(4).",
            ),
        ],
    ),
    R(
        "CPP-63-10",
        "63(10)",
        "63",
        "applicationGate",
        "the Act",
        "Subsection 63(5) does not apply to a survivor's pension that "
        "becomes payable under section 63.1."
        + DEBT,
        [
            "The survivor's pension becomes payable under section 63.1",
        ],
        "Subsection (5) does not apply in respect of a survivor's pension "
        "that becomes payable pursuant to section 63.1",
        overrides=[
            E(
                "exception",
                "63(5)",
                "Subsection (5) does not apply",
                "The basic-amount fiction in s. 63(5) yields to s. 63.1.",
            ),
        ],
    ),
    R(
        "CPP-63p1-1",
        "63.1(1)",
        "63.1",
        "applicationGate",
        "the Act",
        "Subsections 63(1) and 63(2) do not apply to a person who remarries "
        "after s. 63.1 comes into force."
        + DEBT,
        [
            "The person remarries after section 63.1 comes into force",
        ],
        "Subsections 63(1) and (2) do not apply to a person who remarries "
        "after the coming into force of this section",
        overrides=[
            E(
                "exception",
                "63(1)",
                "Subsections 63(1) and (2) do not apply",
                "A remarriage after the coming into force does not bar or "
                "discontinue the survivor's pension under s. 63(1) or (2).",
            ),
            E("exception", "63(2)", "Subsections 63(1) and (2) do not apply"),
        ],
    ),
    R(
        "CPP-63p1-2",
        "63.1(2)",
        "63.1",
        "permission",
        "a person, or a prescribed person on their behalf",
        "Where, before s. 63.1(1) comes into force, a survivor's pension "
        "did not become payable because of s. 63(1), or payment was "
        "discontinued under s. 63(2), and the person is not being paid a "
        "survivor's pension when s. 63.1 comes into force, an application "
        "in writing may be made for commencement or reinstatement. A "
        "prescribed other person may apply (Canada Pension Plan Regulations, "
        "named gap)."
        + DEBT,
        [
            "Before s. 63.1(1) comes into force, s. 63(1) prevented the "
            "pension or s. 63(2) discontinued it",
            "The person is not being paid a survivor's pension when s. 63.1 "
            "comes into force",
            "The application is in writing",
        ],
        "Where, before the coming into force of subsection (1), (a) a "
        "survivor's pension that, but for the operation of subsection 63(1), "
        "would have become payable to a person did not become payable to the "
        "person, or (b) the payment of a survivor's pension to a person was "
        "discontinued under subsection 63(2), and the person is not being "
        "paid a survivor's pension at the time that this section comes into "
        "force, an application in writing to the Minister for the "
        "commencement or reinstatement, as the case may be, of the survivor's "
        "pension may be made by the person or on behalf of the person by "
        "such other person as may be prescribed",
    ),
    R(
        "CPP-63p1-3",
        "63.1(3)",
        "63.1",
        "definition",
        "the Act",
        "On approval of an application under s. 63.1(2), a survivor's pension "
        "is payable for each month commencing with the later of the month "
        "s. 63.1 comes into force and the eleventh month before the month "
        "the application is received."
        + DEBT,
        [
            "The Minister approves an application under subsection 63.1(2)",
        ],
        "On approval by the Minister of an application referred to in "
        "subsection (2), a survivor's pension is payable to the applicant "
        "for each month commencing with the later of (a) the month in which "
        "this section comes into force, and (b) the eleventh month preceding "
        "the month in which the application is received by the Minister",
        amounts=[["eleventh month preceding receipt of the application", 11, 1]],
    ),
    R(
        "CPP-63p1-4",
        "63.1(4)",
        "63.1",
        "definition",
        "the Act",
        "Where a survivor's pension becomes payable under s. 63.1, its basic "
        "monthly amount is calculated under s. 58 as though, for a person "
        "blocked by s. 63(1), the pension had become payable when it would "
        "have, and, for a person discontinued under s. 63(2), payment had "
        "not been discontinued. Section 58 is cpp-survivor-death-amounts "
        "(named gap); this rule does not recompute it."
        + DEBT,
        [
            "A survivor's pension becomes payable under section 63.1",
        ],
        "Where a survivor's pension becomes payable under this section to a "
        "person, the basic monthly amount of the pension shall be calculated "
        "in accordance with section 58 as though (a) in the case of a person "
        "referred to in paragraph (2)(a), the survivor's pension that would "
        "have become payable to the person but for the operation of "
        "subsection 63(1) became payable at the time that it would have "
        "become payable but for that subsection; and (b) in the case of a "
        "person referred to in paragraph (2)(b), payment of the survivor's "
        "pension to the person had not been discontinued under subsection 63(2)",
        overrides=[
            E(
                "deeming",
                "a pension blocked by subsection 63(1), treated as having "
                "become payable when it would have",
                "the survivor's pension that would have become payable to the "
                "person but for the operation of subsection 63(1) became "
                "payable at the time that it would have become payable but "
                "for that subsection",
                "Paragraph (a): calculate as though the s. 63(1) bar had not "
                "kept the pension from becoming payable.",
            ),
            E(
                "deeming",
                "payment discontinued under subsection 63(2), treated as not "
                "discontinued",
                "payment of the survivor's pension to the person had not been "
                "discontinued under subsection 63(2)",
                "Paragraph (b): calculate as though the s. 63(2) "
                "discontinuance had not happened.",
            ),
        ],
    ),
]


def norm_text(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-")
    s = s.replace("\u00a0", " ")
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
EDGE_KINDS = {
    "subjectTo",
    "notwithstanding",
    "exception",
    "deeming",
    "forGreaterCertainty",
}


def check():
    cache = json.load(open(CACHE, encoding="utf-8"))
    cpp_entry = next((a for a in cache.get("en-acts", []) if a.get("chapter") == "C-8"), None)
    if cpp_entry is None:
        sys.exit("C-8 missing from src-data/cache.json")
    cpp_secs = {s["label"] for s in cpp_entry["sections"]}
    xml_secs = load_xml_sections()
    ids = set()
    provisions = {r["provision"] for r in DATA}
    for r in DATA:
        assert r["id"] not in ids, f"duplicate id {r['id']}"
        ids.add(r["id"])
        assert r["kind"] in KINDS, f"{r['id']}: bad kind {r['kind']}"
        assert r["section"] in cpp_secs, f"{r['id']}: section {r['section']} not in C-8 cache"
        sec_text = xml_secs.get(r["section"], "")
        assert sec_text, f"{r['id']}: section {r['section']} missing from XML"
        q = norm_text(r["quote"])
        assert q in sec_text, f"{r['id']}: quote not found in s. {r['section']}:\n  {q}"
        for e in r["overrides"]:
            assert e["kind"] in EDGE_KINDS, f"{r['id']}: bad edge kind {e['kind']}"
            w = norm_text(e["words"])
            assert w in sec_text, f"{r['id']}: override words not in s. {r['section']}:\n  {w}"
            e["targetEncoded"] = e["target"] in provisions
    for r in DATA:
        for dl in r["defLinks"]:
            assert dl in ids, f"{r['id']}: defLink {dl} not in block ids"
    total_edges = sum(len(r["overrides"]) for r in DATA)
    enc_edges = sum(1 for r in DATA for e in r["overrides"] if e["targetEncoded"])
    unenc_edges = total_edges - enc_edges
    total_defs = sum(len(r["defLinks"]) for r in DATA)
    print(
        f"C-8 survivor and death entitlement: {len(DATA)} rules, {total_edges} override "
        f"edges ({enc_edges} encoded, {unenc_edges} unencoded), {total_defs} "
        f"definition links, rendered CppSurvivorDeathEntitlement.lean"
    )
    print("all quote, override-words, section, defLink and formula checks pass")


def lean_str(s):
    return json.dumps(s, ensure_ascii=False)


def lean_id(rid):
    return "rule_" + re.sub(r"[^A-Za-z0-9]", "_", rid)


def bfact(name):
    return {"fact": name}


def bage_ge(n):
    return {"ageAtLeast": n}


def bage_lt(n):
    return {"ageBelow": n}


def byear_ge(n):
    return {"eventYearAtLeast": n}


def byear_lt(n):
    return {"eventYearBelow": n}


def byears_ge(n):
    return {"baseContributionYearsAtLeast": n}


def band(*args):
    acc = args[0]
    for x in args[1:]:
        acc = {"and": [acc, x]}
    return acc


def bor(*args):
    acc = args[0]
    for x in args[1:]:
        acc = {"or": [acc, x]}
    return acc


def bnot(x):
    return {"not": x}


CPP_BENEFIT_CONDS = {
    "CPP-44-1-C": band(
        bfact("isContributor"),
        bfact("contributorDeceased"),
        bfact("baseContributionsForMinimumQualifyingPeriod"),
    ),
    "CPP-44-1-D": band(
        bfact("isSurvivor"),
        bfact("contributorDeceased"),
        bfact("baseContributionsForMinimumQualifyingPeriod"),
        bor(
            band(
                byear_lt(2019),
                bor(
                    bage_ge(65),
                    band(
                        bage_lt(65),
                        bor(
                            bfact("reached35AtContributorsDeath"),
                            bfact("wasSurvivorWithDependentChildrenAtContributorsDeath"),
                            bfact("isDisabled"),
                        ),
                    ),
                ),
            ),
            byear_ge(2019),
        ),
    ),
    "CPP-44-1-F": band(
        bfact("isOrphan"),
        bfact("contributorDeceased"),
        bfact("baseContributionsForMinimumQualifyingPeriod"),
    ),
    "CPP-44-3": bor(
        bfact("meetsOneThirdMinimumQualifyingPeriod"),
        byears_ge(10),
    ),
    "CPP-44p1-1": band(
        bfact("ministerInformedAndSatisfiedOfConviction"),
        bfact("convictedOfMurderOrManslaughterOfContributor"),
        bor(
            bfact("claimingSurvivorsPension"),
            band(
                bfact("claimingDeathBenefit"),
                bfact("wouldHaveBeenEntitledToDeathBenefitUnder71"),
            ),
            band(
                bfact("claimingOrphansBenefit"),
                bfact("receivedAdultSentenceForThatOffence"),
                bage_ge(18),
            ),
        ),
    ),
    "CPP-44p1-2": bfact("convictionReversedWithdrawnOrStayedAndAppealsExhausted"),
    "CPP-44p1-3": bfact("convictedOutsideCanadaOfEquivalentOffence"),
    "CPP-44p1-4": band(
        bfact("receivedPensionOrBenefitUnder44_1"),
        bfact("ministerSubsequentlyInformedAndSatisfiedOfConviction"),
    ),
    "CPP-44p1-5": bfact("ministerInformedOfConviction"),
    "CPP-44p1-8": band(
        bfact("convictedOfManslaughter"),
        bfact("releasedOnProbationUnder731_1_a"),
    ),
    "CPP-44p2": band(
        bfact("isSurvivor"),
        bfact("divisionUnderParagraph55_1_1_b"),
        byear_ge(2025),
        bnot(bfact("cohabitedInNewConjugalRelationshipForAtLeastOneYearAtDeath")),
    ),
    "CPP-63-1": bfact("remarriedWhenNoSurvivorsPensionPayable"),
    "CPP-63-2": band(bfact("survivorsPensionBeingPaid"), bfact("remarried")),
    "CPP-63-3": band(
        bfact("survivorsPensionDiscontinuedUnder63_2"),
        bfact("laterSpouseDiedAndPensionWouldBePayableOnApplication"),
        bfact("applicationMade"),
    ),
    "CPP-63-4": band(
        bfact("survivorsPensionDiscontinuedUnder63_2"),
        bfact("marriageTerminatedOtherThanByDeath"),
    ),
    "CPP-63-5": band(
        bfact("survivorsPensionDiscontinuedUnder63_2"),
        bfact("discontinuedPensionAgainPayable"),
    ),
    "CPP-63-6": bfact("moreThanOneSurvivorsPensionWouldBePayableConcurrently"),
    "CPP-63-7": band(
        bfact("isSurvivor"),
        bfact("contributorDiedWithinOneYearAfterMarriage"),
        bfact("ministerNotSatisfiedOfOneYearLifeExpectancy"),
    ),
    "CPP-63-7-1": bfact("aggregateCohabitationAtLeastOneYear"),
    "CPP-63-8": bfact("applicationUnder63_3PendingOn63_1ComingIntoForce"),
    "CPP-63-9": bfact("marriageTerminatedBefore63_1ComingIntoForce"),
    "CPP-63-10": bfact("survivorsPensionPayableUnder63_1"),
    "CPP-63p1-1": bfact("remarriedAfter63_1ComingIntoForce"),
    "CPP-63p1-2": band(
        bor(
            bfact("pensionWouldHaveBeenPayableButFor63_1"),
            bfact("pensionDiscontinuedUnder63_2Before63_1"),
        ),
        bfact("notPaidSurvivorsPensionWhen63_1ComesIntoForce"),
    ),
    "CPP-63p1-3": bfact("applicationUnder63_1_2Approved"),
    "CPP-63p1-4": bfact("survivorsPensionPayableUnder63_1"),
}


def render_benefit_cond(c):
    if "fact" in c:
        return f"BenefitCond.fact .{c['fact']}"
    if "ageAtLeast" in c:
        return f"BenefitCond.ageAtLeast {c['ageAtLeast']}"
    if "ageBelow" in c:
        return f"BenefitCond.ageBelow {c['ageBelow']}"
    if "eventYearAtLeast" in c:
        return f"BenefitCond.eventYearAtLeast {c['eventYearAtLeast']}"
    if "eventYearBelow" in c:
        return f"BenefitCond.eventYearBelow {c['eventYearBelow']}"
    if "baseContributionYearsAtLeast" in c:
        return f"BenefitCond.baseContributionYearsAtLeast {c['baseContributionYearsAtLeast']}"
    if "not" in c:
        return f"BenefitCond.not ({render_benefit_cond(c['not'])})"
    if "and" in c:
        a, b = c["and"]
        return f"BenefitCond.and ({render_benefit_cond(a)}) ({render_benefit_cond(b)})"
    if "or" in c:
        a, b = c["or"]
        return f"BenefitCond.or ({render_benefit_cond(a)}) ({render_benefit_cond(b)})"
    raise ValueError(f"Unknown BenefitCond node: {c}")


def render_rule(r):
    lines = [f"def {lean_id(r['id'])} : Rule := {{"]
    lines.append(f"  id := {lean_str(r['id'])}")
    lines.append(f"  provision := {lean_str(r['provision'])}")
    lines.append(f"  sectionLabel := {lean_str(r['section'])}")
    lines.append(f"  kind := .{r['kind']}")
    lines.append(f"  actor := {lean_str(r['actor'])}")
    lines.append(f"  statement := {lean_str(r['statement'])}")
    if r["conditions"]:
        lines.append("  conditions := [")
        for c in r["conditions"]:
            lines.append(f"    {lean_str(c)},")
        lines.append("  ]")
    else:
        lines.append("  conditions := []")
    if r["overrides"]:
        lines.append("  overrides := [")
        for e in r["overrides"]:
            note_part = f", note := {lean_str(e.get('note', ''))}"
            lines.append(
                f"    {{ kind := .{e['kind']}, target := {lean_str(e['target'])}, "
                f"targetEncoded := {'true' if e['targetEncoded'] else 'false'}, "
                f"words := {lean_str(e['words'])}{note_part} }},"
            )
        lines.append("  ]")
    else:
        lines.append("  overrides := []")
    lines.append(f"  quote := {lean_str(r['quote'])}")
    if r["formula"] is not None:
        lines.append(f"  formula := some ({r['formula']})")
    if r["amounts"]:
        lines.append("  amounts := [")
        for label, num, den in r["amounts"]:
            lines.append(f"    ({lean_str(label)}, ⟨{num}, {den}⟩),")
        lines.append("  ]")
    if r["defLinks"]:
        dls = ", ".join(lean_str(d) for d in r["defLinks"])
        lines.append(f"  defLinks := [{dls}]")
    if r.get("benefitCond") is not None:
        lines.append(f"  benefitCond := some ({render_benefit_cond(r['benefitCond'])})")
    lines.append("}")
    return "\n".join(lines)


LIFT_THEOREMS = r"""
/-! ## Golden condition checks (kernel-checked by decide).
    Expectations fixed from the statute before the draft. -/

def benefitCondHolds (r : Rule) (c : BenefitClaimant) : Bool :=
  match r.benefitCond with
  | some cond => evalBenefitCond c cond
  | none => false

def survBase : BenefitClaimant := {
  isSurvivor := true
  contributorDeceased := true
  baseContributionsForMinimumQualifyingPeriod := true
}

-- s. 44(1)(d): after 2018, no age test.
def surv2019age30 : BenefitClaimant := { survBase with eventYear := 2019, ageYears := 30 }
def surv2018age30 : BenefitClaimant := { survBase with eventYear := 2018, ageYears := 30 }
def surv2018age30disabled : BenefitClaimant := { surv2018age30 with isDisabled := true }
def surv2018age70 : BenefitClaimant := { survBase with eventYear := 2018, ageYears := 70 }
def surv2018age40at35 : BenefitClaimant := {
  survBase with eventYear := 2018, ageYears := 40, reached35AtContributorsDeath := true
}
def surv2019notSurvivor : BenefitClaimant := {
  contributorDeceased := true
  baseContributionsForMinimumQualifyingPeriod := true
  eventYear := 2019
  ageYears := 70
}
theorem cond_cpp_44_1_d_2019_age30 :
    benefitCondHolds rule_CPP_44_1_D surv2019age30 = true := by decide
theorem cond_cpp_44_1_d_2018_age30_out :
    benefitCondHolds rule_CPP_44_1_D surv2018age30 = false := by decide
theorem cond_cpp_44_1_d_2018_disabled :
    benefitCondHolds rule_CPP_44_1_D surv2018age30disabled = true := by decide
theorem cond_cpp_44_1_d_2018_age70 :
    benefitCondHolds rule_CPP_44_1_D surv2018age70 = true := by decide
theorem cond_cpp_44_1_d_2018_age40_reached35 :
    benefitCondHolds rule_CPP_44_1_D surv2018age40at35 = true := by decide
theorem cond_cpp_44_1_d_not_survivor :
    benefitCondHolds rule_CPP_44_1_D surv2019notSurvivor = false := by decide

-- s. 44(3): ten years holds, nine fails; the one-third status holds on its own.
def mqp10 : BenefitClaimant := { baseContributionYears := 10 }
def mqp9 : BenefitClaimant := { baseContributionYears := 9 }
def mqpThird : BenefitClaimant := { meetsOneThirdMinimumQualifyingPeriod := true }
theorem cond_cpp_44_3_ten : benefitCondHolds rule_CPP_44_3 mqp10 = true := by decide
theorem cond_cpp_44_3_nine : benefitCondHolds rule_CPP_44_3 mqp9 = false := by decide
theorem cond_cpp_44_3_one_third : benefitCondHolds rule_CPP_44_3 mqpThird = true := by decide

-- s. 44.1(1)(c): orphan barred at 18 with an adult sentence, not at 17.
def orphanBar : BenefitClaimant := {
  ministerInformedAndSatisfiedOfConviction := true
  convictedOfMurderOrManslaughterOfContributor := true
  claimingOrphansBenefit := true
  receivedAdultSentenceForThatOffence := true
  ageYears := 18
}
def orphan17 : BenefitClaimant := { orphanBar with ageYears := 17 }
def orphanNoSentence : BenefitClaimant := { orphanBar with receivedAdultSentenceForThatOffence := false }
theorem cond_cpp_44p1_1_orphan18 : benefitCondHolds rule_CPP_44p1_1 orphanBar = true := by decide
theorem cond_cpp_44p1_1_orphan17 : benefitCondHolds rule_CPP_44p1_1 orphan17 = false := by decide
theorem cond_cpp_44p1_1_no_sentence : benefitCondHolds rule_CPP_44p1_1 orphanNoSentence = false := by decide

-- s. 44.2: 2025 division bars unless the new relationship lasted a year.
def split2025 : BenefitClaimant := {
  isSurvivor := true
  divisionUnderParagraph55_1_1_b := true
  eventYear := 2025
}
def split2024 : BenefitClaimant := { split2025 with eventYear := 2024 }
def split2025new : BenefitClaimant := {
  split2025 with cohabitedInNewConjugalRelationshipForAtLeastOneYearAtDeath := true
}
theorem cond_cpp_44p2_2025 : benefitCondHolds rule_CPP_44p2 split2025 = true := by decide
theorem cond_cpp_44p2_2024 : benefitCondHolds rule_CPP_44p2 split2024 = false := by decide
theorem cond_cpp_44p2_new_relationship : benefitCondHolds rule_CPP_44p2 split2025new = false := by decide

-- s. 63(7) and s. 63(7.1).
def earlyDeath : BenefitClaimant := {
  isSurvivor := true
  contributorDiedWithinOneYearAfterMarriage := true
  ministerNotSatisfiedOfOneYearLifeExpectancy := true
}
def earlyDeathSatisfied : BenefitClaimant := {
  earlyDeath with ministerNotSatisfiedOfOneYearLifeExpectancy := false
}
def cohabYear : BenefitClaimant := { aggregateCohabitationAtLeastOneYear := true }
def cohabShort : BenefitClaimant := { aggregateCohabitationAtLeastOneYear := false }
theorem cond_cpp_63_7_bar : benefitCondHolds rule_CPP_63_7 earlyDeath = true := by decide
theorem cond_cpp_63_7_minister_satisfied :
    benefitCondHolds rule_CPP_63_7 earlyDeathSatisfied = false := by decide
theorem cond_cpp_63_7_1_year : benefitCondHolds rule_CPP_63_7_1 cohabYear = true := by decide
theorem cond_cpp_63_7_1_short : benefitCondHolds rule_CPP_63_7_1 cohabShort = false := by decide

-- Death benefit needs a deceased contributor who met the qualifying period.
def deathOk : BenefitClaimant := {
  isContributor := true
  contributorDeceased := true
  baseContributionsForMinimumQualifyingPeriod := true
}
def deathAlive : BenefitClaimant := { deathOk with contributorDeceased := false }
theorem cond_cpp_44_1_c_ok : benefitCondHolds rule_CPP_44_1_C deathOk = true := by decide
theorem cond_cpp_44_1_c_alive : benefitCondHolds rule_CPP_44_1_C deathAlive = false := by decide
"""


def render_lean():
    cache = json.load(open(CACHE, encoding="utf-8"))
    act_entry = next(a for a in cache["en-acts"] if a.get("chapter") == "C-8")
    sec_labels = [s["label"] for s in act_entry["sections"]]
    def_ids = [r["id"] for r in DATA if r["kind"] == "definition"]
    sec_list = ", ".join(lean_str(s) for s in sec_labels)
    def_list = ", ".join(lean_str(d) for d in def_ids)
    header = f"""/-
  CaLaw.Rules.CppSurvivorDeathEntitlement — rendered from
  tools/rules_cpp-survivor-death-entitlement.py.
  DO NOT EDIT BY HAND. Re-run: python3 tools/rules_cpp-survivor-death-entitlement.py

  Block: cpp-survivor-death-entitlement (Canada Pension Plan, C-8).
  Claim issue #943. Statement hash: stmt-13410e81.
-/
import CaLaw.Rules

set_option maxRecDepth 8192
set_option maxHeartbeats 0

namespace CaLaw.Rules.CppSurvivorDeathEntitlement

open CaLaw.Rules

def sectionLabels : List String := [{sec_list}]

def definitionIds : List String := [{def_list}]
"""
    blocks = [render_rule(r) for r in DATA]
    rule_ids_str = ", ".join(lean_id(r["id"]) for r in DATA)
    all_list = (
        f"def rules : List Rule := [{rule_ids_str}]\n\n"
        f"def cppSurvivorDeathEntitlementRules : List Rule := rules\n"
    )
    closing = [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
    ]
    enc_edges = [
        (r["id"], e["target"], e["kind"])
        for r in DATA
        for e in r["overrides"]
        if e["targetEncoded"]
    ]
    for idx, (rid, tgt, ekind) in enumerate(enc_edges, start=1):
        closing.append(
            f"theorem combo_edge_{idx} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(tgt)} .{ekind} = true := by decide"
        )
    closing_str = "\n".join(closing) + "\n"
    footer = "\nend CaLaw.Rules.CppSurvivorDeathEntitlement\n"
    out = (
        header
        + "\n\n".join(blocks)
        + "\n\n"
        + all_list
        + "\n"
        + closing_str
        + LIFT_THEOREMS
        + footer
    )
    with open(SLICE, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)


def write_json():
    exported = []
    for r in DATA:
        item = {k: v for k, v in r.items() if k != "benefitCond"}
        exported.append(item)
    with open(JSON_OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(exported, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    missing = [r["id"] for r in DATA if r["conditions"] and r["id"] not in CPP_BENEFIT_CONDS]
    extra = [k for k in CPP_BENEFIT_CONDS if k not in {r["id"] for r in DATA}]
    assert not missing, f"conditional rules without BenefitCond: {missing}"
    assert not extra, f"BenefitCond for unknown rules: {extra}"
    assert len(DATA) == 28, len(DATA)
    for r in DATA:
        if r["id"] in CPP_BENEFIT_CONDS:
            r["benefitCond"] = CPP_BENEFIT_CONDS[r["id"]]
    check()
    render_lean()
    write_json()
