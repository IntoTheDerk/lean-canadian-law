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

/-! Canada Pension Plan contributions (Part I). `Cond` tests a
taxpayer's age and whether the taxpayer was resident throughout
the year. It has no calendar-year test, and a contribution
condition is about a year, a dollar amount, a count of working
days, or a fact about an employer, a province, a sect, or an
appeal. Those facts are not benefit-claimant facts, so they are
not added to `Taxpayer` or to a benefits scenario. This block
adds its own scenario, in the same additive pattern: one
structure, named facts, comparisons, and `and` / `or` / `not`.
No constructor carries a string. -/

/-- One contributions scenario: the year a provision speaks of,
the cash remuneration and working days in that year, and the
yes-or-no facts the Part I conditions turn on. A field that a
scenario does not use stays at its default. `year = 0` is not a
calendar year under this Act; every year test fails on it. -/
structure ContributionCase where
  year : Nat := 0
  cashRemuneration : Nat := 0
  workingDays : Nat := 0
  noticeGivenAsInParagraph3_1_b : Bool := false
  legislatureProvidedForPlanAndAssumptionInTime : Bool := false
  agreementUnderSubsection4_3InForce : Bool := false
  employmentInParagraph6_2_aIndustries : Bool := false
  termsProvideForCashRemuneration : Bool := false
  residentInCanadaForItaDuringYear : Bool := false
  hasContributorySelfEmployedEarnings : Bool := false
  sectExistedInCanadaOn1966Jan1 : Bool := false
  sectMaintainedTenetsSince1966Jan1 : Bool := false
  electionMadeUnderSubsection13_3 : Bool := false
  isIndianAsDefinedInIndianAct : Bool := false
  withinExtentProvidedByRegulations : Bool := false
  prescribedRegulatoryConditionsMet : Bool := false
  excessPaymentFromClericalAdministrativeOrSystemError : Bool := false
  employerElectedBeforeEndOfThirdYear : Bool := false
  employeeRepaidOrArrangedBeforeEndOfThirdYear : Bool := false
  noCorrectingReturnFiledBeforeElection : Bool := false
  ministerSpecifiedConditionsMet : Bool := false
  appealAddressedToAssistantDirectorAndDeliveredOrMailed : Bool := false
  deriving DecidableEq, Repr

/-- A named yes-or-no fact about a contributions scenario.
    Each constructor is one statutory fact. A status another
    rule defines keeps its criteria on that rule. -/
inductive ContributionFact where
  /-- s. 3(2): notice in writing as described in paragraph (b)
      of the definition in subsection 3(1) was given. -/
  | noticeGivenAsInParagraph3_1_b
  /-- s. 3(2): the legislature provided by law for the plan
      described in that paragraph and for the assumption of the
      obligations, not later than twelve months before the first
      day of the third year following the notice year. -/
  | legislatureProvidedForPlanAndAssumptionInTime
  /-- s. 4(3): an agreement under that subsection is in force
      for the employment. s. 4(2) applies subject to it. -/
  | agreementUnderSubsection4_3InForce
  /-- s. 6(2)(a): employment in agriculture or an agricultural
      enterprise, horticulture, fishing, hunting, trapping,
      forestry, logging or lumbering. -/
  | employmentInParagraph6_2_aIndustries
  /-- s. 6(2)(a), the working-day limb: the employment is on
      terms providing for payment of cash remuneration. -/
  | termsProvideForCashRemuneration
  /-- s. 10(1): the individual is resident in Canada for the
      purposes of the Income Tax Act during the year. This is
      not `Cond.residentThroughout`. -/
  | residentInCanadaForItaDuringYear
  /-- s. 10(1): the individual has contributory self-employed
      earnings for the year. What that amount is is s. 13. -/
  | hasContributorySelfEmployedEarnings
  /-- s. 11(6)(a)(iii), first limb: the sect was in existence
      in Canada on January 1, 1966. -/
  | sectExistedInCanadaOn1966Jan1
  /-- s. 11(6)(a)(iii), second limb: the sect has maintained
      the tenets, teachings and practices of subparagraphs (i)
      and (ii) since that date. -/
  | sectMaintainedTenetsSince1966Jan1
  /-- s. 13(3.1) and (3.2): the person or their representative
      has made an election under subsection 13(3). -/
  | electionMadeUnderSubsection13_3
  /-- s. 14(c): the person is an Indian as defined in the
      Indian Act. -/
  | isIndianAsDefinedInIndianAct
  /-- s. 14(c): the income is included to the extent the
      regulations provide. The dollar quantum of that extent
      is fixed by the regulations, not by this fact. -/
  | withinExtentProvidedByRegulations
  /-- s. 14(c): the conditions prescribed by those regulations
      are met. -/
  | prescribedRegulatoryConditionsMet
  /-- s. 21.01(1): the excess payment was paid as a result of
      a clerical, administrative or system error. -/
  | excessPaymentFromClericalAdministrativeOrSystemError
  /-- s. 21.01(1)(a)(i): before the end of the third year after
      the calendar year of the deduction, the employer elects
      to have the section apply. -/
  | employerElectedBeforeEndOfThirdYear
  /-- s. 21.01(1)(a)(ii): before that same time, the employee
      has repaid, or arranged to repay, the employer. -/
  | employeeRepaidOrArrangedBeforeEndOfThirdYear
  /-- s. 21.01(1)(b): the employer has not filed an information
      return correcting for the excess payment before the
      election. -/
  | noCorrectingReturnFiledBeforeElection
  /-- s. 21.01(1)(c): any additional conditions specified by
      the Minister are met. -/
  | ministerSpecifiedConditionsMet
  /-- s. 27.2(2): the appeal is addressed to the Assistant
      Director of Appeals in a Tax Services Office of the
      Canada Revenue Agency and delivered or mailed to that
      office. -/
  | appealAddressedToAssistantDirectorAndDeliveredOrMailed
  deriving DecidableEq, Repr

/-- Whether a named contributions fact holds of a scenario. -/
def contributionFactHolds (c : ContributionCase) : ContributionFact → Bool
  | .noticeGivenAsInParagraph3_1_b => c.noticeGivenAsInParagraph3_1_b
  | .legislatureProvidedForPlanAndAssumptionInTime =>
      c.legislatureProvidedForPlanAndAssumptionInTime
  | .agreementUnderSubsection4_3InForce => c.agreementUnderSubsection4_3InForce
  | .employmentInParagraph6_2_aIndustries => c.employmentInParagraph6_2_aIndustries
  | .termsProvideForCashRemuneration => c.termsProvideForCashRemuneration
  | .residentInCanadaForItaDuringYear => c.residentInCanadaForItaDuringYear
  | .hasContributorySelfEmployedEarnings => c.hasContributorySelfEmployedEarnings
  | .sectExistedInCanadaOn1966Jan1 => c.sectExistedInCanadaOn1966Jan1
  | .sectMaintainedTenetsSince1966Jan1 => c.sectMaintainedTenetsSince1966Jan1
  | .electionMadeUnderSubsection13_3 => c.electionMadeUnderSubsection13_3
  | .isIndianAsDefinedInIndianAct => c.isIndianAsDefinedInIndianAct
  | .withinExtentProvidedByRegulations => c.withinExtentProvidedByRegulations
  | .prescribedRegulatoryConditionsMet => c.prescribedRegulatoryConditionsMet
  | .excessPaymentFromClericalAdministrativeOrSystemError =>
      c.excessPaymentFromClericalAdministrativeOrSystemError
  | .employerElectedBeforeEndOfThirdYear => c.employerElectedBeforeEndOfThirdYear
  | .employeeRepaidOrArrangedBeforeEndOfThirdYear =>
      c.employeeRepaidOrArrangedBeforeEndOfThirdYear
  | .noCorrectingReturnFiledBeforeElection =>
      c.noCorrectingReturnFiledBeforeElection
  | .ministerSpecifiedConditionsMet => c.ministerSpecifiedConditionsMet
  | .appealAddressedToAssistantDirectorAndDeliveredOrMailed =>
      c.appealAddressedToAssistantDirectorAndDeliveredOrMailed

/-- A typed contributions condition. Year tests are calendar
    years (`yearAtLeast` is "that year and each subsequent
    year", `yearAfter` is "each year after", `yearEq` is "for
    the year"). Dollar and day tests are strict "less than",
    in whole dollars and whole working days. Year 0 fails
    every year test. There is no string atom. -/
inductive ContributionCond where
  | fact : ContributionFact → ContributionCond
  | yearAtLeast : Nat → ContributionCond
  | yearAfter : Nat → ContributionCond
  | yearEq : Nat → ContributionCond
  | cashBelow : Nat → ContributionCond
  | workingDaysBelow : Nat → ContributionCond
  | and : ContributionCond → ContributionCond → ContributionCond
  | or : ContributionCond → ContributionCond → ContributionCond
  | not : ContributionCond → ContributionCond
  deriving DecidableEq, Repr

/-- Evaluate a contributions condition against a scenario.
    Year 0 is unset and fails `yearAtLeast`, `yearAfter` and
    `yearEq`. Cash of 0 and working days of 0 are real
    amounts: both are less than the s. 6(2)(a) thresholds. -/
def evalContributionCond (c : ContributionCase) : ContributionCond → Bool
  | .fact f => contributionFactHolds c f
  | .yearAtLeast n => 0 < c.year && n ≤ c.year
  | .yearAfter n => 0 < c.year && n < c.year
  | .yearEq n => 0 < c.year && c.year == n
  | .cashBelow n => c.cashRemuneration < n
  | .workingDaysBelow n => c.workingDays < n
  | .and a b => evalContributionCond c a && evalContributionCond c b
  | .or a b => evalContributionCond c a || evalContributionCond c b
  | .not a => !evalContributionCond c a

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
    `conditions` either way. `contributionCond` is the same
    kind of optional field for a contributions condition.
    It defaults to none, and no earlier field changes. -/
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
  contributionCond : Option ContributionCond := none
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
