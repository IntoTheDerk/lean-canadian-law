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

Surplus-income extension (Bankruptcy and Insolvency Act, s. 68,
first slice): the core also carries `InsolvencyMatter`,
`InsolvencyFact` and `InsolvencyCond`, and a further optional
field `insolvencyCond` defaulting to none. It does not change
`Cond`, `Taxpayer` or `cond`. Day-count leaves measure whole
days after a reference day and do not count that day.

Discharge extension (ss. 168.1, 168.2 and 176, first slice):
the same insolvency vocabulary gains fields and constructors
only. Month counts sit beside the day counts. No earlier
field, constructor, or equation is removed or rewritten.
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

/-- One insolvency matter the surplus-income conditions are
    predicates over: the event that fixes the date of the
    bankruptcy, the amount asked about, and the acts and
    day counts s. 68 names. Day counts are whole days after
    the reference day. Day 0 is that day itself, and a
    count of zero means the act is not after that day.
    `daysAfterTrusteeInformedCreditor` is counted from the
    day the trustee informed the creditor of the amount
    fixed under subsection 68(4) or (5.1).
    `daysAfterThirtyDayPeriodEnds` is counted from the day
    the thirty-day period in subsection 68(7) ends.
    The fields after `onDayWouldHaveBeenAutomaticallyDischarged`
    are the discharge slice. They default, so a matter
    literal written for s. 68 still elaborates.
    `priorBankruptcies` counts earlier bankruptcies under
    the laws of Canada or of any prescribed jurisdiction.
    `monthsSinceDateOfBankruptcy` is whole months elapsed
    after the date of bankruptcy: 0 is that date, and n
    is the expiry of n months. `monthsWhenOppositionFiled`
    and `monthsWhenSection68PaymentsRequired` are the
    month counts of those two acts. Month 0 on either is
    the date of bankruptcy. -/
structure InsolvencyMatter where
  daysAfterTrusteeInformedCreditor : Nat
  daysAfterThirtyDayPeriodEnds : Nat
  bankruptcyOrderGranted : Bool
  assignmentFiled : Bool
  assignmentDeemed : Bool
  earnedOrReceivedBetweenBankruptcyAndDischarge : Bool
  revenueOfWhateverNature : Bool
  wrongfulDismissalDamages : Bool
  payEquitySettlement : Bool
  workersCompensationAmount : Bool
  giftLegacyInheritanceOrOtherWindfall : Bool
  trusteeFixedAnotherAmountUnder68_5_1 : Bool
  trusteeAndBankruptNotInAgreement : Bool
  sentWithoutDelay : Bool
  inPrescribedForm : Bool
  trusteeInformedCreditorOfFixedAmount : Bool
  creditorRequestedMediation : Bool
  trusteeSentMediationRequest : Bool
  officialReceiverRequestedApplication : Bool
  trusteeHasNotImplementedRecommendationUnder68_5 : Bool
  bankruptEntitledToReceiveMoneyFromPerson : Bool
  orderServedUnder68_13 : Bool
  bankruptIndividualRequiredToPayEstate : Bool
  oppositionToAutomaticDischargeFiled : Bool
  onDayWouldHaveBeenAutomaticallyDischarged : Bool
  priorBankruptcies : Nat := 0
  monthsSinceDateOfBankruptcy : Nat := 0
  monthsWhenOppositionFiled : Nat := 0
  monthsWhenSection68PaymentsRequired : Nat := 0
  individualBankrupt : Bool := false
  bankruptReferredToIn172_1_1 : Bool := false
  appliedToCourtForDischarge : Bool := false
  beforeWouldOtherwiseBeAutomaticallyDischarged : Bool := false
  superintendentOpposesAutomaticDischarge : Bool := false
  creditorOpposesAutomaticDischarge : Bool := false
  trusteeOpposesAutomaticDischarge : Bool := false
  orderGrantedOnTerms : Bool := false
  orderGrantedOnConditions : Bool := false
  orderGrantedOnConsentToJudgment : Bool := false
  termsConditionsOrJudgmentSatisfied : Bool := false
  conditionalOrderProvidesFurtherDividendOrSum : Bool := false
  deriving DecidableEq, Repr

/-- A named yes-or-no fact about an insolvency matter.
    The first constructors are the surplus-income slice.
    The constructors from `individualBankrupt` on are the
    discharge slice. A leaf is one of these constructors,
    never a string. -/
inductive InsolvencyFact where
  | bankruptcyOrderGranted
  | assignmentFiled
  | assignmentDeemed
  | earnedOrReceivedBetweenBankruptcyAndDischarge
  | revenueOfWhateverNature
  | wrongfulDismissalDamages
  | payEquitySettlement
  | workersCompensationAmount
  | giftLegacyInheritanceOrOtherWindfall
  | trusteeFixedAnotherAmountUnder68_5_1
  | trusteeAndBankruptNotInAgreement
  | sentWithoutDelay
  | inPrescribedForm
  | trusteeInformedCreditorOfFixedAmount
  | creditorRequestedMediation
  | trusteeSentMediationRequest
  | officialReceiverRequestedApplication
  | trusteeHasNotImplementedRecommendationUnder68_5
  | bankruptEntitledToReceiveMoneyFromPerson
  | orderServedUnder68_13
  | bankruptIndividualRequiredToPayEstate
  | oppositionToAutomaticDischargeFiled
  | onDayWouldHaveBeenAutomaticallyDischarged
  | individualBankrupt
  | bankruptReferredToIn172_1_1
  | appliedToCourtForDischarge
  | beforeWouldOtherwiseBeAutomaticallyDischarged
  | superintendentOpposesAutomaticDischarge
  | creditorOpposesAutomaticDischarge
  | trusteeOpposesAutomaticDischarge
  | orderGrantedOnTerms
  | orderGrantedOnConditions
  | orderGrantedOnConsentToJudgment
  | termsConditionsOrJudgmentSatisfied
  | conditionalOrderProvidesFurtherDividendOrSum
  deriving DecidableEq, Repr

/-- Whether a named insolvency fact holds of a matter. -/
def insolvencyFactHolds (m : InsolvencyMatter) : InsolvencyFact → Bool
  | .bankruptcyOrderGranted => m.bankruptcyOrderGranted
  | .assignmentFiled => m.assignmentFiled
  | .assignmentDeemed => m.assignmentDeemed
  | .earnedOrReceivedBetweenBankruptcyAndDischarge =>
      m.earnedOrReceivedBetweenBankruptcyAndDischarge
  | .revenueOfWhateverNature => m.revenueOfWhateverNature
  | .wrongfulDismissalDamages => m.wrongfulDismissalDamages
  | .payEquitySettlement => m.payEquitySettlement
  | .workersCompensationAmount => m.workersCompensationAmount
  | .giftLegacyInheritanceOrOtherWindfall =>
      m.giftLegacyInheritanceOrOtherWindfall
  | .trusteeFixedAnotherAmountUnder68_5_1 =>
      m.trusteeFixedAnotherAmountUnder68_5_1
  | .trusteeAndBankruptNotInAgreement =>
      m.trusteeAndBankruptNotInAgreement
  | .sentWithoutDelay => m.sentWithoutDelay
  | .inPrescribedForm => m.inPrescribedForm
  | .trusteeInformedCreditorOfFixedAmount =>
      m.trusteeInformedCreditorOfFixedAmount
  | .creditorRequestedMediation => m.creditorRequestedMediation
  | .trusteeSentMediationRequest => m.trusteeSentMediationRequest
  | .officialReceiverRequestedApplication =>
      m.officialReceiverRequestedApplication
  | .trusteeHasNotImplementedRecommendationUnder68_5 =>
      m.trusteeHasNotImplementedRecommendationUnder68_5
  | .bankruptEntitledToReceiveMoneyFromPerson =>
      m.bankruptEntitledToReceiveMoneyFromPerson
  | .orderServedUnder68_13 => m.orderServedUnder68_13
  | .bankruptIndividualRequiredToPayEstate =>
      m.bankruptIndividualRequiredToPayEstate
  | .oppositionToAutomaticDischargeFiled =>
      m.oppositionToAutomaticDischargeFiled
  | .onDayWouldHaveBeenAutomaticallyDischarged =>
      m.onDayWouldHaveBeenAutomaticallyDischarged
  | .individualBankrupt => m.individualBankrupt
  | .bankruptReferredToIn172_1_1 => m.bankruptReferredToIn172_1_1
  | .appliedToCourtForDischarge => m.appliedToCourtForDischarge
  | .beforeWouldOtherwiseBeAutomaticallyDischarged =>
      m.beforeWouldOtherwiseBeAutomaticallyDischarged
  | .superintendentOpposesAutomaticDischarge =>
      m.superintendentOpposesAutomaticDischarge
  | .creditorOpposesAutomaticDischarge =>
      m.creditorOpposesAutomaticDischarge
  | .trusteeOpposesAutomaticDischarge =>
      m.trusteeOpposesAutomaticDischarge
  | .orderGrantedOnTerms => m.orderGrantedOnTerms
  | .orderGrantedOnConditions => m.orderGrantedOnConditions
  | .orderGrantedOnConsentToJudgment =>
      m.orderGrantedOnConsentToJudgment
  | .termsConditionsOrJudgmentSatisfied =>
      m.termsConditionsOrJudgmentSatisfied
  | .conditionalOrderProvidesFurtherDividendOrSum =>
      m.conditionalOrderProvidesFurtherDividendOrSum

/-- A typed insolvency condition. `withinDaysAfterTrusteeInformed n`
    holds when the act is on a day that is after the day the
    trustee informed the creditor and at most `n` days after
    it (`0 < days ≤ n`). The reference day itself does not
    count: a time expressed to begin after a specified day
    does not include that day. `withinDaysAfterThirtyDayPeriodEnds`
    is the same comparison counted from the day the thirty-day
    period ends. The month leaves are the discharge slice,
    beside those day counts, and they do not change them.
    `monthsSinceDateOfBankruptcyAtLeast n` holds when at
    least n months have expired after the date of bankruptcy
    (`months ≥ n`): n is the expiry, and n − 1 is not.
    `priorBankruptciesEq n` holds when the earlier-bankruptcy
    count is n. `oppositionFiledWithinMonths n` and
    `section68PaymentsRequiredWithinMonths n` hold when that
    act is recorded and its month count is after the date of
    bankruptcy and at most n (`0 < months ≤ n`). Month 0,
    the date itself, is outside a period that runs after
    that date; month n is still inside the n-month period.
    `oppositionFiledBeforeMonth n` holds when an opposition
    is recorded and its month count is strictly before n
    (`months < n`), which is "before the expiry of n months".
    There is no string atom. -/
inductive InsolvencyCond where
  | fact : InsolvencyFact → InsolvencyCond
  | withinDaysAfterTrusteeInformed : Nat → InsolvencyCond
  | withinDaysAfterThirtyDayPeriodEnds : Nat → InsolvencyCond
  | monthsSinceDateOfBankruptcyAtLeast : Nat → InsolvencyCond
  | priorBankruptciesEq : Nat → InsolvencyCond
  | oppositionFiledWithinMonths : Nat → InsolvencyCond
  | oppositionFiledBeforeMonth : Nat → InsolvencyCond
  | section68PaymentsRequiredWithinMonths : Nat → InsolvencyCond
  | and : InsolvencyCond → InsolvencyCond → InsolvencyCond
  | or : InsolvencyCond → InsolvencyCond → InsolvencyCond
  | not : InsolvencyCond → InsolvencyCond
  deriving DecidableEq, Repr

/-- Evaluate a typed insolvency condition against a matter. -/
def evalInsolvencyCond (m : InsolvencyMatter) : InsolvencyCond → Bool
  | .fact f => insolvencyFactHolds m f
  | .withinDaysAfterTrusteeInformed n =>
      (0 < m.daysAfterTrusteeInformedCreditor)
        && (m.daysAfterTrusteeInformedCreditor ≤ n)
  | .withinDaysAfterThirtyDayPeriodEnds n =>
      (0 < m.daysAfterThirtyDayPeriodEnds)
        && (m.daysAfterThirtyDayPeriodEnds ≤ n)
  | .monthsSinceDateOfBankruptcyAtLeast n =>
      n ≤ m.monthsSinceDateOfBankruptcy
  | .priorBankruptciesEq n => m.priorBankruptcies == n
  | .oppositionFiledWithinMonths n =>
      insolvencyFactHolds m .oppositionToAutomaticDischargeFiled
        && (0 < m.monthsWhenOppositionFiled)
        && (m.monthsWhenOppositionFiled ≤ n)
  | .oppositionFiledBeforeMonth n =>
      insolvencyFactHolds m .oppositionToAutomaticDischargeFiled
        && (m.monthsWhenOppositionFiled < n)
  | .section68PaymentsRequiredWithinMonths n =>
      insolvencyFactHolds m .bankruptIndividualRequiredToPayEstate
        && (0 < m.monthsWhenSection68PaymentsRequired)
        && (m.monthsWhenSection68PaymentsRequired ≤ n)
  | .and a b => evalInsolvencyCond m a && evalInsolvencyCond m b
  | .or a b => evalInsolvencyCond m a || evalInsolvencyCond m b
  | .not a => !evalInsolvencyCond m a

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
    `conditions` either way. The field `insolvencyCond`
    defaults to none the same way, for a condition lifted
    over an `InsolvencyMatter` rather than a `Taxpayer`.
    It does not replace `cond`. -/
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
  insolvencyCond : Option InsolvencyCond := none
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
