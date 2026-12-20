import CaLaw.Rules.CanadaWorkersBenefitAdvances

namespace CaLaw.Semantics.CwbAdvances

open CaLaw.Rules CaLaw.Rules.CanadaWorkersBenefit

def smallAdvanceAppliesReference (current : Amount) (laterExpectedSmall : Bool) : Bool :=
  (decide (current.num < 33 * (current.den : Int)) && laterExpectedSmall)

def consolidatedAdvanceReference (remaining : RemainingAdvances) : Amount :=
  amountAdd remaining.current (remaining.later.foldr amountAdd (d 0))

def applyAdvanceConsolidationReference (applies : Bool)
    (remaining : RemainingAdvances) : AdvancePaymentView :=
  ⟨remaining, if applies then
    ⟨amountAdd remaining.current (remaining.later.foldr amountAdd (d 0)),
      List.replicate remaining.later.length (d 0)⟩
  else remaining⟩

def specifiedMonthsReference (year : Nat) : List AdvanceMonth :=
  [⟨year, 6⟩, ⟨year, 9⟩, ⟨year + 1, 0⟩]

def advanceDisqualifiedReference (facts : AdvanceDisqualification) : Bool :=
  (facts.diedInYearBeforeJuly || (facts.confinementStartedByMonth && decide (90 ≤ facts.confinementDaysInYear)) || facts.ceasedResidenceInYearByMonth)

def advanceWithSpouseRuleReference (hadEligibleSpouse spouseDisqualified : Bool)
    (priorTotal : Bool → Amount) : Amount :=
  amountMul ⟨1, 6⟩ (priorTotal (hadEligibleSpouse && !spouseDisqualified))

theorem smallAdvance_eq (current : Amount) (laterExpectedSmall : Bool) :
    smallAdvanceApplies current laterExpectedSmall =
      smallAdvanceAppliesReference current laterExpectedSmall := by
  unfold smallAdvanceApplies smallAdvanceAppliesReference
  change (!decide (33 * (current.den : Int) ≤ current.num * 1) &&
    laterExpectedSmall) = _
  by_cases h : current.num < 33 * (current.den : Int) <;> simp [h]

theorem consolidatedAdvance_eq (remaining : RemainingAdvances) :
    consolidatedAdvance remaining =
      consolidatedAdvanceReference remaining := rfl

private theorem mapZero_eq (later : List Amount) :
    later.map (fun _ => d 0) = List.replicate later.length (d 0) := by
  induction later with
  | nil => rfl
  | cons a rest ih => simp [List.replicate_succ, ih]

theorem advancePaymentView_eq (applies : Bool) (remaining : RemainingAdvances) :
    applyAdvanceConsolidation applies remaining =
      applyAdvanceConsolidationReference applies remaining := by
  simp [applyAdvanceConsolidation, applyAdvanceConsolidationReference,
    consolidatedAdvance_eq, consolidatedAdvanceReference, mapZero_eq]

theorem specifiedMonths_eq (year : Nat) :
    specifiedMonths year =
      specifiedMonthsReference year := rfl

theorem advanceDisqualified_eq (facts : AdvanceDisqualification) :
    advanceDisqualified facts =
      advanceDisqualifiedReference facts := by
  unfold advanceDisqualified advanceDisqualifiedReference
  change (_ || (_ && decide ((90 : Int) * 1 ≤ (facts.confinementDaysInYear : Int) * 1)) || _) = _
  have duration : (90 : Int) ≤ (facts.confinementDaysInYear : Int) ↔
      90 ≤ facts.confinementDaysInYear := by omega
  simp only [Int.mul_one, duration]

def nextNoticeMonth (month : AdvanceMonth) : AdvanceMonth :=
  if h : month.month.val = 11 then ⟨month.year + 1, 0⟩
  else ⟨month.year, ⟨month.month.val + 1, by have := month.month.isLt; omega⟩⟩

def noticeReference (individualWouldReceive partnerWouldReceive : Bool)
    (event : AdvanceNoticeEvent) (month : AdvanceMonth) : Option AdvanceNotice :=
  let deadline := nextNoticeMonth month
  if !individualWouldReceive && !partnerWouldReceive then none else
    match event with
    | .death => some ⟨.legalRepresentative, deadline⟩
    | .lossOfResidence => some ⟨.individual, deadline⟩
    | .confinement days => if 90 ≤ days then some ⟨.individual, deadline⟩ else none

theorem advanceNotice_eq (individualWouldReceive partnerWouldReceive : Bool)
    (event : AdvanceNoticeEvent) (month : AdvanceMonth) :
    advanceNotice individualWouldReceive partnerWouldReceive event month =
      noticeReference individualWouldReceive partnerWouldReceive event month := by
  have next :
      (if h : month.month.val + 1 < 12 then
        (⟨month.year, ⟨month.month.val + 1, h⟩⟩ : AdvanceMonth)
      else ⟨month.year + 1, 0⟩) = nextNoticeMonth month := by
    unfold nextNoticeMonth
    split <;> split <;> first | rfl | (have := month.month.isLt; omega)
  unfold advanceNotice noticeReference
  rw [next]
  have minimum (days : Nat) :
      amountLe (lookupAmount rule_CWB_122_72_6.amounts "prison confinement period")
        (d days) = decide (90 ≤ days) := by
    change decide ((90 : Int) * 1 ≤ (days : Int) * 1) = _
    have duration : (90 : Int) ≤ (days : Int) ↔ 90 ≤ days := by omega
    simp only [Int.mul_one, duration]
  cases individualWouldReceive <;> cases partnerWouldReceive <;> cases event <;>
    simp [minimum]

theorem advanceUsesSpouse_eq (hadEligibleSpouse spouseDisqualified : Bool) :
    advanceUsesSpouse hadEligibleSpouse spouseDisqualified =
      (hadEligibleSpouse && !spouseDisqualified) := by
  cases hadEligibleSpouse <;> cases spouseDisqualified <;> rfl

theorem advanceWithSpouseRule_eq (hadEligibleSpouse spouseDisqualified : Bool)
    (priorTotal : Bool → Amount) :
    advanceWithSpouseRule hadEligibleSpouse spouseDisqualified priorTotal =
      advanceWithSpouseRuleReference hadEligibleSpouse spouseDisqualified priorTotal := by
  unfold advanceWithSpouseRule advanceWithSpouseRuleReference
  rw [advanceUsesSpouse_eq]
  rfl

example : smallAdvanceApplies (d 33) true = false := by decide
example : smallAdvanceApplies ⟨3299, 100⟩ true = true := by decide
example : smallAdvanceApplies (d 32) false = false := by decide

private def threeAdvances : RemainingAdvances :=
  ⟨d 25, [d 25, d 25]⟩

example : (advancePayments threeAdvances true).original = threeAdvances := by decide
example : (advancePayments threeAdvances true).deemedPaid =
    ⟨d 75, [d 0, d 0]⟩ := by decide

example : advanceDisqualified ⟨false, 90, true, false⟩ = true := by decide
example : advanceDisqualified ⟨false, 90, false, false⟩ = false := by decide
example : advanceDisqualified ⟨false, 89, true, false⟩ = false := by decide

example : advanceNotice false true .death ⟨2026, 11⟩ =
    some ⟨.legalRepresentative, ⟨2027, 0⟩⟩ := by decide

end CaLaw.Semantics.CwbAdvances
