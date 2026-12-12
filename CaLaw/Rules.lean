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

/-- Atomic legal facts for the Old Age Security Act (`O-9`) Part IV
    general, reconsideration, appeal, payment, recovery, penalty, and
    inspection block (`oas-general-recovery`, ss. 2, 26.1–47). -/
inductive OgrFact where
  | cohabitingInConjugalRelationship
  | spouseOrCommonLawPartnerDied
  | becameSpouseOrPartnerOfAnotherAfterDeath
  | applicationRequirementWaivedByMinister
  | cpiAdjustedToNewTimeOrContentBasis
  | dissatisfiedWithBenefitDecisionOrAmount
  | requestInPrescribedFormAndManner
  | withinMinisterAllowedLongerPeriod
  | penaltyAssessedUnderS44_1
  | dissatisfiedWithPenaltyDecisionOrAmount
  | reconsiderationRequestReceivedUnderS27_1
  | dissatisfiedWithMinisterS27_1Decision
  | sstAppealGroundChallengesIncomeDecision
  | referralProceedsPerRegulations
  | incomeGroundReferredAndDecidedByTaxCourt
  | sstMadeDecisionRespectingBenefit
  | withinFederalCourtsJrPeriod
  | crownJrProceedingsPending
  | applicationMadeOnBehalfOfPerson
  | ministerSatisfiedIncapableOnActualAppDay
  | applicationMadeByOrOnBehalfOfPerson
  | ministerSatisfiedOnEvidenceOfPriorIncapacity
  | incapableBeforeActualAppDay
  | ceasedToBeIncapableBeforeActualAppDay
  | appliedWithinCappedIncapacityPeriod
  | appliedWithinOneMonthAfterCessationMonth
  | deceasedWouldHaveBeenEntitledToPensionBeforeDeath
  | appliedWithinOneYearAfterDeath
  | applicationMadeUnderS29_1
  | personDiedAndSurvivorEntitledToAllowanceOnJointApp
  | disappearedRaisingPresumptionOfDeathBeyondReasonableDoubt
  | presumptionOfDeathCertIssuedUnderS31_1
  | ministerSatisfiedNewEvidenceShowsDifferentDeathDate
  | presumptionOfDeathCertIssuedUnderS31
  | ministerSatisfiedNewEvidenceShowsPersonAlive
  | ministerSatisfiedDeniedBenefitDueToErroneousAdviceOrAdminError
  | informationNecessaryForActAdministration
  | provincialOrMunicipalAuthorityPaidAdvanceOrWelfare
  | wouldNotHaveBeenPaidIfOasPaid
  | oasBenefitSubsequentlyPayableForPeriod
  | deductionPerPrescribedTerms
  | dvaBenefitReceivedAfterS36_3InForce
  | consentedInWritingOnOrBeforeDvaReceipt
  | receivedUnentitledBenefitPayment
  | receivedExcessBenefitPayment
  | amountPayableToDebtorOrEstateUnderMinisterActOrProgram
  | deductedAndRetainedInPrescribedManner
  | debtUnrecovered
  | ministerOpinesDebtorAvoidingPayment
  | debtCertificateProducedToFederalCourt
  | debtCertificateRegisteredInFederalCourt
  | courtDocumentEvidencesRegisteredDebtCertificate
  | recordedPerProvincialLawAsJudgment
  | ministerKnowsOrSuspectsThirdPartyIndebtedToDebtor
  | noticeServedPersonallyOrByConfirmedDelivery
  | actOrRegsProvideForPersonalService
  | serverAffidavitStatesChargeOfRecordsAndKnowledge
  | serverAffidavitStatesPersonalServiceOnNamedDay
  | serverAffidavitIdentifiesTrueCopyExhibit
  | remissionUncollectibleForeseeableFuture
  | remissionCollectionCostsEqualOrExceed
  | remissionUndueHardship
  | remissionErroneousAdviceOrAdminError
  | convictedOfOasOrCriminalCodeOffenceForBenefit
  | officerAuthorizedByMinisterForOaths
  | actingInCourseOfEmployment
  | provinceProvidesSimilarOrSupplementalBenefits
  | approvedByGovernorInCouncil
  | foreignCountryLawProvidesOldAgeOrOtherBenefits
  | orderLaidBeforeParliamentUnderS42_1
  | revocationMotionFiledWithSpeaker
  | motionForHouseOfCommons
  | motionForSenate
  | revocationMotionFiledUnderS42_2
  | consideredPerHouseRules
  | likeMotionEarlierTakenUpInOtherHouse
  | motionTakenUpUnderS42_3
  | debateConcluded
  | debateReachedFifthHour
  | motionUnderS42_3Adopted
  | concurrenceRequestReceivedUnderS42_5
  | revocationMotionAdoptedByIntroducingHouse
  | revocationMotionConcurredInByOtherHouse
  | revocationMotionRejectedByIntroducingHouse
  | concurrenceRefusedByOtherHouse
  | eachHouseEnactedNegativeResolutionRules
  | knowinglyMadeFalseOrMisleadingStatement
  | madeStatementFalseByNonDisclosure
  | obtainedBenefitByFalsePretences
  | isChequePayee
  | negotiatesOrAttemptsToNegotiateCheque
  | entitledToCheque
  | penaltyImposedUnderS44_1ForActOrOmission
  | ministerAwareOfFactsEstablishingViolation
  | penaltyAct_a_falseStatement
  | penaltyAct_a1_failCorrectInaccuracy
  | penaltyAct_b_nonDisclosure
  | penaltyAct_c_failDeclareIncome
  | penaltyAct_d_unreturnedUnentitledOrExcess
  | penaltyAct_e_participatedOrAcquiesced
  | prosecutionInitiatedForActOrOmission
  | penaltyRescindNewFacts
  | penaltyRescindMaterialMistakeOrUnknownFact
  | penaltyRescindUncollectibleForeseeableFuture
  | penaltyRescindUndueHardship
  | atReasonableTime
  | forActAdministrationOrEnforcementPurpose
  | premisesIsDwellingHouse
  | occupantConsentedToEntry
  | hasDwellingHouseWarrantUnderS44_2_4
  | ministerExParteApplicationOnOath
  | reasonableGroundsDwellingIsS44_2_2Place
  | dwellingEntryNecessaryForAct
  | entryRefusedOrReasonableGroundsWillBeRefused
  | documentAccessRefusedOrExpectedRefused
  | noticeStipulatesReasonableTime
  | s44_2_6RequirementOnThirdPartyForUnnamedPersons
  | hasJudicialAuthorizationUnderS44_2_8
  | unnamedPersonOrGroupAscertainable
  | requirementToVerifyActCompliance
  | noticeServedUnderS44_2_6
  | hearingReviewApplicationUnderS44_2_10
  | documentInspectedExaminedOrProvidedUnderS44_2
  | certifiedCopyMadeUnderS44_2_12
  | parliamentInSession
  | afterFiscalYearTermination
  | afterNextSessionCommencement
  deriving DecidableEq, Repr

/-- Typed case record for evaluating Old Age Security Act (`O-9`) Part IV
    conditions (`oas-general-recovery`, ss. 2, 26.1–47).
    - `cohabitationMonths`: continuous conjugal cohabitation in complete months
      (s. 2 common-law partner: `≥ 12`).
    - `monthsBeforeDeemedApp`: months before deemed application month (s. 26.1: `> 11`).
    - `daysAfterWrittenNotice`: days elapsed after written notice (s. 27.1(1)/(1.1): `≤ 90`).
    - `incapacityPeriodDays`: length of prior incapacity period in days (zero-guarded:
      `1 ≤ d < 30` engages s. 28.1(2)(c)(ii)).
    - `yyyymmdd`: Gregorian date as `YYYYMMDD` (s. 28.1(4): `≥ 19950101`).
    - `deductionCents` / `offsetBaseCents`: OAS deduction and underlying provincial/DVA
      payment in cents (ss. 36(2)/(3): `offsetBaseCents > 0 ∧ deductionCents ≤ offsetBaseCents`).
    - `daysAfterDefault`: days elapsed after debt default (s. 37(2.2)(b): `≥ 30`).
    - `sittingDaysAfterTabling`: sitting days since s. 41 order laid before Parliament
      (s. 42(2): `≥ 30`).
    - `revocationMotionSittingDay`: sitting day on which revocation motion was filed
      (zero-guarded: `1 ≤ d < 20` is before the 20th sitting day under s. 42(2)).
    - `commonsMotionSignatories` / `senateMotionSignatories`: signatories on a s. 42(2)
      revocation motion (`≥ 50` MPs in Commons; `≥ 20` Senators in Senate).
    - `yearsSinceMinisterAware`: integer years elapsed since Minister became aware
      (s. 44(3): `≤ 5` vs `> 5`; s. 44.1(3)(b): `> 5` matching FR *plus de cinq ans*).
    - `penaltyCents`: administrative monetary penalty in cents (s. 44.1(2): `≤ 1000000` = $10,000).
    - `daysAfterNoticeService`: days elapsed after s. 44.2(6) notice service (s. 44.2(10): `≤ 15`). -/
structure OgrCase where
  cohabitationMonths : Nat := 0
  monthsBeforeDeemedApp : Nat := 0
  daysAfterWrittenNotice : Nat := 0
  incapacityPeriodDays : Nat := 0
  yyyymmdd : Nat := 0
  deductionCents : Nat := 0
  offsetBaseCents : Nat := 0
  daysAfterDefault : Nat := 0
  sittingDaysAfterTabling : Nat := 0
  revocationMotionSittingDay : Nat := 0
  commonsMotionSignatories : Nat := 0
  senateMotionSignatories : Nat := 0
  yearsSinceMinisterAware : Nat := 0
  penaltyCents : Nat := 0
  daysAfterNoticeService : Nat := 0
  facts : List OgrFact := []
  deriving DecidableEq, Repr

/-- Whether an atomic OAS Part IV fact holds for a case. -/
def ogrFactHolds (c : OgrCase) (f : OgrFact) : Bool :=
  c.facts.contains f

/-- Typed condition language for Old Age Security Act (`O-9`) Part IV
    (`oas-general-recovery`, ss. 2, 26.1–47). Each rule's `ogrCond` evaluates to
    `true` when that rule's operative legal effect is triggered. -/
inductive OgrCond where
  | hasFact : OgrFact → OgrCond
  | cohabitationMonthsAtLeast : Nat → OgrCond
  | monthsBeforeDeemedAppAbove : Nat → OgrCond
  | daysAfterWrittenNoticeAtMost : Nat → OgrCond
  | incapacityPeriodDaysBelow : Nat → OgrCond
  | dateOnOrAfter : Nat → OgrCond
  | deductionWithinOffsetCap : OgrCond
  | daysAfterDefaultAtLeast : Nat → OgrCond
  | sittingDaysAfterTablingAtLeast : Nat → OgrCond
  | revocationMotionFiledBeforeSittingDay : Nat → OgrCond
  | commonsSignatoriesAtLeast : Nat → OgrCond
  | senateSignatoriesAtLeast : Nat → OgrCond
  | yearsSinceMinisterAwareAtMost : Nat → OgrCond
  | yearsSinceMinisterAwareAbove : Nat → OgrCond
  | penaltyCentsAtMost : Nat → OgrCond
  | daysAfterNoticeServiceAtMost : Nat → OgrCond
  | and : OgrCond → OgrCond → OgrCond
  | or : OgrCond → OgrCond → OgrCond
  | not : OgrCond → OgrCond
  deriving DecidableEq, Repr

/-- Evaluate a typed OAS Part IV condition against a case. -/
def evalOgrCond (c : OgrCase) : OgrCond → Bool
  | .hasFact f => ogrFactHolds c f
  | .cohabitationMonthsAtLeast n => n ≤ c.cohabitationMonths
  | .monthsBeforeDeemedAppAbove n => n < c.monthsBeforeDeemedApp
  | .daysAfterWrittenNoticeAtMost n => c.daysAfterWrittenNotice ≤ n
  | .incapacityPeriodDaysBelow n => 1 ≤ c.incapacityPeriodDays && c.incapacityPeriodDays < n
  | .dateOnOrAfter ymd => ymd ≤ c.yyyymmdd
  | .deductionWithinOffsetCap => 0 < c.offsetBaseCents && c.deductionCents ≤ c.offsetBaseCents
  | .daysAfterDefaultAtLeast n => n ≤ c.daysAfterDefault
  | .sittingDaysAfterTablingAtLeast n => n ≤ c.sittingDaysAfterTabling
  | .revocationMotionFiledBeforeSittingDay n => 1 ≤ c.revocationMotionSittingDay && c.revocationMotionSittingDay < n
  | .commonsSignatoriesAtLeast n => n ≤ c.commonsMotionSignatories
  | .senateSignatoriesAtLeast n => n ≤ c.senateMotionSignatories
  | .yearsSinceMinisterAwareAtMost n => c.yearsSinceMinisterAware ≤ n
  | .yearsSinceMinisterAwareAbove n => n < c.yearsSinceMinisterAware
  | .penaltyCentsAtMost n => c.penaltyCents ≤ n
  | .daysAfterNoticeServiceAtMost n => c.daysAfterNoticeService ≤ n
  | .and a b => evalOgrCond c a && evalOgrCond c b
  | .or a b => evalOgrCond c a || evalOgrCond c b
  | .not a => !evalOgrCond c a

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
  ogrCond : Option OgrCond := none
  deriving DecidableEq, Repr

/-- Evaluate a rule's typed `ogrCond` against an `OgrCase`; returns `false`
    when the rule has no lifted `ogrCond`. -/
def evalRuleOgrCond (r : Rule) (c : OgrCase) : Bool :=
  match r.ogrCond with
  | some k => evalOgrCond c k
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
