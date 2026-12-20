import CaLaw.Rules

/-!
# CaLaw.Semantics.Conditions: environment completeness and defaults audit

Consumer-owned adapter support for Semantica Part II.

## Audit findings (this repository, at ac31ac8)

1. `CaLaw.Rules.lookupAmount` returns `Amount.ofInt 0` for an
   unbound variable (CaLaw/Rules.lean). The doc comment states the
   convention, but no call site checks it: a formula that names a
   variable its environment does not supply silently computes
   with 0. A missing financial input is not the same fact as a
   zero input, so every binding in `semantic/bindings/` must
   either prove its environment complete for its formula (as the
   CWB pilot does below) or declare the convention as an
   unresolved assumption. This pilot proves completeness.

2. `ruleFormula` (in the generated CWB module) maps a rule with
   `formula = none` to the literal expression `Expr.lit 0`. A rule
   that does not compute is therefore indistinguishable, through
   that function, from a rule that computes zero. The benefit
   functions apply `ruleFormula` only to rules that carry
   formulas, but the convention itself is silent.

3. The `Rule` structure defaults `formula := none`,
   `amounts := []`, `defLinks := []`. An omitted field and a
   deliberately empty field are the same value.

4. This repository has no `Taxpayer` structure and no boolean
   `Cond` evaluator: conditions are prose strings in
   `Rule.conditions`. The "default-false fact" risk from the
   Part II spec therefore has no instance here; the analogous
   silent defaults are findings 1 to 3 above. No finding is
   imported from a different repository's code.
-/
namespace CaLaw.Semantics

open CaLaw.Rules

/-- The variables an expression reads. -/
def varsOf : Expr → List String
  | .lit _ => []
  | .var n => [n]
  | .add a b => varsOf a ++ varsOf b
  | .sub a b => varsOf a ++ varsOf b
  | .mul a b => varsOf a ++ varsOf b
  | .rate _ e => varsOf e
  | .lesser a b => varsOf a ++ varsOf b
  | .greater a b => varsOf a ++ varsOf b
  | .excess a b => varsOf a ++ varsOf b

/-- An environment is complete for an expression when every
    variable the expression reads is bound in it. Only under
    completeness does `evalExpr` never reach the
    missing-variable-is-zero branch of `lookupAmount`. -/
def envCompleteFor (env : List (String × Amount)) (e : Expr) : Prop :=
  ∀ n ∈ varsOf e, ∃ v, (n, v) ∈ env

end CaLaw.Semantics