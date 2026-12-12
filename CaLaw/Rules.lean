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

/-! Corporate tax (Income Tax Act ss. 123 to 125). `Cond` is a
predicate over an individual taxpayer. A corporation rule turns
on corporate status, a day count, a taxation-year date, or a
dollar comparison. Those are not benefit, insolvency, or
contribution facts, so they are not added to `Taxpayer`. This
block adds its own scenario, in the same additive pattern: one
structure, named facts, comparisons, and `and` / `or` / `not`.
No constructor carries a string. -/

/-- Which s. 123.1 branch supplies the amount subtracted from
    the tax base. `.unset` matches nothing. `.ccpc125`,
    `.mutualFund` and `.other` are the three cases in
    paragraphs (b), (c) and (d). -/
inductive SurtaxBranch where
  | unset
  | ccpc125
  | mutualFund
  | other
  deriving DecidableEq, Repr

/-- Gregorian day number, days since 1970-01-01 (that date is
    0). Howard Hinnant's civil-from-days algorithm, public
    domain, restricted to dates on or after 1970-01-01. A
    component outside that range yields 0, which is not a
    taxation-year date under the tests below. The slice pins
    the boundary dates with `decide`. -/
def civilDay (y m d : Nat) : Nat :=
  if y < 1970 ∨ m < 1 ∨ m > 12 ∨ d < 1 ∨ d > 31 then
    0
  else
    let yAdj := if m ≤ 2 then y - 1 else y
    let era := yAdj / 400
    let yoe := yAdj % 400
    let mp := if m > 2 then m - 3 else m + 9
    let doy := (153 * mp + 2) / 5 + d - 1
    let doe := yoe * 365 + yoe / 4 - yoe / 100 + doy
    era * 146097 + doe - 719468

/-- One corporate scenario. Dollar fields are whole dollars.
    `branchAmountCents` and `mutualFundLeastCents` are cents,
    so the 15% comparison in s. 123.1(b) is exact. A date
    field left at 0 is unset. A numeric field left at 0 is a
    real zero: an assignment of 0 and a business limit of 0
    are real amounts. `surtaxWindowDays` is the count the
    scenario claims; the condition checks it against the
    dates. -/
structure CorpCase where
  yearStartY : Nat := 0
  yearStartM : Nat := 0
  yearStartD : Nat := 0
  yearEndY : Nat := 0
  yearEndM : Nat := 0
  yearEndD : Nat := 0
  otherYearStartY : Nat := 0
  otherYearStartM : Nat := 0
  otherYearStartD : Nat := 0
  otherYearEndY : Nat := 0
  otherYearEndM : Nat := 0
  otherYearEndD : Nat := 0
  fiscalEndY : Nat := 0
  fiscalEndM : Nat := 0
  fiscalEndD : Nat := 0
  daysInTaxationYear : Nat := 0
  surtaxWindowDays : Nat := 0
  assignedAmount : Nat := 0
  incomeAmountA : Nat := 0
  deductiblePortionB : Nat := 0
  businessLimit : Nat := 0
  leastOf125_1 : Nat := 0
  amount125_1_b : Nat := 0
  branchAmountCents : Nat := 0
  mutualFundLeastCents : Nat := 0
  surtaxBranch : SurtaxBranch := .unset
  otherwiseProvided : Bool := false
  investmentCorporationThroughoutYear : Bool := false
  nonResidentOwnedInvestmentCorporationThroughoutYear : Bool := false
  ccpcToWhichSubsection125_1Applies : Bool := false
  mutualFundCorporation : Bool := false
  secondHasSpecifiedCorporateIncomeDirectlyToFirst : Bool := false
  prescribedFormFiledByFirstCorporation : Bool := false
  prescribedFormFiledBySecondCorporation : Bool := false
  firstCorporationIsCcpc : Bool := false
  secondCorporationIsCcpc : Bool := false
  isCcpc : Bool := false
  personIsMemberOfThePartnership : Bool := false
  assigneeIsDesignatedMember : Bool := false
  personDescribedInDesignatedMemberParagraphB : Bool := false
  prescribedFormFiledByDesignatedMember : Bool := false
  prescribedFormFiledByThePerson : Bool := false
  deriving DecidableEq, Repr

/-- A named yes-or-no fact about a corporate scenario. Each
    constructor is one statutory fact. A status another rule
    defines keeps its criteria on that rule. -/
inductive CorpFact where
  /-- s. 123(1): some other provision provides otherwise
      (`sauf disposition contraire`). The rate condition is
      the negation. The words name no target, so this is not
      an override edge. -/
  | otherwiseProvided
  /-- s. 123.1: the corporation was throughout the year an
      investment corporation (`société de placement`). -/
  | investmentCorporationThroughoutYear
  /-- s. 123.1: the corporation was throughout the year a
      non-resident-owned investment corporation
      (`société de placement appartenant à des non-résidents`). -/
  | nonResidentOwnedInvestmentCorporationThroughoutYear
  /-- s. 123.1(b): the corporation is a Canadian-controlled
      private corporation to which subsection 125(1) applies.
      What 125(1) requires stays on that rule. -/
  | ccpcToWhichSubsection125_1Applies
  /-- s. 123.1(c): the corporation is a mutual fund
      corporation (`société de placement à capital variable`).
      The text does not say "throughout the year". -/
  | mutualFundCorporation
  /-- s. 125(3.2)(a): the second corporation has, for its
      taxation year, income referred to in subparagraph (a)(i)
      of specified corporate income from services or property
      provided directly to the first corporation. The defined
      term is wider ("directly or indirectly"); this fact is
      the direct limb only. -/
  | secondHasSpecifiedCorporateIncomeDirectlyToFirst
  /-- s. 125(3.2)(d)(i): the first corporation files the
      prescribed form in its return. -/
  | prescribedFormFiledByFirstCorporation
  /-- s. 125(3.2)(d)(ii): the second corporation files the
      prescribed form in its return. Both filings are
      required (`à la fois`). -/
  | prescribedFormFiledBySecondCorporation
  /-- s. 125(3.2), the assigning corporation: it is a
      Canadian-controlled private corporation. -/
  | firstCorporationIsCcpc
  /-- s. 125(3.2), the corporation that receives the
      assignment: it is a Canadian-controlled private
      corporation. -/
  | secondCorporationIsCcpc
  /-- s. 125(5)(b): the corporation is a Canadian-controlled
      private corporation. -/
  | isCcpc
  /-- s. 125(8): the person is a member of the partnership
      in the taxation year. -/
  | personIsMemberOfThePartnership
  /-- s. 125(8): the assignee is a designated member of the
      partnership. The definition's own criteria stay on
      s. 125(7). -/
  | assigneeIsDesignatedMember
  /-- s. 125(8)(a): the person is described in paragraph (b)
      of the definition designated member in subsection (7),
      in respect of the designated member in that member's
      taxation year. Paragraph (b)'s own criteria stay on
      s. 125(7). -/
  | personDescribedInDesignatedMemberParagraphB
  /-- s. 125(8)(c)(i): the designated member files the
      prescribed form in its return. -/
  | prescribedFormFiledByDesignatedMember
  /-- s. 125(8)(c)(ii): the person files the prescribed form
      in the person's return. Both filings are required. -/
  | prescribedFormFiledByThePerson
  deriving DecidableEq, Repr

/-- Whether a named corporate fact holds of a scenario. -/
def corpFactHolds (c : CorpCase) : CorpFact → Bool
  | .otherwiseProvided => c.otherwiseProvided
  | .investmentCorporationThroughoutYear =>
      c.investmentCorporationThroughoutYear
  | .nonResidentOwnedInvestmentCorporationThroughoutYear =>
      c.nonResidentOwnedInvestmentCorporationThroughoutYear
  | .ccpcToWhichSubsection125_1Applies =>
      c.ccpcToWhichSubsection125_1Applies
  | .mutualFundCorporation => c.mutualFundCorporation
  | .secondHasSpecifiedCorporateIncomeDirectlyToFirst =>
      c.secondHasSpecifiedCorporateIncomeDirectlyToFirst
  | .prescribedFormFiledByFirstCorporation =>
      c.prescribedFormFiledByFirstCorporation
  | .prescribedFormFiledBySecondCorporation =>
      c.prescribedFormFiledBySecondCorporation
  | .firstCorporationIsCcpc => c.firstCorporationIsCcpc
  | .secondCorporationIsCcpc => c.secondCorporationIsCcpc
  | .isCcpc => c.isCcpc
  | .personIsMemberOfThePartnership => c.personIsMemberOfThePartnership
  | .assigneeIsDesignatedMember => c.assigneeIsDesignatedMember
  | .personDescribedInDesignatedMemberParagraphB =>
      c.personDescribedInDesignatedMemberParagraphB
  | .prescribedFormFiledByDesignatedMember =>
      c.prescribedFormFiledByDesignatedMember
  | .prescribedFormFiledByThePerson => c.prescribedFormFiledByThePerson

/-- The amount, if any, by which `left` exceeds `right`, in
    the same unit. A right-hand side that is greater yields 0.
    s. 123.1(b) uses this for "the amount, if any, by which". -/
def excessIfAny (left right : Nat) : Nat :=
  if right ≤ left then left - right else 0

/-- s. 123.1(b) in cents: 15% of the least of the
    s. 125(1)(a) to (c) amounts, minus the s. 125.1(1)(b)
    amount, floored at zero by "if any" / `excédent éventuel`.
    Inputs are whole dollars. -/
def branchBCents (least para : Nat) : Nat :=
  excessIfAny (15 * least) (100 * para)

/-- Days of the taxation year strictly after 1985-06-30 and
    strictly before 1987-01-01, that is the inclusive range
    1985-07-01 through 1986-12-31. An unset or inverted year
    contributes no days. -/
def countedSurtaxDays (c : CorpCase) : Nat :=
  let s := civilDay c.yearStartY c.yearStartM c.yearStartD
  let e := civilDay c.yearEndY c.yearEndM c.yearEndD
  let loBound := civilDay 1985 7 1
  let hiBound := civilDay 1986 12 31
  if s == 0 then 0
  else if e == 0 then 0
  else if e < s then 0
  else
    let lo := max s loBound
    let hi := min e hiBound
    if lo ≤ hi then hi + 1 - lo else 0

/-- The claimed s. 123.1 day count is the statutory count for
    the scenario's taxation year. -/
def surtaxWindowMatches (c : CorpCase) : Bool :=
  let s := civilDay c.yearStartY c.yearStartM c.yearStartD
  let e := civilDay c.yearEndY c.yearEndM c.yearEndD
  s != 0 && e != 0 && s ≤ e && c.surtaxWindowDays == countedSurtaxDays c

/-- Paragraphs (b), (c) and (d) of s. 123.1 name three cases.
    The text does not rank (b) against (c) when both "in the
    case of" phrases hold, so the overlap matches nothing.
    Paragraph (d) is "in any other case" / `dans les autres cas`.
    The branch amount has to be the amount that case states:
    the s. 123.1(b) excess, the s. 123.1(c) least, or nil. -/
def surtaxBranchMatches (c : CorpCase) : Bool :=
  match c.surtaxBranch with
  | .unset => false
  | .ccpc125 =>
      c.ccpcToWhichSubsection125_1Applies &&
      !c.mutualFundCorporation &&
      c.branchAmountCents == branchBCents c.leastOf125_1 c.amount125_1_b
  | .mutualFund =>
      !c.ccpcToWhichSubsection125_1Applies &&
      c.mutualFundCorporation &&
      c.branchAmountCents == c.mutualFundLeastCents
  | .other =>
      !c.ccpcToWhichSubsection125_1Applies &&
      !c.mutualFundCorporation &&
      c.branchAmountCents == 0

/-- `day` falls on a day of the inclusive span from `sy-sm-sd`
    through `ey-em-ed`. Unset or inverted spans fail. -/
def dayOnOrBetween (y m d sy sm sd ey em ed : Nat) : Bool :=
  let day := civilDay y m d
  let start := civilDay sy sm sd
  let stop := civilDay ey em ed
  day != 0 && start != 0 && stop != 0 && start ≤ day && day ≤ stop

/-- A typed corporate condition. Comparisons read the
    scenario. There is no string atom. `daysInYearBelow 357`
    is "less than 51 weeks" (51 × 7 = 357): 356 holds and 357
    does not. -/
inductive CorpCond where
  | fact : CorpFact → CorpCond
  | daysInYearBelow : Nat → CorpCond
  | assignedWithinBusinessLimit : CorpCond
  | assignedDoesNotExceedAMinusB : CorpCond
  | firstYearEndsInSecond : CorpCond
  | fiscalPeriodEndsInDesignatedMemberYear : CorpCond
  | surtaxBranchMatches : CorpCond
  | surtaxWindowMatches : CorpCond
  | and : CorpCond → CorpCond → CorpCond
  | or : CorpCond → CorpCond → CorpCond
  | not : CorpCond → CorpCond
  deriving DecidableEq, Repr

/-- Evaluate a corporate condition against a scenario.
    `assignedDoesNotExceedAMinusB` is `assigned + B ≤ A`, so
    a negative A − B (B greater than A) rejects every
    assignment, including zero. It does not apply the s. 257
    nil floor; that floor is a formula question and is not
    decided here. -/
def evalCorpCond (c : CorpCase) : CorpCond → Bool
  | .fact f => corpFactHolds c f
  | .daysInYearBelow n => c.daysInTaxationYear < n
  | .assignedWithinBusinessLimit => c.assignedAmount ≤ c.businessLimit
  | .assignedDoesNotExceedAMinusB =>
      c.assignedAmount + c.deductiblePortionB ≤ c.incomeAmountA
  | .firstYearEndsInSecond =>
      dayOnOrBetween c.yearEndY c.yearEndM c.yearEndD
        c.otherYearStartY c.otherYearStartM c.otherYearStartD
        c.otherYearEndY c.otherYearEndM c.otherYearEndD
  | .fiscalPeriodEndsInDesignatedMemberYear =>
      dayOnOrBetween c.fiscalEndY c.fiscalEndM c.fiscalEndD
        c.yearStartY c.yearStartM c.yearStartD
        c.yearEndY c.yearEndM c.yearEndD
  | .surtaxBranchMatches => surtaxBranchMatches c
  | .surtaxWindowMatches => surtaxWindowMatches c
  | .and a b => evalCorpCond c a && evalCorpCond c b
  | .or a b => evalCorpCond c a || evalCorpCond c b
  | .not a => !evalCorpCond c a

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
    `conditions` either way. `corpCond` is the same kind of
    optional field for a corporate condition. It defaults
    to none, and no earlier field changes. -/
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
  corpCond : Option CorpCond := none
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
