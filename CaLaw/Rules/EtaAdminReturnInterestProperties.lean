import CaLaw.Rules.EtaAdminReturnInterest
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.EtaAdminReturnInterestProperties

Full-range proofs for the s. 280(3) instalment-interest cap, and the
limit on the s. 280.1 filing penalty.

The cap (`ETA-280-3`, `instalmentInterestCap`) is `excess` of the
interest that would accrue if no instalment were paid over the
interest on instalments that were paid. It is non-negative, never
more than the first input when both inputs are non-negative, and
zero when the first does not exceed the second.

Limit L1. The s. 280.1 penalty (`filingPenalty`) is `1%` of the
shortfall plus one quarter of that amount times the number of
complete months, and the month count is the lesser of the count and
12. The slice decides the statute's own examples: a $1,000 shortfall
is $10 at zero months and $20 at four months, and month 13 equals
month 12 (`golden_fp1` through `golden_fp3` in
`EtaAdminReturnInterest.lean`). Those are samples. A proof that every
month count of 12 or more yields the 12-month penalty, for every
shortfall, is not in this file.
-/

namespace CaLaw.Rules.EtaAdminReturnInterestProperties

open CaLaw.Rules
open CaLaw.Rules.EtaAdminReturnInterest

private theorem cap_unfold (a b : Amount) :
    instalmentInterestCap a b = amountExcess a b := rfl

theorem instalmentInterestCap_nonneg {a b : Amount} :
    ale (Amount.ofInt 0) (instalmentInterestCap a b) := by
  rw [cap_unfold]
  exact excess_nonneg

theorem instalmentInterestCap_le_ifNone {a b : Amount}
    (ha : ale (Amount.ofInt 0) a) (hb : ale (Amount.ofInt 0) b) :
    ale (instalmentInterestCap a b) a := by
  rw [cap_unfold]
  exact excess_le_left ha hb

theorem instalmentInterestCap_eq_zero {a b : Amount} (h : ale a b) :
    amountEq (instalmentInterestCap a b) (Amount.ofInt 0) = true := by
  rw [cap_unfold]
  exact excess_eq_zero h

end CaLaw.Rules.EtaAdminReturnInterestProperties
