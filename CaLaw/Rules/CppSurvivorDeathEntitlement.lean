/-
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

def sectionLabels : List String := ["1", "2", "3", "4", "4.1", "5", "6", "7", "8", "9", "10", "11", "11.1", "11.2", "12", "13", "14", "14.1", "15", "15.1", "15.2", "15.3", "16", "17", "17.1", "18", "18.1", "19", "20", "21", "21.01", "21.1", "22", "23", "24", "25", "26", "26.1", "27", "27.1", "27.2", "27.3", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "44.1", "44.2", "45", "46", "47", "48", "48.1", "48.2", "49", "49.1", "49.2", "50", "50.1", "50.2", "51", "51.1", "51.2", "51.3", "52", "52.1", "52.2", "53", "53.1", "53.2", "53.3", "53.4", "53.5", "53.6", "54", "54.1", "54.2", "55", "55.1", "55.2", "55.3", "56", "57", "58", "59", "59.1", "59.2", "60", "61", "62", "63", "63.1", "64", "65", "65.1", "66", "66.1", "67", "68", "68.1", "69", "70", "70.01", "70.02", "70.1", "71", "72", "73", "74", "75", "76", "76.1", "76.2", "77", "78", "78.1", "78.2", "79", "79.1", "79.2", "80", "80.1", "81", "82", "83", "84", "85", "86", "86.1", "87", "88", "89", "90", "90.1", "90.2", "91", "92", "93", "94", "95", "96", "97", "98", "99", "100", "101", "102", "103", "104", "104.01", "104.02", "104.03", "104.04", "104.05", "104.06", "104.07", "104.08", "104.09", "104.1", "104.101", "104.102", "104.11", "105", "106", "107", "107.1", "108", "108.1", "108.2", "108.3", "109", "110", "111", "111.1", "112", "113", "113.1", "114", "115", "116", "117", "118"]

def definitionIds : List String := ["CPP-44-3", "CPP-44p1-4", "CPP-44p1-6", "CPP-44p1-7", "CPP-63-5", "CPP-63p1-3", "CPP-63p1-4"]
def rule_CPP_44_1_C : Rule := {
  id := "CPP-44-1-C"
  provision := "44(1)(c)"
  sectionLabel := "44"
  kind := .duty
  actor := "the Minister"
  statement := "Death benefit entitlement: subject to Part II, a death benefit shall be paid to the estate or succession of a deceased contributor who has made base contributions for not less than the minimum qualifying period (s. 44(3)). Paragraphs (a), (b), (d), (e), (f), (g) and (h) are other benefits (partial coverage of s. 44(1)). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Subject to Part II, including the application gate in s. 60(1) (cpp-retirement)",
    "The contributor is deceased",
    "The contributor has made base contributions for not less than the minimum qualifying period",
  ]
  overrides := [
    { kind := .subjectTo, target := "this Part", targetEncoded := false, words := "Subject to this Part", note := "The chapeau qualifies every paragraph of s. 44(1). s. 60(1) is encoded in cpp-retirement, not in this slice." },
  ]
  quote := "a death benefit shall be paid to the estate or succession of a deceased contributor who has made base contributions for not less than the minimum qualifying period"
  defLinks := ["CPP-44-3"]
  benefitCond := some (BenefitCond.and (BenefitCond.and (BenefitCond.fact .isContributor) (BenefitCond.fact .contributorDeceased)) (BenefitCond.fact .baseContributionsForMinimumQualifyingPeriod))
}

def rule_CPP_44_1_D : Rule := {
  id := "CPP-44-1-D"
  provision := "44(1)(d)"
  sectionLabel := "44"
  kind := .duty
  actor := "the Minister"
  statement := "Survivor's pension entitlement: subject to Part II, a survivor's pension shall be paid to the survivor of a deceased contributor who has made base contributions for not less than the minimum qualifying period. Before 2019 the survivor must have reached 65, or, if under 65, have reached 35 at the death, have then been a survivor with dependent children, or be disabled. After 2018 there is no age or disability test. 'Survivor', 'survivor with dependent children' and 'disabled' are s. 42 definitions (named gaps inside those statuses). Partial coverage of s. 44(1). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Subject to Part II",
    "The payee is the survivor (s. 42(1)) of a deceased contributor",
    "Minimum qualifying period (s. 44(3))",
    "Before 2019: age 65, or under 65 and (35 at the death, or survivor with dependent children at the death, or disabled)",
    "After 2018: no further age test",
  ]
  overrides := [
    { kind := .subjectTo, target := "this Part", targetEncoded := false, words := "Subject to this Part", note := "" },
  ]
  quote := "a survivor's pension shall be paid (i) before 2019, to the survivor of a deceased contributor who has made base contributions for not less than the minimum qualifying period, if the survivor (A) has reached 65 years of age, or (B) in the case of a survivor who has not reached 65 years of age, (I) had at the time of the death of the contributor reached 35 years of age, (II) was at the time of the death of the contributor a survivor with dependent children, or (III) is disabled, and (ii) after 2018, to the survivor of a deceased contributor who has made base contributions for not less than the minimum qualifying period"
  amounts := [
    ("65 years of age", ⟨65, 1⟩),
    ("35 years of age at the contributor's death", ⟨35, 1⟩),
  ]
  defLinks := ["CPP-44-3"]
  benefitCond := some (BenefitCond.and (BenefitCond.and (BenefitCond.and (BenefitCond.fact .isSurvivor) (BenefitCond.fact .contributorDeceased)) (BenefitCond.fact .baseContributionsForMinimumQualifyingPeriod)) (BenefitCond.or (BenefitCond.and (BenefitCond.eventYearBelow 2019) (BenefitCond.or (BenefitCond.ageAtLeast 65) (BenefitCond.and (BenefitCond.ageBelow 65) (BenefitCond.or (BenefitCond.or (BenefitCond.fact .reached35AtContributorsDeath) (BenefitCond.fact .wasSurvivorWithDependentChildrenAtContributorsDeath)) (BenefitCond.fact .isDisabled))))) (BenefitCond.eventYearAtLeast 2019)))
}

def rule_CPP_44_1_F : Rule := {
  id := "CPP-44-1-F"
  provision := "44(1)(f)"
  sectionLabel := "44"
  kind := .duty
  actor := "the Minister"
  statement := "Orphan's benefit entitlement (the surviving child's benefit): subject to Part II, an orphan's benefit shall be paid to each orphan of a deceased contributor who has made base contributions for not less than the minimum qualifying period. 'Orphan' is s. 42(1) (named gap inside the status). The amount is s. 59, already encoded in cpp-disability. Partial coverage of s. 44(1). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Subject to Part II",
    "The payee is an orphan (s. 42(1)) of a deceased contributor",
    "Minimum qualifying period (s. 44(3))",
  ]
  overrides := [
    { kind := .subjectTo, target := "this Part", targetEncoded := false, words := "Subject to this Part", note := "" },
  ]
  quote := "an orphan's benefit shall be paid to each orphan of a deceased contributor who has made base contributions for not less than the minimum qualifying period"
  defLinks := ["CPP-44-3"]
  benefitCond := some (BenefitCond.and (BenefitCond.and (BenefitCond.fact .isOrphan) (BenefitCond.fact .contributorDeceased)) (BenefitCond.fact .baseContributionsForMinimumQualifyingPeriod))
}

def rule_CPP_44_3 : Rule := {
  id := "CPP-44-3"
  provision := "44(3)"
  sectionLabel := "44"
  kind := .definition
  actor := "the Act"
  statement := "Minimum qualifying period for the death benefit, the survivor's pension and the orphan's benefit: for paragraphs 44(1)(c), (d) and (f), a contributor is deemed to have made base contributions for not less than the minimum qualifying period only if they made base contributions during the contributory period (a) for at least one third of the total number of years included either wholly or partly in that period, excluding from the calculation of the contributory period any month in a year after the year the contributor reaches 65 for which that year's base unadjusted pensionable earnings were equal to or less than that year's basic exemption, and in no case for less than three years, or (b) for at least ten years. A year that lies only partly in the contributory period counts as one year in the one-third total. The one-third count, that exclusion and the three-year floor are inside the one-third status; ten years is the typed count. Contributory period, basic exemption and base unadjusted pensionable earnings are earlier blocks or named gaps. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "For the purposes of paragraphs 44(1)(c), (d) and (f)",
    "Base contributions for at least one third of the years included wholly or partly in the contributory period, excluding from that period any month in a year after the year the contributor reaches 65 for which base unadjusted pensionable earnings were equal to or less than that year's basic exemption, and in no case for less than three years",
    "Or base contributions for at least ten years",
  ]
  overrides := [
    { kind := .deeming, target := "minimum qualifying period for paragraphs 44(1)(c), (d) and (f)", targetEncoded := false, words := "a contributor is deemed to have made base contributions for not less than the minimum qualifying period", note := "Deeming target is the qualifying status, not a provision." },
  ]
  quote := "For the purposes of paragraphs (1)(c), (d) and (f), a contributor is deemed to have made base contributions for not less than the minimum qualifying period only if the contributor has made base contributions during their contributory period (a) for at least one third of the total number of years included either wholly or partly within their contributory period, excluding from the calculation of that contributory period any month in a year after the year in which the contributor reaches 65 years of age and for which the contributor's base unadjusted pensionable earnings were equal to or less than the contributor's basic exemption for that year, but in no case for less than three years; or (b) for at least ten years"
  amounts := [
    ("three years, floor of the one-third test", ⟨3, 1⟩),
    ("ten years", ⟨10, 1⟩),
    ("65 years of age, post-65 exclusion", ⟨65, 1⟩),
  ]
  benefitCond := some (BenefitCond.or (BenefitCond.fact .meetsOneThirdMinimumQualifyingPeriod) (BenefitCond.baseContributionYearsAtLeast 10))
}

def rule_CPP_44p1_1 : Rule := {
  id := "CPP-44p1-1"
  provision := "44.1(1)"
  sectionLabel := "44.1"
  kind := .prohibition
  actor := "the Minister"
  statement := "Disqualification for murder or manslaughter of the contributor: despite s. 44, a survivor's pension, death benefit or orphan's benefit is not payable if the Minister is informed and satisfied that the individual was convicted of first or second degree murder or manslaughter of the contributor. The death-benefit case is the person who would have been entitled under s. 71. For the orphan's benefit, that same satisfaction covers the conviction, an adult sentence for that murder or manslaughter, and age 18 or older; the sentence and the age are not free-standing facts outside the Minister's satisfaction. Murder and manslaughter are defined in ss. 44.1(6) and (7). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Despite section 44",
    "Minister informed and satisfied of a conviction for first or second degree murder or manslaughter of the contributor",
    "Death benefit: the individual would have been entitled under s. 71",
    "Orphan's benefit: the Minister is informed and satisfied that the individual was convicted, received an adult sentence for that murder or manslaughter, and is 18 or older",
  ]
  overrides := [
    { kind := .notwithstanding, target := "44(1)(c)", targetEncoded := true, words := "Despite section 44", note := "Despite s. 44, as it qualifies the three benefits this slice encodes. Sibling paragraphs of s. 44(1) are not these benefits." },
    { kind := .notwithstanding, target := "44(1)(d)", targetEncoded := true, words := "Despite section 44", note := "" },
    { kind := .notwithstanding, target := "44(1)(f)", targetEncoded := true, words := "Despite section 44", note := "" },
  ]
  quote := "Despite section 44, a survivor's pension, death benefit or orphan's benefit is not payable to an individual in the following circumstances: (a) in the case of the survivor's pension, the individual who otherwise would have been entitled to receive the survivor's pension as a result of the death of the contributor is not so entitled if the Minister is informed and satisfied that the individual has been convicted of first or second degree murder or manslaughter of the contributor; (b) in the case of the death benefit, the individual who otherwise would have been entitled to receive the death benefit under section 71 as a result of the death of the contributor is not so entitled if the Minister is informed and satisfied that the individual has been convicted of first or second degree murder or manslaughter of the contributor; and (c) in the case of the orphan's benefit, the individual who otherwise would have been entitled to receive the orphan's benefit as a result of the death of the contributor is not so entitled if the Minister is informed and satisfied that the individual (i) has been convicted of first or second degree murder or manslaughter of the contributor, (ii) has received an adult sentence for that murder or manslaughter, and (iii) is 18 years of age or older"
  amounts := [
    ("18 years of age", ⟨18, 1⟩),
  ]
  defLinks := ["CPP-44p1-6", "CPP-44p1-7"]
  benefitCond := some (BenefitCond.and (BenefitCond.and (BenefitCond.fact .ministerInformedAndSatisfiedOfConviction) (BenefitCond.fact .convictedOfMurderOrManslaughterOfContributor)) (BenefitCond.or (BenefitCond.or (BenefitCond.fact .claimingSurvivorsPension) (BenefitCond.and (BenefitCond.fact .claimingDeathBenefit) (BenefitCond.fact .wouldHaveBeenEntitledToDeathBenefitUnder71))) (BenefitCond.and (BenefitCond.and (BenefitCond.fact .claimingOrphansBenefit) (BenefitCond.fact .receivedAdultSentenceForThatOffence)) (BenefitCond.ageAtLeast 18))))
}

def rule_CPP_44p1_2 : Rule := {
  id := "CPP-44p1-2"
  provision := "44.1(2)"
  sectionLabel := "44.1"
  kind := .duty
  actor := "the Minister"
  statement := "Reinstatement when the conviction is reversed, the charges are withdrawn, or the proceedings were stayed and not recommenced within the required time, and all rights of appeal are exhausted: the pension or benefit is reinstated and any amount recovered is repaid. The required time period is not stated in the Act (named gap). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Minister informed and satisfied that the conviction was reversed, the charges withdrawn, or the proceedings stayed and not recommenced within the required time",
    "All rights of appeal have been exhausted",
  ]
  overrides := []
  quote := "If the Minister is informed and satisfied that an individual's conviction for first or second degree murder or manslaughter of the contributor has been reversed, the charges have been withdrawn or the proceedings were stayed and not recommenced within the required time period and that all rights of appeal have been exhausted, the individual's entitlement to the pension or benefit to which they would otherwise have been entitled under this Act shall be reinstated and any amount recovered from the individual shall be repaid"
  defLinks := ["CPP-44p1-6", "CPP-44p1-7"]
  benefitCond := some (BenefitCond.fact .convictionReversedWithdrawnOrStayedAndAppealsExhausted)
}

def rule_CPP_44p1_3 : Rule := {
  id := "CPP-44p1-3"
  provision := "44.1(3)"
  sectionLabel := "44.1"
  kind := .power
  actor := "the Minister"
  statement := "Foreign conviction: if an individual was convicted outside Canada of an offence that would have been first or second degree murder or manslaughter if committed in Canada, the Minister may deem that conviction to be such a conviction for the purposes of s. 44.1. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Convicted by a court outside Canada",
    "The offence would have been first or second degree murder or manslaughter if committed in Canada",
  ]
  overrides := [
    { kind := .deeming, target := "a foreign conviction, treated as first or second degree murder or manslaughter", targetEncoded := false, words := "the Minister may deem that conviction to be a conviction of first or second degree murder or manslaughter", note := "The Minister's power. The deeming target is the character of the conviction, not a provision." },
  ]
  quote := "If an individual has been convicted by a court outside Canada in respect of an offence that, if it had been committed in Canada, would have constituted first or second degree murder or manslaughter, the Minister may deem that conviction to be a conviction of first or second degree murder or manslaughter for the purposes of this section"
  defLinks := ["CPP-44p1-6", "CPP-44p1-7"]
  benefitCond := some (BenefitCond.fact .convictedOutsideCanadaOfEquivalentOffence)
}

def rule_CPP_44p1_4 : Rule := {
  id := "CPP-44p1-4"
  provision := "44.1(4)"
  sectionLabel := "44.1"
  kind := .definition
  actor := "the Act"
  statement := "Recovery after a later conviction: an individual who received a pension or benefit referred to in s. 44.1, and about whom the Minister is subsequently informed and satisfied of a conviction for murder or manslaughter of the contributor, is deemed not to have been entitled. The amount is a debt due to Her Majesty under s. 66 (cpp-adjustments-admin, named gap), including amounts paid before the conviction, and the Minister shall recover it. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The individual received a pension or benefit referred to in s. 44.1",
    "The Minister is subsequently informed and satisfied that the individual has been convicted of first or second degree murder or manslaughter of the contributor",
  ]
  overrides := [
    { kind := .deeming, target := "entitlement to the pension or benefit already received", targetEncoded := false, words := "shall be deemed not to have been entitled to receive such pension or benefit", note := "Deeming of non-entitlement. The debt under s. 66 is outside this slice." },
  ]
  quote := "An individual who has received a pension or benefit referred to in this section and in respect of whom the Minister is subsequently informed and satisfied that the individual has been convicted of first or second degree murder or manslaughter of the contributor shall be deemed not to have been entitled to receive such pension or benefit, which shall constitute a debt due to Her Majesty under section 66 and the Minister shall recover those amounts, including any amounts paid before the date of the individual's conviction"
  defLinks := ["CPP-44p1-6", "CPP-44p1-7"]
  benefitCond := some (BenefitCond.and (BenefitCond.fact .receivedPensionOrBenefitUnder44_1) (BenefitCond.fact .ministerSubsequentlyInformedAndSatisfiedOfConviction))
}

def rule_CPP_44p1_5 : Rule := {
  id := "CPP-44p1-5"
  provision := "44.1(5)"
  sectionLabel := "44.1"
  kind := .applicationGate
  actor := "the Act"
  statement := "For greater certainty, s. 44.1 applies to a first or second degree murder or manslaughter conviction of which the Minister is informed before, on or after the coming into force of the section. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The Minister is informed of the conviction",
    "The information may be before, on or after the coming into force",
  ]
  overrides := [
    { kind := .forGreaterCertainty, target := "44.1(1)", targetEncoded := true, words := "For greater certainty", note := "This section applies to a conviction the Minister is informed of before, on or after it comes into force. The same words reach reinstatement, the foreign-conviction power, and the recovery deeming." },
    { kind := .forGreaterCertainty, target := "44.1(2)", targetEncoded := true, words := "For greater certainty", note := "" },
    { kind := .forGreaterCertainty, target := "44.1(3)", targetEncoded := true, words := "For greater certainty", note := "" },
    { kind := .forGreaterCertainty, target := "44.1(4)", targetEncoded := true, words := "For greater certainty", note := "" },
  ]
  quote := "For greater certainty, this section applies in respect of any first or second degree murder or manslaughter conviction of which the Minister is informed before, on or after the coming into force of this section"
  defLinks := ["CPP-44p1-6", "CPP-44p1-7"]
  benefitCond := some (BenefitCond.fact .ministerInformedOfConviction)
}

def rule_CPP_44p1_6 : Rule := {
  id := "CPP-44p1-6"
  provision := "44.1(6)"
  sectionLabel := "44.1"
  kind := .definition
  actor := "the Act"
  statement := "For s. 44.1, first or second degree murder means murder within the meaning of section 231 of the Criminal Code. The Criminal Code text is a named gap."
  conditions := []
  overrides := []
  quote := "For the purpose of this section, first or second degree murder means murder within the meaning of section 231 of the Criminal Code"
}

def rule_CPP_44p1_7 : Rule := {
  id := "CPP-44p1-7"
  provision := "44.1(7)"
  sectionLabel := "44.1"
  kind := .definition
  actor := "the Act"
  statement := "For s. 44.1, manslaughter means manslaughter within the meaning of the Criminal Code. The Criminal Code text is a named gap."
  conditions := []
  overrides := []
  quote := "For the purpose of this section, manslaughter means manslaughter within the meaning of the Criminal Code"
}

def rule_CPP_44p1_8 : Rule := {
  id := "CPP-44p1-8"
  provision := "44.1(8)"
  sectionLabel := "44.1"
  kind := .applicationGate
  actor := "the Act"
  statement := "Probation exception: s. 44.1 does not apply to an individual convicted of manslaughter who is released on the conditions prescribed in a probation order under Criminal Code paragraph 731(1)(a). The prescribed conditions and the Criminal Code paragraph are named gaps. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The individual is convicted of manslaughter",
    "Released on the conditions prescribed in a probation order under Criminal Code paragraph 731(1)(a)",
  ]
  overrides := [
    { kind := .exception, target := "44.1(1)", targetEncoded := true, words := "This section does not apply", note := "The probation-order manslaughter case takes the section out, including the payment bar, reinstatement, the foreign-conviction power, and the recovery deeming." },
    { kind := .exception, target := "44.1(2)", targetEncoded := true, words := "This section does not apply", note := "" },
    { kind := .exception, target := "44.1(3)", targetEncoded := true, words := "This section does not apply", note := "" },
    { kind := .exception, target := "44.1(4)", targetEncoded := true, words := "This section does not apply", note := "" },
  ]
  quote := "This section does not apply to an individual who is convicted of manslaughter if the individual is released on the conditions prescribed in a probation order under paragraph 731(1)(a) of the Criminal Code"
  defLinks := ["CPP-44p1-7"]
  benefitCond := some (BenefitCond.and (BenefitCond.fact .convictedOfManslaughter) (BenefitCond.fact .releasedOnProbationUnder731_1_a))
}

def rule_CPP_44p2 : Rule := {
  id := "CPP-44p2"
  provision := "44.2"
  sectionLabel := "44.2"
  kind := .prohibition
  actor := "the Minister"
  statement := "Credit-split bar: despite paragraph 44(1)(d), a survivor's pension is not payable by reason of the contributor's death if, on or after 1 January 2025, a division of unadjusted pensionable earnings has taken place under paragraph 55.1(1)(b) between the contributor and that individual, unless at the death they had been cohabiting in a new conjugal relationship for a continuous period of at least one year. Sections 55 to 55.3 are cpp-adjustments-admin (named gap). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Despite paragraph 44(1)(d)",
    "On or after 1 January 2025, a division under paragraph 55.1(1)(b)",
    "Unless, at the time of the contributor's death, the individual had been cohabiting with the contributor in a new conjugal relationship for a continuous period of at least one year",
  ]
  overrides := [
    { kind := .notwithstanding, target := "44(1)(d)", targetEncoded := true, words := "Despite paragraph 44(1)(d)", note := "Bars the survivor's pension this slice encodes at CPP-44-1-D." },
  ]
  quote := "Despite paragraph 44(1)(d), a survivor's pension is not payable to an individual as a result of a contributor's death if, on or after January 1, 2025, a division of unadjusted pensionable earnings has taken place under paragraph 55.1(1)(b) between the contributor and that individual unless, at the time of the contributor's death, that individual had been cohabiting with the contributor in a new conjugal relationship for a continuous period of at least one year"
  amounts := [
    ("one continuous year of the new conjugal relationship", ⟨1, 1⟩),
  ]
  benefitCond := some (BenefitCond.and (BenefitCond.and (BenefitCond.and (BenefitCond.fact .isSurvivor) (BenefitCond.fact .divisionUnderParagraph55_1_1_b)) (BenefitCond.eventYearAtLeast 2025)) (BenefitCond.not (BenefitCond.fact .cohabitedInNewConjugalRelationshipForAtLeastOneYearAtDeath)))
}

def rule_CPP_63_1 : Rule := {
  id := "CPP-63-1"
  provision := "63(1)"
  sectionLabel := "63"
  kind := .prohibition
  actor := "a person whose spouse has died"
  statement := "Remarriage before a survivor's pension is payable: no survivor's pension is payable during the remarriage. If, after the death of the spouse of that or any later remarriage, a survivor's pension would be payable on application, the deceased spouse for the Act is deemed to be the spouse named in the application. Section 63.1(1) gates this rule for a remarriage after that section comes into force. The s. 2 definition of spouse is repealed; s. 63 still uses the word. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The person remarries when no survivor's pension is payable",
    "During that remarriage, no survivor's pension is payable",
    "If a later spouse dies and a pension would be payable on application, the deceased spouse is the one named in the application",
  ]
  overrides := [
    { kind := .deeming, target := "which deceased spouse the application names", targetEncoded := false, words := "his deceased spouse for the purposes of this Act shall be deemed to be his spouse named in the application", note := "The deeming picks the spouse. It fires only if a pension would be payable on the later death." },
  ]
  quote := "Where a person whose spouse has died remarries at a time when no survivor's pension is payable to him, no survivor's pension is payable to that person during the period of his remarriage and if following the death of his spouse of that or any subsequent remarriage a survivor's pension would be payable to him if he applied for such a pension, his deceased spouse for the purposes of this Act shall be deemed to be his spouse named in the application"
  benefitCond := some (BenefitCond.fact .remarriedWhenNoSurvivorsPensionPayable)
}

def rule_CPP_63_2 : Rule := {
  id := "CPP-63-2"
  provision := "63(2)"
  sectionLabel := "63"
  kind := .duty
  actor := "the Minister"
  statement := "A survivor's pension being paid is discontinued commencing with the month after the month in which the beneficiary remarries. Section 63.1(1) gates this rule for a remarriage after that section comes into force. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "A survivor's pension is being paid",
    "The person remarries",
  ]
  overrides := []
  quote := "Where a person to whom a survivor's pension is being paid remarries, the survivor's pension shall be discontinued commencing with the month following the month in which that person was married"
  benefitCond := some (BenefitCond.and (BenefitCond.fact .survivorsPensionBeingPaid) (BenefitCond.fact .remarried))
}

def rule_CPP_63_3 : Rule := {
  id := "CPP-63-3"
  provision := "63(3)"
  sectionLabel := "63"
  kind := .permission
  actor := "a person whose survivor's pension was discontinued under subsection 63(2)"
  statement := "If the spouse of a person whose survivor's pension was discontinued under s. 63(2) dies, that person may on application be paid the greater of the discontinued pension and the pension that would have been payable because of that death if none had been payable before. The two amounts are computed under s. 58 (cpp-survivor-death-amounts, named gap); this rule does not recompute them. Section 63(8) limits who s. 63(3) still applies to. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The survivor's pension was discontinued under subsection 63(2)",
    "The spouse of the later marriage dies",
    "An application is made",
  ]
  overrides := []
  quote := "Where the spouse of a person whose survivor's pension has been discontinued under subsection (2) dies, that person may on application therefor be paid a survivor's pension equal to the survivor's pension that was discontinued under subsection (2) or the survivor's pension that would have been payable by reason of the death of the spouse if no survivor's pension had been previously payable to that person, whichever is the greater"
  benefitCond := some (BenefitCond.and (BenefitCond.and (BenefitCond.fact .survivorsPensionDiscontinuedUnder63_2) (BenefitCond.fact .laterSpouseDiedAndPensionWouldBePayableOnApplication)) (BenefitCond.fact .applicationMade))
}

def rule_CPP_63_4 : Rule := {
  id := "CPP-63-4"
  provision := "63(4)"
  sectionLabel := "63"
  kind := .duty
  actor := "the Minister"
  statement := "If the marriage of a person whose survivor's pension was discontinued under s. 63(2) ends other than by the spouse's death, the pension previously payable becomes payable again. Section 63(9) limits who s. 63(4) still applies to. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The survivor's pension was discontinued under subsection 63(2)",
    "The marriage ends otherwise than by the death of the spouse",
  ]
  overrides := []
  quote := "Where the marriage of a person whose survivor's pension has been discontinued under subsection (2) is terminated otherwise than by the death of his spouse, the survivor's pension previously payable to that person shall thereupon become payable to him"
  benefitCond := some (BenefitCond.and (BenefitCond.fact .survivorsPensionDiscontinuedUnder63_2) (BenefitCond.fact .marriageTerminatedOtherThanByDeath))
}

def rule_CPP_63_5 : Rule := {
  id := "CPP-63-5"
  provision := "63(5)"
  sectionLabel := "63"
  kind := .definition
  actor := "the Act"
  statement := "Where a survivor's pension discontinued under s. 63(2) later becomes payable again, or a pension equal to it becomes payable, the basic monthly amount is calculated as though the pension had not been discontinued. Section 63(10) takes this rule out for a pension that becomes payable under s. 63.1. The basic amount is s. 45(1) (cpp-retirement). The calculation treats the discontinued pension as not discontinued. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The pension was discontinued under subsection 63(2)",
    "It, or a pension equal to it, later becomes payable",
  ]
  overrides := [
    { kind := .deeming, target := "the pension discontinued under subsection 63(2), treated as not discontinued", targetEncoded := false, words := "shall be calculated as though the pension discontinued under subsection (2) had not been discontinued", note := "The basic monthly amount is computed as if the discontinuance had not happened." },
  ]
  quote := "Where a survivor's pension payable to a person has been discontinued under subsection (2) and subsequently a survivor's pension equal to the pension so discontinued becomes payable to that person or the pension so discontinued again becomes payable to him, the basic monthly amount of the pension thereupon payable to that person shall be calculated as though the pension discontinued under subsection (2) had not been discontinued"
  benefitCond := some (BenefitCond.and (BenefitCond.fact .survivorsPensionDiscontinuedUnder63_2) (BenefitCond.fact .discontinuedPensionAgainPayable))
}

def rule_CPP_63_6 : Rule := {
  id := "CPP-63-6"
  provision := "63(6)"
  sectionLabel := "63"
  kind := .prohibition
  actor := "the Minister"
  statement := "Only one survivor's pension is payable. If more than one would be payable at the same time under this Act, or one under this Act and one under a provincial pension plan, the amount is the greatest or greater of them. The compared amounts are not recomputed here (s. 58 is the amounts sub-block; a provincial pension plan is CPP-3-PPP). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "More than one survivor's pension would otherwise be payable at the same time under this Act, or under this Act and a provincial pension plan",
  ]
  overrides := []
  quote := "Where, but for this subsection, more than one survivor's pension would be payable concurrently to a person under this Act, or a survivor's pension would be payable concurrently to a person under this Act and under a provincial pension plan, only one survivor's pension shall be payable to that person, the amount of which shall be the greatest or greater of the survivor's pensions that would, but for this subsection, be payable to that person"
  benefitCond := some (BenefitCond.fact .moreThanOneSurvivorsPensionWouldBePayableConcurrently)
}

def rule_CPP_63_7 : Rule := {
  id := "CPP-63-7"
  provision := "63(7)"
  sectionLabel := "63"
  kind := .prohibition
  actor := "the Minister"
  statement := "If a contributor dies within one year after the marriage, no survivor's pension is payable to the survivor unless the Minister is satisfied that, at the marriage, the contributor's health justified an expectation of surviving at least one year. Section 63(7.1) states when this subsection does not apply. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The contributor dies within one year after the marriage",
    "The Minister is not satisfied that, at the marriage, the contributor's condition of health justified an expectation of surviving for at least one year thereafter",
  ]
  overrides := []
  quote := "Where a contributor dies within one year after his marriage, no survivor's pension is payable to his survivor if the Minister is not satisfied that the contributor was at the time of his marriage in such a condition of health as to justify him in having an expectation of surviving for at least one year thereafter"
  amounts := [
    ("one year after the marriage", ⟨1, 1⟩),
  ]
  benefitCond := some (BenefitCond.and (BenefitCond.and (BenefitCond.fact .isSurvivor) (BenefitCond.fact .contributorDiedWithinOneYearAfterMarriage)) (BenefitCond.fact .ministerNotSatisfiedOfOneYearLifeExpectancy))
}

def rule_CPP_63_7_1 : Rule := {
  id := "CPP-63-7-1"
  provision := "63(7.1)"
  sectionLabel := "63"
  kind := .applicationGate
  actor := "the Act"
  statement := "Subsection 63(7) does not apply if the cohabitation during the marriage and the conjugal cohabitation immediately before the marriage aggregate to one year or more. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Subsection 63(7) does not apply if the aggregate is one year or more of (a) cohabitation during the marriage and (b) cohabitation in a conjugal relationship immediately before the marriage",
  ]
  overrides := [
    { kind := .exception, target := "63(7)", targetEncoded := true, words := "Subsection (7) does not apply", note := "Takes the one-year-of-marriage bar out when cohabitation already totals a year." },
  ]
  quote := "Subsection (7) does not apply if the aggregate of the following periods is one year or more: (a) the period during which the contributor and the survivor had cohabited during the marriage; and (b) the period during which the contributor and the survivor had cohabited in a conjugal relationship immediately before the marriage"
  amounts := [
    ("one year or more of aggregate cohabitation", ⟨1, 1⟩),
  ]
  benefitCond := some (BenefitCond.fact .aggregateCohabitationAtLeastOneYear)
}

def rule_CPP_63_8 : Rule := {
  id := "CPP-63-8"
  provision := "63(8)"
  sectionLabel := "63"
  kind := .applicationGate
  actor := "the Act"
  statement := "Subsection 63(3) applies only to a person who has made an application under that subsection that is pending when s. 63.1 comes into force. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "An application under subsection 63(3) is pending on the coming into force of section 63.1",
  ]
  overrides := [
    { kind := .exception, target := "63(3)", targetEncoded := true, words := "Subsection (3) applies only", note := "Narrows who may still use the greater-of permission." },
  ]
  quote := "Subsection (3) applies only to a person who has made an application pursuant to that subsection that is pending on the coming into force of section 63.1"
  benefitCond := some (BenefitCond.fact .applicationUnder63_3PendingOn63_1ComingIntoForce)
}

def rule_CPP_63_9 : Rule := {
  id := "CPP-63-9"
  provision := "63(9)"
  sectionLabel := "63"
  kind := .applicationGate
  actor := "the Act"
  statement := "Subsection 63(4) applies only to a person whose marriage ends as that subsection describes before s. 63.1 comes into force. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The marriage ends, other than by death, before section 63.1 comes into force",
  ]
  overrides := [
    { kind := .exception, target := "63(4)", targetEncoded := true, words := "Subsection (4) applies only", note := "Narrows whose discontinued pension revives under s. 63(4)." },
  ]
  quote := "Subsection (4) applies only to a person whose marriage is terminated as described in that subsection before the coming into force of section 63.1"
  benefitCond := some (BenefitCond.fact .marriageTerminatedBefore63_1ComingIntoForce)
}

def rule_CPP_63_10 : Rule := {
  id := "CPP-63-10"
  provision := "63(10)"
  sectionLabel := "63"
  kind := .applicationGate
  actor := "the Act"
  statement := "Subsection 63(5) does not apply to a survivor's pension that becomes payable under section 63.1. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The survivor's pension becomes payable under section 63.1",
  ]
  overrides := [
    { kind := .exception, target := "63(5)", targetEncoded := true, words := "Subsection (5) does not apply", note := "The basic-amount fiction in s. 63(5) yields to s. 63.1." },
  ]
  quote := "Subsection (5) does not apply in respect of a survivor's pension that becomes payable pursuant to section 63.1"
  benefitCond := some (BenefitCond.fact .survivorsPensionPayableUnder63_1)
}

def rule_CPP_63p1_1 : Rule := {
  id := "CPP-63p1-1"
  provision := "63.1(1)"
  sectionLabel := "63.1"
  kind := .applicationGate
  actor := "the Act"
  statement := "Subsections 63(1) and 63(2) do not apply to a person who remarries after s. 63.1 comes into force. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The person remarries after section 63.1 comes into force",
  ]
  overrides := [
    { kind := .exception, target := "63(1)", targetEncoded := true, words := "Subsections 63(1) and (2) do not apply", note := "A remarriage after the coming into force does not bar or discontinue the survivor's pension under s. 63(1) or (2)." },
    { kind := .exception, target := "63(2)", targetEncoded := true, words := "Subsections 63(1) and (2) do not apply", note := "" },
  ]
  quote := "Subsections 63(1) and (2) do not apply to a person who remarries after the coming into force of this section"
  benefitCond := some (BenefitCond.fact .remarriedAfter63_1ComingIntoForce)
}

def rule_CPP_63p1_2 : Rule := {
  id := "CPP-63p1-2"
  provision := "63.1(2)"
  sectionLabel := "63.1"
  kind := .permission
  actor := "a person, or a prescribed person on their behalf"
  statement := "Where, before s. 63.1(1) comes into force, a survivor's pension did not become payable because of s. 63(1), or payment was discontinued under s. 63(2), and the person is not being paid a survivor's pension when s. 63.1 comes into force, an application in writing may be made for commencement or reinstatement. A prescribed other person may apply (Canada Pension Plan Regulations, named gap). Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "Before s. 63.1(1) comes into force, s. 63(1) prevented the pension or s. 63(2) discontinued it",
    "The person is not being paid a survivor's pension when s. 63.1 comes into force",
    "The application is in writing",
  ]
  overrides := []
  quote := "Where, before the coming into force of subsection (1), (a) a survivor's pension that, but for the operation of subsection 63(1), would have become payable to a person did not become payable to the person, or (b) the payment of a survivor's pension to a person was discontinued under subsection 63(2), and the person is not being paid a survivor's pension at the time that this section comes into force, an application in writing to the Minister for the commencement or reinstatement, as the case may be, of the survivor's pension may be made by the person or on behalf of the person by such other person as may be prescribed"
  benefitCond := some (BenefitCond.and (BenefitCond.or (BenefitCond.fact .pensionWouldHaveBeenPayableButFor63_1) (BenefitCond.fact .pensionDiscontinuedUnder63_2Before63_1)) (BenefitCond.fact .notPaidSurvivorsPensionWhen63_1ComesIntoForce))
}

def rule_CPP_63p1_3 : Rule := {
  id := "CPP-63p1-3"
  provision := "63.1(3)"
  sectionLabel := "63.1"
  kind := .definition
  actor := "the Act"
  statement := "On approval of an application under s. 63.1(2), a survivor's pension is payable for each month commencing with the later of the month s. 63.1 comes into force and the eleventh month before the month the application is received. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "The Minister approves an application under subsection 63.1(2)",
  ]
  overrides := []
  quote := "On approval by the Minister of an application referred to in subsection (2), a survivor's pension is payable to the applicant for each month commencing with the later of (a) the month in which this section comes into force, and (b) the eleventh month preceding the month in which the application is received by the Minister"
  amounts := [
    ("eleventh month preceding receipt of the application", ⟨11, 1⟩),
  ]
  benefitCond := some (BenefitCond.fact .applicationUnder63_1_2Approved)
}

def rule_CPP_63p1_4 : Rule := {
  id := "CPP-63p1-4"
  provision := "63.1(4)"
  sectionLabel := "63.1"
  kind := .definition
  actor := "the Act"
  statement := "Where a survivor's pension becomes payable under s. 63.1, its basic monthly amount is calculated under s. 58 as though, for a person blocked by s. 63(1), the pension had become payable when it would have, and, for a person discontinued under s. 63(2), payment had not been discontinued. Section 58 is cpp-survivor-death-amounts (named gap); this rule does not recompute it. Prose conditions marked debt; the typed BenefitCond is the executable condition."
  conditions := [
    "A survivor's pension becomes payable under section 63.1",
  ]
  overrides := [
    { kind := .deeming, target := "a pension blocked by subsection 63(1), treated as having become payable when it would have", targetEncoded := false, words := "the survivor's pension that would have become payable to the person but for the operation of subsection 63(1) became payable at the time that it would have become payable but for that subsection", note := "Paragraph (a): calculate as though the s. 63(1) bar had not kept the pension from becoming payable." },
    { kind := .deeming, target := "payment discontinued under subsection 63(2), treated as not discontinued", targetEncoded := false, words := "payment of the survivor's pension to the person had not been discontinued under subsection 63(2)", note := "Paragraph (b): calculate as though the s. 63(2) discontinuance had not happened." },
  ]
  quote := "Where a survivor's pension becomes payable under this section to a person, the basic monthly amount of the pension shall be calculated in accordance with section 58 as though (a) in the case of a person referred to in paragraph (2)(a), the survivor's pension that would have become payable to the person but for the operation of subsection 63(1) became payable at the time that it would have become payable but for that subsection; and (b) in the case of a person referred to in paragraph (2)(b), payment of the survivor's pension to the person had not been discontinued under subsection 63(2)"
  benefitCond := some (BenefitCond.fact .survivorsPensionPayableUnder63_1)
}

def rules : List Rule := [rule_CPP_44_1_C, rule_CPP_44_1_D, rule_CPP_44_1_F, rule_CPP_44_3, rule_CPP_44p1_1, rule_CPP_44p1_2, rule_CPP_44p1_3, rule_CPP_44p1_4, rule_CPP_44p1_5, rule_CPP_44p1_6, rule_CPP_44p1_7, rule_CPP_44p1_8, rule_CPP_44p2, rule_CPP_63_1, rule_CPP_63_2, rule_CPP_63_3, rule_CPP_63_4, rule_CPP_63_5, rule_CPP_63_6, rule_CPP_63_7, rule_CPP_63_7_1, rule_CPP_63_8, rule_CPP_63_9, rule_CPP_63_10, rule_CPP_63p1_1, rule_CPP_63p1_2, rule_CPP_63p1_3, rule_CPP_63p1_4]

def cppSurvivorDeathEntitlementRules : List Rule := rules

theorem ids_unique : idsUnique rules = true := by decide
theorem sections_exist : sectionsExist sectionLabels rules = true := by decide
theorem provisions_match_sections : provisionsMatchSections rules = true := by decide
theorem quotes_present : quotesPresent rules = true := by decide
theorem overrides_resolve : overridesResolve rules = true := by decide
theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide
theorem combo_edge_1 : edgeExists rules "CPP-44p1-1" "44(1)(c)" .notwithstanding = true := by decide
theorem combo_edge_2 : edgeExists rules "CPP-44p1-1" "44(1)(d)" .notwithstanding = true := by decide
theorem combo_edge_3 : edgeExists rules "CPP-44p1-1" "44(1)(f)" .notwithstanding = true := by decide
theorem combo_edge_4 : edgeExists rules "CPP-44p1-5" "44.1(1)" .forGreaterCertainty = true := by decide
theorem combo_edge_5 : edgeExists rules "CPP-44p1-5" "44.1(2)" .forGreaterCertainty = true := by decide
theorem combo_edge_6 : edgeExists rules "CPP-44p1-5" "44.1(3)" .forGreaterCertainty = true := by decide
theorem combo_edge_7 : edgeExists rules "CPP-44p1-5" "44.1(4)" .forGreaterCertainty = true := by decide
theorem combo_edge_8 : edgeExists rules "CPP-44p1-8" "44.1(1)" .exception = true := by decide
theorem combo_edge_9 : edgeExists rules "CPP-44p1-8" "44.1(2)" .exception = true := by decide
theorem combo_edge_10 : edgeExists rules "CPP-44p1-8" "44.1(3)" .exception = true := by decide
theorem combo_edge_11 : edgeExists rules "CPP-44p1-8" "44.1(4)" .exception = true := by decide
theorem combo_edge_12 : edgeExists rules "CPP-44p2" "44(1)(d)" .notwithstanding = true := by decide
theorem combo_edge_13 : edgeExists rules "CPP-63-7-1" "63(7)" .exception = true := by decide
theorem combo_edge_14 : edgeExists rules "CPP-63-8" "63(3)" .exception = true := by decide
theorem combo_edge_15 : edgeExists rules "CPP-63-9" "63(4)" .exception = true := by decide
theorem combo_edge_16 : edgeExists rules "CPP-63-10" "63(5)" .exception = true := by decide
theorem combo_edge_17 : edgeExists rules "CPP-63p1-1" "63(1)" .exception = true := by decide
theorem combo_edge_18 : edgeExists rules "CPP-63p1-1" "63(2)" .exception = true := by decide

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

end CaLaw.Rules.CppSurvivorDeathEntitlement
