import CaLaw.Rules.EtaRebates
import CaLaw.Rules.Properties

/-!
# Excise Tax Act rebate amount properties

These statements use the formulas attached to the rules. Eligibility conditions,
filing dates, the three override-edge checks, and the prescribed selection of
provincial inputs have separate legal content. The partial quotient in s. 256.6(1) stays in prose.
-/

namespace CaLaw.Rules.EtaRebatesProperties
open CaLaw.Rules CaLaw.Rules.EtaRebates
set_option maxRecDepth 8192

private def rebateValue (r : Rule) (inputs : List (String × Amount)) : Amount :=
  evalExpr inputs (r.formula.getD (.lit (Amount.ofInt 0)))

theorem sale_rebate_bounded (content tax : Amount) :
    let rebate := rebateValue rule_ETA_257_1 [("basicContent", content), ("saleTax", tax)]
    ale rebate content ∧ ale rebate tax :=
  ⟨min_le_left, min_le_right⟩

theorem overpayment_nonnegative (paid entitlement : Amount) :
    ale (Amount.ofInt 0)
      (rebateValue rule_ETA_264_1 [("paidOrApplied", paid), ("entitlement", entitlement)]) :=
  excess_nonneg

theorem no_overpayment_when_entitled {paid entitlement : Amount} (h : ale paid entitlement) :
    amountEq (rebateValue rule_ETA_264_1 [("paidOrApplied", paid), ("entitlement", entitlement)])
      (Amount.ofInt 0) = true :=
  excess_eq_zero h

theorem ordinary_housing_cap (tax : Amount) :
    ale (rebateValue rule_ETA_254_2_H [("taxPaid", tax)]) (Amount.ofInt 6300) :=
  min_le_left

private def ordinaryBase (tax : Amount) : Amount :=
  amountMin ⟨6300, 1⟩ (amountMul ⟨36, 100⟩ tax)

theorem housing_bands_meet (tax : Amount) :
    amountEq (rebateValue rule_ETA_254_2_H [("taxPaid", tax)])
      (rebateValue rule_ETA_254_2_I [("taxPaid", tax), ("totalConsideration", ⟨350000,1⟩)]) =
      true := by
  change amountEq (ordinaryBase tax) (amountMul (ordinaryBase tax) (amountMul ⟨1,100000⟩ (amountSub ⟨450000,1⟩ ⟨350000,1⟩))) = true
  have factor : amountMul ⟨1,100000⟩ (amountSub ⟨450000,1⟩ ⟨350000,1⟩) = ⟨100000,100000⟩ := by decide
  rw [factor]
  rw [amountEq_iff]
  simp [amountMul, Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]

theorem housing_phaseout_ends (tax : Amount) :
    amountEq (rebateValue rule_ETA_254_2_I
      [("taxPaid", tax), ("totalConsideration", ⟨450000,1⟩)]) (Amount.ofInt 0) = true := by
  change amountEq (amountMul (ordinaryBase tax) (amountMul ⟨1,100000⟩ (amountSub ⟨450000,1⟩ ⟨450000,1⟩))) (Amount.ofInt 0) = true
  have factor : amountMul ⟨1,100000⟩ (amountSub ⟨450000,1⟩ ⟨450000,1⟩) = ⟨0,100000⟩ := by decide
  rw [factor]
  rw [amountEq_iff]
  simp [amountMul, Amount.ofInt]

theorem provincial_rebate_nonnegative {tax allocation : Amount} (h : ale allocation tax) :
    ale (Amount.ofInt 0)
      (rebateValue rule_ETA_261_3_NET [("actualProvincialTax", tax), ("allocationTotal", allocation)]) :=
  sub_nonneg_of_le h

theorem provincial_rebate_decreases_with_allocation (tax a b : Amount) (h : ale a b) :
    ale (rebateValue rule_ETA_261_3_NET [("actualProvincialTax", tax), ("allocationTotal", b)])
        (rebateValue rule_ETA_261_3_NET [("actualProvincialTax", tax), ("allocationTotal", a)]) :=
  sub_anti_right h

-- The two PSB computations use the same arithmetic once the separately
-- prescribed class, rate, activity and intended share have been established.
theorem psb_component_shape (rate base share : Amount) :
    let inputs := [("specifiedProvincialRate", rate), ("qualifyingAmount", base),
                   ("intendedShare", share)]
    rebateValue rule_ETA_259_3_PROV_COMP inputs = amountMul rate (amountMul base share) ∧
    rebateValue rule_ETA_259_4_PROV_COMP inputs = amountMul rate (amountMul base share) :=
  ⟨rfl, rfl⟩

-- Without a domain guard the statutory quotient cannot be evaluated safely.
theorem no_total_transition_formula : rule_ETA_256_6_1_PART.formula = none := rfl

-- Regressions from the independent source review.

private def bothTaxes : List (String × Amount) :=
  [("taxPaid", ⟨2600,1⟩), ("federalTax165_1", ⟨1000,1⟩),
   ("taxShare", ⟨1,1⟩), ("unitValue", ⟨300000,1⟩)]
theorem federalOnlyBuilder : (rule_ETA_256_2_4.formula.map (evalExpr bothTaxes)).any
    (fun x => amountEq x ⟨360,1⟩) = true := by decide
theorem federalOnlyCooperative : (rule_ETA_256_2_5.formula.map (evalExpr bothTaxes)).any
    (fun x => amountEq x ⟨360,1⟩) = true := by decide
private def slfiInputs : List (String × Amount) :=
  [("federalSlfiTax", ⟨600,1⟩), ("provincialAllocation", ⟨1,1⟩),
   ("provinceRate", ⟨8,100⟩)]
theorem slfiResidualFive : (rule_ETA_123_BASIC_SLFI_FIVE.formula.map (evalExpr slfiInputs)).any
    (fun x => amountEq x ⟨960,1⟩) = true := by decide
theorem slfiIncludedSix : (rule_ETA_123_BASIC_SLFI_SIX.formula.map (evalExpr slfiInputs)).any
    (fun x => amountEq x ⟨800,1⟩) = true := by decide

theorem pensionRegistrantLinks : [rule_ETA_261_01_QUAL_EMPLOYER, rule_ETA_261_01_3,
    rule_ETA_261_01_3_2_A, rule_ETA_261_01_10].all
    (fun r => r.defLinks.contains "ETA-123-REGISTRANT") = true := by decide

-- This environment supplies only the inputs named in subsection (3).
theorem ordinaryRentalDocumentedInputs :
    (rule_ETA_256_2_3.formula.map (evalExpr [("federalTax165_1", ⟨1000,1⟩),
        ("taxShare", ⟨1,1⟩), ("unitValue", ⟨300000,1⟩)])).any
      (fun x => amountEq x ⟨360,1⟩) = true := by decide

theorem prescribedPlanRestrictionScope :
    rule_ETA_261_31_REBATE.overrides.any (fun e => e.target == "261.4(1)") = true ∧
    rule_ETA_261_31_REBATE.overrides.any (fun e => e.target == "261.4(2)") = false := by decide

-- Section 125 applies to each completed formula before any aggregation.
private def rentalUnit (tax value : Int) (share : Amount) : Amount :=
  rebateValue rule_ETA_256_2_3
    [("federalTax165_1", ⟨tax,1⟩), ("taxShare", share), ("unitValue", ⟨value,1⟩)]

theorem rentalBelowThreshold : amountEq (rentalUnit 20000 400000 ⟨1,1⟩) ⟨3150,1⟩ = true := by decide
theorem rentalAtThreshold : amountEq (rentalUnit 22500 450000 ⟨1,1⟩) ⟨0,1⟩ = true := by decide
theorem rentalAboveThreshold : amountEq (rentalUnit 25000 500000 ⟨1,1⟩) ⟨0,1⟩ = true := by decide

-- One $1.3 million triplex, with the same $65,000 purchase tax for all three units.
theorem rentalTriplex :
    let small := rentalUnit 65000 400000 ⟨4,13⟩
    let large := rentalUnit 65000 500000 ⟨5,13⟩
    amountEq (amountAdd (amountAdd small small) large) ⟨6300,1⟩ = true := by decide

-- Formula inputs only. Subsections (4) and (5) deduct both entitlements before flooring.
private def netUnit (r : Rule) (extra : Int) : Amount :=
  rebateValue r [("federalTax165_1", ⟨20000,1⟩), ("taxShare", ⟨1,1⟩),
    ("unitValue", ⟨400000,1⟩), ("ordinaryEntitlement", ⟨3000,1⟩), ("extraEntitlement", ⟨extra,1⟩)]

theorem rentalNetOfCredits :
    [rule_ETA_256_2_4, rule_ETA_256_2_5].all (fun r =>
      amountEq (netUnit r 50) ⟨100,1⟩ && amountEq (netUnit r 200) ⟨0,1⟩) = true := by decide

theorem rentalLandAboveThreshold :
    amountEq (rebateValue rule_ETA_256_2_6
      [("landTaxBase", ⟨6250,1⟩), ("siteValue", ⟨125000,1⟩)]) ⟨0,1⟩ = true := by decide

-- SOR/91-37 s. 5.4(2.1) displaces only the (4.3) addition.
theorem newfoundlandMunicipalitySwitch :
    [0, 1].all (fun enabled =>
      amountEq (rebateValue rule_ETA_259_4_3
        [("ordinaryEntitlement", ⟨70,1⟩), ("hypotheticalEntitlement", ⟨30,1⟩),
         ("additionApplies", ⟨enabled,1⟩)]) ⟨70 + 30 * enabled,1⟩) = true := by decide

-- Of $300 on the same property only $200 is payable to this claimant.
-- The $100 belonging to another person never enters the filtered subtotal.
private def transitionInputs (before after : Int) : List (String × Amount) :=
  [("federalTax165_1", ⟨1000,1⟩), ("samePersonTransitionRebates", ⟨200,1⟩),
   ("entitledBefore", ⟨before,1⟩), ("entitledAfter", ⟨after,1⟩),
   ("taxShare", ⟨1,1⟩), ("unitValue", ⟨300000,1⟩)]

theorem transitionTaxBase :
    amountEq (rebateValue rule_ETA_256_2_6_1 (transitionInputs 0 1)) ⟨800,1⟩ = true ∧
    [(0,0), (1,0), (1,1)].all (fun p =>
      amountEq (rebateValue rule_ETA_256_2_6_1 (transitionInputs p.1 p.2)) ⟨1000,1⟩) = true := by decide

theorem transitionBeforeRentalCalculation :
    [rule_ETA_256_2_3, rule_ETA_256_2_4, rule_ETA_256_2_5].all (fun r =>
      amountEq (rebateValue r (transitionInputs 0 1)) ⟨288,1⟩ &&
      amountEq (rebateValue r (transitionInputs 1 1)) ⟨360,1⟩ &&
      amountEq (rebateValue r (("samePersonTransitionRebates", ⟨0,1⟩) ::
        transitionInputs 0 1)) ⟨360,1⟩) = true := by decide

-- ETA 125 applies after the fixed-denominator builder calculation.
-- With buildingPrice = 1000 × E, the break-even deemed-supply FMV is 100000.
private def builderFloorCases (r : Rule) (e : Int) : Bool :=
  [(90000, 0), (100000, 0), (110000, 100)].all fun p =>
    amountEq (rebateValue r [("possessionValue", ⟨p.1,1⟩), ("buildingPrice", ⟨1000 * e,1⟩)])
      ⟨p.2,1⟩

theorem builderFloor2564 :
    builderFloorCases rule_ETA_256_4_2_F_PART 115 = true ∧
    builderFloorCases rule_ETA_256_4_2_F_OTHER 107 = true := by decide

theorem builderFloor25671 :
    builderFloorCases rule_ETA_256_71_2_F_PART 115 = true ∧
    builderFloorCases rule_ETA_256_71_2_F_OTHER 107 = true := by decide

theorem builderFloor25675 :
    builderFloorCases rule_ETA_256_75_2_F_PART 114 = true ∧
    builderFloorCases rule_ETA_256_75_2_F_OTHER 106 = true := by decide

-- The designation and exclusivity tests are legal predicates outside evalExpr.
theorem designatedPropertySaleDependencies :
    rule_ETA_257_1_1.defLinks.contains "ETA-123-DEF-DESIGNATED-MUNICIPAL-PROPERTY" = true ∧
    rule_ETA_123_DEF_DESIGNATED_MUNICIPAL_PROPERTY.defLinks.contains "ETA-123-EXCLUSIVE" = true ∧
    amountEq (rebateValue rule_ETA_257_1_1
      [("basicContent", ⟨75,1⟩), ("saleTax", ⟨90,1⟩)]) ⟨75,1⟩ = true := by decide

-- Sections 256.2(3)-(5) call A1 × A2 a separate formula. The fixtures
-- test arithmetic alone, without inferring historic entitlement.
private def offsetUnit (r : Rule) (gross offset value before after : Int) : Amount :=
  rebateValue r [("federalTax165_1", ⟨gross,1⟩), ("samePersonTransitionRebates", ⟨offset,1⟩),
    ("entitledBefore", ⟨before,1⟩), ("entitledAfter", ⟨after,1⟩),
    ("unitValue", ⟨value,1⟩), ("taxShare", ⟨1,1⟩),
    ("ordinaryEntitlement", ⟨0,1⟩), ("extraEntitlement", ⟨0,1⟩)]

theorem rentalIntermediateFormulaFloor :
    [rule_ETA_256_2_3, rule_ETA_256_2_4, rule_ETA_256_2_5].all (fun r =>
      amountEq (offsetUnit r 1000 2000 500000 0 1) ⟨0,1⟩ &&
      amountEq (offsetUnit r 1000 1000 500000 0 1) ⟨0,1⟩ &&
      amountEq (offsetUnit r 1000 2000 300000 0 1) ⟨0,1⟩ &&
      amountEq (offsetUnit r 16000 2000 300000 0 1) ⟨5040,1⟩ &&
      amountEq (offsetUnit r 16000 2000 300000 1 1) ⟨5760,1⟩) = true := by decide

theorem multipleUnitExcludesComplex :
    let links := rule_ETA_123_DEF_MULTIPLE_UNIT_RESIDENTIAL_COMPLEX.defLinks
    links.contains "ETA-123-DEF-CONDOMINIUM-COMPLEX" = true ∧
    links.contains "ETA-123-RES-CONDO-UNIT" = false ∧
    rule_ETA_123_BUILDER.defLinks.contains "ETA-123-DEF-CONDOMINIUM-COMPLEX" = true := by decide

private def scopedEffect (r : Rule) (p a c : String) : Prop :=
  r.provision = p ∧ r.actor = a ∧ r.conditions = [c]

private instance (r : Rule) (p a c : String) : Decidable (scopedEffect r p a c) := by
  unfold scopedEffect
  infer_instance

theorem crownAssignmentPriority :
    rule_ETA_256_21_8.overrides.map (fun e => (e.kind, e.target, e.targetEncoded, e.words)) =
      [(.subjectTo, "all equitable and statutory rights of set-off in favour of Her Majesty in right of Canada",
        false, "the rights of the assignee are subject to all equitable and statutory rights of set-off in favour of Her Majesty in right of Canada")] := by decide

theorem supplierForwardingOnly :
    scopedEffect rule_ETA_258_1_4 "258.1(4)(a)" "the registrant"
      "The recipient submits its subsection (2) rebate application to the registrant in the circumstances of subsection (3)." ∧
    rule_ETA_258_1_4.overrides = [] := by decide

theorem insurerForwardingOnly :
    scopedEffect rule_ETA_261_31_6 "261.31(6)(a)" "the insurer"
      "The insurer’s segregated fund submits its subsection (2) rebate application to the insurer in the circumstances of subsection (5)." ∧
    rule_ETA_261_31_6.overrides = [] := by decide

theorem independentInterestBars :
    [rule_ETA_258_1_4_B, rule_ETA_261_31_6_B].all (fun r =>
      r.actor == "the Minister" && r.overrides.map (fun e => e.target) == ["297(4)"]) = true ∧
    rule_ETA_258_1_4_B.conditions = rule_ETA_258_1_4.conditions ∧
    rule_ETA_261_31_6_B.conditions = rule_ETA_261_31_6.conditions := by decide

theorem recipientCreditBar :
    rule_ETA_258_1_4_C.actor = "the recipient" ∧
    rule_ETA_258_1_4_C.kind = .prohibition ∧
    rule_ETA_258_1_4_C.conditions = rule_ETA_258_1_4.conditions ∧
    rule_ETA_258_1_4_C.overrides = [] := by decide

end CaLaw.Rules.EtaRebatesProperties
