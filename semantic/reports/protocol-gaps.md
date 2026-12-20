> Historical pilot observations. See [current CI policy](semantic-ci.md) for the landed bindings.

# Semantica protocol gaps found in Part II

Semantica was not modified. These gaps are recorded for the
Semantica maintainers, each with a minimal example from this
integration. Bindings and reports in this repo classify results
by the underlying reason, not by the misleading state where a
gap applies.

## Gap 1: route B/C returns REFUTED for a missing module

- Where: semantica.leanproof verify_route_b / verify_route_c
  (semantica-leanproof/1), shared _check_theorem path.
- Behaviour: when the binding's lean_module does not exist in
  the consumer workspace, the checker module's import fails and
  the result state is REFUTED, with the reason "theorem ... does
  not prove the declared expected statement".
- Why it is wrong: REFUTED should mean the expected statement
  was elaborated against the actual declaration and failed. A
  missing module is an operational error, the same distinction
  the workspace bridge already makes (resolve_declaration
  returns operational_error, "declaration not found", for the
  identical input).
- Minimal example (this repo): binding
  `calaw-cc-222-1-homicide` (route C, module
  CaLaw.Rules.HomicideCausation, which does not exist).
  verify_route_c returns state REFUTED; the Lean error inside
  the reason is an object-file-not-found import error for
  CaLaw/Rules/HomicideCausation.olean.
- Impact on this integration: pilot reports B and C take their
  unbound status from the workspace bridge result
  (operational_error), and do not use the route C result.
- Suggested fix, for Semantica: in the Lean proof routes,
  distinguish import/object-file failures from statement
  failures and return an operational error for the former.

## Gap 2: none other found

- The workspace bridge, binding validator, envelope replay, and
  route B path all behaved as documented for the supported
  work in these pilots. The v4.23.0 exporter fragment limits
  (structure projections, Decidable instances) returned
  explicit unsupported results, as the freeze documents.
