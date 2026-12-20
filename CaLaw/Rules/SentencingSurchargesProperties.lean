import CaLaw.Rules.SentencingSurcharges
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.SentencingSurchargesProperties: the s. 737(2)(a) victim
surcharge of the Criminal Code, proved over the full input range

Combination properties for the cc-sentencing-dispositions-surcharges
slice, stated on the slice's own evaluation function and proved for
every input, using the property layer in CaLaw.Rules.Properties.

The claims the encoding makes:

1. s. 737(2)(a): the surcharge on an offence for which a fine is
   imposed is 30% of that fine (surcharge_eq).
2. It is never negative on a nonnegative fine (surcharge_nonneg).
3. It never falls as the fine rises (surcharge_mono).

Limits recorded: the s. 737(2)(b) amounts ($100 and $200 where no fine
is imposed) and the s. 735(1)(b) organization maximum are fixed amounts
with no formula, so no property is claimed for them; which paragraph of
s. 737(2) applies is a condition, not part of the formula; the waiver,
reduction and increase powers of s. 737(2.1) and (3) are court
discretions and edges, not formulas; the surcharge is per offence, and
the text sets no total across offences.
-/

namespace CaLaw.Rules

open CaLaw.Rules.SentencingSurcharges

private theorem surch_rate_nonneg : ale (Amount.ofInt 0) ⟨30, 100⟩ := by
  unfold ale Amount.ofInt; decide

theorem surcharge_eq (f : Amount) : surchargeOnFine f = amountMul ⟨30, 100⟩ f := by rfl

theorem surcharge_nonneg {f : Amount} (hf : ale (Amount.ofInt 0) f) :
    ale (Amount.ofInt 0) (surchargeOnFine f) := by
  rw [surcharge_eq]; exact mul_nonneg surch_rate_nonneg hf

theorem surcharge_mono {f1 f2 : Amount} (h : ale f1 f2) :
    ale (surchargeOnFine f1) (surchargeOnFine f2) := by
  rw [surcharge_eq, surcharge_eq]; exact mul_mono_right surch_rate_nonneg h

end CaLaw.Rules
