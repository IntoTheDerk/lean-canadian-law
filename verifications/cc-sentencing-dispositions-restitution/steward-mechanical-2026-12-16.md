# Restitution checks and arithmetic limits

Claim #1311, statement hash `stmt-64398ec1`.

The generator checks the whole approved scope, operative English quotes and override words, linked definition IDs, and the expected bilingual structure. The French text of s. 739 combines both English numbered paths into a single sentence. Definitions for the court, fine, Attorney General and property are linked to existing slices. The four definition-kind records in this slice express legal effects.

## Arithmetic and boundaries

- Case s. 738(1)(a) is the only typed arithmetic formula. The two exact inputs are replacement value at the order date and the value of the returned portion at return. `Expr.sub` yields the raw upper bound, including zero at equal inputs. A negative raw difference supplies no positive payment. Ascertainability, valuation evidence and discretion remain statutory conditions outside the expression.
- Comparator scan for both official languages reported one formula rule and zero unaccounted items. The generated suite at `tests/boundary/BoundaryRestitution.lean` has two passing examples and no literal comparator nodes to mutate or fixed thresholds to shift. Its inputs pair equal zero and equal rich values. The separate worked and one-cent cases distinguish arithmetic direction and zero crossing.
- `CaLaw/Rules/RestitutionProperties.lean` proves the ceiling monotone in replacement value, antitone in returned value and nonnegative when returned value is at most replacement value. Both exact inputs are supplied to the real rule. One-cent cases immediately below, at and above equality passed with positive, zero and negative raw results. The algebra proofs do not decide eligibility, pick a valuation, grant restitution, or calculate a civil recovery.

## Mechanical evidence

- The full `CaLaw` build (169 jobs after rebasing onto `21ebe3a`), direct restitution modules and generated boundary module, Income Tax Act pilot, full and committed-only goldens, counts, and four law-history tests passed. The proof-placeholder scan was clean. Design checks reported zero errors and 77 existing warnings on the current base.
- English accounting reported one T1 flag on the `CC-740.1-DURATION` row. Its shared source packet contains the distinct deeming sentence encoded by the sibling `CC-740.1-DEEM` row and its exact edge. The duration rule supplies the payment endpoint. Adding the same edge to the duration row would give it a second legal effect unsupported by its own sentence.
- Raw French accounting with English defaults reported 15 quote-anchor misses. Rerunning with French operative anchors reported zero unaccounted items. The projection uses the complete standalone clauses in ss. 739, 739.1–739.3, 740, 740.1, 741.1 and 741.2. For the two French s. 739 routes the projection uses the single parent provision reference with a separate conveyance or secured borrowing anchor. The published data retains its exact English provision designations and quotes.

## Pinned source digests

Bilingual corpus commit `855cdfc65207a6906c414e09a77d7f93267c5356`. C-46, Y-1.5 and C-23.7 are point-in-time July 18, 2026 and current to July 21. I-21 is point-in-time November 27, 2024 and current to July 24, 2025 in both official languages. The borrowing and property provisions were reviewed against the sample of pinned dependencies named in the source record.

| XML path | SHA-256 |
|---|---|
| `eng/acts/C-46.xml` | `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` |
| `fra/lois/C-46.xml` | `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` |
| `eng/acts/Y-1.5.xml` | `1316b66c4de3b0417e043506b2e1e1c4f522e437389591b7d505cad69981f3e4` |
| `fra/lois/Y-1.5.xml` | `20e2f333bd1038d458f79248c0a5c47130be8f53edeaa9a66a3867e2bd9caf3d` |
| `eng/acts/C-23.7.xml` | `1a3ef00cc5e05a01d250feaca199d71a34deb1596b4241b4d621627e6c567f4f` |
| `fra/lois/C-23.7.xml` | `ba3951aadd0bb063691c074e77e3e970637b21ab003d15559bd7bbc0268cf2e1` |
| `eng/acts/I-21.xml` | `1e0d75e708e8f79751c982ba2ba48a1da3215885ee74adc41d5601ec87df0097` |
| `fra/lois/I-21.xml` | `775b35dd6f631b5164181c817d8df0beba833a17b95f22a4a2662eaf17a0402b` |
