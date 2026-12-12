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

/-- Atomic statutory facts for the Income Tax Act (`I-3.3`) Scientific Research
    and Experimental Development (SR&ED) and Investment Tax Credit block
    (`ita-sred`: ss. 37, 127, 127.1). Each constructor corresponds to an
    enacted statutory element in the verbatim English and French Act texts. -/
inductive SredFact where
  | carriedOnBusinessInCanadaInYear
  | taxpayerIsCorporation
  | relatedToOtherCorpIgnoringS251_5_b
  | otherCorpActivelyEngagedInBusinessAtExpenditureTime
  | forPara37_1_bPurposes
  | expenditureInRespectOfProperty
  | expenditureInCourseOfCanadianBusiness
  | forSredInExclusiveEconomicZoneAirspaceOrSeabed
  | hasS37_1_5DeterminedAmount
  | employeeResidentInCanadaWhenExpenseIncurred
  | outsideCanadaSredDirectlyUndertakenRelatedToBusiness
  | solelyInSupportOfCanadianSred
  | currentNatureExpenditureInYear
  | outsideCanadaSredRelatedToBusiness
  | directlyUndertakenByOrOnBehalfOfTaxpayer
  | deemedMadeInCanadaByS37_1_4
  | paidToApprovedOutsideCanadaInstitution
  | entitledToExploitSredResults
  | expenditureToAcquireRightsInOrArisingOutOfSred
  | otherwiseDeductibleUnderS37
  | otherwiseDeductibleUnderS110_1Or118_1
  | amountClaimedUnderS37_1
  | reasonablyAttributableToPara37_1_bProperty
  | subjectToLossRestrictionEventBeforeYearEnd
  | determinedInRespectOfBusiness
  | excludedBuildingExpenditureUnderS37_8_e
  | forS37_2OutsideCanada
  | usesTraditionalMethodUnderS37_8_a_ii_A
  | electedProxyMethodInPrescribedFormUnderS37_10
  | forClauses37_8_a_ii_AOrB
  | profitBasedRemunerationOrBonusForSpecifiedEmployee
  | forPara37_1_5_a
  | reasonablyBelievesNotSubjectToForeignIncomeOrProfitsTax
  | specifiedEmployeeSalaryExceeds5xYmpeProRata
  | employsSpecifiedEmployeeInCalendarYear
  | associatedWithAnotherCorpInSameCalendarYear
  | individualAlsoSpecifiedEmployeeOfAssociatedCorp
  | allAssociatedCorpsFiledS37_9_3Agreement
  | allAssociatedGroupMembersFiledS37_9_3Agreement
  | satisfiesS37_9_4FilingRules
  | allocatedTotalWithin5xYmpeProRataCap
  | agreementInPrescribedForm
  | accompaniedByCertifiedAuthorizingResolutionOrDocument
  | forS37_9_2_Or_9_3_Or_9_5Purposes
  | individualRelatedToParticularCorp
  | partnershipWithRelatedOrAssociatedMajorityPartner
  | limitedPartnershipWithRelatedOrAssociatedGeneralPartner
  | electedProxyMethodUnderS37_8_a_ii_B
  | filedOnFirstS37_11FormFilingDay
  | expenditureClaimedUnderS37InPost1995Year
  | formContainsPrescribedExpenditureInfo
  | formContainsClaimPreparerInfo
  | filedPrescribedFormInAccordanceWithS37_11
  | workPerformedForNonArmsLengthPersonOrPartnership
  | workWouldBeSredIfPerformedByRecipient
  | isS37_1_a_iOrS37_1_bOrSharedUseOrProxyAmount
  | isS37_1_a_i01ToIiiContractExpenditure
  | isPrescribedExpenditure
  | isNonArmsLengthPerformedNonSalaryExpenditure
  | isPaidToNonTaxableSupplierNonDirect
  | hasQualifiedExpenditureOrS127_13_d_Adjustment
  | hasS127_13_eTransferIn
  | filedPrescribedFormForS127_13_e
  | hasProvincialSredDeduction
  | incomeIsExemptUnderPartI
  | filedPrescribedItcFormWithin12Months
  | hasTaxOtherwisePayableUnderPartI
  | hasEligibleItcForYearOrCarryover
  | isCooperativeCorpUnderS136_2
  | withheldPatronageAmountUnderS135_3
  | trustIsGraduatedRateEstate
  | trustDeemedByS143
  | portionReasonablyAttributableToBeneficiary
  | portionDesignatedToOtherBeneficiary
  | ccpcOrEcpcThroughoutYear
  | isCcpcInParticularYear
  | associatedWithOtherCcpcInYear
  | otherwiseProvidedInS127
  | associatedOnlyDueToPara256_1_2_a
  | hasCommonShareholder
  | hasNonCommonShareholderOnEitherSide
  | ministerSatisfiedS127_10_23
  | allAssociatedCcpcsFiledPrescribedAgreement
  | allocatedExpenditureLimitWithinCap
  | isEligibleCanadianPublicCorpInYear
  | transferorAndTransfereeFiledS127_13Agreement
  | sredPerformedWhileNonArmsLength
  | transferredAmountAddedUnderS127_13
  | costWasQualifiedExpenditureInItc
  | convertedOrDisposedWithoutPriorCommercialUse
  | qualifiedExpenditureSubjectToS127_13Agreement
  | memberOfPartnershipAtFiscalPeriodEnd
  | purchaserIsPartnership
  | acquiredInS127_33Circumstances
  | purchaserNonArmsLengthWithOriginalUser
  | exemptUnderS149
  | filedS127_1PrescribedFormWithQualifyingOrAmendedReturn
  | priorYearCombinedTaxableIncomeWithinQil
  | isQualifyingCorporation
  | isIndividualOtherThanTrust
  | isTrustAllBeneficiariesQualifyingOrIndividual
  | isExcludedCorporation
  | ministerSatisfiedNotOtherwiseAssociated
  | ministerSatisfiedNonCommonShareholderNotForS127_1_2_2Or127_10_22
  deriving DecidableEq, Repr

/-- Typed case record for evaluating ITA SR&ED (`I-3.3`, ss. 37, 127, 127.1)
    conditions.
    - `yyyymmdd`: Gregorian date encoded as `YYYYMMDD` (`> 20080225` for
      s. 37(1.5) outside-Canada SR&ED salary; `> 19980223` for ss. 127(27),
      127(29), and 127(34) ITC recapture).
    - `monthsAfterFilingDueDate`: smallest `n` such that the prescribed form
      is filed on or before the day `n` months after the filing-due date
      (`≤ 12` satisfies s. 37(11) and s. 127(9) SR&ED pool `B`).
    - `daysAfterYearEnd`: calendar days elapsed after the transferor's
      taxation year-end when contract payment / expenditure is paid (`≤ 180`
      satisfies s. 127(13)(c)).
    - `acquisitionYearsAgo`: years elapsed since acquisition of the property
      (`0` = current year, `1..10` = 10 preceding taxation years under
      ss. 127(27), 127(29), and 127(34); `≥ 11` = outside lookback window).
    - `taxationYearWeeks`: length of the CCPC's taxation year in whole weeks
      (zero-guarded: `1 ≤ taxationYearWeeks < 51` triggers s. 127.1(4) short-year
      annualization). -/
structure SredCase where
  yyyymmdd : Nat := 0
  monthsAfterFilingDueDate : Nat := 0
  daysAfterYearEnd : Nat := 0
  acquisitionYearsAgo : Nat := 0
  taxationYearWeeks : Nat := 52
  facts : List SredFact := []
  deriving DecidableEq, Repr

/-- Whether an atomic SR&ED fact holds for a case. -/
def sredFactHolds (c : SredCase) (f : SredFact) : Bool :=
  c.facts.contains f

/-- Typed condition language for ITA SR&ED (`ita-sred`, `I-3.3` ss. 37, 127, 127.1).
    Each rule's `sredCond` evaluates to `true` when that rule's operative legal effect
    (inclusion, exclusion, sanction, deeming, or eligibility gate) is triggered. -/
inductive SredCond where
  | hasFact : SredFact → SredCond
  | dateAfter : Nat → SredCond
  | monthsAfterFilingDueDateAtMost : Nat → SredCond
  | daysAfterYearEndAtMost : Nat → SredCond
  | acquisitionYearsAgoAtMost : Nat → SredCond
  | taxationYearWeeksBelow : Nat → SredCond
  | and : SredCond → SredCond → SredCond
  | or : SredCond → SredCond → SredCond
  | not : SredCond → SredCond
  deriving DecidableEq, Repr

/-- Evaluate a typed ITA SR&ED condition against a `SredCase`. -/
def evalSredCond (c : SredCase) : SredCond → Bool
  | .hasFact f => sredFactHolds c f
  | .dateAfter d => d < c.yyyymmdd
  | .monthsAfterFilingDueDateAtMost n => c.monthsAfterFilingDueDate ≤ n
  | .daysAfterYearEndAtMost n => c.daysAfterYearEnd ≤ n
  | .acquisitionYearsAgoAtMost n => c.acquisitionYearsAgo ≤ n
  | .taxationYearWeeksBelow n => 1 ≤ c.taxationYearWeeks && c.taxationYearWeeks < n
  | .and a b => evalSredCond c a && evalSredCond c b
  | .or a b => evalSredCond c a || evalSredCond c b
  | .not a => !evalSredCond c a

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
    where the rule has been lifted; `sredCond` carries the
    typed `SredCond` for ITA SR&ED rules; the prose stays in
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
  sredCond : Option SredCond := none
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
