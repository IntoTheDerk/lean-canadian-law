# Verification: cc-conjugal-marriage

- **Layer:** cross-family-judge. The block entry on `upstream/main` records the second-reading readers as Anthropic Claude `claude-opus-5-5`, explicitly the same family as the drafter; this run is OpenAI Codex.
- **Role / model family and version:** independent cross-family lawyer agent, OpenAI Codex (`gpt-6-luna` runner).
- **Date:** 2026-12-12.
- **Source version:** Criminal Code (C-46), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; English and French; `lims:pit-date` 2026-07-18, `lims:current-date` 2026-07-21, consolidation dated 2026-07-22.
- **Statement hash / claim:** `stmt-fc509f1b`, claim issue #915 (the parent `cc-offences-person` brief hash; this sub-block has no separate brief).
- **Scope:** all 23 rules and all eight fields (184 field judgments) in ss. 290–295. Reviewed English and French text, definitions and override closure, golden theorems, rule shape, and error-pattern library.

## Mechanical layers

- `check_golden.py --committed-only`: PASS, 0 faults.
- `check_counts.py`: PASS.
- `accounting.py`: 23 rules, 0 unaccounted items.
- `comparators.py` (English and French): 0 formula rules, 0 unaccounted items.
- Boundary suite: not applicable; the block has no typed formulas.
- `lake build CaLaw`: PASS, 88 jobs.

## Findings

Five wrong fields:

- `kind` on `CC-290-1-a-i`, `CC-290-1-a-ii`, `CC-290-1-a-iii`, and `CC-290-1-b`: each is a criminal prohibition, not a definition. The official text begins “Every one commits bigamy who”.
- `actor` on those same four rules: the liable person is the actor, not “the Act”; the same operative phrase identifies the person.
- `actor` on `CC-291-1`: the subject is “Every person who commits bigamy”, not “a court sentencing a person”.

Nine contestable fields:

- `kind` on `CC-290-3`, `CC-290-4`, `CC-290-5`, `CC-291-2`, and `CC-293-2-EVID`. Their text describes, respectively, an exclusion of a defence (“it is not a defence”), a deeming/presumption (“shall … be deemed to be valid”), a legal effect (“No act or omission … invalidates a marriage”), and evidence rules (“is evidence”; “no averment or proof … is necessary”). The block uses the definition kind by convention because the taxonomy has no direct kind for these provisions; the classification remains contestable.
- `defLinks` on `CC-290-1-a-i`, `CC-290-1-a-ii`, `CC-290-1-a-iii`, and `CC-290-5`: each statement expressly relies on s. 214 “form of marriage”, but the field has no link to `CC-214-FOM` in the related `cc-duties-negligence` block. This is recorded as a gap because that target is outside this slice’s encoded definitions.

No missing fields. The remaining fields were judged ok rule by rule; each rule-specific reason is in the raw JSON. No typed formula or amount field is used; statutory imprisonment maxima are carried in prose statements.

## Against prior runs

The prior same-family rounds recorded 0 wrong and 7 defensible, then 0 wrong and 2 defensible on the re-read subset. This cross-family pass independently identifies five wrong fields and nine contestable fields as listed above. The registry's prior summaries do not map their defensible counts to individual fields, so exact item-by-item alignment cannot be established from the recorded artifacts.

## Not checked

- Case law.
- Guidance divergence.
- Provisions outside the closure.
- Versions after the pinned date.

French version was checked; no scope inversion was found in the bilingual provisions reviewed.

## Evidence

- Raw verdicts: [openai-codex-2026-12-12.json](openai-codex-2026-12-12.json).
- Verification run and registry entry are verification-only; no rule data or generated files were changed.
