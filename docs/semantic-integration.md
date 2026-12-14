# Semantic integration: Semantica as a consumer dependency

Lean Canadian Law owns Canadian law. Semantica owns the generic
semantic verification infrastructure. This integration uses
Semantica only through its public protocols, at the pinned freeze
commit recorded in `semantica.toml` (37958a6, protocols
semantica-sdk/1, semantica-binding/1, semantica-extension/1,
semantica-certificate-envelope/1, semantica-leanproof/1,
semantica-workspace/1).

Nothing here patches, forks, or monkey-patches Semantica, and no
file in this repo imports Semantica internals. The Python runner
(`tools/semantics/run_pilots.py`) imports `semantica.api`,
`semantica.binding`, `semantica.leanproof`, `semantica.workspace`,
and `semantica.sir` (the public SIR constructors), located through
the `SEMANTICA_HOME` environment variable.

## Layout

- `semantica.toml`: the pinned dependency and source snapshot.
- `CaLaw/Semantics/`: the consumer-owned adapter library
  (Amounts, Conditions, Tax, Benefits, Criminal, Adapters).
  It builds as the optional Lake target `CaLawSemantics`
  (`lake build CaLawSemantics`). It is not in `defaultTargets`;
  `lake build CaLaw` does not depend on it.
- `semantic/bindings.json`: the binding registry (protocol
  semantica-binding/1). Bindings also live under
  `semantic/bindings/` as the registry grows.
- `semantic/interpretations/`: interpretation bundles built from
  the pinned Justice Canada snapshot (855cdfc), EN and FR spans
  with sha256 hashes, produced by
  `tools/semantics/extract_spans.py` through the source provider
  in `tools/semantics/source_provider.py`.
- `semantic/certificates/`: certificate envelopes
  (semantica-certificate-envelope/1).
- `semantic/reports/`: one pilot report per block.
- `semantic/coverage.json`: the coverage model, with explicit
  denominators.

## How a check runs

1. The source provider pins the laws-lois-xml snapshot revision
   and extracts verbatim spans. A different revision is refused.
2. The reference interpretation is written from the statutory
   text first. Only then is it compared with the existing Lean
   formalization.
3. Route B bindings are checked by Semantica's Lean proof route
   inside this repo's own Lake workspace, on this repo's
   toolchain (v4.23.0, a tested consumer toolchain for the
   Nat/Int/Bool fragment; the Amount/Expr adapters are route B
   precisely because those evaluators sit outside the exporter
   fragment).
4. Results keep Semantica's dimensions separate. A VERIFIED
   formal correspondence at a declared scope is not a claim that
   a whole provision is legally verified.

## Replay (offline)

```
export SEMANTICA_HOME=<checkout of richardsondx/semantica at 37958a6>
export SOURCE_SNAPSHOT=<laws-lois-xml checkout at 855cdfc>
export PATH="$HOME/.elan/bin:$PATH"
lake build CaLaw
lake build CaLawSemantics
python3 tools/semantics/extract_spans.py   # regenerates the spans; hashes must match
python3 tools/semantics/run_pilots.py      # reruns every pilot check
```

## Known limits

- The v4.23.0 route A exporter fragment does not cover CaLaw's
  `Amount`/`Cond`-style evaluators (Decidable instances, structure
  projections). Those return explicit unsupported results, and the
  adapters in `CaLaw/Semantics/` carry the correspondence proofs
  instead (route B).
- Two of the three pilot targets named in the Part II spec do
  not exist in this repository yet. Their bindings are registered
  as unbound, with the evidence in the pilot reports. No parallel
  replacement formalization was built to fill the gap.
