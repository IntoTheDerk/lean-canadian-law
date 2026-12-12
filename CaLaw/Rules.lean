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

/-- Atomic factual predicates for Excise Tax Act (E-15) block `eta-registration-filing`. -/
inductive EtaRfFact where
  | acquiredForUseOrSupplyPrimarilyInCommercialActivities
  | agreedToSupplyCanadianPerformedServices
  | agreedToSupplyIppForCanadianUseOrCanadianPropertyOrService
  | allKnownRequiredReturnsUnderSevenListedActsFiled
  | allPreAppointmentReturnsFiledAndAmountsRemittedOnOrBeforeFiling
  | amountPreviouslyClaimedOrIncludedInPrecedingPeriod
  | amountPreviouslyIncludedInPrecedingFiscalYear
  | applicationMadeUnderS240_1_4bToAddSlfiToGroup
  | appliedForRegistrationUnderSubdivD
  | appliesForPartIXRegistration
  | appliesToRegisterPrescribedS240_1_3SlfiGroup
  | baseYearDaysPositive
  | becomesMemberOfExistingGroupRegisteredUnderSubdivD
  | becomesMemberOfExistingGroupRequiredToBeRegistered
  | becomesRegistrantOnParticularDay
  | becomesSlfiDuringPeriodEndingInFiscalYear
  | biaTrusteeAppointedForBankruptRegistrant
  | carriedOnBusinessInYearForItaPurposes
  | carriesOnBusinessInCanada
  | carriesOnBusinessOutsideCanadaOrdinaryCourse
  | carriesOnTaxiBusiness
  | ceasesAnnualReportingAtStartOfFiscalMonth
  | ceasesToBeRegistrantOnParticularDay
  | claimedOnOrBefore2YrAfterFyReturnDueDate
  | claimedOnOrBefore4YrReturnDueDate
  | claimedOnOrBeforeDueDateOfPaymentPeriodReturn
  | claimedOnOrBeforeEarlierOf2YrAfterChargeFyAnd4YrAfterPeriod
  | claimedS228_2_4InterimNetTaxRefund
  | claimingInReturnWithoutMinisterialDisallowance
  | claimsPartIXNonDivIIIRefundOrRebatePayableAtThatTime
  | computingAnnualThresholdForS245S247S248OrS225_4_1
  | computingNetTaxForReportingPeriod
  | computingQuarterlyThresholdForS245S247OrS248
  | considerationOrValueIncludedInItaCostOrAcb
  | considerationPayableOtherwise
  | considerationPayableUnderAgreement
  | divIITaxPayableOnRealPropertyOrEmissionAllowance
  | endsDayBeforeSameCalendarDayNextMonth
  | endsLastDayOfNextCalendarMonth
  | engagedInCommercialActivityInCanada
  | entersCanadaToMakeTaxableSuppliesOfAdmissions
  | failsToGiveOrMaintainSatisfactorySecurity
  | filesPrescribedCancellationRequest
  | filesPrescribedRequestToExtendRegistrationToAllCanadianActivities
  | filesPrescribedVariationRequestToTaxiOnly
  | filesReturnReportingRequiredRemittanceOrPayment
  | filesS167_11_2ElectionBeforeS167_11_7aDay
  | fiscalMonthIsFirstInFiscalYear
  | groupRegisteredUnderSubdivD
  | hasPermanentEstablishmentInCanada
  | hasSalesTaxHarmonizationAgreement
  | hypotheticalS248ElectionAtYearStartWouldBeEffective
  | interimNetTaxIsNegative
  | interimNetTaxIsPositive
  | interimRefundExceedsCounterfactualS228_3Refund
  | interimReturnFiledBeforeFinalReturnDueDate
  | involvesMakingExemptSupplies
  | isAdventureOrConcernInNatureOfTrade
  | isAllowanceCreditOrSimilarInstrument
  | isBuildingPartWithResidentialUnits
  | isBusinessCarriedOnByPerson
  | isCharityInFiscalYear
  | isCharityInPeriod
  | isCharityOnFirstDayOfFiscalYear
  | isCorpAcquiringSubstantiallyAllVotingSharesOfCommercialPropCorp
  | isCorpPartnershipOrTrustHoldingS186OperatingCorpUnitsOrDebt
  | isCorpThatWouldBeS156_1TempMemberAbsentParaA
  | isCurrencyFmvExceedsFaceValueOrNumismatic
  | isCurrencyOrNegotiablePaymentInstrument
  | isEmployeeSupplyToEmployerInOfficeOrEmployment
  | isExcludedFinancialActivityParasNToT
  | isExcludedTaxDutyOrFeeRefundRebateOrCredit
  | isExemptSupply
  | isFirstFiscalYear
  | isFixedPlaceOfBusinessOfAnotherPerson
  | isFixedPlaceOfBusinessOfPerson
  | isFloatingHome
  | isHotelMotelInnBoardingOrLodgingPremises
  | isIndividualOwnedPrimaryResidenceBuilding
  | isIndividualWithCalendarFiscalYear
  | isItaRegSchIIClass12_14_14_1Or44
  | isItaRegisteredCaaa
  | isItaRegisteredCharity
  | isItaS249_1_1biiPartnership
  | isItaTaxpayer
  | isItaTaxpayerOrS249PartnershipBranch
  | isLfiS149_1aItoX
  | isListedFinancialActivityParasAToM
  | isListedFinancialInstitution
  | isMobileHome
  | isMoney
  | isNoReopByIndividualPersonalTrustOrAllIndivPartnership
  | isNonResident
  | isNonTaxableSupplyPartOfPlatformBusiness
  | isNsOrNlOffshoreArea
  | isOfficeOrEmployment
  | isOrWouldBeItaCapitalProperty
  | isPersonPrescribedForPrescribedSlfiGroup
  | isPlatformArrangedAutomobilePassengerTransportInCanada
  | isPrescribedAllowanceCreditOrInstrument
  | isPrescribedEmissionAllowanceProperty
  | isPrescribedExcludedTaxiBusinessOrActivity
  | isPrescribedHarmonizedProvince
  | isPrescribedSlfiForS240_1_2
  | isPrescribedSlfiGroup
  | isProfessionCallingTradeManufactureOrUndertaking
  | isProperty
  | isPropertyOrServiceSuppliedOrGoodsImportedToImproveProperty
  | isProvinceOrAreaInScheduleVIII
  | isPublicInstitution
  | isPublicInstitutionInFiscalYear
  | isPublicServiceBody
  | isRealPersonalTangibleIntangibleRightShareOrChoseInAction
  | isRecipientOfS167_11QualifyingOrHypotheticalSupply
  | isRegisteredUnderSubdivD
  | isRegisteredUnderSubdivEDivII
  | isRegistrant
  | isRegularOrContinuousLeaseLicenceActivity
  | isRegulatedTaxiPassengerTransportBusinessInCanada
  | isResidentInCanada
  | isS178_1IndependentSalesContractor
  | isS178_1SalesRepresentative
  | isS238_1aiiJune15Individual
  | isS240_6SecurityRequiredPerson
  | isSecondFiscalYear
  | isSeparateParcelResidentialUnit
  | isSightseeingOrSchoolTransportOperation
  | isSlfi
  | isSlfiRequiredToFileS238_2_1FinalReturn
  | isSlfiRequiredToFileS238_2_1InterimReturn
  | isSmallSupplier
  | isSpecifiedPersonInPeriod
  | isSupplyOfPersonsRealProperty
  | isUnincPersonExemptUnderItaS149_1
  | issuedOrCreatedByRegulatorOrBodyOrAgency
  | itaFilingDueDateIsJune15FollowingYear
  | itcPreviouslyClaimedWithin2YrByUnentitledOtherPerson
  | lastReportingPeriodWasFiscalMonth
  | lastReportingPeriodWasFiscalYear
  | madeS248Election
  | makesSupplyInCanadaOfAdmissions
  | makesTaxableSupplyInCanadaInCanadianCommercialActivity
  | makesTaxableSupplyInCanadaOfAdmissionInPeriod
  | memberRegisteredUnderSubdivDOnDayBeforeEffectiveDate
  | ministerAddsSlfiToGroupUnderS241_1_2
  | ministerGaveReasonableWrittenNotice
  | ministerGaveReasonableWrittenNoticeToGroupAndPrescribedPerson
  | ministerGaveReasonableWrittenNoticeToMemberAndPrescribedPerson
  | ministerHasReasonToBelieveRegistrationRequiredAndApplicationMissed
  | ministerRegistersSlfiGroupUnderS241_1_1
  | ministerSatisfiedGroupRegistrationNotRequired
  | ministerSatisfiedMemberInclusionNotRequired
  | ministerSatisfiedRegistrationNotRequired
  | ministerSatisfiedS240RegistrationInfoProvidedAndAccurate
  | neitherAnnualNorMonthlyPeriodApplies
  | netTaxIsNegative
  | netTaxIsPositive
  | netTaxIsRemittableForPeriod
  | netTaxRefundPaidUnderS229_1
  | netTaxRefundPayableClaimedInDivVReturn
  | nextCalendarMonthHasSameCalendarDay
  | offshoreActivitiesCarriedOnInArea
  | onEffectiveDateOfS241_1RegOrS242_2_1Variation
  | onlyBusinessInCanadaIsAdmissionsSupplies
  | onlyCommercialActivityIsNonBusinessRealPropertySale
  | otherPersonActsInCanadaOnBehalfOfPerson
  | otherPersonEntitledToPartIXRefundOrRebateAtThatTime
  | otherPersonIsIndependentBrokerOrAgentInOrdinaryCourse
  | overriddenBySpecializedSubdivBNetTaxRegime
  | paidAmountAndInterestAtOrBeforeFiling
  | peInCanadaOnlyBecauseOfParaB
  | periodBeginsOnDayInCalendarMonth
  | periodDeemedSeparateUnderS251_1OrS265To267
  | periodDeterminedUnderS244_1
  | periodIsFiscalMonth
  | periodIsFiscalQuarter
  | periodIsFiscalYear
  | periodIsHypotheticalNonProfCorpTaxYear
  | periodIsItaTaxationYear
  | periodIsPartnershipFiscalPeriod
  | periodIsS244ElectedPeriod
  | periodIsTaxationYear
  | personLiableOtherwiseToPay
  | personLiableUnderAgreementToPay
  | personMakesSuppliesThroughOtherInOrdinaryCourse
  | personMakesSuppliesThroughPlace
  | personPaidTaxAfter4YrWindowAndBeforeClaim
  | personPaidTaxAfterPeriodEndAndBeforeClaim
  | personPaidTaxPayableOnAcquisitionOrImportation
  | personReceivingDeliveryPossessionOrService
  | preAppointmentItcOrDeductionClaimedInPostAppointmentPeriodReturn
  | prescribedCircumstancesAndConditionsForThirdPartyOffsetMet
  | prescribedMandatoryGroupCancellationCircumstancesApply
  | prescribedMandatoryGroupRemovalCircumstancesApply
  | priorDisentitlementSolelyForS169_4BeforeFiling
  | receivedS241_1_3NoticeOfIntent
  | regularlySolicitsOrdersForTppExportOrDeliveryToCanada
  | remitDeadlineIsApril30FollowingYear
  | remitDeadlineIsReturnDueDate
  | reportedAtLeast3MonthsBeforeS298_1Expiry
  | reportedPriorErrorInWritingAtOrBeforeFiling
  | reportingPeriodIsFiscalMonth
  | reportingPeriodIsFiscalQuarter
  | reportingPeriodIsOrWouldBeFiscalYearAbsentS251_1
  | representsSpecificCo2eQuantity
  | requiredToBeRegisteredForPartIX
  | requiredToBeRegisteredOrIncludedInGroupUnderS240
  | requiredToBeRegisteredUnderS240_1To1_2Or1_5
  | requiredUnderS211_22ToBeRegisteredUnderSubdivD
  | residentOnlyBecauseOfS132_2
  | returnFiledAfterAppointmentForPreAppointmentPeriod
  | revenueRecognizedUnderAccountingMethodOrItaForYear
  | s178_2_3DirectSellerApprovalInEffect
  | s178_5NetworkSellerApprovalInEffect
  | s225_4aiOr4aiiApplies
  | s225_4cApplies
  | s228_2_1Applies
  | s228_2_2FirstFyModificationApplies
  | s228_2_3Applies
  | s240_3_1ApprovalEffectiveOnThatDay
  | s244ElectionInEffect
  | s244_1Applies
  | s246ElectionEffective
  | s247ElectionEffective
  | s248ElectionCeasesAtStartOfQuarterUnderS248_2b
  | s248ElectionEffective
  | s248_3OrS251OrS265To267OrS322_1Applies
  | solicitsOrOffersInCanadaS143_1PrescribedMailOrCourierProperty
  | substantiallyAllLeasesProvideShortTermPossession
  | substantiallyAllNonFinServSuppliesTaxableInEitherPrev2Fy
  | supplierDidNotChargeTaxBeforeEndOf4YrWindow
  | supplierDidNotChargeTaxBeforeEndOfPeriod
  | supplierDisclosedInWritingMinisterAssessedSupplier
  | supplierRequiredOrDeemedToCollectTax
  | testingFourPrecedingCalendarQuarters
  | testingSingleCalendarQuarter
  | thresholdConsiderationExcludesGoodwillFinServCapRealPropSchVIPartV
  | usableUnderPrescribedGhgScheme
  | usableUnderRegulatorGhgScheme
  | wouldBeSmallSupplierIfApprovalAlwaysInEffect
  deriving Repr, DecidableEq, BEq

/-- Decidable condition DSL for Excise Tax Act (E-15) block `eta-registration-filing`. -/
inductive EtaRfCond where
  | fact (f : EtaRfFact)
  | not (c : EtaRfCond)
  | and (a b : EtaRfCond)
  | or (a b : EtaRfCond)
  | consLePlusPrizes (limit : Int)
  | consGtPlusPrizes (limit : Int)
  | prevYr1GrossRevLe (limit : Int)
  | prevYr2GrossRevLe (limit : Int)
  | currThresholdGt (limit : Int)
  | prevThresholdGt (limit : Int)
  | qtrThresholdGt (limit : Int)
  | currThresholdLe (limit : Int)
  | daysLt (n : Nat)
  | daysGt (n : Nat)
  | yyyymmGe (n : Nat)
  | completedYearsGe (n : Nat)
  deriving Repr, DecidableEq, BEq

/-- Evaluation environment for `EtaRfCond`.
    - `days`: lease possession/use duration in days (`RF-123-RES-COMPLEX`, `< 60`) or
      days elapsed after notice of intent (`RF-241-1.5`, `> 60`).
    - `yyyymm`: year-month `YYYYMM` of fiscal year start (`RF-228-2.2`, `>= 199704` = April 1, 1997).
    - `completedYears`: completed years registered (`RF-242-2`, `>= 1`) or since registration
      last became applicable to all Canadian commercial activities (`RF-242-2.1`, `>= 1`). -/
structure EtaRfEnv where
  facts : List EtaRfFact := []
  consideration : Int := 0
  prizes : Int := 0
  prevYr1GrossRev : Int := 0
  prevYr2GrossRev : Int := 0
  currThreshold : Int := 0
  prevThreshold : Int := 0
  qtrThreshold : Int := 0
  days : Nat := 0
  yyyymm : Nat := 0
  completedYears : Nat := 0
  deriving Repr, DecidableEq

/-- Decidable evaluator for `EtaRfCond`. -/
def evalEtaRfCond (env : EtaRfEnv) : EtaRfCond → Bool
  | .fact f => env.facts.contains f
  | .not c => !(evalEtaRfCond env c)
  | .and a b => evalEtaRfCond env a && evalEtaRfCond env b
  | .or a b => evalEtaRfCond env a || evalEtaRfCond env b
  | .consLePlusPrizes limit => decide (env.consideration ≤ limit + env.prizes)
  | .consGtPlusPrizes limit => decide (env.consideration > limit + env.prizes)
  | .prevYr1GrossRevLe limit => decide (env.prevYr1GrossRev ≤ limit)
  | .prevYr2GrossRevLe limit => decide (env.prevYr2GrossRev ≤ limit)
  | .currThresholdGt limit => decide (env.currThreshold > limit)
  | .prevThresholdGt limit => decide (env.prevThreshold > limit)
  | .qtrThresholdGt limit => decide (env.qtrThreshold > limit)
  | .currThresholdLe limit => decide (env.currThreshold ≤ limit)
  | .daysLt n => decide (env.days < n)
  | .daysGt n => decide (env.days > n)
  | .yyyymmGe n => decide (env.yyyymm ≥ n)
  | .completedYearsGe n => decide (env.completedYears ≥ n)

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
  etaRfCond : Option EtaRfCond := none
  deriving DecidableEq, Repr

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
