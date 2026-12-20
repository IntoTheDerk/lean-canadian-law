# Adversarial bilingual verification: cpp-admin-finance

- **Agent role:** independent lawyer agent; Layer 5 adversarial re-reading and bilingual parity pass
- **Model family and version:** OpenAI Codex, GPT-6 Luna (`gpt-6-luna`)
- **Date:** 2026-12-15
- **Jurisdiction:** Federal (Canada)
- **Source version:** Canada Pension Plan (C-8), Justice Canada EN/FR XML; pit date 2024-12-17; current date 2026-10-19; baseline `855cdfc65207a6906c414e09a77d7f93267c5356`. XML SHA-256: EN `8cf4d4049fa0dd74a9b372a4f89d59bcb59b9fd0318caf12e52f93614395f5b6`; FR `fd33e1764d74cfb9abbf45576529d8e69f78078602bba20eabaab758fddbdcdd`.
- **Scope:** all 26 rules and all eight fields (208 field verdicts), against both full English and French subsections.

## Findings

- **13 wrong, 1 contestable, 0 missing.** Twelve statement defects are internal review commentary embedded in operative prose (pattern 95). These occur in CPP-108.1-1/2/3, CPP-108.3-1/2/3, CPP-110-1/2, CPP-111.1-1, CPP-113-1/1.1/3. In addition, CPP-108.1-3 and CPP-108.3-3 misattach the Treasury payment phrase to the balance that earns interest. CPP-113-1 also combines paragraph (a)'s cessation effect with paragraph (b)'s payment duty; its actor and statement do not represent both effects separately (patterns 39/93).
- **Bilingual shared meaning:** CPP-113-1(b) differs on sequencing. English says provincial securities transfer “in the first instance” and Canada securities “in the second instance.” French says “d’une part ... et, d’autre part,” naming both classes without an express order. The shared wording supports transfers of both classes as needed, but the supplied texts do not establish the English priority. This remains contestable pending context or case-law evidence.
- **Formula warning adjudication:** comparator accounting emitted four C3 warnings (two rules in two languages) because the text lacks an explicit nil-floor phrase for the s.108.1(1) and s.108.3(1) excesses. “Amounts ... that exceed the immediate obligations” and French “solde créditeur ... qui excède les obligations immédiates” define the positive excess as the transferred amount; I found no formula defect.

## Mechanical checks

- Golden corpus and counts: passed.
- Accounting: English and French each report 26 rules, 0 unaccounted items.
- Comparator accounting: 5 typed formula rules; 4 C3 warnings described above.
- Boundary generator: emitted 10 theorems for 5 formula rules, but its output references `rule_*` identifiers while the slice defines `r_*`. A temporary name substitution allowed all 10 theorems to typecheck; the unmodified output did not. Registry status is therefore `suite-generated`, not `suite-passing`.
- `lake build CaLaw`: completed successfully (150 jobs).

## Prior run comparison

The registry records one Google Gemini 4 Neon same-family second reading, dated 2026-12-15, with 3 issues resolved before merge. No prior raw report file was present in this worktree. This run is cross-family to the recorded Google drafter; there were no prior disagreements to adjudicate.

## Pattern coverage

Patterns 1–12 concern structural-layer checks and do not govern these rule-field judgments. I screened every rules-layer entry, patterns 13–95, against all 26 provisions and both language versions. Matches are listed above; I identified no further matches. The block concerns CPP finance and does not itself encode ITA, ETA, BIA or Criminal Code rules. The s.113 securities transfers intersect the Canada Pension Plan Investment Board Act; provincial opting-out conditions also refer to provincial law.

## Not checked

- Case law or context that could resolve the s.113(1)(b) sequence question.
- Administrative guidance divergence.
- Provisions outside this block's closure, including CPPIB Act, DESDA, CPP provisions and regulations named as dependencies.
- Versions after the pinned 2024-12-17 pit-date snapshot.

Raw verdicts: [JSON report](openai-codex-gpt-6-luna-2026-12-15.json).
