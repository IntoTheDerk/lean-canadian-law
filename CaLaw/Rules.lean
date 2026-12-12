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

/-- Required hours of insurable employment in the qualifying period under
    Employment Insurance Act (E-5.6) s. 7(2) TABLE, indexed by the applicable
    regional rate of unemployment expressed in tenths of a percent
    (e.g., `60` = 6.0%, `61` = 6.1%, `130` = 13.0%, `131` = 13.1%). -/
def eiRequiredHours (regionalRateTenths : Nat) : Nat :=
  if regionalRateTenths ≤ 60 then 700
  else if regionalRateTenths ≤ 70 then 665
  else if regionalRateTenths ≤ 80 then 630
  else if regionalRateTenths ≤ 90 then 595
  else if regionalRateTenths ≤ 100 then 560
  else if regionalRateTenths ≤ 110 then 525
  else if regionalRateTenths ≤ 120 then 490
  else if regionalRateTenths ≤ 130 then 455
  else 420

/-- An Employment Insurance claimant scenario (Design Plan v2 rule 2:
    typed domain structure for Employment Insurance Act E-5.6).
    All fields carry zero/false defaults so fixtures state only the facts
    relevant to the provision under test. -/
structure EiClaimant where
  regionalRateTenths : Nat := 0
  insurableHoursInQualifyingPeriod : Nat := 0
  violationCount : Nat := 0
  violationWeeksBeforeClaim : Nat := 0
  waitingPeriodWeeksServed : Nat := 0
  dependentChildrenCount : Nat := 0
  weeksBeforeExpiryOrLayoff : Nat := 0
  isInsuredPerson : Bool := false
  qualifiesUnderSection7Or7_1 : Bool := false
  hadInterruptionOfEarnings : Bool := false
  canadaUsArticleVIDeterminationRequiresOtherRights : Bool := false
  qualifyingPeriodUnder8_1_a : Bool := false
  provedNonEmploymentWeekUnder8_2_a_to_d : Bool := false
  madeInitialClaim : Bool := false
  provedNonEntitlementUnder10_10_a_to_d : Bool := false
  benefitPeriodEstablished : Bool := false
  isSpecialBenefitReasonUnder12_3 : Bool := false
  lowIncomeFamilyCriteriaEstablished : Bool := false
  provedCapableAvailableUnableToObtain : Bool := false
  provedIllnessInjuryQuarantineOtherwiseAvailable : Bool := false
  provedJuryService : Bool := false
  hasEarningsInWaitingPeriod : Bool := false
  hasEarningsInNonWaitingUnemploymentWeek : Bool := false
  notEntitledForWorkingDaysInWaitingPeriod : Bool := false
  attendingReferredCourseOrActivity : Bool := false
  actedWithoutGoodCauseSinceInterruption : Bool := false
  conductWithin27_1_a_to_d : Bool := false
  disqualifiedUnderSection27 : Bool := false
  lostEmploymentForMisconduct : Bool := false
  voluntarilyLeftWithoutJustCause : Bool := false
  requalifiedHoursSinceLoss : Bool := false
  disentitledUnderSections31To33 : Bool := false
  suspendedForMisconduct : Bool := false
  requalifiedHoursWithAnotherEmployerSinceSuspension : Bool := false
  voluntarilyTookLeaveWithoutJustCause : Bool := false
  employerAuthorizedLeaveAndAgreedResumptionDay : Bool := false
  hasSetTermOrLayoffNotice : Bool := false
  lostOrCannotResumeDueToLabourDispute : Bool := false
  workStoppageEnded : Bool := false
  regularlyEngagedElsewhereInInsurableEmployment : Bool := false
  prescribedExceptionApplies : Bool := false
  isPrisonInmate : Bool := false
  isOutsideCanada : Bool := false
  initialClaimMadePerSection50AndRegs : Bool := false
  provedQualificationToReceiveBenefits : Bool := false
  weeklyClaimMadePerSection50AndRegs : Bool := false
  provedWeeklyEligibilityAndNoDisentitlement : Bool := false
  failedSection50ConditionOrRequirement : Bool := false
  deriving DecidableEq, Repr

/-- Named typed yes-or-no facts over `EiClaimant` (no string atoms). -/
inductive EiFact where
  | isInsuredPerson
  | qualifiesUnderSection7Or7_1
  | hadInterruptionOfEarnings
  | canadaUsArticleVIDeterminationRequiresOtherRights
  | qualifyingPeriodUnder8_1_a
  | provedNonEmploymentWeekUnder8_2_a_to_d
  | madeInitialClaim
  | provedNonEntitlementUnder10_10_a_to_d
  | benefitPeriodEstablished
  | isSpecialBenefitReasonUnder12_3
  | lowIncomeFamilyCriteriaEstablished
  | provedCapableAvailableUnableToObtain
  | provedIllnessInjuryQuarantineOtherwiseAvailable
  | provedJuryService
  | hasEarningsInWaitingPeriod
  | hasEarningsInNonWaitingUnemploymentWeek
  | notEntitledForWorkingDaysInWaitingPeriod
  | attendingReferredCourseOrActivity
  | actedWithoutGoodCauseSinceInterruption
  | conductWithin27_1_a_to_d
  | disqualifiedUnderSection27
  | lostEmploymentForMisconduct
  | voluntarilyLeftWithoutJustCause
  | requalifiedHoursSinceLoss
  | disentitledUnderSections31To33
  | suspendedForMisconduct
  | requalifiedHoursWithAnotherEmployerSinceSuspension
  | voluntarilyTookLeaveWithoutJustCause
  | employerAuthorizedLeaveAndAgreedResumptionDay
  | hasSetTermOrLayoffNotice
  | lostOrCannotResumeDueToLabourDispute
  | workStoppageEnded
  | regularlyEngagedElsewhereInInsurableEmployment
  | prescribedExceptionApplies
  | isPrisonInmate
  | isOutsideCanada
  | initialClaimMadePerSection50AndRegs
  | provedQualificationToReceiveBenefits
  | weeklyClaimMadePerSection50AndRegs
  | provedWeeklyEligibilityAndNoDisentitlement
  | failedSection50ConditionOrRequirement
  deriving DecidableEq, Repr

/-- Whether a named Employment Insurance fact holds of an `EiClaimant`. -/
def eiFactHolds (c : EiClaimant) : EiFact → Bool
  | .isInsuredPerson => c.isInsuredPerson
  | .qualifiesUnderSection7Or7_1 => c.qualifiesUnderSection7Or7_1
  | .hadInterruptionOfEarnings => c.hadInterruptionOfEarnings
  | .canadaUsArticleVIDeterminationRequiresOtherRights => c.canadaUsArticleVIDeterminationRequiresOtherRights
  | .qualifyingPeriodUnder8_1_a => c.qualifyingPeriodUnder8_1_a
  | .provedNonEmploymentWeekUnder8_2_a_to_d => c.provedNonEmploymentWeekUnder8_2_a_to_d
  | .madeInitialClaim => c.madeInitialClaim
  | .provedNonEntitlementUnder10_10_a_to_d => c.provedNonEntitlementUnder10_10_a_to_d
  | .benefitPeriodEstablished => c.benefitPeriodEstablished
  | .isSpecialBenefitReasonUnder12_3 => c.isSpecialBenefitReasonUnder12_3
  | .lowIncomeFamilyCriteriaEstablished => c.lowIncomeFamilyCriteriaEstablished
  | .provedCapableAvailableUnableToObtain => c.provedCapableAvailableUnableToObtain
  | .provedIllnessInjuryQuarantineOtherwiseAvailable => c.provedIllnessInjuryQuarantineOtherwiseAvailable
  | .provedJuryService => c.provedJuryService
  | .hasEarningsInWaitingPeriod => c.hasEarningsInWaitingPeriod
  | .hasEarningsInNonWaitingUnemploymentWeek => c.hasEarningsInNonWaitingUnemploymentWeek
  | .notEntitledForWorkingDaysInWaitingPeriod => c.notEntitledForWorkingDaysInWaitingPeriod
  | .attendingReferredCourseOrActivity => c.attendingReferredCourseOrActivity
  | .actedWithoutGoodCauseSinceInterruption => c.actedWithoutGoodCauseSinceInterruption
  | .conductWithin27_1_a_to_d => c.conductWithin27_1_a_to_d
  | .disqualifiedUnderSection27 => c.disqualifiedUnderSection27
  | .lostEmploymentForMisconduct => c.lostEmploymentForMisconduct
  | .voluntarilyLeftWithoutJustCause => c.voluntarilyLeftWithoutJustCause
  | .requalifiedHoursSinceLoss => c.requalifiedHoursSinceLoss
  | .disentitledUnderSections31To33 => c.disentitledUnderSections31To33
  | .suspendedForMisconduct => c.suspendedForMisconduct
  | .requalifiedHoursWithAnotherEmployerSinceSuspension => c.requalifiedHoursWithAnotherEmployerSinceSuspension
  | .voluntarilyTookLeaveWithoutJustCause => c.voluntarilyTookLeaveWithoutJustCause
  | .employerAuthorizedLeaveAndAgreedResumptionDay => c.employerAuthorizedLeaveAndAgreedResumptionDay
  | .hasSetTermOrLayoffNotice => c.hasSetTermOrLayoffNotice
  | .lostOrCannotResumeDueToLabourDispute => c.lostOrCannotResumeDueToLabourDispute
  | .workStoppageEnded => c.workStoppageEnded
  | .regularlyEngagedElsewhereInInsurableEmployment => c.regularlyEngagedElsewhereInInsurableEmployment
  | .prescribedExceptionApplies => c.prescribedExceptionApplies
  | .isPrisonInmate => c.isPrisonInmate
  | .isOutsideCanada => c.isOutsideCanada
  | .initialClaimMadePerSection50AndRegs => c.initialClaimMadePerSection50AndRegs
  | .provedQualificationToReceiveBenefits => c.provedQualificationToReceiveBenefits
  | .weeklyClaimMadePerSection50AndRegs => c.weeklyClaimMadePerSection50AndRegs
  | .provedWeeklyEligibilityAndNoDisentitlement => c.provedWeeklyEligibilityAndNoDisentitlement
  | .failedSection50ConditionOrRequirement => c.failedSection50ConditionOrRequirement

/-- A typed condition over an `EiClaimant`, mirroring `Cond` for `Taxpayer`.
    No string atoms: leaves are typed `EiFact` values or exact `Nat`
    comparisons including the s. 7(2) regional unemployment rate entrance
    table (`meetsRegionalHoursTable`), `260`-week violation lookback,
    `1`-week waiting period, dependent children threshold, and `3`-week
    term-expiry/layoff window. -/
inductive EiCond where
  | fact : EiFact → EiCond
  | meetsRegionalHoursTable : EiCond
  | violationWithinWeeks : Nat → EiCond
  | waitingPeriodWeeksAtLeast : Nat → EiCond
  | dependentChildrenAtLeast : Nat → EiCond
  | weeksBeforeExpiryAtMost : Nat → EiCond
  | and : EiCond → EiCond → EiCond
  | or : EiCond → EiCond → EiCond
  | not : EiCond → EiCond
  deriving DecidableEq, Repr

/-- Evaluate a typed Employment Insurance condition against an `EiClaimant`. -/
def evalEiCond (c : EiClaimant) : EiCond → Bool
  | .fact f => eiFactHolds c f
  | .meetsRegionalHoursTable => eiRequiredHours c.regionalRateTenths ≤ c.insurableHoursInQualifyingPeriod
  | .violationWithinWeeks n => 0 < c.violationCount && c.violationWeeksBeforeClaim ≤ n
  | .waitingPeriodWeeksAtLeast n => n ≤ c.waitingPeriodWeeksServed
  | .dependentChildrenAtLeast n => n ≤ c.dependentChildrenCount
  | .weeksBeforeExpiryAtMost n => c.hasSetTermOrLayoffNotice && c.weeksBeforeExpiryOrLayoff ≤ n
  | .and a b => evalEiCond c a && evalEiCond c b
  | .or a b => evalEiCond c a || evalEiCond c b
  | .not a => !evalEiCond c a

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
  eiCond : Option EiCond := none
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
