import CaLaw.Rules.CanadaWorkersBenefitCoordination

namespace CaLaw.Semantics.CwbCoordination

open CaLaw.Rules CaLaw.Rules.CanadaWorkersBenefit

/-- The pair represents ordinary eligibility for the base benefit and the
eligible-spouse relation. In the agreement branch the designation is irrelevant. -/
def baseAgreementReference (pair : Option (Nat × Nat)) (choice : Nat) : ClaimRestriction :=
  match pair with
  | none => .inapplicable
  | some (first, second) =>
    if first = second then .inapplicable
    else if choice = first ∨ choice = second then .only choice
    else .invalidSelection

def baseDesignationReference (pair : Option (Nat × Nat)) (designee : Option Nat) :
    ClaimRestriction :=
  match designee with
  | some choice => baseAgreementReference pair choice
  | none => match pair with
    | none => .inapplicable
    | some (first, second) => if first = second then .inapplicable else .awaitingDesignation

theorem baseAgreement_eq (pair : Option (Nat × Nat)) (choice : Nat)
    (designation : Option Nat) :
    baseBenefitClaimant pair (some choice) designation = baseAgreementReference pair choice := by
  cases pair with
  | none => rfl
  | some pair =>
    rcases pair with ⟨first, second⟩
    by_cases same : first = second <;>
      simp [baseBenefitClaimant, baseAgreementReference, same,
        CanadaWorkersBenefit.selectedClaimant]

theorem baseDesignation_eq (pair : Option (Nat × Nat)) (designee : Option Nat) :
    baseBenefitClaimant pair none designee = baseDesignationReference pair designee := by
  cases designee with
  | some choice =>
    change baseBenefitClaimant pair (some choice) none = baseAgreementReference pair choice
    exact baseAgreement_eq pair choice none
  | none =>
    cases pair with
    | none => rfl
    | some pair =>
      rcases pair with ⟨first, second⟩
      simp [baseBenefitClaimant, baseDesignationReference, CanadaWorkersBenefit.selectedClaimant]

/-- More than one claimant means that a first claimant and a distinct
claimant are present. Repetition in the candidate list is immaterial. -/
def hasCompetingClaimants : List Nat → Prop
  | [] => False
  | first :: rest => ∃ other ∈ rest, other ≠ first

instance (candidates : List Nat) : Decidable (hasCompetingClaimants candidates) :=
  match candidates with
  | [] => isFalse id
  | first :: rest => inferInstanceAs (Decidable (∃ other ∈ rest, other ≠ first))

def dependantAgreementReference (candidates : List Nat) (choice : Nat) : ClaimRestriction :=
  if hasCompetingClaimants candidates then
    if choice ∈ candidates then .only choice else .invalidSelection
  else .inapplicable

def dependantDesignationReference (candidates : List Nat) (designee : Option Nat) :
    ClaimRestriction :=
  match designee with
  | some choice => dependantAgreementReference candidates choice
  | none => if hasCompetingClaimants candidates then .awaitingDesignation else .inapplicable

private theorem multipleCandidates_iff (candidates : List Nat) :
    CanadaWorkersBenefit.multipleCandidates candidates = true ↔
      hasCompetingClaimants candidates := by
  cases candidates <;>
    simp [CanadaWorkersBenefit.multipleCandidates, hasCompetingClaimants, List.any_eq_true]

theorem dependantAgreement_eq (candidates : List Nat) (choice : Nat)
    (designation : Option Nat) :
    dependantClaimant candidates (some choice) designation =
      dependantAgreementReference candidates choice := by
  simp [dependantClaimant, dependantAgreementReference, multipleCandidates_iff,
    CanadaWorkersBenefit.selectedClaimant]

theorem dependantDesignation_eq (candidates : List Nat) (designee : Option Nat) :
    dependantClaimant candidates none designee =
      dependantDesignationReference candidates designee := by
  cases designee with
  | some choice =>
    change dependantClaimant candidates (some choice) none =
      dependantAgreementReference candidates choice
    exact dependantAgreement_eq candidates choice none
  | none =>
    simp [dependantClaimant, dependantDesignationReference, multipleCandidates_iff,
      CanadaWorkersBenefit.selectedClaimant]

def bankruptcyYearReference (ordinary : TaxYear) (bankruptcy : Option Nat)
    (withinSubsection11 : Bool) : TaxYear :=
  match bankruptcy, withinSubsection11 with
  | some year, false => ⟨year⟩
  | _, _ => ordinary

theorem bankruptcyYear_eq (ordinary : TaxYear) (bankruptcy : Option Nat)
    (withinSubsection11 : Bool) :
    bankruptcyReferenceYear ordinary bankruptcy withinSubsection11 =
      bankruptcyYearReference ordinary bankruptcy withinSubsection11 := by
  cases bankruptcy <;> cases withinSubsection11 <;> rfl

def bankruptcyIncomeReference (yearEnd : CwbIncomeTotals)
    (january : Option CwbIncomeTotals) : CwbIncomeTotals :=
  ⟨january.elim yearEnd.workingIncome (fun early => amountAdd yearEnd.workingIncome early.workingIncome),
    january.elim yearEnd.adjustedNetIncome (fun early =>
      amountAdd yearEnd.adjustedNetIncome early.adjustedNetIncome)⟩

theorem bankruptcyIncome_eq (yearEnd : CwbIncomeTotals) (january : Option CwbIncomeTotals) :
    bankruptcyIncomeTotals yearEnd january = bankruptcyIncomeReference yearEnd january := by
  cases january <;> rfl

example : baseBenefitClaimant (some (1, 2)) (some 1) (some 2) = .only 1 := by decide
example : baseBenefitClaimant (some (1, 2)) none none = .awaitingDesignation := by decide
example : dependantClaimant [1, 1] none (some 1) = .inapplicable := by decide
example : dependantClaimant [1, 2, 3] none (some 3) = .only 3 := by decide
example : dependantClaimant [1, 2] (some 3) (some 2) = .invalidSelection := by decide
example : (ClaimRestriction.only 3).eligible 1 true = some false := by decide
example : bankruptcyReferenceYear ⟨2026⟩ (some 2025) true = ⟨2026⟩ := by decide
example : bankruptcyIncomeTotals ⟨d 7300, d 8300⟩ (some ⟨d 2700, d 1700⟩) =
    ⟨d 10000, d 10000⟩ := by decide

end CaLaw.Semantics.CwbCoordination
