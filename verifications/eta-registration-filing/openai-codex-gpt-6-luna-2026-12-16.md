# Layer 5 adversarial review: ETA registration, returns and remittance

- **Block:** `eta-registration-filing`
- **Layer:** adversarial (Layer 5)
- **Reviewer of record:** lawyer agent, OpenAI Codex GPT-6-Luna
- **Date:** 2026-12-16
- **Source version:** Excise Tax Act (E-15), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; consolidation 2026-10-29, EN SHA-256 `a7177f17c66f30b37dc47c9bc38f672540840dd3fb86714b90cecaf49c9fbbac`, FR SHA-256 `442c23e426c2eba8989870e11078136c0960f623043de1c950cb065cbe192c61`.
- **Scope:** adversarial and EN/FR parity screening across the generated 172-rule block, with detailed verdicts for the five rules below. The registry notes 171 rules; the generated rules JSON and generator both report 172.

## Mechanical checks

- Golden corpus: passed; no faults moved to the table class.
- Counts: passed.
- Block generator: all quote, override-word, and section checks passed.
- Accounting: 121 unaccounted flags over 172 rules (113 D1, 7 T1, 1 T3, 0 N1). These are scan flags, not adjudicated omissions; the registry previously describes the known classes of false positives.
- Comparator scan: 15 typed formula rules, no unaccounted items in EN or FR. This differs from the registry note’s prior three flags.
- Boundary generator: 30 theorems over 15 typed formula rules. Lean evaluation and the single full build did not complete: the LeanLawBar serialized build slot remained occupied by another checkout. No kernel result is claimed.

## Findings

Five rules have confirmed non-ok verdicts:

- **RF-123-RES-COMPLEX — statement and conditions wrong (pattern 83).** The English and French definitions distinguish the land area reasonably necessary for use from the proportion of subjacent land; they also distinguish additions for buildings under (a) from those for premises under (b)(i) in (c)(i) and (c)(ii). The encoding compresses these into grouped “subjacent/contiguous land” and common-area descriptions, losing those distinct tests and attributions. It also abbreviates the conjunction in paragraph (b): EN requires both a separate parcel and a residential unit; FR sets out the parallel two-limb structure.
- **RF-225-5 — conditions wrong (patterns 32/45).** `conditions` is empty although both versions condition the no-ITC rule on an exempt sale and on filing the return on or after transfer. The statement’s paraphrase does not fill the structured conditions field.
- **RF-247-2 — conditions wrong (patterns 31/45).** `conditions` is empty despite the non-charity gate and the $6,000,000 fiscal-quarter and fiscal-year threshold triggers in both languages.
- **RF-248-2 — conditions wrong (patterns 31/45).** `conditions` is empty despite the non-charity gate and the $1,500,000 second/third-quarter and fiscal-year triggers in both languages.
- **RF-238-3B — quote transcription error.** The encoded quote has “as or on an account of tax”; the EN text reads “as or on account of tax”. The FR text reads “au titre de la taxe prévue à la section II”. This quote error is separately reported because `quote` is checked mechanically and is not one of the eight semantic verdict slots.

The full evidence and the eight semantic field verdicts for each affected rule are in the JSON artifact.

No clear silent EN/FR divergence was identified in the provisions screened. I rejected an initial concern about RF-245-2: its typed condition applies the no-s.246/no-s.247-election gate to the listed-financial-institution branch as well.

No CBCA or provincial Securities Act intersection was identified in this block.

## Against prior runs

The registry contains one prior second-reading record, Anthropic Claude Fable 5.2 (2026-12-10), whose summary says its identified defects were fixed. No prior raw verification file exists in this checkout, so no field-by-field disagreement with that run can be established. These findings are new to the registry record.

## Not checked

- Case law.
- CRA guidance divergence.
- Provisions and regulations outside the block closure, including statutory applicability instruments and SLFI regulations.
- Versions after the pinned 2026-10-29 consolidation.
- Lean kernel/full build: the shared serialized build slot was occupied; no result is claimed.

## Record

- Raw verdict file: `verifications/eta-registration-filing/openai-codex-gpt-6-luna-2026-12-16.json`.
- Registry entry updated with this run.
- This verification PR adds verdict artifacts and registry metadata only; it does not change rule data or Lean rule files.
