/-!
# CaLaw.Rules: typed rules for the F6 rules-layer pilot

Hand-encoded rules for a bounded slice of two Acts (the Criminal
Code, C-46, and the Income Tax Act, I-3.3). Each rule records the
kind of norm the provision states, the provision it comes from, a
one-sentence statement in our words, the conditions the provision
attaches, its override edges, and a verbatim quote of the source
words. The quote is checked mechanically against the official XML
by tools/rules_pilot.py (executable layer); the checks in the
slice files themselves are kernel-proved with `decide`.

Representation choices, stated plainly (the pilot report in
CHARTER.md carries the full account):

- A rule is data, not a formula. The pilot tests whether the
  encoding is faithful (a second reader measures that), not
  whether legal reasoning can be automated over it.
- Overrides are edges, not deletions. A provision that says
  "subject to X", "notwithstanding Y", "for greater certainty"
  or "except ..." keeps its own rule, and the edge names the
  target provision and quotes the override words. A target that
  is not itself encoded in the slice (another Act, a whole Part,
  a fact rather than a provision) is carried with
  `targetEncoded = false`; the kernel check proves that every
  edge marked encoded does resolve to an encoded provision.
- Computation provisions (a tax rate schedule, the definition
  of taxable income) are carried as `definition` rules: they
  define the computed amount. Principle statements (the purpose
  of sentencing) are also carried as `definition` rules, of the
  purpose. The seven kinds are the ones the F6 brief named;
  where a provision strains them, the strain is recorded in the
  pilot report, not hidden.

Stage 1 extension (Canada Workers Benefit, Dec 9, 2026): the
pilot report named two missing kinds, and the tax Act's
computations named a third gap. The core now also carries an
`applicationGate` kind (a provision that fixes when another
rule applies), a `saving` kind (a provision that preserves a
status or a right against a rule that would otherwise remove
it), and, on every rule, three further fields with defaults
(so the pilot encodings compile unchanged): `formula`, a typed
arithmetic expression over exact amounts, for provisions that
compute; `amounts`, the rule's quantity constants (dollar
amounts, rates, counts of days, weeks or years) as exact
values; and `defLinks`, the encoded definitions the rule
depends on. Amounts are exact rationals carried as a
numerator/denominator pair: Lean core provides no arithmetic
instances for its own rational type, and the statute states
no rounding rule, so none is invented.

Stage 4a extension (design plan v2, Dec 11, 2026): the core
now also carries `Cond`, a typed condition over typed domain
structures (`Taxpayer`, `TaxYear`, `ResidencyStatus`), and a
further field on every rule, `cond`, optional and defaulting
to none like the stage 1 fields. A condition is a real Lean
predicate carried as data, in the pattern of `Expr`; there
is no string atom. Prose conditions stay in a rule's
`conditions` field until the rule is lifted, and a lifted
rule carries its `Cond` beside the prose.
-/

namespace CaLaw.Rules

/-- The kind of norm a provision states. The first seven are
    the F6 pilot's; `applicationGate` and `saving` are the
    stage 1 extension the pilot report called for. -/
inductive RuleKind where
  | duty
  | prohibition
  | permission
  | power
  | definition
  | penalty
  | exemption
  | applicationGate
  | saving
  deriving DecidableEq, Repr

/-- How one provision overrides, limits or clarifies another.
    `deeming` is the statutory fiction case: the provision
    directs that a thing be treated as another thing. -/
inductive OverrideKind where
  | subjectTo
  | notwithstanding
  | forGreaterCertainty
  | exception
  | deeming
  deriving DecidableEq, Repr

/-- One override edge out of a rule. `target` is the provision
    designation overridden (for example `"18(1)(a)"`), or, when
    the override aims outside the slice, the words that name
    the target (for example `"this Part"`). `words` quotes the
    override words in the source. `note` records anything the
    second reader needs to know about the edge. -/
structure OverrideEdge where
  kind : OverrideKind
  target : String
  targetEncoded : Bool
  words : String
  note : String
  deriving DecidableEq, Repr

/-- An exact quantity: `num / den` of the unit in play (dollars
    in a formula; a count of days, weeks or years in an
    `amounts` entry, where the entry's name carries the unit).
    Equality and order are by cross-multiplication, so values
    need no normalisation and every operation below reduces
    in the kernel. -/
structure Amount where
  num : Int
  den : Nat
  deriving DecidableEq, Repr

/-- A whole number of units as an amount. -/
def Amount.ofInt (n : Int) : Amount := ⟨n, 1⟩

/-- Cross-multiplication equality of amounts. -/
def amountEq (a b : Amount) : Bool := a.num * b.den == b.num * a.den

/-- Cross-multiplication less-than-or-equal on amounts. -/
def amountLe (a b : Amount) : Bool := a.num * b.den ≤ b.num * a.den

def amountAdd (a b : Amount) : Amount :=
  ⟨a.num * b.den + b.num * a.den, a.den * b.den⟩

def amountSub (a b : Amount) : Amount :=
  ⟨a.num * b.den - b.num * a.den, a.den * b.den⟩

def amountMul (a b : Amount) : Amount := ⟨a.num * b.num, a.den * b.den⟩

def amountMin (a b : Amount) : Amount := if amountLe a b then a else b

def amountMax (a b : Amount) : Amount := if amountLe a b then b else a

/-- The amount, if any, by which `a` exceeds `b`: the statute's
    own formula shape, floored at zero. -/
def amountExcess (a b : Amount) : Amount := amountMax (Amount.ofInt 0) (amountSub a b)

/-- A typed arithmetic expression over amounts, for provisions
    that compute. `rate r e` is the fraction `r` of `e`;
    `excess a b` is the amount, if any, by which `a` exceeds
    `b`. Variables are named amounts computed elsewhere (an
    individual's working income, adjusted net income, and so
    on); an environment supplies their values. -/
inductive Expr where
  | lit : Amount → Expr
  | var : String → Expr
  | add : Expr → Expr → Expr
  | sub : Expr → Expr → Expr
  | mul : Expr → Expr → Expr
  | rate : Amount → Expr → Expr
  | lesser : Expr → Expr → Expr
  | greater : Expr → Expr → Expr
  | excess : Expr → Expr → Expr
  deriving DecidableEq, Repr

/-- Look up a variable in an evaluation environment; an unbound
    variable is zero, and the encodings state the variables
    they use. -/
def lookupAmount (env : List (String × Amount)) (n : String) : Amount :=
  match env with
  | [] => Amount.ofInt 0
  | (k, v) :: rest => if k == n then v else lookupAmount rest n

/-- Evaluate an expression under an environment. -/
def evalExpr (env : List (String × Amount)) : Expr → Amount
  | .lit q => q
  | .var n => lookupAmount env n
  | .add a b => amountAdd (evalExpr env a) (evalExpr env b)
  | .sub a b => amountSub (evalExpr env a) (evalExpr env b)
  | .mul a b => amountMul (evalExpr env a) (evalExpr env b)
  | .rate r e => amountMul r (evalExpr env e)
  | .lesser a b => amountMin (evalExpr env a) (evalExpr env b)
  | .greater a b => amountMax (evalExpr env a) (evalExpr env b)
  | .excess a b => amountExcess (evalExpr env a) (evalExpr env b)

/-- A taxation year, identified by its calendar year. One
    of the typed domain structures of design plan rule 2:
    conditions are predicates over structures like this one,
    never over strings. -/
structure TaxYear where
  year : Nat
  deriving DecidableEq, Repr

/-- An individual's residency in Canada for a taxation
    year, at the grain the benefit provisions state it:
    resident throughout the year, or not. Finer statuses
    (deemed residence, part-year residence) arrive with the
    blocks that state them. -/
inductive ResidencyStatus where
  | residentThroughout
  | notResidentThroughout
  deriving DecidableEq, Repr

/-- A named yes-or-no fact about a taxpayer, of the kind a
    provision's conditions turn on. The vocabulary starts
    with the facts the Canada Workers Benefit eligibility
    conditions use; a block that needs a new fact adds a
    constructor here rather than encoding the fact as a
    string. Where a fact names a status another rule
    defines (an eligible spouse), the defining rule's own
    condition states the criteria. -/
inductive TaxpayerFact where
  | ineligibleIndividual
  | filesReturn
  | hasCohabitingSpouseOrPartner
  | isParentOfResidentChild
  | hasEligibleSpouse
  | hasEligibleDependant
  | mayDeductDisabilityAmount
  | spouseMayDeductDisabilityAmount
  deriving DecidableEq, Repr

/-- A taxpayer in a taxation year: the typed domain
    structure the tax conditions are predicates over. The
    fields are the facts and measures the encoded
    provisions' conditions turn on; the amounts a
    computation needs stay in the `Expr` environments,
    not here. -/
structure Taxpayer where
  taxYear : TaxYear
  ageAtYearEnd : Nat
  residency : ResidencyStatus
  ineligibleIndividual : Bool
  filesReturn : Bool
  hasCohabitingSpouseOrPartner : Bool
  isParentOfResidentChild : Bool
  hasEligibleSpouse : Bool
  hasEligibleDependant : Bool
  mayDeductDisabilityAmount : Bool
  spouseMayDeductDisabilityAmount : Bool
  deriving DecidableEq, Repr

/-- Whether a named fact holds of a taxpayer. -/
def factHolds (t : Taxpayer) : TaxpayerFact → Bool
  | .ineligibleIndividual => t.ineligibleIndividual
  | .filesReturn => t.filesReturn
  | .hasCohabitingSpouseOrPartner => t.hasCohabitingSpouseOrPartner
  | .isParentOfResidentChild => t.isParentOfResidentChild
  | .hasEligibleSpouse => t.hasEligibleSpouse
  | .hasEligibleDependant => t.hasEligibleDependant
  | .mayDeductDisabilityAmount => t.mayDeductDisabilityAmount
  | .spouseMayDeductDisabilityAmount => t.spouseMayDeductDisabilityAmount

/-- A typed condition: a provision's conditions carried as
    data over the typed domain structures, in the pattern
    of `Expr`. Stage 4a of the design plan. There is no
    string atom: a leaf is a named taxpayer fact, the
    residency status, or an age comparison, and conditions
    combine with `and`, `or` and `not`. A rule that has
    not been lifted carries no `Cond`; its conditions stay
    in its `conditions` field as prose, recorded as marked
    debt. -/
inductive Cond where
  | fact : TaxpayerFact → Cond
  | residentThroughout : Cond
  | ageAtLeast : Nat → Cond
  | ageBelow : Nat → Cond
  | and : Cond → Cond → Cond
  | or : Cond → Cond → Cond
  | not : Cond → Cond
  deriving DecidableEq, Repr

/-- Evaluate a typed condition against a taxpayer. -/
def evalCond (t : Taxpayer) : Cond → Bool
  | .fact f => factHolds t f
  | .residentThroughout => t.residency == .residentThroughout
  | .ageAtLeast n => n ≤ t.ageAtYearEnd
  | .ageBelow n => t.ageAtYearEnd < n
  | .and a b => evalCond t a && evalCond t b
  | .or a b => evalCond t a || evalCond t b
  | .not a => !evalCond t a

/-- Atomic statutory facts for `ita-partnerships-trusts` (Income Tax Act,
    `I-3.3`, Subdivision J Partnerships & Subdivision K Trusts, ss. 96-108). -/
inductive ItaPtFact where
  | taxpayerIsPartner
  | taxpayerCeasedToBePartnerInFiscalPeriod
  | principalActivityBusinessInCanada
  | membersAgreedToAllocateShare
  | retiringPartnerOfThisPartnership
  | retiringPartnerOfPredecessorWithAllocationAgreement
  | recipientIsRetiringPartnerSpouseEstateHeirsOrS96_1_3Person
  | isSiftPartnershipLiableUnderPartIX1
  | hasS96_1_1IncomeShareRight
  | disposesOfRightInTaxationYear
  | amountIncludedUnderS96_1_1OrS96_1_2
  | hasS96_1_1RightAtDeath
  | partnershipCarriesOnBusinessInCanada
  | deemedMemberUnderS96_1_1a
  | fiscalPeriodEndsInTaxationYear
  | fractionCCannotBeDetermined
  | fiscalPeriodEndedBeforeOrIncludes2000TransitionDates
  | periodEndedOrBeganBefore20000228
  | periodBeganIn20000228To20001017
  | deemedFractionIsThreeFourths
  | deemedFractionIsTwoThirds
  | deemedFractionIsOneHalf
  | individualTransferredOrLentPropertyToPerson
  | propertyOrSubstitutedPropertyIsPartnershipInterest
  | personWasSpecifiedMemberInFiscalPeriod
  | isLimitedPartnerInYear
  | taxpayerIsPartnership
  | lossFromNonFarmingBusinessOrProperty
  | isLimitedPartnerAtParticularTime
  | acquiredInterestFromNonPartnershipTransferor
  | isExemptPartnershipInterestS96_2_5
  | appliesAtTimeOrWithin3YearsAfter
  | liabilityLimitedByGoverningLaw
  | llpShieldOnlyForOthersFault
  | entitledToS96_2_2dBenefit
  | existenceReasonLimitingLiabilityNotEffectiveBusiness
  | dispositionArrangementToAvoidS96_2_4
  | isPrescribedPartnershipInterest
  | activeBusinessOrRentalSinceBefore19860226
  | substantialPost19860225CapitalOrDebtIncrease
  | meetsS96_2_5SafeHarbourAToC
  | amountOwingRepaid
  | partOfSeriesOfLoansAndRepayments
  | taxpayerContributedCapitalToPartnership
  | partnershipOrNonArmsLengthMakesLoanOrRepaysCapital
  | isEnumeratedPartnershipElectionS96_3
  | executedOnBehalfOfAllFiscalPeriodMembers
  | taxpayerHasAuthorityToActForPartnership
  | isS97_2OrS98_3Election
  | madeByS96_4Deadline
  | madeInPrescribedForm
  | penaltyEstimatePaidWhenMade
  | ministerConsidersJustAndEquitable
  | isAmendmentOfS97_2Election
  | isLateOrAmendedS97_2ElectionUnderS96_5Or5_1
  | isLateS98_3ElectionUnderS96_5Or5_1
  | penaltyAssessedUnderS96_7
  | canadianResidentBecomesPartnerOrMemberBecomesResident
  | noMemberResidentInCanadaImmediatelyBefore
  | mainReasonPartnerResidentInCanadaIsAvoidS96_8
  | upperTierPartnershipIsMemberOfLowerTierPartnership
  | transferorIsPartnerImmediatelyAfter
  | isCapitalOrResourcePropertyOrInventory
  | isExcludedS10_1EligibleDerivative
  | isCanadianPartnershipImmediatelyAfter
  | allMembersJointlyElectTimelyS96_4
  | validS97_2ElectionApplies
  | seriesIncludesControlAcqWindUpAnd88_1dBump
  | dispositionAfterSubsidiaryControlAcquisition
  | propertyIs88_1dClauseAToCOrHoldingPartnership
  | subsidiaryIsOrHoldsInterestInTaxpayer
  | isDepreciableProperty
  | capitalCostExceedsProceedsOfDisposition
  | transferorIsIndividual
  | costIncludedInS8_1rOrSToolDeduction
  | partnershipWouldCeaseToExist
  | allPropertyNotYetDistributed
  | partnershipContinuedUnderS98_1
  | atEndOfPartnershipFiscalPeriod
  | s53_2DeductionsExceedCostPlusS53_1Additions
  | acquiringTaxpayerWasPartnerImmediatelyBefore
  | canadianPartnershipCeasesToExist
  | allPropertyDistributedToFormerMembersEqually
  | s98_5Applies
  | s85_3Applies
  | isNonDepreciableCapitalProperty
  | s98_3RolloverApplies
  | s98_5RolloverApplies
  | singleFormerMemberCarriesOnBusinessAlone
  | proprietorContinuesUsingReceivedPartnershipProperty
  | allPropertyTransferredToSuccessorCanadianPartnership
  | newPartnershipOnlyHasPredecessorMembers
  | isRightOtherThanS96_1_1IncomeShare
  | holdsResidualInterestUnderS98_1
  | originalPartnershipCeasedOrWouldHaveButForS98_1
  | taxpayerHeldS98_1_1aRightsAtTime
  | otherPartnershipMembersAgreeToSatisfyRights
  | acquisitionByVirtueOfIndividualDeath
  | s98_1AppliedImmediatelyBeforeDeath
  | taxpayerIsIndividual
  | s249_1_4AppliesToPartnership
  | isS99_2Election
  | individualResidentInCanadaAtDeemedEnd
  | individualElectsItarMultiFiscalPeriod
  | taxpayerDisposesOfPartnershipInterest
  | interestAcquiredByS100_1_1aToD
  | s100_1_2DeMinimisApplies
  | s100_1_3CanadianPeExceptionApplies
  | acquirerIsS149TaxExempt
  | acquirerIsNonResident
  | acquirerIsS100_1_1cLookThroughPartnership
  | acquirerIsS100_1_1dLookThroughNonMftTrust
  | acquirerIsDiscretionaryTrust
  | propertyUsedInCanadianPeBeforeAndAfter
  | purposeOfDilutionOrAlterationIsAvoidS100_1
  | sameSeriesIncludesS100_1_1aToDAcquisitionOrAlteration
  | triggeredByS100_1_4
  | interestPassesToNewCorpOnAmalgamationOrMerger
  | predecessorRelatedToNewCorp
  | propertyWasPartnershipInterestBeforeDeath
  | taxpayerIsOrBecomesPartner
  | partnershipHoldsCorporateShareDirectlyOrIndirectly
  | previouslyDisposedInterestOrAcquiredS100_3Right
  | paymentMadeAfterPriorDispositionOrAcquisition
  | amountWouldBeS53_1eIvContribution
  | paidPursuantToLegalObligation
  | partnerAtEndOfFarmlandDispositionYear
  | lossNotDeductibleUnderS31
  | lossNotDeductedInThatOrPrecedingYear
  | withinS101cAndDCaps
  | membersAgreedToShareInSpecifiedProportion
  | principalReasonIsTaxReductionOrPostponement
  | nonArmsLengthPartnersAgreedToShare
  | agreedShareIsNotReasonable
  | trustOrEstateReferenceApplies
  | isBareTrustAgentForAllBeneficiaries
  | isExceptionProvisionForBareTrust
  | isS108_1ParaAToE1Trust
  | beneficiallyInterestedSolelyViaS104_1_1aToE
  | isTrustForS104_4
  | isNonExemptNonDepreciableCapPropOrInventoryLand
  | isPost1971SpousalOrClpTrust
  | isAlterEgoTrustPost1999
  | electedOutOfAlterEgoInFirstReturn
  | isJointSpousalOrClpTrustPost1999
  | isQualifyingPre1972SpousalTrust
  | isLiabilityFinancedCapitalDistToAvoidDeathTax
  | isPreEmigrationS73_1TransferAndCeasedResidence
  | isS73Or107_4IndividualNoChangeBeneficialTransfer
  | is21YearDeemedDispositionDay
  | isS104_4DeemedDispositionDay
  | isNonExemptDepreciablePropertyOfTrust
  | trustHoldsNisaFundNo2UnderS70_6_1b
  | spouseOrClpDiesOnDay
  | trustOwnsNonExemptResourceProperty
  | qualifyingPropertyTransferredTrustToTrustUnder107_2Or107_4Or248_1f
  | isExemptMatchingCategoryTrustTransferWhileAlive
  | isSpecializedTrustS104_6aToA4
  | beneficiaryIsDesignatedBeneficiaryS210_3
  | trustResidentInCanadaThroughoutYear
  | trustDeemedResidentUnderS94_3
  | isPartXIIIAmountPayableToNonResidentBeneficiary
  | treatyLimitationEstablishedToMinister
  | isEstateArisingOnIndividualDeath
  | paymentIsGiftDeductedUnderS118_1
  | isPersonalTrust
  | mainPurposePropertyPctExceedsIncomePct
  | acquiredRightToTrustInterestOrProperty
  | mainPurposeOfAcquisitionAvoidS104_7_1
  | disposesRightNotByExerciseOrDisposesInterestOrProp
  | hasS104_14PreferredBeneficiaryDesignations
  | isNonParaAS108_1TrustWithAmountPayable
  | isEbpTrustEmployerBeneficiaryPaidInYear
  | trustNotExemptUnderS149_1ThroughoutYear
  | designatedInTrustPartIReturn
  | withinS104_13_1Limit
  | withinS104_13_2Limit
  | isS104_13_1Or13_2Designation
  | deathIsMeasuringDeathUnderS104_4aA1OrA4
  | trustAndPreferredBeneficiaryJointlyElect
  | withinS104_15AllocableAmount
  | isSpousalOrAlterEgoOrJointTrustWithMeasuringAlive
  | preferredBeneficiaryIsMeasuringBeneficiary
  | interestSolelyContingentOnCapitalBeneficiaryDeath
  | siftTrustHasNonDeductibleDistributionsAmount
  | amountBecamePayableToBeneficiaryInYear
  | incomeNotPayableInYear
  | rightVestedNonDiscretionarily
  | hasFutureConditionOtherThanSurvivalToMaxAge
  | taxpayerIsBeneficiaryInTrustYear
  | reasonablyPartOfBeneficiaryTrustIncome
  | withinTotalTaxableCanadianDividendsReceived
  | nonTaxableDividendFromCanadianCorp
  | beneficiaryResidentInCanada
  | trustIsMutualFundTrustThroughoutYear
  | withinNetTaxableCapitalGains
  | filedReturnFor19940222Year
  | solelyDueToS110_6_25To27ElectionOrRevocation
  | filedWithAmendedReturnAtSameTime
  | s104_21_01ActionAffectsS104_21_2
  | makesAndFilesMatchingS104_21_2Action
  | actionUnderS104_21Or21_2PerS104_21_01
  | isPersonalOrS7_2Trust
  | trustDesignatesUnderS104_21
  | deemedQffpGainUnderS104_21_2bIiA
  | trustCompliesWithS104_21_22
  | deemedQsbcGainUnderS104_21_2bIiB
  | trustCompliesWithS104_21_24
  | excludedAlreadyInS104_21_21Qffp
  | trustComputesNetTaxableCapitalGains
  | withinTrustForeignSourceIncome
  | beneficiaryHasS104_22ForeignSourceDesignation
  | trustIsGraduatedRateEstate
  | amountPaidInYearToBeneficiary
  | beneficiaryEntitledToEnforcePaymentInYear
  | trustResidentInCanada
  | greReceivesPensionOrForeignRetirementBenefit
  | designatedSolelyToThisBeneficiaryInReturn
  | beneficiaryIsSpouseOrClp
  | beneficiaryIsInfirmDependantChildOrGrandchild
  | beneficiaryIsChildOrGrandchild
  | benefitWouldBeS60jAmountForBeneficiary
  | greReceivesNonPeriodicDpspDeathLumpSum
  | deceasedWasParticipatingEmployerEmployee
  | includedInTrustIncomeUnderS147_10AndDesignated
  | greReceivesDeathBenefitInRecognitionOfService
  | amountDeemedPaidUnderS210_2_3
  | receivedBenefitFromOrUnderTrust
  | valueOtherwiseRequiredInIncome
  | valueDeductedUnderS53_2h
  | trustPaidOutOfIncomeForPropertyUpkeepOrTaxes
  | propertyRequiredMaintainedForBeneficiaryUse
  | incomeInterestAmountIncludedUnderS106_2Or104_13
  | deductedUnderS112_1Or138_6
  | acquiredFromImmediatePriorBeneficiary
  | nonNilCostUnderS128_1_1cOr4c
  | taxpayerDisposesOfIncomeInterest
  | trustDistributesPropertyToBeneficiary
  | inSatisfactionOfIncomeInterest
  | isPersonalOrPrescribedTrust
  | disposesOfCapitalInterestForGain
  | interestEverAcquiredForConsideration
  | trustIsNonResidentAtDisposition
  | taxpayerIsMutualFundTrust
  | disposesOfCapitalInterest
  | hasRelevantPriorS104_19Or20Dividends
  | partnerIsPartnershipOrMft
  | capitalInterestIsCapitalProperty
  | elected1994S110_6_19OnInterestAndTrustDidNot
  | nonNilCostUnderPre1993S48Or111_4eOr128_1
  | s10InventoryValuationOfCapitalInterest
  | isSiftTrustWindUpEvent
  | distributionInSatisfactionOfCapitalInterest
  | s107_2RolloverApplies
  | trustElectsInPrescribedFormS107_2_001
  | propertyIsTaxableCanadianProperty
  | propertyIsCanadianPeBusinessCapPropOrInventory
  | beneficiaryElectsInPrescribedFormS107_2_002
  | qualifiesAsPersonalTrustPrincipalResidence
  | trustElectsInReturnS107_2_01
  | s107_3_1Or88_1Or132_2Applies
  | makesS107_2_1DistributionsInYear
  | electsInPrescribedFormS107_2_11
  | isCanadianDollarCashDistribution
  | s107_2_11ElectionMadePost20001220Pre2003
  | beneficiaryProceedsDeterminedUnderS107_2_1e
  | fromS39_1FlowThroughEntityTrust
  | propertyIsMoney
  | timelyPrescribedElectionS107_2_2
  | s88_1Applies
  | isSingleClassShareOfTaxableCanadianCorp
  | trustIsSiftWindUpEntity
  | triggeredByS107_3
  | isPara104_4aTrust
  | recipientIsMeasuringBeneficiary
  | distributionOnOrBeforeDeathReacquisitionOrCessation
  | propertyIsExcludedProperty
  | s75_2Or94_8_2AttributionAppliedWithoutFmvDisp
  | recipientIsContributorOrS73_1Eligible
  | contributorInExistenceAtDistribution
  | pre20021221S107_4QualifyingDispByCorpOrPartnership
  | beneficiaryIsThatCorpOrPartnership
  | recipientIsNonResidentOrNonCanadianPartnership
  | isNroSharesOrS128_1_4bProperty
  | s107_2DisappliedSolelyByS107_5OnTcp
  | vendorWouldOtherwiseHaveLoss
  | lossAccruedWhileHeldByTrust
  | neitherVendorNorAffiliatedHeldCapitalInterest
  | isElhtEmployeeEbpOrParaA1Trust
  | isRcaTrust
  | isBeneficiaryUnderQet
  | propertyOfQetTransferredForInterest
  | trustCeasesToBeQet
  | trustIsQetDuringTaxationYear
  | transferorIsPersonOrPartnership
  | noChangeInBeneficialOwnership
  | proceedsNotOtherwiseDetermined
  | transfereeTrustResidentInCanada
  | transferorIsTrust
  | noOtherBeneficiaryRightS104_1_1
  | prohibitedNonParaAE1ToParaAE1Transfer
  | partOfProhibitedS107_4_1gSeries
  | prohibitedPost19991217Consideration
  | s73_1AppliesOrWouldApply
  | sameSpecialTrustTypeIfListedS107_4_1j
  | noConsiderationForTrustSplit
  | identicalBeneficiaryValuePerProperty
  | isSameAnnuitantFhsaRrspRrifTransfer
  | isPara107_4_2aTransferWithShareAndMoney
  | substitutesForFractionalShareInterest
  | valueNotExceedingFractionalShareFmv
  | isQualifyingDispositionS107_4_1
  | capitalInterestVestedIndefeasibly
  | interestsOrdinarilyDisposedAtNetAssetFmv
  | computingTrustAccumulatingIncome
  | isBeneficiaryRightUnderTrust
  | isRightToEnforcePayment
  | acquiredPre2000AndDisposedPre200003
  | isIncomeInterestInTrust
  | forS107_3_1Or107_4OrForeignAffiliateTrust
  | assumedDebtApplicableToDistributedProperty
  | distributionConditionalOnDebtAssumption
  | computingEligibleTaxableCapitalGains
  | ownedByTrustAtEndOf2016AndDistributedAfter2016
  | isEligiblePrTrustUnderS54c1Iii1Post2016
  | wouldQualifyAsPrincipalResidenceIgnoringIii1
  | isBeneficiaryRightToIncomeUnderPersonalTrust
  | createdByWillOfPre1972Decedent
  | createdInterVivosPre19710618
  | spouseExclusiveIncomeAndNoOtherUseThroughoutPeriod
  | beneficiaryAtTrustYearEndResidentInCanada
  | isDtcEligibleS118_3
  | isInfirmDependantS118_6
  | pre104_14IncomeLeS118_1_1F
  | isSettlorOrQualifyingFamilyMember
  | isTestamentaryTrust
  | soleCreatorContributedMajorityFmv
  | jointSpouseClpCreatorsContributedMajorityFmv
  | aroseOnAndAsConsequenceOfIndividualDeath
  | disqualifiedUnderS108_1TestamentaryTrustAToD
  | isInterVivosOrTestamentaryTrust
  | isS108_1ParaFToHTrust
  | forS104_4To15Or105To107Context
  | forS104_4To15OnlyContext
  | isQualifyingRenovationExpenditureS118_04Or041Or122_92
  | isDeathYearTaxPaymentUnderS104_13_4bJointElection
  | isInterVivosUnitTrust
  | passiveOrRealEstateUndertakingWithClosedEndTests
  | isPre1994GrandfatheredRealEstateUnitTrust
  | isInterestRateHedgeOnS108_2bIiiDebt
  | isTrustLawIncomeContext
  | trustCreatedByTaxpayer
  | safeHarbourDeathDutiesOrTrustTaxes
  | safeHarbourPrincipalResidenceOccupation
  | beneficiaryIncomeInclusionOrTrustDeductionUnderPartI
  | termsOfTrustVaried
  | acquiredSolelyInSatisfactionOfEnforcePaymentRight
  | allPropertyTransferInterestsAcquiredByOneOrRelatedPersons
  deriving DecidableEq, Repr

/-- Typed case facts for `ita-partnerships-trusts` predicates. -/
structure ItaPtCase where
  facts : List ItaPtFact := []
  dateYmd : Nat := 0
  year : Nat := 0
  months : Nat := 0
  days : Nat := 0
  ageYears : Nat := 0
  survivalAgeYears : Nat := 0
  pct : Nat := 0
  amountCents : Nat := 0
  deriving DecidableEq, Repr

/-- Typed condition predicates for `ita-partnerships-trusts`. -/
inductive ItaPtCond where
  | fact : ItaPtFact → ItaPtCond
  | dateGt : Nat → ItaPtCond
  | dateGe : Nat → ItaPtCond
  | yearGt : Nat → ItaPtCond
  | yearLt : Nat → ItaPtCond
  | monthsLe : Nat → ItaPtCond
  | daysLe : Nat → ItaPtCond
  | ageGe : Nat → ItaPtCond
  | ageLt : Nat → ItaPtCond
  | survivalAgeLe : Nat → ItaPtCond
  | pctLe : Nat → ItaPtCond
  | pctGe : Nat → ItaPtCond
  | amountCentsGt : Nat → ItaPtCond
  | amountCentsLe : Nat → ItaPtCond
  | and : ItaPtCond → ItaPtCond → ItaPtCond
  | or : ItaPtCond → ItaPtCond → ItaPtCond
  | not : ItaPtCond → ItaPtCond
  deriving DecidableEq, Repr

/-- Evaluate an `ItaPtCond` predicate against an `ItaPtCase`. -/
def evalItaPtCond (c : ItaPtCase) : ItaPtCond → Bool
  | .fact f => c.facts.contains f
  | .dateGt n => n < c.dateYmd
  | .dateGe n => n ≤ c.dateYmd
  | .yearGt n => n < c.year
  | .yearLt n => c.year < n
  | .monthsLe n => c.months ≤ n
  | .daysLe n => c.days ≤ n
  | .ageGe n => n ≤ c.ageYears
  | .ageLt n => c.ageYears < n
  | .survivalAgeLe n => c.survivalAgeYears ≤ n
  | .pctLe n => c.pct ≤ n
  | .pctGe n => n ≤ c.pct
  | .amountCentsGt n => n < c.amountCents
  | .amountCentsLe n => c.amountCents ≤ n
  | .and a b => evalItaPtCond c a && evalItaPtCond c b
  | .or a b => evalItaPtCond c a || evalItaPtCond c b
  | .not a => !evalItaPtCond c a

/-- One hand-encoded rule. `provision` is the designation of
    the provision encoded (for example `"25(3)"`); `sectionLabel` is
    its section label in the structural layer (for example
    `"25"`). `statement` is the rule in our words; `quote` is
    the source's words, verbatim from the official XML text
    layer (whitespace normalised, marginal notes excluded
    where they interleave). The last three fields are the
    stage 1 extension and default to empty, so the pilot
    encodings stand unchanged: `formula` is the provision's
    computation as a typed expression, where it computes;
    `amounts` is the rule's quantity constants as exact
    values (dates and deadlines are not quantities and live
    in `conditions`); `defLinks` is the ids of the encoded
    definition rules this rule depends on. The stage 4a
    field `cond` defaults to none the same way: it is the
    provision's conditions lifted into a typed `Cond`,
    where the rule has been lifted; the prose stays in
    `conditions` either way. -/
structure Rule where
  id : String
  provision : String
  sectionLabel : String
  kind : RuleKind
  actor : String
  statement : String
  conditions : List String
  overrides : List OverrideEdge
  quote : String
  formula : Option Expr := none
  amounts : List (String × Amount) := []
  defLinks : List String := []
  cond : Option Cond := none
  itaPtCond : Option ItaPtCond := none
  deriving DecidableEq, Repr

/-- Evaluate a rule's typed `itaPtCond` against an `ItaPtCase`; returns `false`
    when the rule has no lifted `itaPtCond`. -/
def evalRuleItaPtCond (r : Rule) (c : ItaPtCase) : Bool :=
  match r.itaPtCond with
  | some k => evalItaPtCond c k
  | none => false

/-- All rule ids in the list are distinct. -/
def idsUnique (rules : List Rule) : Bool :=
  (rules.map (·.id)).eraseDups.length == rules.length

/-- Every rule's section exists in the structural layer's
    section label list for the Act. -/
def sectionsExist (labels : List String) (rules : List Rule) : Bool :=
  rules.all (fun r => labels.contains r.sectionLabel)

/-- Prefix check on character lists. `String.startsWith` does
    not reduce in the kernel in Lean 4.23, so the provision
    check below is stated on `String.toList` instead. -/
def charsPrefixOf : List Char → List Char → Bool
  | [], _ => true
  | _ :: _, [] => false
  | a :: as, b :: bs => a == b && charsPrefixOf as bs

/-- Every rule's provision designation is its section label,
    or the section label followed by a parenthesised
    subdivision. -/
def provisionsMatchSections (rules : List Rule) : Bool :=
  rules.all (fun r =>
    r.provision == r.sectionLabel ||
      charsPrefixOf (r.sectionLabel ++ "(").toList r.provision.toList)

/-- Every rule carries a non-empty source quote. -/
def quotesPresent (rules : List Rule) : Bool :=
  rules.all (fun r => !r.quote.isEmpty)

/-- Every override edge marked `targetEncoded` resolves to the
    provision of some rule in the same list. -/
def overridesResolve (rules : List Rule) : Bool :=
  rules.all (fun r => r.overrides.all (fun o =>
    !o.targetEncoded || rules.any (fun r2 => r2.provision == o.target)))

/-- Every definition link of every rule names a rule in the
    definition list: the definition graph has no dangling
    edges. -/
def defLinksResolve (definitionIds : List String) (rules : List Rule) : Bool :=
  rules.all (fun r => r.defLinks.all (fun d => definitionIds.contains d))

/-- A named override edge exists: the rule `id` carries an
    override of kind `kind` aimed at `target`. Used for the
    combination checks: facts about how encoded rules interact,
    proved over the encoding, not legal conclusions. -/
def edgeExists (rules : List Rule) (id target : String)
    (kind : OverrideKind) : Bool :=
  rules.any (fun r => r.id == id && r.overrides.any
    (fun o => o.target == target && o.kind == kind))

end CaLaw.Rules
