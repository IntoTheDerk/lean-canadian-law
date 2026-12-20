# Semantic CI

The [workflow](../../.github/workflows/semantic-checks.yml) checks every
required binding on each PR to main. The migration covers 34 bindings
and 32 distinct rule records. It requires fresh Lean verification, complete
v2 certificate replay and equality with committed evidence. An operational
error, missing verdict or disagreement blocks coverage publication.

See the [migration record](../../docs/semantic-integration.md),
[replay instructions](../README.md) and [coverage by Act](../coverage.md).
Earlier pilot reports use historical denominators and v1 evidence.
