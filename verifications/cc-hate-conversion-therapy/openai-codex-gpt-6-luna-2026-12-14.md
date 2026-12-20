# Cross-family verification: `cc-hate-conversion-therapy`

- **Block:** `cc-hate-conversion-therapy` — Criminal Code, Part VIII, ss. 318–320.104
- **Claim:** #999
- **Statement hash:** `stmt-fc509f1b` (from the block entry on `main`)
- **Layer:** `cross-family-judge`
- **Judge:** OpenAI Codex (GPT-6 Luna runner)
- **Drafter's family on main:** Google Gemini (Antigravity, Gemini 4 Neon), recorded by the first verification's `who` entry as the same family as the drafter; this run is from a different family.
- **Date:** 2026-12-14
- **Source version:** Justice Canada Criminal Code (C-46) XML, `lims:pit-date` 2026-07-18, English and French

## Scope and result

Judged all 61 rules field by field against the pinned English and French source: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`, and `quote` (549 verdicts). The English and French versions were both checked. The result is **2 wrong, 7 contestable, 0 missing, 540 ok**.

| Field | Wrong | Contestable | Findings |
|---|---:|---:|---|
| `kind` | 0 | 0 | 0 |
| `actor` | 0 | 0 | 0 |
| `statement` | 0 | 1 | 1 |
| `conditions` | 0 | 0 | 0 |
| `amounts` | 0 | 3 | 3 |
| `formula` | 0 | 0 | 0 |
| `overrides` | 2 | 3 | 5 |
| `defLinks` | 0 | 0 | 0 |
| `quote` | 0 | 0 | 0 |

The two wrong override findings are `CC-320-7` and `CC-320.1-4`. The seven contestable findings are `CC-319-6.overrides`, `CC-319-7-PUB.statement`, `CC-320.1-8.overrides`, `CC-320.1001-5-a/b/c.amounts`, and `CC-320.101.overrides`. Each verdict has its evidence in the raw JSON.

## Escalations and prior runs

- **`CC-320-7`:** adjudication determined that the exception edge must reach each relevant encoded proceeding rule in 320(1)–(6), because the statute says “No proceeding under this section shall be instituted without the consent of the Attorney General.” The existing edge reaches only 320(1).
- **`CC-320.1-8`:** adjudication found that the text applies encoded subsections 320(6)–(8) to s. 320.1, but the five `OverrideKind`s do not represent incorporation by reference. The missing relation is contestable as a schema gap; this verification does not invent an edge kind.
- **Disagreements with the prior cross-family run:** I marked `CC-320-7.overrides` wrong rather than contestable after adjudication; marked `CC-320.1-4.overrides` wrong (the “as if” clause describes the effect of a procedural power, not a deeming); and marked `CC-320.1-8.statement` ok while flagging its `overrides` relation as a schema gap. I marked `CC-319-2.2.quote` ok because the official XML text layer and block checker preserve the inline-term spacing; the earlier run called that spacing contestable. The other shared findings agree on their fields.
- **Earlier not-checked items covered:** French version.

## Mechanical layers

- Block checker: 61 rules, 28 override edges (25 encoded, 3 unencoded), 63 definition links; quote, override-word, section, and defLink checks pass.
- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- No accounting vars file exists and this block has no typed formulas; accounting, comparator, and boundary scans are not applicable.
- `lake env lean CaLaw/Rules/HateConversionTherapy.lean`: clean exit (exit 0).
- `lake build CaLaw`: completed successfully (127 jobs).

## Not checked

- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date

The registry records ten named definition gaps, including case-law mental elements, and the summary does not resolve those gaps.

## Jurisdiction and priority note

Federal Canada only. This Criminal Code block has no identified CBCA or provincial Securities Act intersection. No corporate tax, securities, or commercial insolvency issue is within this block.

## Raw verdicts

[openai-codex-gpt-6-luna-2026-12-14.json](openai-codex-gpt-6-luna-2026-12-14.json)
