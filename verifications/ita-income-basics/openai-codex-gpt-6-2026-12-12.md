# Verification: ita-income-basics

- **Agent role:** independent lawyer agent; second-reading
- **Model family and version:** OpenAI Codex (GPT-6; exact deployment version not surfaced)
- **Date:** 2026-12-12
- **Source version:** Income Tax Act (I-3.3), lims pit-date 2026-06-18, src-data/laws-lois-xml snapshot 855cdfc, English and French
- **Statement hash:** stmt-8a9bf759
- **Scope:** all 84 rules and all 8 fields (672 fields)

## Mechanical layers

- Golden check: PASS, committed-only, 0 faults moved to table class.
- Counts check: PASS.
- Rules source check: PASS, 84 rules, 54 definitions, 28 override edges; quotes, override words and section checks pass.
- Accounting: not run; no block accounting-vars file exists.
- Comparator accounting: PASS, 2 typed formula rules, 0 unaccounted items.
- Boundary suite: PASS, 4 theorems over 2 formula rules; generated Lean boundary file compiled.
- `lake build CaLaw`: PASS, 84 jobs.

## Findings

The run recorded 64 non-`ok` field verdicts. Counts by field and verdict: `{"actor": {"contestable": 0, "missing": 0, "ok": 82, "wrong": 2}, "amounts": {"contestable": 0, "missing": 1, "ok": 83, "wrong": 0}, "conditions": {"contestable": 17, "missing": 2, "ok": 58, "wrong": 7}, "defLinks": {"contestable": 3, "missing": 1, "ok": 79, "wrong": 1}, "formula": {"contestable": 1, "missing": 0, "ok": 83, "wrong": 0}, "kind": {"contestable": 1, "missing": 0, "ok": 83, "wrong": 0}, "overrides": {"contestable": 4, "missing": 0, "ok": 80, "wrong": 0}, "statement": {"contestable": 19, "missing": 0, "ok": 60, "wrong": 5}}`.

Notable field findings include omissions in the s. 6(2) automobile standby charge calculation, the designated-individual branch of s. 56(6), and the student-relocation branch of the s. 62(1) typed formula. Full anchored reasons and per-rule bilingual notes are in the raw JSON.

## Disagreements with the prior run

Compared after this run was written with the 2026-12-10 Google Gemini verdict file: **156 field-level verdict differences**, chiefly different calls on earlier `missing` fields and additional identified omissions. The raw JSON lists every rule, field, and pair of verdicts. The prior run also recorded eight bilingual escalations; this run's bilingual notes do not settle those questions.

### Field-level differences

- ITA-248-ER — statement: this run **ok**, prior run **wrong**.
- ITA-248-ER — conditions: this run **wrong**, prior run **missing**.
- ITA-248-ER — defLinks: this run **ok**, prior run **contestable**.
- ITA-248-OFFICE — statement: this run **ok**, prior run **contestable**.
- ITA-7-7-SEC — statement: this run **ok**, prior run **contestable**.
- ITA-62-3-ME — statement: this run **ok**, prior run **contestable**.
- ITA-62-3-ME — conditions: this run **ok**, prior run **missing**.
- ITA-62-3-ME — overrides: this run **contestable**, prior run **missing**.
- ITA-63-3-ACCEA — amounts: this run **ok**, prior run **missing**.
- ITA-63-3-ACCEA — defLinks: this run **ok**, prior run **missing**.
- ITA-63-3-CCE — statement: this run **contestable**, prior run **wrong**.
- ITA-63-3-CCE — conditions: this run **contestable**, prior run **missing**.
- ITA-63-3-CCE — overrides: this run **ok**, prior run **missing**.
- ITA-63-3-CCE — defLinks: this run **ok**, prior run **missing**.
- ITA-63-3-EARN — defLinks: this run **ok**, prior run **missing**.
- ITA-63-3-ELIG — defLinks: this run **contestable**, prior run **ok**.
- ITA-63-3-PCCEA — amounts: this run **ok**, prior run **contestable**.
- ITA-63-3-PCCEA — formula: this run **ok**, prior run **missing**.
- ITA-63-3-PCCEA — defLinks: this run **ok**, prior run **missing**.
- ITA-63-3-SUPP — defLinks: this run **ok**, prior run **missing**.
- ITA-3 — statement: this run **contestable**, prior run **ok**.
- ITA-3 — formula: this run **ok**, prior run **contestable**.
- ITA-3 — defLinks: this run **contestable**, prior run **missing**.
- ITA-5-2 — actor: this run **ok**, prior run **contestable**.
- ITA-6-1A — statement: this run **contestable**, prior run **ok**.
- ITA-6-1A — conditions: this run **contestable**, prior run **missing**.
- ITA-6-1A — overrides: this run **ok**, prior run **missing**.
- ITA-6-1B — statement: this run **contestable**, prior run **wrong**.
- ITA-6-1B — conditions: this run **contestable**, prior run **wrong**.
- ITA-6-1B — amounts: this run **ok**, prior run **missing**.
- ITA-6-1B — overrides: this run **ok**, prior run **missing**.
- ITA-6-1D — overrides: this run **ok**, prior run **missing**.
- ITA-6-1E — statement: this run **contestable**, prior run **wrong**.
- ITA-6-1E — conditions: this run **contestable**, prior run **missing**.
- ITA-6-1E — formula: this run **ok**, prior run **missing**.
- ITA-6-1E — defLinks: this run **ok**, prior run **missing**.
- ITA-6-1E1 — overrides: this run **contestable**, prior run **ok**.
- ITA-6-1F — statement: this run **wrong**, prior run **contestable**.
- ITA-6-1F — formula: this run **ok**, prior run **missing**.
- ITA-6-1F — defLinks: this run **ok**, prior run **missing**.
- ITA-6-1G — defLinks: this run **ok**, prior run **contestable**.
- ITA-6-1I — conditions: this run **wrong**, prior run **ok**.
- ITA-6-1I — formula: this run **ok**, prior run **contestable**.
- ITA-6-1J — overrides: this run **ok**, prior run **missing**.
- ITA-6-1K — conditions: this run **ok**, prior run **wrong**.
- ITA-6-1K — formula: this run **ok**, prior run **missing**.
- ITA-6-1K — defLinks: this run **ok**, prior run **missing**.
- ITA-6-1L — defLinks: this run **ok**, prior run **missing**.
- ITA-6-2 — statement: this run **wrong**, prior run **missing**.
- ITA-6-2 — conditions: this run **contestable**, prior run **missing**.
- ITA-6-2 — amounts: this run **ok**, prior run **missing**.
- ITA-6-2 — defLinks: this run **wrong**, prior run **missing**.
- ITA-6-3 — statement: this run **contestable**, prior run **missing**.
- ITA-6-3 — conditions: this run **wrong**, prior run **missing**.
- ITA-6-3 — defLinks: this run **ok**, prior run **missing**.
- ITA-6-4 — conditions: this run **ok**, prior run **wrong**.
- ITA-6-4 — defLinks: this run **ok**, prior run **missing**.
- ITA-6-6 — statement: this run **contestable**, prior run **missing**.
- ITA-6-6 — conditions: this run **contestable**, prior run **missing**.
- ITA-6-6 — amounts: this run **ok**, prior run **missing**.
- ITA-6-6 — defLinks: this run **ok**, prior run **missing**.
- ITA-6-16 — actor: this run **ok**, prior run **contestable**.
- ITA-6-16 — statement: this run **contestable**, prior run **wrong**.
- ITA-6-16 — conditions: this run **wrong**, prior run **missing**.
- ITA-7-1 — actor: this run **ok**, prior run **contestable**.
- ITA-7-1 — statement: this run **contestable**, prior run **missing**.
- ITA-7-1 — conditions: this run **contestable**, prior run **wrong**.
- ITA-7-1 — overrides: this run **ok**, prior run **missing**.
- ITA-7-1.1 — statement: this run **contestable**, prior run **missing**.
- ITA-7-1.1 — conditions: this run **ok**, prior run **missing**.
- ITA-7-2 — conditions: this run **ok**, prior run **missing**.
- ITA-7-2 — overrides: this run **ok**, prior run **missing**.
- ITA-7-2 — defLinks: this run **ok**, prior run **wrong**.
- ITA-7-3 — actor: this run **ok**, prior run **wrong**.
- ITA-7-3 — conditions: this run **contestable**, prior run **ok**.
- ITA-7-3 — overrides: this run **ok**, prior run **missing**.
- ITA-7-5 — kind: this run **contestable**, prior run **ok**.
- ITA-7-5 — overrides: this run **contestable**, prior run **ok**.
- ITA-8-1B — conditions: this run **contestable**, prior run **missing**.
- ITA-8-1C — conditions: this run **wrong**, prior run **missing**.
- ITA-8-1C — formula: this run **ok**, prior run **contestable**.
- ITA-8-1C — defLinks: this run **ok**, prior run **missing**.
- ITA-8-1F — statement: this run **contestable**, prior run **wrong**.
- ITA-8-1F — conditions: this run **wrong**, prior run **missing**.
- ITA-8-1F — overrides: this run **ok**, prior run **missing**.
- ITA-8-1F — defLinks: this run **ok**, prior run **missing**.
- ITA-8-1H — defLinks: this run **ok**, prior run **missing**.
- ITA-8-1H1 — statement: this run **contestable**, prior run **ok**.
- ITA-8-1H1 — defLinks: this run **ok**, prior run **missing**.
- ITA-8-1I — defLinks: this run **ok**, prior run **missing**.
- ITA-8-1J — conditions: this run **ok**, prior run **missing**.
- ITA-8-1J — defLinks: this run **ok**, prior run **missing**.
- ITA-8-1S — statement: this run **ok**, prior run **contestable**.
- ITA-8-1S — conditions: this run **contestable**, prior run **ok**.
- ITA-8-1S — formula: this run **ok**, prior run **missing**.
- ITA-8-1S — defLinks: this run **ok**, prior run **missing**.
- ITA-8-1T — formula: this run **ok**, prior run **missing**.
- ITA-8-2 — statement: this run **ok**, prior run **contestable**.
- ITA-8-10 — overrides: this run **contestable**, prior run **missing**.
- ITA-8-13 — actor: this run **ok**, prior run **contestable**.
- ITA-8-13 — statement: this run **ok**, prior run **missing**.
- ITA-8-13 — conditions: this run **contestable**, prior run **missing**.
- ITA-8-13 — overrides: this run **ok**, prior run **missing**.
- ITA-8-13 — defLinks: this run **ok**, prior run **missing**.
- ITA-56-1A — statement: this run **contestable**, prior run **wrong**.
- ITA-56-1A — conditions: this run **ok**, prior run **missing**.
- ITA-56-1A — overrides: this run **ok**, prior run **missing**.
- ITA-56-1A1 — actor: this run **wrong**, prior run **ok**.
- ITA-56-1B — formula: this run **ok**, prior run **contestable**.
- ITA-56-1N — formula: this run **ok**, prior run **missing**.
- ITA-56-1N — defLinks: this run **ok**, prior run **missing**.
- ITA-56-1O — statement: this run **ok**, prior run **contestable**.
- ITA-56-1O — conditions: this run **ok**, prior run **missing**.
- ITA-56-1O — formula: this run **ok**, prior run **missing**.
- ITA-56-1R — conditions: this run **contestable**, prior run **ok**.
- ITA-56-1R — defLinks: this run **ok**, prior run **missing**.
- ITA-56-1U — statement: this run **contestable**, prior run **missing**.
- ITA-56-1U — conditions: this run **ok**, prior run **wrong**.
- ITA-56-1X — defLinks: this run **ok**, prior run **missing**.
- ITA-56-2 — actor: this run **wrong**, prior run **ok**.
- ITA-56-2 — conditions: this run **ok**, prior run **missing**.
- ITA-56-4 — statement: this run **ok**, prior run **missing**.
- ITA-56-4 — conditions: this run **ok**, prior run **missing**.
- ITA-56-6 — statement: this run **ok**, prior run **missing**.
- ITA-56-6 — conditions: this run **missing**, prior run **wrong**.
- ITA-60-A — conditions: this run **ok**, prior run **missing**.
- ITA-60-B — conditions: this run **ok**, prior run **missing**.
- ITA-60-B — formula: this run **ok**, prior run **missing**.
- ITA-60-J — statement: this run **ok**, prior run **missing**.
- ITA-60-J — conditions: this run **ok**, prior run **missing**.
- ITA-60-L — statement: this run **contestable**, prior run **wrong**.
- ITA-60-L — conditions: this run **contestable**, prior run **missing**.
- ITA-60-L — amounts: this run **ok**, prior run **contestable**.
- ITA-60-N — conditions: this run **contestable**, prior run **ok**.
- ITA-60-O — statement: this run **contestable**, prior run **wrong**.
- ITA-60-O — conditions: this run **contestable**, prior run **missing**.
- ITA-62-1 — formula: this run **contestable**, prior run **ok**.
- ITA-62-1 — defLinks: this run **ok**, prior run **missing**.
- ITA-62-2 — overrides: this run **ok**, prior run **missing**.
- ITA-62-2 — defLinks: this run **ok**, prior run **contestable**.
- ITA-63-1 — statement: this run **ok**, prior run **contestable**.
- ITA-63-1 — conditions: this run **contestable**, prior run **missing**.
- ITA-63-2 — kind: this run **ok**, prior run **contestable**.
- ITA-63-2 — statement: this run **contestable**, prior run **wrong**.
- ITA-63-2 — conditions: this run **contestable**, prior run **missing**.
- ITA-63-2 — amounts: this run **ok**, prior run **missing**.
- ITA-63-2 — formula: this run **ok**, prior run **missing**.
- ITA-63-2 — overrides: this run **ok**, prior run **missing**.
- ITA-63-2 — defLinks: this run **ok**, prior run **missing**.
- ITA-63-2.2 — statement: this run **ok**, prior run **wrong**.
- ITA-63-2.2 — conditions: this run **ok**, prior run **missing**.
- ITA-63-2.2 — overrides: this run **ok**, prior run **missing**.
- ITA-63-4 — statement: this run **ok**, prior run **wrong**.
- ITA-63-4 — conditions: this run **ok**, prior run **missing**.
- ITA-63-4 — overrides: this run **ok**, prior run **missing**.
- ITA-63-4 — defLinks: this run **contestable**, prior run **ok**.

### Bilingual issues retained for adjudication

- ITA-248-ER: English/French divergence previously escalated; resolution remains open.
- ITA-248-OFFICE: English/French divergence previously escalated; resolution remains open.
- ITA-63-3-CCE: English/French divergence previously escalated; resolution remains open.
- ITA-8-1H: English/French divergence previously escalated; resolution remains open.
- ITA-8-1H1: English/French divergence previously escalated; resolution remains open.
- ITA-56-1U: English/French divergence previously escalated; resolution remains open.
- ITA-60-J: English/French divergence previously escalated; resolution remains open.
- ITA-63-4: English/French divergence previously escalated; resolution remains open.

Shared-meaning divergences identified previously and not reproduced in this run: ITA-63-3-EARN, ITA-6-1H, ITA-6-2, ITA-8-13, ITA-56-1N, ITA-56-1O, ITA-60-L, ITA-63-1, ITA-63-2.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The provisions reviewed include ITA employee stock-option rules in s. 7. This block does not encode a CBCA or provincial Securities Act rule; those intersections were outside the closure. No rules were changed.
