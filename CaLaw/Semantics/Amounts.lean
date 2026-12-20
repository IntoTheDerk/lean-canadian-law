import CaLaw.Rules

/-!
# CaLaw.Semantics.Amounts: the Amount adapter (route B support)

Consumer-owned adapter code for Semantica Part II. It connects
`CaLaw.Rules.Amount` and `CaLaw.Rules.evalExpr` to exact rational
semantics, and states the restrictions the adapter certifies.

## The denominator invariant

`Amount` is a structure with fields `num : Int` and `den : Nat`.
Nothing in the structure enforces `den > 0`. That matters:

- `amountEq` and `amountLe` work by cross-multiplication.
- With `den = 0` on both sides, cross-multiplication compares
  `num * 0` with `num * 0`, so ANY two amounts with denominator 0
  are `amountEq` (proved below by `decide`).

So the adapter's declared restriction is: an `Amount` carries its
exact rational value `num / den` only when `0 < den`. Every amount
literal in the encoded rules checked in this pilot has `den > 0`
(the CWB amounts are `⟨1395, 1⟩`, `⟨27, 100⟩`, and so on), and the
adapter certifies nothing about a `den = 0` amount.

## What the adapter preserves and omits

Preserves: the exact rational value, under `amountEq`
(cross-multiplication equality, the right equality for
numerator/denominator pairs, not structural equality).
Omits: the unit. `Amount` carries no unit field; the unit lives in
the name of the `amounts` entry or the variable ("dollars" for the
CWB formulas). The adapter certifies no unit claim.
-/
namespace CaLaw.Semantics

open CaLaw.Rules

/-- An amount is well-formed for the adapter when its denominator
    is positive. The `Amount` structure does not enforce this; the
    adapter declares it as a restriction. -/
def Amount.WellFormed (a : Amount) : Prop := 0 < a.den

/-- The audit counterexample: with denominator 0, `amountEq`
    equates amounts with different numerators. This is why the
    adapter requires `den > 0`. -/
theorem den_zero_amountEq_collapses :
    amountEq (⟨1, 0⟩ : Amount) (⟨5, 0⟩ : Amount) = true := by decide

/-- `amountEq` is reflexive, the property the formula adapter's
    preserved proposition relies on after term equality. -/
theorem amountEq_refl (a : Amount) : amountEq a a = true := by
  unfold amountEq
  exact beq_self_eq_true _

/-- The adapter encoding of an amount: the numerator/denominator
    pair itself, read as the exact rational `num / den`. The
    encoding is the identity on pairs; what the adapter adds is
    the well-formedness restriction and the equality relation. -/
def encodeAmount (a : Amount) : Int × Nat := (a.num, a.den)

/-- The encoding preserves `amountEq` exactly, for well-formed
    amounts: two amounts are `amountEq` iff their encodings
    cross-multiply equal. -/
-- The hypotheses are unused: cross-multiplication equality is
-- preserved for all pairs. Well-formedness is what licenses
-- reading the pair as a rational value, not this identity.
theorem encodeAmount_preserves_amountEq (a b : Amount)
    (_ha : Amount.WellFormed a) (_hb : Amount.WellFormed b) :
    (amountEq a b = true) ↔
      (encodeAmount a).1 * (encodeAmount b).2 = (encodeAmount b).1 * (encodeAmount a).2 := by
  simp [amountEq, encodeAmount, beq_iff_eq]

end CaLaw.Semantics
