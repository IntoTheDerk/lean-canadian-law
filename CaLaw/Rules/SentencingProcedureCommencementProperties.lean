import CaLaw.Rules.SentencingProcedureCommencement
import CaLaw.Rules.Properties

/-!
The two expressions in s. 719 are ceilings in days. The premises range
over exact amounts. They give no judgment about an award or the facts
that justify the enhanced rate.
-/
namespace CaLaw.Rules.SentencingProcedureCommencement

open CaLaw.Rules

theorem ordinary_cap_nonnegative {days : Amount} (h : ale (Amount.ofInt 0) days) :
    ale (Amount.ofInt 0) (creditCap rule_CC_719_3B days) :=
  mul_nonneg (r := ⟨1, 1⟩) (ale_zero_iff.mpr (by decide)) h

theorem ordinary_cap_monotone {a b : Amount} (h : ale a b) :
    ale (creditCap rule_CC_719_3B a) (creditCap rule_CC_719_3B b) :=
  mul_mono_right (r := ⟨1, 1⟩) (ale_zero_iff.mpr (by decide)) h

theorem enhanced_cap_nonnegative {days : Amount} (h : ale (Amount.ofInt 0) days) :
    ale (Amount.ofInt 0) (creditCap rule_CC_719_3_1 days) :=
  mul_nonneg (r := ⟨3, 2⟩) (ale_zero_iff.mpr (by decide)) h

theorem enhanced_cap_monotone {a b : Amount} (h : ale a b) :
    ale (creditCap rule_CC_719_3_1 a) (creditCap rule_CC_719_3_1 b) :=
  mul_mono_right (r := ⟨3, 2⟩) (ale_zero_iff.mpr (by decide)) h

end CaLaw.Rules.SentencingProcedureCommencement
