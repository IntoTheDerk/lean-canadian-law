import CaLaw.Rules.CapitalGainsAcb
open CaLaw.Rules CaLaw.Rules.CapitalGainsAcb

def bd (n : Int) : Amount := Amount.ofInt n

theorem b46a_249 : amountEq (pupPartAcb (bd 249) ⟨1,4⟩) (bd 250) = true := by decide
theorem b46a_250 : amountEq (pupPartAcb (bd 250) ⟨1,4⟩) (bd 250) = true := by decide
theorem b46a_251 : amountEq (pupPartAcb (bd 251) ⟨1,4⟩) (bd 251) = true := by decide
theorem b46b_249 : amountEq (pupPartProceeds (bd 249) ⟨1,4⟩) (bd 250) = true := by decide
theorem b46b_250 : amountEq (pupPartProceeds (bd 250) ⟨1,4⟩) (bd 250) = true := by decide
theorem b46b_251 : amountEq (pupPartProceeds (bd 251) ⟨1,4⟩) (bd 251) = true := by decide

theorem b4811_fmv_199 : amountEq (sbcGoPublicProceeds (bd 100) (bd 199) (bd 200)) (bd 199) = true := by decide
theorem b4811_fmv_200 : amountEq (sbcGoPublicProceeds (bd 100) (bd 200) (bd 200)) (bd 200) = true := by decide
theorem b4811_fmv_201 : amountEq (sbcGoPublicProceeds (bd 100) (bd 201) (bd 200)) (bd 200) = true := by decide

theorem b4814_excess_below_zero : amountEq (sbcLatePenalty (bd 9) (bd 10) (bd 1)) (bd 0) = true := by decide
theorem b4814_excess_equal_zero : amountEq (sbcLatePenalty (bd 10) (bd 10) (bd 1)) (bd 0) = true := by decide
theorem b4814_excess_above_floor : amountEq (sbcLatePenalty (bd 11) (bd 10) (bd 1)) ⟨1,400⟩ = true := by decide
theorem b4814_cap_below : amountEq (sbcLatePenalty (bd 49999) (bd 10000) (bd 1)) ⟨39999,400⟩ = true := by decide
theorem b4814_cap_equal : amountEq (sbcLatePenalty (bd 50000) (bd 10000) (bd 1)) (bd 100) = true := by decide
theorem b4814_cap_above : amountEq (sbcLatePenalty (bd 50001) (bd 10000) (bd 1)) (bd 100) = true := by decide

theorem b4815_paid_below : amountEq (sbcPenaltyBalance (bd 99) (bd 100)) (bd 0) = true := by decide
theorem b4815_paid_equal : amountEq (sbcPenaltyBalance (bd 100) (bd 100)) (bd 0) = true := by decide
theorem b4815_paid_above : amountEq (sbcPenaltyBalance (bd 101) (bd 100)) (bd 1) = true := by decide

theorem b502_acb_below : amountEq (pupBadDebtProceeds (bd 99) (bd 100)) (bd 0) = true := by decide
theorem b502_acb_equal : amountEq (pupBadDebtProceeds (bd 100) (bd 100)) (bd 0) = true := by decide
theorem b502_acb_above : amountEq (pupBadDebtProceeds (bd 101) (bd 100)) (bd 1) = true := by decide

theorem b512d_fmv_below : amountEq (convGiftProceeds (bd 100) (bd 50) (bd 149)) (bd 149) = true := by decide
theorem b512d_fmv_equal : amountEq (convGiftProceeds (bd 100) (bd 50) (bd 150)) (bd 150) = true := by decide
theorem b512d_fmv_above : amountEq (convGiftProceeds (bd 100) (bd 50) (bd 151)) (bd 150) = true := by decide

theorem b512ef_fmv_below : amountEq (convGiftNewShareCost ⟨1,2⟩ (bd 100) (bd 99) (bd 0)) ⟨99,2⟩ = true := by decide
theorem b512ef_fmv_equal : amountEq (convGiftNewShareCost ⟨1,2⟩ (bd 100) (bd 100) (bd 0)) (bd 50) = true := by decide
theorem b512ef_fmv_above : amountEq (convGiftNewShareCost ⟨1,2⟩ (bd 100) (bd 101) (bd 0)) (bd 50) = true := by decide

theorem b513a_increase_below : amountEq (convPucReduction (bd 99) (bd 100) ⟨1,2⟩) (bd 0) = true := by decide
theorem b513a_increase_equal : amountEq (convPucReduction (bd 100) (bd 100) ⟨1,2⟩) (bd 0) = true := by decide
theorem b513a_increase_above : amountEq (convPucReduction (bd 101) (bd 100) ⟨1,2⟩) ⟨1,2⟩ = true := by decide

theorem b513b_cap_below : amountEq (convPucAddBack (bd 149) (bd 100) (bd 50)) (bd 49) = true := by decide
theorem b513b_cap_equal : amountEq (convPucAddBack (bd 150) (bd 100) (bd 50)) (bd 50) = true := by decide
theorem b513b_cap_above : amountEq (convPucAddBack (bd 151) (bd 100) (bd 50)) (bd 50) = true := by decide

theorem b523b_dividend_below : amountEq (stockDivCostCorp (bd 99) (bd 100) (bd 0) (bd 0) (bd 0) (bd 0)) (bd 99) = true := by decide
theorem b523b_dividend_equal : amountEq (stockDivCostCorp (bd 100) (bd 100) (bd 0) (bd 0) (bd 0) (bd 0)) (bd 100) = true := by decide
theorem b523b_dividend_above : amountEq (stockDivCostCorp (bd 101) (bd 100) (bd 0) (bd 0) (bd 0) (bd 0)) (bd 100) = true := by decide
theorem b523b_net112_below : amountEq (stockDivCostCorp (bd 100) (bd 200) (bd 101) (bd 0) (bd 0) (bd 0)) (bd 0) = true := by decide
theorem b523b_net112_equal : amountEq (stockDivCostCorp (bd 100) (bd 200) (bd 100) (bd 0) (bd 0) (bd 0)) (bd 0) = true := by decide
theorem b523b_net112_above : amountEq (stockDivCostCorp (bd 100) (bd 200) (bd 99) (bd 0) (bd 0) (bd 0)) (bd 1) = true := by decide
theorem b523b_reduction_below : amountEq (stockDivCostCorp (bd 60) (bd 100) (bd 10) (bd 0) (bd 49) (bd 0)) (bd 50) = true := by decide
theorem b523b_reduction_equal : amountEq (stockDivCostCorp (bd 60) (bd 100) (bd 10) (bd 0) (bd 50) (bd 0)) (bd 50) = true := by decide
theorem b523b_reduction_above : amountEq (stockDivCostCorp (bd 60) (bd 100) (bd 10) (bd 0) (bd 51) (bd 0)) (bd 51) = true := by decide

theorem b527_puc_below : amountEq (branchIncShareCost (bd 99) (bd 100)) (bd 99) = true := by decide
theorem b527_puc_equal : amountEq (branchIncShareCost (bd 100) (bd 100)) (bd 100) = true := by decide
theorem b527_puc_above : amountEq (branchIncShareCost (bd 101) (bd 100)) (bd 100) = true := by decide

theorem b5311_elected_below : amountEq (pre1974CapContrib (bd 99) (bd 100)) (bd 0) = true := by decide
theorem b5311_elected_equal : amountEq (pre1974CapContrib (bd 100) (bd 100)) (bd 0) = true := by decide
theorem b5311_elected_above : amountEq (pre1974CapContrib (bd 101) (bd 100)) (bd 1) = true := by decide

theorem b5321_acb_below : amountEq (assistanceCostRedCap (bd 99) (bd 100)) (bd 99) = true := by decide
theorem b5321_acb_equal : amountEq (assistanceCostRedCap (bd 100) (bd 100)) (bd 100) = true := by decide
theorem b5321_acb_above : amountEq (assistanceCostRedCap (bd 101) (bd 100)) (bd 100) = true := by decide

theorem b534_g1_below : amountEq (rolloverG1Carryover (bd 99) (bd 100)) (bd 0) = true := by decide
theorem b534_g1_equal : amountEq (rolloverG1Carryover (bd 100) (bd 100)) (bd 0) = true := by decide
theorem b534_g1_above : amountEq (rolloverG1Carryover (bd 101) (bd 100)) (bd 1) = true := by decide
theorem b535_g1_below : amountEq (nalG1Carryover (bd 99) (bd 100)) (bd 0) = true := by decide
theorem b535_g1_equal : amountEq (nalG1Carryover (bd 100) (bd 100)) (bd 0) = true := by decide
theorem b535_g1_above : amountEq (nalG1Carryover (bd 101) (bd 100)) (bd 1) = true := by decide

theorem b4811_acb_below : amountEq (sbcGoPublicProceeds (bd 199) (bd 200) (bd 200)) (bd 200) = true := by decide
theorem b4811_acb_equal : amountEq (sbcGoPublicProceeds (bd 200) (bd 200) (bd 200)) (bd 200) = true := by decide
theorem b4811_acb_above : amountEq (sbcGoPublicProceeds (bd 201) (bd 200) (bd 200)) (bd 201) = true := by decide
theorem b513b_floor_below : amountEq (convPucAddBack (bd 99) (bd 100) (bd 50)) (bd 0) = true := by decide
theorem b513b_floor_equal : amountEq (convPucAddBack (bd 100) (bd 100) (bd 50)) (bd 0) = true := by decide
theorem b513b_floor_above : amountEq (convPucAddBack (bd 101) (bd 100) (bd 50)) (bd 1) = true := by decide
