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

/-- Relative taxation-year offset of a listed-personal-property (LPP) loss
    carried under ITA s. 41(2)(b) (`7` taxation years immediately preceding
    and `3` taxation years immediately following the taxation year).
    Zero-guarded: `priorYears 0` and `subsequentYears 0` are outside the
    carried-loss window (current-year LPP losses are netted in para. 41(2)(a)). -/
inductive LppLossYearOffset where
  | currentYear
  | priorYears : Nat → LppLossYearOffset
  | subsequentYears : Nat → LppLossYearOffset
  deriving DecidableEq, Repr

/-- Atomic statutory facts for the Income Tax Act (`I-3.3`) capital gains
    core block (`ita-capital-gains-core`: ss. 38, 39(1)/(1.1), 40(1)-(2),
    41(2), 46(1), 54, 54.1, 248(1), 257). Each constructor corresponds to
    an enacted statutory element in the verbatim English and French Act texts. -/
inductive CapGainFact where
  | expresslyOtherwiseProvided
  | isNonMoneyProperty
  | isMoney
  | contraryIntentionEvident
  | specificallyOtherwiseProvided
  | determinedByAlgebraicFormula
  | formulaResultWouldBeNegative
  | otherwiseProvided
  | ownedByTaxpayer
  | usedPrimarilyForPersonalUseOfListedPersons
  | isDebtFromPersonalUsePropertyDisposition
  | isOptionToAcquirePersonalUseProperty
  | isPartnershipPropertyUsedPrimarilyForPersonalUse
  | qualifyingHousingPropertyOwnedInYear
  | isIndividualOtherThanPersonalTrust
  | designatedByIndividualWithoutFamilyConflict
  | isPersonalTrust
  | meetsTrustDesignationRulesS54_c1
  | ordinarilyInhabitedUnderParaAOrA1
  | hasActiveS45_2OrS45_3Election
  | isEnumeratedProceedsOfDispositionItem
  | isDamageCompensationOrInsurance
  | expendedOnRepairWithinReasonableTime
  | excludedAsDeemedDividendUnderParaJOrK
  | hasLossFromDisposition
  | substitutedPropertyHeldAtEndOfPeriod
  | superficialLossExceptionApplies
  | notOrdinarilyInhabitedDueToEmploymentRelocation
  | employerUnrelatedToTaxpayerAndSpouse
  | subsequentlyOrdinarilyInhabitedBeforeYearAfterTermination
  | taxpayerDiesDuringEmployment
  | giftOfListedSecurityToQualifiedDonee
  | estateS70GiftOfListedSecurityToQualifiedDonee
  | exchangeOfConvertibleShareForListedSecurity
  | receivedNoOtherConsiderationOnExchange
  | giftsExchangedSecurityToQualifiedDonee
  | isQualifiedDonee
  | isPrivateFoundation
  | isEcologicalGiftProperty
  | isDirectGiftDisposition
  | isEstateS70GiftUnderS118_1_5_1
  | isPartnershipInterest
  | isPrescribedPartnershipInterest
  | wouldBeS38_a1_iiiExchangeIfShare
  | gainDeterminedUnderSubdivisionC
  | notIncludedInIncomeUnderS3WithoutCapitalGainExclusion
  | isExcludedPropertyUnderS39_1_a
  | lossDeterminedUnderSubdivisionC
  | notDeductibleInIncomeUnderS3WithoutAbilExclusion
  | isDepreciableProperty
  | isExcludedPropertyUnderS39_1_b
  | hasCapitalLossFromPost1977Disposition
  | s50_1Applies
  | disposedAtArmsLength
  | isSmallBusinessCorpShare
  | isQualifyingCcpcDebt
  | taxpayerIsCorporation
  | debtorCorpNonArmsLength
  | isIndividualOtherThanTrust
  | fromPost1971ForeignCurrencyFluctuation
  | wouldOtherwiseBeS39_1CapitalGainOrLoss
  | expresslyOtherwiseProvidedInPartI
  | disposedInTaxationYear
  | disposedBeforeTaxationYear
  | claimedPriorYearS40_1_a_iiiReserve
  | proceedsPayableAfterYearEnd
  | claimedInPrescribedFormWithReturn
  | claimedInReturn
  | disposedToTaxpayersChild
  | childResidentInCanadaBeforeDisposition
  | isCanadianFarmOrFishingLandOrDepreciableProperty
  | isFamilyFarmOrFishingCorpShareOrPartnershipInterest
  | isQualifiedSmallBusinessCorpShare
  | nonResidentOrTaxExemptAtYearEndOrNextYear
  | purchaserCorpControlledByTaxpayer
  | purchaserCorpUnderCommonControl
  | purchaserCorpControlsTaxpayer
  | purchaserPartnershipWhereTaxpayerMajorityInterestPartner
  | taxpayerIsIndividual
  | wasPrincipalResidenceAfterAcquisitionDate
  | isFarmLandIncludingPrincipalResidence
  | electedS40_2_c_iiInPrescribedManner
  | isForeignAffiliateExcludedPropertyForSurplus
  | isSuperficialLoss
  | isLossOnDebtOrRightToReceiveAmount
  | debtAcquiredForNonExemptIncomeOrArmsLengthCapitalSale
  | isPersonalUseProperty
  | isListedPersonalProperty
  | isS50_2Debt
  | disposedToRegisteredPlanTrustWhereTaxpayerBeneficiary
  | disposedToRrspTrust
  | taxpayerOrSpouseIsRrspAnnuitant
  | becomesRrspAnnuitantAfterYearEnd
  | lppLossNotPreviouslyDeducted
  | earlierLppLossesDeductedFirst
  | lppClaimWithinParaANetGain
  | disposedOfPersonalUseProperty
  | isExcludedPropertyDisposedInGiftCircumstances
  deriving DecidableEq, Repr

/-- Typed case record for evaluating ITA capital gains core (`I-3.3`)
    conditions.
    - `prElectionPrecedingYears`: number of preceding taxation years for which
      the property would already have been a principal residence solely under
      para. (b) (`s. 45(2)/(3)` election, excluding years deemed out by s. 54.1); para. (d) requires `< 4` (fails at `≥ 4`).
    - `absDaysToSubstitutedAcquisition`: absolute calendar days between the
      disposition and acquisition of the substituted property (`0..30` falls
      within the 61-day `[-30, +30]` superficial-loss window of s. 54).
    - `relocationDistanceKm`: extra distance in kilometres by which the former
      housing unit is farther from the new place of employment than the
      subsequent residence (`≥ 40` satisfies s. 54.1(2)).
    - `giftDaysAfterExchange`: calendar days elapsed between the share exchange
      and the gift to a qualified donee (`≤ 30` satisfies s. 38(a.1)(iii)(B)).
    - `rrspAnnuitantDaysAfterYearEnd`: calendar days elapsed after taxation
      year-end when the taxpayer or spouse/partner becomes an RRSP annuitant
      (`≤ 60` satisfies s. 40(2)(g)(iv)(B)).
    - `lppLossOffset`: year offset of the claimed LPP loss (`priorYears 1..7`
      or `subsequentYears 1..3` under s. 41(2)(b)). -/
structure CapGainCase where
  prElectionPrecedingYears : Nat := 0
  absDaysToSubstitutedAcquisition : Nat := 0
  relocationDistanceKm : Nat := 0
  giftDaysAfterExchange : Nat := 0
  rrspAnnuitantDaysAfterYearEnd : Nat := 0
  lppLossOffset : LppLossYearOffset := .currentYear
  facts : List CapGainFact := []
  deriving DecidableEq, Repr

/-- Whether an atomic capital-gains fact holds for a case. -/
def capGainFactHolds (c : CapGainCase) (f : CapGainFact) : Bool :=
  c.facts.contains f

/-- Typed condition language for ITA capital gains core (`ita-capital-gains-core`,
    `I-3.3` ss. 38–41, 46, 54, 54.1, 248, 257). -/
inductive CapGainCond where
  | hasFact : CapGainFact → CapGainCond
  | prElectionPrecedingYearsBelow : Nat → CapGainCond
  | absDaysToSubstitutedAcquisitionAtMost : Nat → CapGainCond
  | relocationDistanceKmAtLeast : Nat → CapGainCond
  | giftDaysAfterExchangeAtMost : Nat → CapGainCond
  | rrspAnnuitantDaysAfterYearEndAtMost : Nat → CapGainCond
  | lppLossPriorYearsAtMost : Nat → CapGainCond
  | lppLossSubsequentYearsAtMost : Nat → CapGainCond
  | and : CapGainCond → CapGainCond → CapGainCond
  | or : CapGainCond → CapGainCond → CapGainCond
  | not : CapGainCond → CapGainCond
  deriving DecidableEq, Repr

/-- Evaluate a typed ITA capital gains core condition against a `CapGainCase`. -/
def evalCapGainCond (c : CapGainCase) : CapGainCond → Bool
  | .hasFact f => capGainFactHolds c f
  | .prElectionPrecedingYearsBelow n => c.prElectionPrecedingYears < n
  | .absDaysToSubstitutedAcquisitionAtMost n => c.absDaysToSubstitutedAcquisition ≤ n
  | .relocationDistanceKmAtLeast n => n ≤ c.relocationDistanceKm
  | .giftDaysAfterExchangeAtMost n => c.giftDaysAfterExchange ≤ n
  | .rrspAnnuitantDaysAfterYearEndAtMost n => c.rrspAnnuitantDaysAfterYearEnd ≤ n
  | .lppLossPriorYearsAtMost n =>
      match c.lppLossOffset with
      | .priorYears k => 1 ≤ k && k ≤ n
      | _ => false
  | .lppLossSubsequentYearsAtMost n =>
      match c.lppLossOffset with
      | .subsequentYears k => 1 ≤ k && k ≤ n
      | _ => false
  | .and a b => evalCapGainCond c a && evalCapGainCond c b
  | .or a b => evalCapGainCond c a || evalCapGainCond c b
  | .not a => !evalCapGainCond c a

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
    where the rule has been lifted; `capGainCond` carries the
    typed `CapGainCond` for ITA capital gains core rules; the
    prose stays in `conditions` either way. -/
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
  capGainCond : Option CapGainCond := none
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
