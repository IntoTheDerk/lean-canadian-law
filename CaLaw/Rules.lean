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

/-- A federal benefits claimant / contributor scenario (Design Plan v2
    rule 2: typed domain structure for federal benefit regimes such as
    the Canada Pension Plan, Employment Insurance, and Old Age Security).
    All fields carry zero/false defaults so fixtures state only the facts
    relevant to the provision under test. One value is one scenario: `ageYears`
    is the age of the person that scenario's condition is about.

    The fields and constructors through `appliedForRetirementPension` are the
    vocabulary proposed for `cpp-retirement` (claim #798, PR #801). PR #801
    has not merged. This definition matches that proposal and then extends it
    strictly additively for `cpp-disability` (claim #804): `deemedDisabledYear`
    and the constructors that follow `appliedForRetirementPension`. No earlier
    field or constructor is removed or renamed. -/
structure BenefitClaimant where
  ageYears : Nat := 0
  commencementYear : Nat := 0
  benefitPayableYear : Nat := 0
  currentYear : Nat := 0
  monthsAfterDeath : Nat := 0
  daysAfterNotice : Nat := 0
  includedProvinces : Nat := 0
  consentingProvinces : Nat := 0
  includedPopulation : Nat := 0
  consentingPopulation : Nat := 0
  /-- Calendar year of the s. 42(2) deemed-disabled date. `0` means unset,
      not year 0: a CPP deemed-disabled year is never 0. -/
  deemedDisabledYear : Nat := 0
  isContributor : Bool := false
  benefitPayable : Bool := false
  isFormerDisabilityRecipient : Bool := false
  divisionApprovedUnder55Or55_1 : Bool := false
  divisionReducesRetirementPension : Bool := false
  divisionIncreasesAlreadyPayablePension : Bool := false
  divisionAfterAge65BeforeCommencement : Bool := false
  commencesInMonthOfAge65 : Bool := false
  ministerOfFinanceRecommends : Bool := false
  wasFamilyAllowanceRecipient : Bool := false
  earningsBelowAverageMonthly : Bool := false
  preservesBasicContributoryMonths : Bool := false
  applicationMade : Bool := false
  paymentApproved : Bool := false
  isDeathBenefit : Bool := false
  deceasedEntitledPriorToDeath : Bool := false
  appliedByEstateOrEligibleRepresentative : Bool := false
  isEstateApplicant : Bool := false
  cancellationRequestedInPrescribedMannerAndTime : Bool := false
  disabilityPensionCeasedByReversal : Bool := false
  disabilityPensionCeasedByRecovery : Bool := false
  ministerAllowedLongerPeriod : Bool := false
  appliedForRetirementPension : Bool := false
  /-- s. 42(1) "dependent child" (b)(ii): in part-time attendance at a school
      or university. What the regulations call a school or university stays
      inside this status. -/
  inPartTimeAttendanceAtSchoolOrUniversity : Bool := false
  /-- s. 42(1) "child" of the contributor. The adoption and parenting-time
      criteria of that definition stay inside this status. -/
  isChildOfContributor : Bool := false
  /-- s. 69: payment of a disability pension is approved. Not the s. 60(1)
      general `paymentApproved` gate, and not approval of another benefit. -/
  disabilityPensionPaymentApproved : Bool := false
  /-- s. 70(1)(c) / s. 70(2): the disability pension ceases because the
      beneficiary reaches age 65, rather than by recovery, retirement, or death. -/
  disabilityPensionCeasedByReachingAge65 : Bool := false
  /-- s. 70(3): has commenced to receive a retirement pension under the CPP
      or under a provincial pension plan. -/
  commencedReceivingRetirementPensionCppOrProvincial : Bool := false
  /-- s. 70(3) exception: s. 66.1, or a substantially similar provision of a
      provincial pension plan, applies. -/
  section66_1OrSimilarProvincialCancellationApplies : Bool := false
  /-- s. 70.01: payment of a post-retirement disability benefit is approved. -/
  postRetirementDisabilityBenefitPaymentApproved : Bool := false
  /-- s. 70.1(2): the person requests reinstatement of a disability pension
      or a post-retirement disability benefit. The regulation manner and the
      incorporated s. 60 subsections stay outside this status. -/
  requestsReinstatementUnder70_1 : Bool := false
  /-- s. 74(1): an application is made on behalf of a disabled contributor's
      child (by the child or by another person or agency). The orphan limb
      of s. 74(1) is the cpp-survivor-death block. -/
  applicationOnBehalfOfDisabledContributorsChild : Bool := false
  /-- s. 74(2): payment of a disabled contributor's child's benefit is approved. -/
  disabledContributorsChildBenefitPaymentApproved : Bool := false
  /-- s. 75(1): a disabled contributor's child's benefit is payable to a child
      of a disabled contributor. The orphan limb of s. 75(1) is the
      cpp-survivor-death block. -/
  disabledContributorsChildBenefitPayable : Bool := false
  /-- s. 74(1): the applicant is the disabled contributor's child. -/
  applicantIsDisabledContributorsChild : Bool := false
  /-- s. 74(1): the applicant is another person or agency to whom the
      child's benefit would, if the application were approved, be payable
      under Part II. Which Part II rules make it payable stays inside
      this status. -/
  applicantIsPersonOrAgencyToWhomChildBenefitWouldBePayable : Bool := false
  deriving DecidableEq, Repr

/-- Named typed yes-or-no facts over `BenefitClaimant` (no string atoms).
    Constructors through `appliedForRetirementPension` match PR #801.
    Constructors after that line are the cpp-disability extension. -/
inductive BenefitFact where
  | isContributor
  | benefitPayable
  | isFormerDisabilityRecipient
  | divisionApprovedUnder55Or55_1
  | divisionReducesRetirementPension
  | divisionIncreasesAlreadyPayablePension
  | divisionAfterAge65BeforeCommencement
  | commencesInMonthOfAge65
  | ministerOfFinanceRecommends
  | wasFamilyAllowanceRecipient
  | earningsBelowAverageMonthly
  | preservesBasicContributoryMonths
  | applicationMade
  | paymentApproved
  | isDeathBenefit
  | deceasedEntitledPriorToDeath
  | appliedByEstateOrEligibleRepresentative
  | isEstateApplicant
  | cancellationRequestedInPrescribedMannerAndTime
  | disabilityPensionCeasedByReversal
  | disabilityPensionCeasedByRecovery
  | ministerAllowedLongerPeriod
  | appliedForRetirementPension
  | inPartTimeAttendanceAtSchoolOrUniversity
  | isChildOfContributor
  | disabilityPensionPaymentApproved
  | disabilityPensionCeasedByReachingAge65
  | commencedReceivingRetirementPensionCppOrProvincial
  | section66_1OrSimilarProvincialCancellationApplies
  | postRetirementDisabilityBenefitPaymentApproved
  | requestsReinstatementUnder70_1
  | applicationOnBehalfOfDisabledContributorsChild
  | disabledContributorsChildBenefitPaymentApproved
  | disabledContributorsChildBenefitPayable
  | applicantIsDisabledContributorsChild
  | applicantIsPersonOrAgencyToWhomChildBenefitWouldBePayable
  deriving DecidableEq, Repr

/-- Whether a named federal-benefit fact holds of a `BenefitClaimant`. -/
def benefitFactHolds (c : BenefitClaimant) : BenefitFact → Bool
  | .isContributor => c.isContributor
  | .benefitPayable => c.benefitPayable
  | .isFormerDisabilityRecipient => c.isFormerDisabilityRecipient
  | .divisionApprovedUnder55Or55_1 => c.divisionApprovedUnder55Or55_1
  | .divisionReducesRetirementPension => c.divisionReducesRetirementPension
  | .divisionIncreasesAlreadyPayablePension => c.divisionIncreasesAlreadyPayablePension
  | .divisionAfterAge65BeforeCommencement => c.divisionAfterAge65BeforeCommencement
  | .commencesInMonthOfAge65 => c.commencesInMonthOfAge65
  | .ministerOfFinanceRecommends => c.ministerOfFinanceRecommends
  | .wasFamilyAllowanceRecipient => c.wasFamilyAllowanceRecipient
  | .earningsBelowAverageMonthly => c.earningsBelowAverageMonthly
  | .preservesBasicContributoryMonths => c.preservesBasicContributoryMonths
  | .applicationMade => c.applicationMade
  | .paymentApproved => c.paymentApproved
  | .isDeathBenefit => c.isDeathBenefit
  | .deceasedEntitledPriorToDeath => c.deceasedEntitledPriorToDeath
  | .appliedByEstateOrEligibleRepresentative => c.appliedByEstateOrEligibleRepresentative
  | .isEstateApplicant => c.isEstateApplicant
  | .cancellationRequestedInPrescribedMannerAndTime => c.cancellationRequestedInPrescribedMannerAndTime
  | .disabilityPensionCeasedByReversal => c.disabilityPensionCeasedByReversal
  | .disabilityPensionCeasedByRecovery => c.disabilityPensionCeasedByRecovery
  | .ministerAllowedLongerPeriod => c.ministerAllowedLongerPeriod
  | .appliedForRetirementPension => c.appliedForRetirementPension
  | .inPartTimeAttendanceAtSchoolOrUniversity => c.inPartTimeAttendanceAtSchoolOrUniversity
  | .isChildOfContributor => c.isChildOfContributor
  | .disabilityPensionPaymentApproved => c.disabilityPensionPaymentApproved
  | .disabilityPensionCeasedByReachingAge65 => c.disabilityPensionCeasedByReachingAge65
  | .commencedReceivingRetirementPensionCppOrProvincial => c.commencedReceivingRetirementPensionCppOrProvincial
  | .section66_1OrSimilarProvincialCancellationApplies => c.section66_1OrSimilarProvincialCancellationApplies
  | .postRetirementDisabilityBenefitPaymentApproved => c.postRetirementDisabilityBenefitPaymentApproved
  | .requestsReinstatementUnder70_1 => c.requestsReinstatementUnder70_1
  | .applicationOnBehalfOfDisabledContributorsChild => c.applicationOnBehalfOfDisabledContributorsChild
  | .disabledContributorsChildBenefitPaymentApproved => c.disabledContributorsChildBenefitPaymentApproved
  | .disabledContributorsChildBenefitPayable => c.disabledContributorsChildBenefitPayable
  | .applicantIsDisabledContributorsChild => c.applicantIsDisabledContributorsChild
  | .applicantIsPersonOrAgencyToWhomChildBenefitWouldBePayable =>
      c.applicantIsPersonOrAgencyToWhomChildBenefitWouldBePayable

/-- A typed condition over a `BenefitClaimant`, mirroring `Cond` for
    `Taxpayer`. No string atoms: leaves are typed `BenefitFact` values
    or exact `Nat` comparisons for statutory age thresholds, calendar-year
    regime cutoffs, filing deadlines, and the CPP s. 46(8) two-thirds
    provinces and two-thirds population consent formula.
    `deemedDisabledYearAtLeast` is the cpp-disability extension: the
    calendar year of the s. 42(2) deemed-disabled date is at least `n`,
    and an unset year (`0`) does not satisfy it. -/
inductive BenefitCond where
  | fact : BenefitFact → BenefitCond
  | ageAtLeast : Nat → BenefitCond
  | ageBelow : Nat → BenefitCond
  | commencementYearAtLeast : Nat → BenefitCond
  | commencementYearBelow : Nat → BenefitCond
  | benefitPayableYearAtLeast : Nat → BenefitCond
  | commencedInPriorYear : BenefitCond
  | monthsAfterDeathAtMost : Nat → BenefitCond
  | daysAfterNoticeAtMost : Nat → BenefitCond
  | twoThirdsProvincesAndPopulationConsent : BenefitCond
  | deemedDisabledYearAtLeast : Nat → BenefitCond
  | and : BenefitCond → BenefitCond → BenefitCond
  | or : BenefitCond → BenefitCond → BenefitCond
  | not : BenefitCond → BenefitCond
  deriving DecidableEq, Repr

/-- Evaluate a typed federal-benefits condition against a `BenefitClaimant`. -/
def evalBenefitCond (c : BenefitClaimant) : BenefitCond → Bool
  | .fact f => benefitFactHolds c f
  | .ageAtLeast n => n ≤ c.ageYears
  | .ageBelow n => c.ageYears < n
  | .commencementYearAtLeast n => n ≤ c.commencementYear
  | .commencementYearBelow n => 0 < c.commencementYear && c.commencementYear < n
  | .benefitPayableYearAtLeast n => n ≤ c.benefitPayableYear
  | .commencedInPriorYear => 0 < c.commencementYear && c.commencementYear < c.currentYear
  | .monthsAfterDeathAtMost n => c.monthsAfterDeath ≤ n
  | .daysAfterNoticeAtMost n => c.daysAfterNotice ≤ n
  | .twoThirdsProvincesAndPopulationConsent =>
      0 < c.includedProvinces &&
      2 * c.includedProvinces ≤ 3 * c.consentingProvinces &&
      0 < c.includedPopulation &&
      2 * c.includedPopulation ≤ 3 * c.consentingPopulation
  | .deemedDisabledYearAtLeast n => 0 < c.deemedDisabledYear && n ≤ c.deemedDisabledYear
  | .and a b => evalBenefitCond c a && evalBenefitCond c b
  | .or a b => evalBenefitCond c a || evalBenefitCond c b
  | .not a => !evalBenefitCond c a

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
    `conditions` either way. `benefitCond` is the same optional
    lift for a federal benefits rule, over `BenefitCond`, and
    also defaults to none. -/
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
  benefitCond : Option BenefitCond := none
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
