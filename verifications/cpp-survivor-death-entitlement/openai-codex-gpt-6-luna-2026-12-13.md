# Independent verification: cpp-survivor-death-entitlement

- **Reviewer of record:** independent lawyer agent, OpenAI Codex (GPT-6 Luna)
- **Date:** 2026-12-13
- **Layer:** second-reading. The block is absent from `main`'s registry; no drafter family is recorded there, so the cross-family condition cannot be established.
- **Statement hash / claim:** `stmt-13410e81`, claim issue #943.
- **Source:** Canada Pension Plan (C-8), LIMS pit-date 2026-10-31, last amended 2026-10-31, current-date 2026-11-12; official English and French XML in the pinned worktree source snapshot.
- **Scope:** all 28 rules and 224 fields, with bilingual provision review.

## Mechanical layers

Golden expectations passed (committed-only, zero faults); counts passed; the block renderer passed quote, override-word, section, defLink, and formula checks; accounting reported 28 rules and zero unaccounted items. Comparator accounting and boundary suites are not applicable because the block has no typed amount formulas. The full `lake build CaLaw` passed (96 jobs), including `CppSurvivorDeathEntitlement`.

## Findings

Of 224 fields, 151 are ok and 73 are wrong:

- **Conditions wrong x1:** `CPP-63-1` omits the trigger for its later-spouse deeming. The official text says “if following the death of his spouse of that or any subsequent remarriage a survivor’s pension would be payable to him if he applied for such a pension.” The conditions field instead lists the consequence that no pension is payable during remarriage.
- **Historical/non-operative source mismatch x72:** `CPP-63-3`, `CPP-63-4`, `CPP-63-5`, `CPP-63-6`, `CPP-63-7`, `CPP-63-7-1`, `CPP-63-8`, `CPP-63-9`, and `CPP-63-10` represent all eight fields as current law. Their text appears in the XML's “Related Provisions” material and is identified as “2016, c. 14, s. 63.” The operative Body/Section 63 at this consolidation has only subsections (1) and (2), with different remarriage content. These nine rules should not be represented as operative s. 63 entitlement rules.

The full per-field results, statutory anchors, gap calls, and verdict reasons are in the [raw verdict file](openai-codex-gpt-6-luna-2026-12-13.json). No rules were changed.

## Against prior runs

No verification run was recorded for this block. A separate blind reading independently found the `CPP-63-1` conditions omission and no other clear field defect. This run agrees on that defect and additionally identified the historical placement of s. 63(3)–(10) in the official XML.

## Not checked

- Case law.
- Guidance divergence.
- Provisions outside the closure.
- Versions after the pinned date.

The French version was read alongside English for the operative provisions; the statutory terms relevant to these findings agree in meaning.
