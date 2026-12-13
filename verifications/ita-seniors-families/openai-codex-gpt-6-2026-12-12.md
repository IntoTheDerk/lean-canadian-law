# Verification: ita-seniors-families

- **Layer:** cross-family-judge
- **Reviewer of record:** independent cross-family lawyer agent; OpenAI Codex (GPT-6)
- **Date:** 2026-12-12
- **Drafter:** Google Gemini (Antigravity), recorded in `docs/rules-blocks.json` on `upstream/main` under this block's `notes` field; different family from this judge.
- **Claim / statement hash:** issue #60; `stmt-6dae7186`
- **Source version:** Income Tax Act (I-3.3), consolidated 2026-10-29 (`lims:pit-date` 2026-06-18; `current-date` 2026-10-29), English and French official XML.

## Scope

Reviewed all 82 rules and all eight fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks), plus the bilingual text. The packet used the encoded rule data, full official English and French XML, definition links and override edges, Lean-rendered goldens and boundary suite, `docs/rule-shape.md`, and `docs/error-patterns.md`.

The registry lists 317 definition links, 57 override edges (36 resolved inside the block; 21 explicitly unencoded), 18 golden fact patterns, 18 typed formulas, and 49 boundary theorems. The relevant external gaps are recorded per rule and in the block registry.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: **PASS**, zero faults.
- `python3 tools/check_counts.py`: **PASS**.
- `tools/accounting.py`: 12 D1 flags; all 12 are the block's documented false positives, with no unexplained items. No block accounting-vars file exists.
- `tools/comparators.py` (English and French): 8 flags; all match the block's documented false positives, with no unexplained items.
- `tools/boundary.py`: 49 theorems over 18 formula rules. It records the documented discrimination gap for the SF-118.01-2 $15,000 lesser threshold.
- `lake build CaLaw`: **PASS**, 84 jobs. `lake env lean CaLaw/Rules/SeniorsFamilies.lean` and `lake env lean tests/boundary/BoundarySeniorsFamilies.lean`: **PASS**.
- `rg` scan of `CaLaw/Rules` for `sorry` and `native_decide`: no matches.

## Findings

| Field | Wrong | Contestable |
|---|---:|---:|
| kind | 2 | 1 |
| actor | 0 | 0 |
| statement | 1 | 4 |
| conditions | 1 | 3 |
| amounts | 0 | 0 |
| formula | 0 | 1 |
| overrides | 2 | 10 |
| defLinks | 0 | 0 |

The wrong fields are `SF-60.03-4` kind; `SF-118-8.1` overrides; `SF-118-5.1` kind and overrides; and `SF-118.041-2A` statement and conditions. Contestable fields are itemized in the raw record. The key substantive findings are the two unsupported `applicationGate` kinds and gate edge in `SF-118-5.1`, the deeming target in `SF-118-8.1`, and the omitted dwelling-attributable share and alternative notice recipient in `SF-118.041-2A`.

Other contestable points include bilingual scope differences in ss. 248(1), 257, and 118(7); target precision for deeming and read-without-reference edges; the s. 118(8)(d) algebraic simplification; and the positive shared-cap edges in ss. 118.01(3) and 118.041(5).

## Disagreements with the prior registry run

The main-branch registry records the post-fix second reading as PASS with zero HIGH and MEDIUM findings, but records no raw artifact path for that run. This run disagrees with that aggregate clean result on the 25 field-level wrong/contestable verdicts listed in the raw JSON. The disagreement list names each rule and field.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked. No CBCA or provincial Securities Act intersection was identified in this federal personal-tax block.

## Evidence

Raw verdicts: [openai-codex-gpt-6-2026-12-12.json](openai-codex-gpt-6-2026-12-12.json).
