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

/-- Atomic factual predicates for Excise Tax Act (E-15) block `eta-input-tax-credits`. -/
inductive EtaItcFact where
  | acquiredExclusivelyForPersonalBenefitOfEmployeeOfficerOrRelated
  | acquiredExclusivelyForResupplyInOrdinaryCourseOfMembershipBusiness
  | acquiredImportedOrBroughtInExclusivelyForCommercialUse
  | acquiredImportedOrBroughtInForUseInEndeavour
  | acquiredImportedOrBroughtInPartlyToImproveCapitalPropertyAndPartlyOther
  | acquiredImportedOrBroughtInPrimarilyForCommercialUse
  | acquiredImportedOrBroughtInPropertyOrService
  | acquisitionOrImprovementTaxPreviouslyClaimedAsItc
  | allConsumptionUseOrSupply
  | allOrSubstantiallyAllConsumptionUseOrSupply
  | allowanceDeductibleOrWouldBeUnderIta
  | allowancePaidToEmployeePartnerOrCharityVolunteerForCanadianTaxableOrMotor
  | amountAlreadyClaimedInS225_1_2BForPrecedingPeriod
  | amountAlreadyIncludedInS225_1_2AForPrecedingPeriod
  | appropriatesNonCapitalCommercialPropOrServiceForInsiderNonFmv
  | appropriatesNonCapitalCommercialPropOrServiceForPersonalUse
  | assistanceFundsActivityMakingTaxableSuppliesForNoConsideration
  | auctionSupplyOfPrescribedPropertyForRegistrantOtherwiseTaxable
  | automobileReimbursementReducesS6OrS15Benefit
  | becomesRegistrant
  | becomesRegistrantAtParticularTime
  | beginsToUsePrimarilyInCommercialActivities
  | beneficiaryIsRegistrantEntitledToItcOrDivVIRebate
  | beneficiaryOfNonInsuranceTangibleWarrantyIncurredTax
  | benefitIsOrWouldBeItaS6_1kOrL
  | buysUsedTppUsualContainerNonReturnableInCanadaTaxFreeForCommercial
  | capitalPersonalPropLastAcqNotPrimarilyForCommercialUse
  | capitalPersonalPropertyAcqImpOrBroughtIn
  | capitalPropertyUsedImmediatelyBeforeInCommercialActivities
  | capitalPropertyUsedPrimarilyInCommercialWhenTaxPayable
  | ceasesToBeRegistrant
  | charityAppliedUnderS178_7_2
  | charityDesignatedUnderS178_7
  | charityRequestsRevocationInWriting
  | charityS225_1_6OptOutElectionBecomesEffective
  | charityS225_1_6OptOutElectionInEffect
  | claimingWithoutMinisterialDisallowance
  | collectingBodyOrCollectiveSocietyMakesTaxableSupplyToEligibleRecipient
  | computingBasicTaxContentOfProperty
  | considerationAtLeastRegistrantsChargePlusTax
  | considerationExceedsFmvAtOwnershipTransfer
  | constructiveImporterReceivesTaxAdjustmentNote
  | consumedOrUsedInCourseOfEndeavour
  | deemedCircumstanceAndAllOtherRequiredConditionsExist
  | deemedCollectedOnLastDayOfFollowingFebruary
  | deemedCollectedOnLastDayOfRegistrantsTaxYear
  | deemedImporterUnderS178_8_2
  | deemedUnderS203ToHaveMadeTaxableSupplyOfVehicleOrAircraft
  | determiningExtentOfCommercialOrOtherUseInFiscalYear
  | determiningS225_2_2SamAdjustmentOfSlfi
  | directSellerProvisionAppliedEarlierToProperty
  | divIIITaxPaidOrPayableByRegistrantAbsentS178_8_2
  | engagedInCommercialActivities
  | engagedInTaxiAndOtherCanadianCommercialActivitiesNonRealPropSale
  | entitledToIncludeInS225_1_2BForPreElectionPeriod
  | entitledToItaIncludedIncomeOrBusinessIncome
  | filesPrescribedRevocationNoticeByLastPeriodReturnDueDate
  | forPostRegistrationCommercialRentOrRoyaltyPeriod
  | forPostRegistrationCommercialServices
  | forPreCessationCommercialRentOrRoyaltyPeriod
  | forPreCessationCommercialServices
  | forPreRegistrationRentOrRoyaltyPeriod
  | forPreRegistrationServices
  | forWorkSpaceInSelfContainedDomesticEstablishmentWhereResiding
  | givesRiseToItaS6_1aeklOrS15_1Benefit
  | goodsImportedForRecipientConsumptionUseOrSupply
  | gstOnlyTaxAppliesUnderS202_4Ai
  | hadPriorVoluntaryRevocationUnderS178_7_4
  | importationTaxPayableOrPaidInPeriod
  | importedToMakeTaxableCommercialServiceSupplyToNonResident
  | importsGoodsOfUnregisteredNonResident
  | improvementToCapitalPassengerVehicleOrAircraft
  | improvementToCapitalPersonalProperty
  | includedInS225_2_2AForSlfiPeriod
  | includedInS232_3CreditOrDebitNoteBeforePeriodEnd
  | incomePayableOrAvailableForPersonalBenefitOfMember
  | inputAcquiredForMakingFreeSupply
  | inputConsumedOrUsedForMakingFreeSupply
  | involvesMakingExemptSupplies
  | isAccidentAndSicknessInsuranceContract
  | isAdventureOrConcernInNatureOfTrade
  | isAgentDeemedSupplyUnderS177_1Or1_2
  | isBuildingPartWithResidentialUnits
  | isBusinessCarriedOnByPerson
  | isCapitalPassengerVehicleOrAircraft
  | isCharity
  | isConstructionBidPerformanceMaintenanceOrPaymentBond
  | isDeemedSupplyUnderS175_1Or181_1Or183_5To6
  | isDisabilityCareEmploymentTrainingPlacementOrInstructionService
  | isEmployee
  | isEmployeeSupplyToEmployerInOfficeOrEmployment
  | isEntityRegistrantCorpPartnerTrustCharityPubInstOrNpo
  | isExcludedFinancialActivityParasNToT
  | isExemptSupply
  | isFinancialInstitution
  | isFinancialService
  | isFloatingHome
  | isHotelMotelInnBoardingOrLodgingPremises
  | isInRelationToOfficer
  | isIndividualEstateTrustCharityPublicInstMunicipalityOrGov
  | isIndividualOrPartnershipRegistrant
  | isIndividualOwnedPrimaryResidenceBuilding
  | isIndividualRegistrant
  | isInsuranceContractIssuedByInsurer
  | isItaRegSchIIClass12_14_14_1Or44
  | isItaRegisteredCaaa
  | isItaRegisteredCharity
  | isItaS248_1Office
  | isItaS6_1bvToVii1AllowanceType
  | isLfiS149_1aItoXDuringTaxationYear
  | isListedFinancialActivityParasAToM
  | isMobileHome
  | isMobileOrFloatingHomeOrInterestTherein
  | isMoney
  | isNoReopByIndividualPersonalTrustOrAllIndivPartnership
  | isNonQuebecCanadianLandEstateOrInterestInRealProperty
  | isNonTaxableSupplyPartOfPlatformBusiness
  | isOfficeOrEmployment
  | isOfficer
  | isOrWouldBeItaCapitalProperty
  | isOrWouldBeItaS15_1ShareholderBenefit
  | isParticipatingProvinceBenefitUnderS173_1dviBI
  | isPassengerVehicleOrAircraft
  | isPlatformArrangedAutomobilePassengerTransportInCanada
  | isPrescribedAmountForS169_3c
  | isPrescribedExcludedTaxiBusinessOrActivity
  | isPrescribedFiThroughoutReportingPeriod
  | isPrescribedPersonForS259_12DuringPeriod
  | isPrescribedRegistrantForS199
  | isPrescribedTaxForS225_2_2Fa
  | isProfessionCallingTradeManufactureOrUndertaking
  | isProperty
  | isPublicInstitution
  | isQuebecImmovablePropertyOrLease
  | isRealPersonalTangibleIntangibleRightShareOrChoseInAction
  | isReceiverIncludingS266_1
  | isRegistrant
  | isRegistrantDuringReportingPeriod
  | isRegularOrContinuousLeaseLicenceActivity
  | isRegulatedTaxiPassengerTransportBusinessInCanada
  | isSaleOfRealOrCapitalProperty
  | isSeparateParcelResidentialUnit
  | isService
  | isServiceForMiningActivityS188_2InCanada
  | isServiceInRespectOfTpp
  | isShippingServiceSuppliedByCarrier
  | isSightseeingOrSchoolTransportOperation
  | isSlfi
  | isSlfiOfPrescribedClass
  | isSlfiWhenTaxBecameOrWouldBecomePayable
  | isSmallSupplier
  | isSupplyOfPersonsRealProperty
  | isSupplyUnderS172_2OrS173_1
  | isTangiblePropertyWarrantyToNonReseller
  | isTaxDeemedPaidUnderS171_1Or171_1_2Or206Or208
  | isTaxDeemedPayableUnderS202_4
  | isTaxableSupply
  | isTrustTrusteeOrDeceasedPersonalRep
  | isTrusteeInBankruptcy
  | itaS6_1eOrS15_1BenefitIncludedInIndivIncome
  | itcPermittedUnderS193_1Or2
  | jointS150ElectionInEffectWithOtherPerson
  | jointS177_1_12RevocationInPrescribedFormWithEffectiveDate
  | jointS177_1_1ElectionInPrescribedForm
  | jointS177_1_3AuctionElectionInPrescribedForm
  | leaseLicenceSupplyPrimarilyForPersonalBenefitOfInsiderOrRelated
  | leasedVehicleOrAircraftUsedOtherwiseThanPrimarilyCommercial
  | mainPurposeIsDisabilityEmploymentTrainingPlacementOrInstruction
  | makesS225_1_6OptOutElection
  | makesSuppliesOutsideCanadaOrZeroRatedInOrdinaryBusiness
  | makesTaxableSpecifiedSupplyOutsideCanadaToConstructiveImporter
  | makesTaxableSupplyForNoOrNominalConsiderationInEndeavour
  | memberIsCanadianAmateurAthleticsPromotionClub
  | ministerSatisfiedS178_7_2ConditionsMet
  | ministerSatisfiedS178_7_2ConditionsNoLongerMet
  | ministerSatisfiedSufficientRecordsAvailableToEstablishParticularsAndTax
  | noItaS6IncomeInclusionEvenIfNothingPayable
  | nonCapitalPropertyHeldImmediatelyBeforeForCommercialActivities
  | nonCapitalPropertyHeldImmediatelyBeforeForOtherActivities
  | nonExemptNonZeroRatedNonAuctionTppSupplyPrincipalNotCollecting
  | nonExemptNonZeroRatedNonSaleSupplyToIndivOrRelated
  | nonExemptNonZeroRatedSupplyOfPropertyOrServiceToIndivOrRelated
  | nonResidentDeliversOrMakesTppAvailableInCanadaBeforeUse
  | nonResidentNotRegisteredUnderSubdivD
  | nonResidentPaidDivIIIOrS179_1Tax
  | nonResidentProvidesSatisfactoryTaxPaymentEvidence
  | nonResidentTransfersPossessionToRegistrantForCommercialService
  | obtainedSufficientDocumentaryEvidenceBeforeFiling
  | onLastDayOfTaxationYearEndingAfterAcquisition
  | organizedAndOperatedSolelyForNonProfitPurpose
  | otherPartIXProvisionDeemsFactsBasedOnCommercialExtent
  | otherPersonIsPrescribedPersonOrClassForS225_2_4
  | otherwiseRebatedRefundedRemittedOrRecoveredBeforePeriodEnd
  | paidAmountAndInterestAtOrBeforeFiling
  | particularPersonDeemedUnderS180dToHavePaidNonResidentTax
  | partiesAgreeInPrescribedFormForS178_8_4
  | passengerVehicleAcqImpOrBroughtInAsCapitalPropInCommercial
  | passengerVehicleImprovementPushesCostAboveItaS13_7Ceiling
  | payerConsideredAllowanceReasonableAtPayment
  | paysRemunerationToOfficer
  | paysWarrantyReimbursementWithWrittenTaxIndication
  | postCessationTaxForPreCessationServicesOrRentInOtherActivities
  | postEffectiveLeaseTaxPreviouslyClaimedAsItc
  | postEffectiveOperatingTaxPreviouslyClaimedAsItc
  | preExpansionTaxForPostExpansionServicesOrRentInOtherActivities
  | prescribedParticipatingProvinceAllowanceCircumstances
  | prescribedRegistrantInCommercialActivitySuppliesArtistIppOnBehalfOfOther
  | principalAndAgentJointlyElectInWriting
  | principalIsRegistrant
  | priorDisentitlementSolelyForS169_4BeforeFiling
  | priorItcClaimedForPostCessationServicesOrLeaseInOtherActivities
  | priorItcClaimedForPostCessationServicesOrRentRoyaltyPeriod
  | propertyBroughtIntoParticipatingProvinceUnderS220_05
  | propertyHeldImmediatelyBeforeCessation
  | propertyHeldImmediatelyBeforeForCommercialActivities
  | propertyLastSuppliedByLease
  | propertyLastSuppliedBySale
  | propertyLastUsedOrAcquiredInS141_01Endeavour
  | provincialHstOrPrescribedTaxAppliesUnderS202_4AiiToIv
  | provincialTaxUnderS165_2OrS212_1Payable
  | purchasedOrLeasedPassengerVehicleOrAircraft
  | purposeFacilitatesAnyPersonsEndeavour
  | purposeFacilitatesOtherPersonsPropertyOrService
  | qualityNatureOrCostReasonableForCommercialActivities
  | realPropertyIncludesResidentialComplexAndNonResidentialPart
  | reasonableForPayerToHaveSoConsidered
  | receivesNonConsiderationAssistanceFromQualifyingPublicBody
  | recipientIsPublicSectorBodyOrGovBoard
  | recipientOfSpecifiedSupplyMadeOutsideCanada
  | recipientSuppliedGoodsOutsideCanadaBeforeRelease
  | registrantActsAsAuctioneerAndAgentInCommercialActivityForTppAuction
  | registrantActsAsBillingAgentChargingAndCollectingWithoutSupplyAgency
  | registrantActsAsNonAuctionAgentForTaxCollectingSupplierNon177_1d
  | registrantAgentActsInCommercialActivity
  | registrantMakesFmvTaxableSupplyToIndividualDueInPeriod
  | registrationAppliesToOtherCommercialActivities
  | registrationBeginsToApplyToOtherCommercialActivities
  | registrationCeasesToApplyToOtherCommercialActivities
  | regularlySuppliesSpecifiedServicesPerformedByIndividualsWithDisabilities
  | reimbursementForPartnershipMemberInput
  | reimbursementPaidAfterMemberFiledS238ReturnClaimingItc
  | reportedAtLeast3MonthsBeforeS298_1Expiry
  | reportedPriorErrorInWritingAtOrBeforeFiling
  | reportedSelfAssessedSupplyTaxInReturn
  | requiredToSelfAssessOrReportSupplyTaxInReturn
  | s141_02FinancialInstitutionAllocationApplies
  | s155_1NonArmsLengthFmvRuleApplies
  | s15_1WithYearEndResidenceInParticipatingProvince
  | s167BusinessAssetElectionApplies
  | s169_2AppliesToImportedGoods
  | s170BarredItcOnLastAcqOrImp
  | s171_1Applies
  | s173AppliesToAppropriatedPropertyOrService
  | s173_1dExclusionIToIVApplies
  | s173_2ElectionBecomesEffectiveInPeriod
  | s173_2ElectionInEffect
  | s175_2PartnershipReturnFilingExclusionApplies
  | s177_1_3PrescribedAuctionElectionApplies
  | s178_8_3AgreementEnteredForPreviousImportation
  | s178_8_3AgreementInEffect
  | s178_8_4Or7Or8Or9DisappliesS178_8_2
  | s178_8_5AgreementInEffect
  | s180OrS211_23_1ciDeemsTaxPaidEqualToDivIIITax
  | s199_1ExcludesProperty
  | s225_2_4ElectionInPrescribedForm
  | s225_2_4ElectionMadeBySlfi
  | s225_2_6_1RevocationInPrescribedForm
  | s263_01WouldBarRebateToConstructiveImporter
  | s272_1_2bAppliesToInput
  | s6_1aOrEWithLastEstablishmentInParticipatingProvince
  | specifiedImporterIdentifiedUnderCustomsActS32AndPaidDivIIITax
  | specifiedImporterIssuesTaxAdjustmentNoteWithinReasonableTime
  | substantiallyAllConsumptionOrUseInCommercialActivities
  | substantiallyAllConsumptionOrUseInNonCommercialActivities
  | substantiallyAllDayAuctionConsiderationFromElectedPrescribedProp
  | substantiallyAllIntendedUseOnAcqImpBringInCommercial
  | substantiallyAllIntendedUseOnAcqImpBringInNonCommercial
  | substantiallyAllLeasesProvideShortTermPossession
  | substantiallyAllSuppliesAreTaxableSupplies
  | supplierAndRegistrantNotAtArmsLength
  | suppliesMadeByAnotherSlfi
  | supplyIncludesCopyrightActS82LevyCollectionOrDistribution
  | supplyMadeInParticipatingProvince
  | supplyOfDiningRecreationalOrSportingClubMembership
  | taxBecamePayableBeforeBecomingRegistrant
  | taxBecomesPayableAfterBecomingRegistrant
  | taxBecomesPayableAfterCessation
  | taxBecomesPayableOrPaidWithoutBecomingPayableInPeriod
  | taxCalculatedOnReasonableConsiderationOrValue
  | taxExemptUnderOtherActOrLaw
  | taxRelatesToPostEffectiveOperatingPropertyOrServices
  | unclaimedPreElectionItcOrSpecifiedSupplyDeduction
  | usedExclusivelyInCommercialThroughoutPeriodUntilImprovementTax
  | usesCapitalMusicalInstrumentInEmploymentOrPartnershipBusiness
  | wasSmallSupplierImmediatelyBefore
  | workSpaceIsPrincipalPlaceOfBusiness
  | workSpaceUsedExclusivelyToEarnBusinessIncome
  | workSpaceUsedRegularlyAndContinuouslyToMeetClients
  | workerPaidTaxOnInputForPersonsActivitiesAndReimbursed
  deriving Repr, DecidableEq, BEq

/-- Decidable condition DSL for Excise Tax Act (E-15) block `eta-input-tax-credits`.
    Calendar-day counts (`daysLt`, `daysLe`, `daysGt`, `daysGe`) measure elapsed days
    (e.g., s. 178.7(3)-(4) 365-day lookback ending immediately before the effective day
    excludes `days <= 365`, whereas s. 225.2(6.1) requires `days >= 365`).
    Year-month boundaries (`yyyymmLt`, `yyyymmGe`) are exact for month-start cutoffs
    (July 1, 2006 = `200607`; January 1, 2008 = `200801`). -/
inductive EtaItcCond where
  | fact (f : EtaItcFact)
  | not (c : EtaItcCond)
  | and (a b : EtaItcCond)
  | or (a b : EtaItcCond)
  | yyyymmLt (n : Nat)
  | yyyymmGe (n : Nat)
  | daysLt (n : Nat)
  | daysLe (n : Nat)
  | daysGt (n : Nat)
  | daysGe (n : Nat)
  | costLe (limit : Int)
  | completedYearsGe (n : Nat)
  deriving Repr, DecidableEq, BEq

/-- Evaluation environment for `EtaItcCond`. -/
structure EtaItcEnv where
  facts : List EtaItcFact := []
  yyyymm : Nat := 0
  days : Nat := 0
  cost : Int := 0
  completedYears : Nat := 0
  deriving Repr, DecidableEq

/-- Decidable evaluator for `EtaItcCond`. -/
def evalEtaItcCond (env : EtaItcEnv) : EtaItcCond → Bool
  | .fact f => env.facts.contains f
  | .not c => !(evalEtaItcCond env c)
  | .and a b => evalEtaItcCond env a && evalEtaItcCond env b
  | .or a b => evalEtaItcCond env a || evalEtaItcCond env b
  | .yyyymmLt n => decide (env.yyyymm < n)
  | .yyyymmGe n => decide (env.yyyymm ≥ n)
  | .daysLt n => decide (env.days < n)
  | .daysLe n => decide (env.days ≤ n)
  | .daysGt n => decide (env.days > n)
  | .daysGe n => decide (env.days ≥ n)
  | .costLe limit => decide (env.cost ≤ limit)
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
  etaItcCond : Option EtaItcCond := none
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
