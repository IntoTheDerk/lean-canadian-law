import CaLaw.Rules
import CaLaw.Rules.OasPensionEligibilityAmount
import CaLaw.Semantics.Amounts

/-!
# CaLaw.Semantics.OasAmounts: Old Age Security amount rules

References and correspondence theorems for seven amount rules of the
oas-pension-eligibility-amount block, written from the pinned text of
Old Age Security Act ss. 7(1), 7(5) and 7.1(1), (2), (3), (5), (6)
(snapshot 855cdfc; see the interp-oas-* files in
semantic/interpretations):

- s. 7(1): the 1985 basic amount, $273.80.
- s. 7(5), s. 7.1(5), s. 7.1(6): a 10% increase from the month after
  the month a person attains 75, in payment quarters commencing on or
  after July 1, 2022.
- s. 7.1(1), s. 7.1(2): a 0.6% increase for each month of deferral.
- s. 7.1(3): the greatest of the listed amounts, unless the person
  decides otherwise.

Scope: arithmetic over supplied amounts, and the date and election
gates the generated rules carry as typed conditions. How the base
amounts are fixed, how deferral months are counted under s. 7.1(4),
and who is qualified are supplied findings, not formalized here.

Each amount reference is composed from the exact-amount primitives as
the text reads. Where that composition has the same shape as the
generated formula, a separate value theorem states the result as one
exact fraction, so the reading does not rest on the shape alone.
-/
namespace CaLaw.Semantics.OasAmounts

open CaLaw.Rules CaLaw.Rules.OasPensionEligibilityAmount

/-! ## Order facts about exact amounts -/

theorem amountLe_refl (a : Amount) : amountLe a a = true := by
  simp [amountLe]

/-- The cross-multiplication order is total. -/
theorem amountLe_total (a b : Amount) (h : amountLe a b = false) :
    amountLe b a = true := by
  simp only [amountLe, decide_eq_false_iff_not, decide_eq_true_eq] at *
  omega

/-- The order is transitive through an amount with a positive
    denominator. -/
theorem amountLe_trans (a b c : Amount) (hb : 0 < b.den)
    (hab : amountLe a b = true) (hbc : amountLe b c = true) :
    amountLe a c = true := by
  simp only [amountLe, decide_eq_true_eq] at *
  have hbd : (0 : Int) < (b.den : Int) := Int.natCast_pos.mpr hb
  have h1 := Int.mul_le_mul_of_nonneg_right hab (Int.natCast_nonneg c.den)
  have h2 := Int.mul_le_mul_of_nonneg_right hbc (Int.natCast_nonneg a.den)
  have h3 : a.num * (c.den : Int) * (b.den : Int)
      ≤ c.num * (a.den : Int) * (b.den : Int) := by
    calc a.num * (c.den : Int) * (b.den : Int)
        = a.num * (b.den : Int) * (c.den : Int) := by ac_rfl
      _ ≤ b.num * (a.den : Int) * (c.den : Int) := h1
      _ = b.num * (c.den : Int) * (a.den : Int) := by ac_rfl
      _ ≤ c.num * (b.den : Int) * (a.den : Int) := h2
      _ = c.num * (a.den : Int) * (b.den : Int) := by ac_rfl
  exact Int.le_of_mul_le_mul_right h3 hbd

theorem amountLe_max_left (a b : Amount) : amountLe a (amountMax a b) = true := by
  unfold amountMax
  cases h : amountLe a b
  · simpa using amountLe_refl a
  · simpa using h

theorem amountLe_max_right (a b : Amount) : amountLe b (amountMax a b) = true := by
  unfold amountMax
  cases h : amountLe a b
  · simpa using amountLe_total a b h
  · simpa using amountLe_refl b

theorem amountMax_eq_or (a b : Amount) : amountMax a b = a ∨ amountMax a b = b := by
  unfold amountMax
  cases amountLe a b <;> simp

/-! ## Section 7(1): basic amount of the full pension -/

/-- Reference only, from s. 7(1): "two hundred and seventy-three
    dollars and eighty cents", as dollars and cents over one hundred. -/
def basicAmountReference : Amount := ⟨273 * 100 + 80, 100⟩

/-- Whether the generated s. 7(1) rule applies to a payment quarter,
    given the day the quarter commences as YYYYMMDD. -/
def basicAmountApplies (quarterStart : Nat) : Bool :=
  evalRuleOasPensionCond rule_OASP_7_1 { paymentQuarterStartYyyymmdd := quarterStart }

/-- The evaluator of the encoded s. 7(1) rule returns the amount the
    text states. The formula is a literal and reads no variable. -/
theorem basicFullPension1985_eq_reference :
    basicFullPension1985 = basicAmountReference := by
  decide

/-- The encoded rule applies exactly to the payment quarter
    commencing on January 1, 1985. -/
theorem basicAmountApplies_eq (quarterStart : Nat) :
    basicAmountApplies quarterStart = decide (quarterStart = 19850101) := by
  simp [basicAmountApplies, evalRuleOasPensionCond, rule_OASP_7_1, evalOasPensionCond,
    Bool.beq_eq_decide_eq]

example : amountEq basicAmountReference ⟨1369, 5⟩ = true := by decide
example : basicAmountApplies 19850101 = true := by decide
example : basicAmountApplies 19850401 = false := by decide
example : basicAmountApplies 19841001 = false := by decide

/-! ## Sections 7(5), 7.1(5) and 7.1(6): the age-75 increase -/

/-- Reference only, from "is increased by 10%" (EN) and "est majoré
    de dix pour cent" (FR): the amount plus ten hundredths of it. -/
def increaseByTenPercent (base : Amount) : Amount :=
  amountAdd base (amountMul ⟨10, 100⟩ base)

/-- The increased amount is exactly eleven tenths of the base. -/
theorem increaseByTenPercent_value (base : Amount) :
    amountEq (increaseByTenPercent base) ⟨11 * base.num, 10 * base.den⟩ = true := by
  simp only [increaseByTenPercent, amountEq, amountAdd, amountMul, beq_iff_eq]
  grind

/-- The dates the age-75 provisions turn on. `quarterStart` is the day
    the payment quarter commences, as YYYYMMDD. `month` is the month the
    amount is for and `attained75` the month the person attains 75
    years of age, both as YYYYMM. The evaluator treats a month before
    January 1900 as not supplied, so a supplied month is at least
    190001. -/
structure Age75Timing where
  quarterStart : Nat
  month : Nat
  attained75 : Nat
  attainedSupplied : 190001 ≤ attained75

/-- Reference only, from the opening words shared by ss. 7(5), 7.1(5)
    and 7.1(6) in both languages: the payment quarter commences on or
    after July 1, 2022, and the month is after the month in which the
    person attains 75 years of age. -/
def age75PeriodReference (t : Age75Timing) : Bool :=
  decide (20220701 ≤ t.quarterStart ∧ t.attained75 < t.month)

/-- The case the evaluator sees: the three dates, and the finding that
    the amount being increased is the one the subsection names. -/
def age75Case (t : Age75Timing) (baseFinding : OasPensionFact) : OasPensionCase :=
  { paymentQuarterStartYyyymmdd := t.quarterStart
    yyyymm := t.month
    attained75Yyyymm := t.attained75
    facts := [baseFinding] }

theorem age75FullPension_eq_reference (base : Amount) :
    age75FullPension base = increaseByTenPercent base := rfl

theorem age75DeferredFullPension_eq_reference (deferredFull : Amount) :
    age75DeferredFullPension deferredFull = increaseByTenPercent deferredFull := rfl

theorem age75DeferredPartialPension_eq_reference (deferredPartial : Amount) :
    age75DeferredPartialPension deferredPartial = increaseByTenPercent deferredPartial := rfl

/-- The encoded s. 7(5) gate holds exactly in the period the text
    describes, given the finding that the base is the full pension
    calculated under subsections 7(1) to (4). -/
theorem age75_full_applies (t : Age75Timing) :
    evalRuleOasPensionCond rule_OASP_7_5
        (age75Case t .fullPensionBaseCalculatedUnderS7_1To4)
      = age75PeriodReference t := by
  have h := t.attainedSupplied
  simp [evalRuleOasPensionCond, rule_OASP_7_5, evalOasPensionCond, age75Case,
    age75PeriodReference, oasPensionFactHolds, h]

/-- The encoded s. 7.1(5) gate, given the finding that the base is the
    full pension as increased under subsection 7.1(1). -/
theorem age75_deferredFull_applies (t : Age75Timing) :
    evalRuleOasPensionCond rule_OASP_7_1_5
        (age75Case t .deferredFullUnderS7_1_1)
      = age75PeriodReference t := by
  have h := t.attainedSupplied
  simp [evalRuleOasPensionCond, rule_OASP_7_1_5, evalOasPensionCond, age75Case,
    age75PeriodReference, oasPensionFactHolds, h]

/-- The encoded s. 7.1(6) gate, given the finding that the base is the
    partial pension as increased under subsection 7.1(2). -/
theorem age75_deferredPartial_applies (t : Age75Timing) :
    evalRuleOasPensionCond rule_OASP_7_1_6
        (age75Case t .deferredPartialUnderS7_1_2)
      = age75PeriodReference t := by
  have h := t.attainedSupplied
  simp [evalRuleOasPensionCond, rule_OASP_7_1_6, evalOasPensionCond, age75Case,
    age75PeriodReference, oasPensionFactHolds, h]

-- $700 becomes $770.
example : amountEq (increaseByTenPercent ⟨700, 1⟩) ⟨770, 1⟩ = true := by decide
-- Attained 75 in March 2023: no increase for March, increase for April.
example : age75PeriodReference ⟨20230101, 202303, 202303, by decide⟩ = false := by decide
example : age75PeriodReference ⟨20230401, 202304, 202303, by decide⟩ = true := by decide
-- The quarter commencing April 1, 2022 is too early; July 1, 2022 is not.
example : age75PeriodReference ⟨20220401, 202206, 202001, by decide⟩ = false := by decide
example : age75PeriodReference ⟨20220701, 202207, 202001, by decide⟩ = true := by decide
-- The gate fails when the base finding is a different one.
example : evalRuleOasPensionCond rule_OASP_7_5
    (age75Case ⟨20220701, 202207, 202001, by decide⟩ .deferredFullUnderS7_1_1) = false := by
  decide

/-! ## Sections 7.1(1) and 7.1(2): voluntary deferral -/

/-- Reference only, from "is increased by 0.6% for each month in the
    period" (EN) and "est majoré de 0,6 pour cent pour chaque mois de
    la période" (FR): the amount as calculated, plus six thousandths of
    that same amount for each counted month. The increase is taken on
    the calculated amount each time and is not compounded. -/
def deferralReference (base : Amount) (months : Nat) : Amount :=
  amountAdd base (amountMul (amountMul ⟨6, 1000⟩ base) (Amount.ofInt months))

/-- The deferred amount is exactly (1000 + 6 × months) thousandths of
    the base. -/
theorem deferralReference_value (base : Amount) (months : Nat) :
    amountEq (deferralReference base months)
      ⟨base.num * (1000 + 6 * (months : Int)), 1000 * base.den⟩ = true := by
  simp only [deferralReference, amountEq, amountAdd, amountMul, Amount.ofInt, beq_iff_eq]
  grind

/-- The evaluator of the encoded s. 7.1(1) rule computes the
    reference for a supplied whole number of counted months. -/
theorem deferredFullPension_eq_reference (base : Amount) (months : Nat) :
    deferredFullPension base (Amount.ofInt months) = deferralReference base months := rfl

/-- The evaluator of the encoded s. 7.1(2) rule computes the same
    reference on the partial pension as calculated at qualification. -/
theorem deferredPartialPension_eq_reference (partialAtQualification : Amount) (months : Nat) :
    deferredPartialPension partialAtQualification (Amount.ofInt months)
      = deferralReference partialAtQualification months := rfl

-- No counted month leaves the amount unchanged.
example : amountEq (deferralReference ⟨700, 1⟩ 0) ⟨700, 1⟩ = true := by decide
-- Sixty months is 36%, not the roughly 43% a compounded rate would give.
example : amountEq (deferralReference ⟨700, 1⟩ 60) ⟨952, 1⟩ = true := by decide
example : amountEq (deferralReference ⟨350, 1⟩ 60) ⟨476, 1⟩ = true := by decide

/-! ## Section 7.1(3): greatest amount -/

/-- Reference only, from s. 7.1(3): the greatest of the listed
    amounts. Paragraph (a) is on the list only "if the person is
    qualified to receive a full monthly pension", so it is optional
    here. Paragraphs (b) and (c) are supplied. -/
def greatestReference (deferredFull : Option Amount)
    (deferredPartial approvalPartial : Amount) : Amount :=
  match deferredFull with
  | some full => amountMax full (amountMax deferredPartial approvalPartial)
  | none => amountMax deferredPartial approvalPartial

/-- The amounts on the s. 7.1(3) list for a person. -/
def greatestCandidates (deferredFull : Option Amount)
    (deferredPartial approvalPartial : Amount) : List Amount :=
  deferredFull.toList ++ [deferredPartial, approvalPartial]

/-- How the generated rule is used: when paragraph (a) is not on the
    list, the evaluator is given zero in its place. -/
def greatestEvaluated (deferredFull : Option Amount)
    (deferredPartial approvalPartial : Amount) : Amount :=
  greatestPension (deferredFull.getD (Amount.ofInt 0)) deferredPartial approvalPartial

/-- The evaluator computes the reference when the two partial amounts
    are not negative. That condition is needed: the zero standing in
    for an absent paragraph (a) would otherwise exceed them. -/
theorem greatestEvaluated_eq_reference (deferredFull : Option Amount)
    (deferredPartial approvalPartial : Amount)
    (hp : 0 ≤ deferredPartial.num) (ha : 0 ≤ approvalPartial.num) :
    greatestEvaluated deferredFull deferredPartial approvalPartial
      = greatestReference deferredFull deferredPartial approvalPartial := by
  cases deferredFull with
  | some full => rfl
  | none =>
    have hm : 0 ≤ (amountMax deferredPartial approvalPartial).num := by
      rcases amountMax_eq_or deferredPartial approvalPartial with h | h <;> rw [h] <;> assumption
    have hz : amountLe (Amount.ofInt 0) (amountMax deferredPartial approvalPartial) = true := by
      simp only [amountLe, Amount.ofInt, decide_eq_true_eq]
      omega
    show amountMax (Amount.ofInt 0) (amountMax deferredPartial approvalPartial)
      = amountMax deferredPartial approvalPartial
    rw [amountMax, hz]
    rfl

/-- What "greatest" means: the reference is one of the listed amounts
    and no listed amount exceeds it. -/
theorem greatestReference_is_greatest (deferredFull : Option Amount)
    (deferredPartial approvalPartial : Amount)
    (hp : 0 < deferredPartial.den) (ha : 0 < approvalPartial.den) :
    greatestReference deferredFull deferredPartial approvalPartial
        ∈ greatestCandidates deferredFull deferredPartial approvalPartial ∧
      ∀ c ∈ greatestCandidates deferredFull deferredPartial approvalPartial,
        amountLe c (greatestReference deferredFull deferredPartial approvalPartial) = true := by
  have hmden : 0 < (amountMax deferredPartial approvalPartial).den := by
    rcases amountMax_eq_or deferredPartial approvalPartial with h | h <;> rw [h] <;> assumption
  cases deferredFull with
  | none =>
    refine ⟨?_, ?_⟩
    · rcases amountMax_eq_or deferredPartial approvalPartial with h | h <;>
        simp [greatestReference, greatestCandidates, h]
    · intro c hc
      simp only [greatestCandidates, Option.toList, List.nil_append, List.mem_cons,
        List.not_mem_nil, or_false] at hc
      rcases hc with rfl | rfl
      · exact amountLe_max_left _ _
      · exact amountLe_max_right _ _
  | some full =>
    refine ⟨?_, ?_⟩
    · rcases amountMax_eq_or full (amountMax deferredPartial approvalPartial) with h | h
      · simp [greatestReference, greatestCandidates, h]
      · show amountMax full (amountMax deferredPartial approvalPartial)
          ∈ [full, deferredPartial, approvalPartial]
        rw [h]
        rcases amountMax_eq_or deferredPartial approvalPartial with h' | h' <;> rw [h'] <;> simp
    · intro c hc
      simp only [greatestCandidates, Option.toList, List.cons_append, List.nil_append,
        List.mem_cons, List.not_mem_nil, or_false] at hc
      rcases hc with rfl | rfl | rfl
      · exact amountLe_max_left _ _
      · exact amountLe_trans _ _ _ hmden (amountLe_max_left _ _) (amountLe_max_right _ _)
      · exact amountLe_trans _ _ _ hmden (amountLe_max_right _ _) (amountLe_max_right _ _)

/-- The case the evaluator sees for the election: the person is
    qualified to receive a monthly pension, and has or has not decided
    otherwise. -/
def greatestCase (decidesOtherwise : Bool) : OasPensionCase :=
  { facts := if decidesOtherwise
      then [.qualifiedToReceiveMonthlyPension, .personDecidesOtherwise]
      else [.qualifiedToReceiveMonthlyPension] }

/-- The duty to pay the greatest amount applies exactly when the
    qualified person has not decided otherwise. -/
theorem greatest_applies (decidesOtherwise : Bool) :
    evalRuleOasPensionCond rule_OASP_7_1_3 (greatestCase decidesOtherwise)
      = !decidesOtherwise := by
  cases decidesOtherwise <;> decide

-- Deferred partial of $476 beats the approval-time partial of $437.50.
example : amountEq (greatestReference none ⟨476, 1⟩ ⟨875, 2⟩) ⟨476, 1⟩ = true := by decide
-- A deferred full pension of $952 beats both.
example : amountEq (greatestReference (some ⟨952, 1⟩) ⟨476, 1⟩ ⟨875, 2⟩) ⟨952, 1⟩ = true := by decide
-- Why the non-negativity condition is stated: with a negative amount the
-- zero stand-in wins.
example : greatestEvaluated none ⟨-1, 1⟩ ⟨-2, 1⟩ ≠ greatestReference none ⟨-1, 1⟩ ⟨-2, 1⟩ := by
  decide

end CaLaw.Semantics.OasAmounts
