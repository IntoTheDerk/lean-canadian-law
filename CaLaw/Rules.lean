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

/-- Payment quarter selector for `oas-gis` (`O-9` Part II, s. 2 adjustment quarters). -/
inductive OasGisQuarter where
  | april
  | july
  | october
  | january
  | unspecified
  deriving DecidableEq, Repr

/-- Atomic legal facts for the Old Age Security Act (`O-9`) Part II
    Guaranteed Income Supplement block (`oas-gis`, ss. 2, 2.1, 10–18.2). -/
inductive OasGisFact where
  | cohabitingInConjugalRelationship
  | singleCombinedAmountAcrossAllEmployments
  | itaS121AndS126_7InputsSupplied
  | computedUnderItaWithS2Adjustments
  | isSpeciallyQualifiedIndividual
  | pensionOrAllowancePayableByMarch1996
  | pensionOrAllowancePayableByJan2001
  | residedInCanadaAsCitizenOrPrBefore19960307
  | calculatedUnderS7
  | increasedUnderS7_1Deferral
  | recipientIsPensioner
  | monthInPaymentPeriod
  | pensionerAppliedForSupplement
  | supplementApprovedUnderPartII
  | allowanceCeasedDueToAge65
  | ministerSatisfiedQualifiedUnderS11AtAge65
  | ministerIntendsToWaiveUnderS11_3_1
  | inaccuraciesInS11_3_2Info
  | notifiedMinisterInWritingOfDecline
  | ministerNotifiesInWritingOfAppRequirement
  | supplementAppMadeForEarlierPaymentPeriod
  | requirementWaivedUnderS11_4
  | appRequiredForSubsequentMonthsInPeriod
  | pensionPayableForMonth
  | absentFromCanadaThroughoutMonth
  | notResidentInCanadaThroughoutMonth
  | irpaSponsorUndertakingInEffect
  | qualifiedBeforeS11_8_aInForce
  | prescribedEventUnderRegsOccurred
  | describedInS12_1_aOrS12_1_b_i
  | hadPensionerSpouseDayBeforeQuarter
  | monthOnOrAfterSpouseFirstPensionMonth
  | describedInS12_1_b_ii
  | cpiFirstAdjustmentQuarterLowerThanSecond
  | mbiRoundedToMultipleOf2
  | bothIndividualsArePensionerSpousesOrPartners
  | aggregateCouplePensionsAndSuppLessThanSingleCounterfactual
  | describedInS12_6_bOrC
  | hadNonPensionerSpouseDayBeforePeriod
  | hadPensionerSpouseDayBeforePeriod
  | monthBeforeSpouseFirstPensionMonth
  | bRoundedToMultipleOf4
  | describedInS12_1_aNoSpouse
  | describedInS12_1_aSpouseNoBenefit
  | describedInS12_1_b_i
  | cRoundedDownToMultipleOf4
  | appliesToS12_1_1OrS12_1_2_a
  | incomeInfoMadeAvailableUnderAct
  | appWaivedUnderS11_3_1OrS11_4
  | incomeEstimatedUnderS14_1_1
  | ceasedEmploymentOrBusinessInCurrentPeriod
  | filedWithinTwoPaymentPeriodsAfterCurrent
  | filedInAdditionToS14_1OrS15_2_aStatement
  | ceasedEmploymentOrBusinessInLastMonthOfYearEndingInPeriod
  | sufferedPensionIncomeLossInCurrentPeriod
  | ceasedInPriorYearOrBetweenYearAndPeriod
  | filedWithinOnePaymentPeriodAfterCurrent
  | sufferedPensionLossInPriorYearOrBetweenYearAndPeriod
  | estimatedIncomeStatementFiledUnderS14_2To4
  | monthBeforeMonthFollowingCessationMonth
  | monthBeforePensionLossMonth
  | noSpouseBeforeLastPaidOrAppliedPeriod
  | hasSpouseBeforeCurrentPeriod
  | hasOrHadSpouseInPeriodOrPriorMonth
  | spouseFiledIncomeStatement
  | spouseAppliedForSupplement
  | spouseIncomeEstimatedUnderS14_1_1
  | s15_1InfoSubmittedInJointS19_4App
  | spousalIncomeInfoMadeAvailableUnderAct
  | hasSpouseOrCommonLawPartner
  | inaccuraciesInS15_2_3Info
  | supplementAppMadeForPeriod
  | ministerSatisfiedInvoluntarilyLivingApartAtAppTime
  | afterMinisterInvestigation
  | spouseIncarceratedS5_3DuringPrecedingMonth
  | monthOfSpouseRelease
  | ceasedCommonLawPartnerNotByDeath
  | priorS15_3DirectionMade
  | subsequentS15_2SpousalStatementOrApp
  | priorS15_3_aDirectionMade
  | otherS15_3DirectionReasonExists
  | acquiredSpouseDuringMonth
  | ceasedToMeetS15_3_bConditions
  | ceasedToBeSeparatedUnderS15_4_1
  | monthAfterTriggerMonth
  | ceasedToHaveSpouseInPeriod
  | monthAfterCessationMonth
  | ceasedCommonLawPartnerByDeathInPeriod
  | monthAfterDeathMonth
  | separatedFromSpouseOrPartner
  | ceasedToHaveSpouseOrPartner
  | hadSpouseAtMonthStartWithoutPriorMonthSpouse
  | applicantRequestsBasisParticulars
  | ministerDeterminesNoSupplementPayable
  | approvedAfterFirstPayableMonthEnd
  | pensionerRequestedSupplementCessationInWriting
  | ministerApprovedCessationRequest
  | cancellationInPrescribedManner
  | cancellationWithinPrescribedTimeAfterCommencement
  | cancellationRequestGranted
  | supplementAndAllowanceRepaidWithinPrescribedTime
  deriving DecidableEq, Repr

/-- Typed case record for evaluating Old Age Security Act (`O-9`) Part II
    Guaranteed Income Supplement conditions (`oas-gis`, ss. 2, 2.1, 10–18.2).
    - `cohabitationMonths`: continuous conjugal cohabitation in months (s. 2: `≥ 12`).
    - `paymentQuarter`: quarter selector for s. 2 first/second adjustment quarters.
    - `yyyymm`: benefit month as `YYYYMM` (zero-guarded `≥ 190001` on `<` / range checks).
    - `paymentQuarterStartYyyymm`: payment quarter start month as `YYYYMM`.
    - `paymentPeriodStartYyyymm` / `paymentPeriodEndYyyymm`: payment period boundaries as `YYYYMM`.
    - `canadaResYearsAfter18`: aggregate residence years in Canada after age 18 (s. 2 SQI: `< 10`).
    - `ageYears`: person's age in whole years (zero-guarded `1 ≤ age < 65` vs `≥ 65`).
    - `daysNoticeBeforeMonth`: written notice lead time in days (ss. 11(5)/(6): `≥ 15`).
    - `monthsBeforeAppOrWaiver`: months prior to app/deemed/waiver month (s. 11(7)(a): `> 11`).
    - `consecutiveAbsenceMonthsPrior`: consecutive months outside Canada prior to month (s. 11(7)(c): `≥ 6`).
    - `monthsSinceCeasedResidence`: months since ceasing Canadian residence (s. 11(7)(d): `≥ 6`).
    - `separationMonths`: continuous spousal separation months exclusive of separation month (s. 15(4.1): `≥ 3`)
      or months after common-law cessation (s. 15(4.2): `> 3`).
    - `actualIncomeCents` / `shownIncomeCents`: actual vs shown base calendar year income in cents (s. 18). -/
structure OasGisCase where
  cohabitationMonths : Nat := 0
  paymentQuarter : OasGisQuarter := .unspecified
  yyyymm : Nat := 0
  paymentQuarterStartYyyymm : Nat := 0
  paymentPeriodStartYyyymm : Nat := 0
  paymentPeriodEndYyyymm : Nat := 0
  canadaResYearsAfter18 : Nat := 0
  ageYears : Nat := 0
  daysNoticeBeforeMonth : Nat := 0
  monthsBeforeAppOrWaiver : Nat := 0
  consecutiveAbsenceMonthsPrior : Nat := 0
  monthsSinceCeasedResidence : Nat := 0
  separationMonths : Nat := 0
  actualIncomeCents : Nat := 0
  shownIncomeCents : Nat := 0
  facts : List OasGisFact := []
  deriving DecidableEq, Repr

/-- Whether an atomic OAS Part II GIS fact holds for a case. -/
def oasGisFactHolds (c : OasGisCase) (f : OasGisFact) : Bool :=
  c.facts.contains f

/-- Typed condition language for Old Age Security Act (`O-9`) Part II
    (`oas-gis`, ss. 2, 2.1, 10–18.2). Each rule's `oasGisCond` evaluates to
    `true` when that rule's operative legal effect is triggered. -/
inductive OasGisCond where
  | hasFact : OasGisFact → OasGisCond
  | cohabitationMonthsAtLeast : Nat → OasGisCond
  | paymentQuarterIsSpecified : OasGisCond
  | yyyymmBefore : Nat → OasGisCond
  | yyyymmInRange : Nat → Nat → OasGisCond
  | yyyymmAfter : Nat → OasGisCond
  | paymentQuarterStartEq : Nat → OasGisCond
  | paymentQuarterStartAfter : Nat → OasGisCond
  | paymentPeriodStartAfter : Nat → OasGisCond
  | paymentPeriodEndBefore : Nat → OasGisCond
  | canadaResYearsBelow : Nat → OasGisCond
  | ageYearsAtLeast : Nat → OasGisCond
  | ageYearsBelow : Nat → OasGisCond
  | daysNoticeBeforeMonthAtLeast : Nat → OasGisCond
  | monthsBeforeAppOrWaiverAbove : Nat → OasGisCond
  | consecutiveAbsenceMonthsAtLeast : Nat → OasGisCond
  | monthsSinceCeasedResidenceAtLeast : Nat → OasGisCond
  | separationMonthsAtLeast : Nat → OasGisCond
  | separationMonthsAbove : Nat → OasGisCond
  | actualIncomeDiffersFromShown : OasGisCond
  | and : OasGisCond → OasGisCond → OasGisCond
  | or : OasGisCond → OasGisCond → OasGisCond
  | not : OasGisCond → OasGisCond
  deriving DecidableEq, Repr

/-- Evaluate a typed OAS Part II GIS condition against a case. -/
def evalOasGisCond (c : OasGisCase) : OasGisCond → Bool
  | .hasFact f => oasGisFactHolds c f
  | .cohabitationMonthsAtLeast n => n ≤ c.cohabitationMonths
  | .paymentQuarterIsSpecified => c.paymentQuarter != .unspecified
  | .yyyymmBefore ym => 190001 ≤ c.yyyymm && c.yyyymm < ym
  | .yyyymmInRange lo hi => lo ≤ c.yyyymm && c.yyyymm < hi
  | .yyyymmAfter ym => ym < c.yyyymm
  | .paymentQuarterStartEq ym => c.paymentQuarterStartYyyymm == ym
  | .paymentQuarterStartAfter ym => ym < c.paymentQuarterStartYyyymm
  | .paymentPeriodStartAfter ym => ym < c.paymentPeriodStartYyyymm
  | .paymentPeriodEndBefore ym => 190001 ≤ c.paymentPeriodEndYyyymm && c.paymentPeriodEndYyyymm < ym
  | .canadaResYearsBelow n => c.canadaResYearsAfter18 < n
  | .ageYearsAtLeast n => n ≤ c.ageYears
  | .ageYearsBelow n => 1 ≤ c.ageYears && c.ageYears < n
  | .daysNoticeBeforeMonthAtLeast n => n ≤ c.daysNoticeBeforeMonth
  | .monthsBeforeAppOrWaiverAbove n => n < c.monthsBeforeAppOrWaiver
  | .consecutiveAbsenceMonthsAtLeast n => n ≤ c.consecutiveAbsenceMonthsPrior
  | .monthsSinceCeasedResidenceAtLeast n => n ≤ c.monthsSinceCeasedResidence
  | .separationMonthsAtLeast n => n ≤ c.separationMonths
  | .separationMonthsAbove n => n < c.separationMonths
  | .actualIncomeDiffersFromShown => c.actualIncomeCents != c.shownIncomeCents
  | .and a b => evalOasGisCond c a && evalOasGisCond c b
  | .or a b => evalOasGisCond c a || evalOasGisCond c b
  | .not a => !evalOasGisCond c a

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
  oasGisCond : Option OasGisCond := none
  deriving DecidableEq, Repr

/-- Evaluate a rule's typed `oasGisCond` against an `OasGisCase`; returns `false`
    when the rule has no lifted `oasGisCond`. -/
def evalRuleOasGisCond (r : Rule) (c : OasGisCase) : Bool :=
  match r.oasGisCond with
  | some k => evalOasGisCond c k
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
