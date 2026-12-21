# Layer 5 adversarial and bilingual verification: Dangerous offenders

- **Block:** `cc-dangerous-offenders`
- **Agent role:** Layer 5 adversarial and bilingual EN/FR parity reviewer
- **Model family and version:** OpenAI Codex GPT-6 Luna
- **Date:** 2026-12-20
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 English and French, PIT 2026-07-18 (current-to 2026-07-21)
- **Scope:** All 75 rules and eight rule fields; full bilingual reading of the provisions and all applicable patterns from `docs/error-patterns.md`.

## Findings

One confirmed conditions defect and one contestable bilingual condition remain. In CC-753-1-B, French s. 753(1)(b) expressly says “conduite antérieure dans le domaine sexuel”; the condition omits the prior-conduct qualification. The adjudicated shared meaning is prior sexual conduct, including conduct involved in the offence.

For CC-753.1-2-B-II, English s. 753.1(2)(b)(ii) says “in the future through similar offences”; French says “à l’avenir ... de ce fait” and specifies prior sexual conduct. On the quoted evidence, future harm resulting from prior sexual conduct is common ground, but whether “similar offences” is also required remains contestable. Keep this as a published contestable point rather than selecting one version silently.

An isolated independent statutory reading found the same two issues. A separate quoted-evidence adjudication confirmed the first finding and retained the second as contestable.

## Mechanical checks

- `python3 tools/check_golden.py`: passed.
- `python3 tools/check_counts.py`: passed.
- `python3 contributions/cc-dangerous-offenders/check.py`: passed; 75-rule rejudgment and six golden cases.
- `tools/accounting.py`: 15 flags, all considered individually; no further substantive defect established.
- `tools/comparators.py`: 0 formula rules, 0 unaccounted items; comparator accounting is not applicable to this prose-formula block.
- Boundary suites and combination properties: not applicable because this block has no typed formulas.
- `lake build CaLaw`: passed (278 jobs).

## Against prior run

The sole prior registry run is Google Gemini 4 Neon, Layer 4, 2026-12-20. It marked both affected conditions `ok`, noting but accepting the language differences. This run finds CC-753-1-B's omitted prior-conduct qualification wrong and CC-753.1-2-B-II contestable on whether “similar offences” is part of the shared meaning.

## Applicability and limits

The source pair is the pinned C-46 XML pair with SHA-256 digests recorded in the raw JSON. Section 756 is repealed and not treated as operative. The 752.01 rules' July 18, 2026 offence-date condition was checked as represented in the block; this run did not independently establish the amending Act commencement instrument or saved-transition applications.

Not checked: case law; guidance divergence; provisions outside the closure; versions after the pinned date. No CBCA or provincial Securities Act intersection was identified.

**Raw verdict file:** `verifications/cc-dangerous-offenders/openai-codex-gpt-6-luna-2026-12-20.json`.
