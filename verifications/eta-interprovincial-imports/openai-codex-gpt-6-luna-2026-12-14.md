# Verification: eta-interprovincial-imports

- **Role:** Independent cross-family lawyer agent, Layer 4
- **Model family/version:** OpenAI Codex, GPT-6 Luna runner
- **Date:** 2026-12-14
- **Drafter family:** Anthropic Claude, recorded in the block notes on `upstream/main` as the family of the same-family second reading
- **Same family as drafter:** No
- **Statement hash:** `stmt-055733fc` (verify in `docs/rules-blocks.json`)
- **Source version:** Excise Tax Act (E-15), consolidation 2026-10-29 (`lims:pit-date 2026-10-29`), English and French XML

## Scope and checks

Reviewed all 31 rules and all eight fields per rule (248 fields), with an English/French comparison for each provision. The packet set contains the draft records, bilingual text, definition closure and named gaps, override neighbourhoods, golden cases, and the versioned error-pattern-library reference.

- `check_golden.py --committed-only`: passed.
- `check_counts.py`: passed.
- `accounting.py`: six documented false positives on pension deemings in ss. 220.05(3.1) and 220.08(3.1).
- `comparators.py`: two documented C3 flags on IPI-220.09-3 (EN/FR), where the deduction is limited by the statute to all or part of tax payable.
- Boundary suite: six generated theorems over three typed-formula rules; compiled successfully. The suite has no literal thresholds or comparator nodes, so it checks only all-zero and all-rich inputs.
- `lake env lean` on the slice and `lake build CaLaw`: passed (127 jobs).

## Findings

17 non-ok fields: 8 wrong, 5 missing, and 4 contestable.

- **Kind:** 6 wrong (220.02, 220.03, 220.05(4), 220.06(4), 220.07(5), 220.08(4)); 1 contestable (220.09(2)). The deeming provisions are encoded as application gates; the four offshore provisions say the tax subsection “does not apply ... unless/only if,” which fixes when it applies and fits `applicationGate`.
- **Actor:** 2 wrong (220.09(2), 220.09(4)); the statutory subject is “the person,” not “the Act.”
- **Statement:** 2 contestable bilingual scope points: 220.03’s English time anchors (“at any time” / “at that time”) have no express French counterpart; 220.06(1) B(b) says “prescribed manner” in English but attributes the manner to the Minister in French.
- **Conditions:** 3 missing: 220.06(1) omits the paragraph (a) arm’s-length sale prerequisite from conditions; 220.09(2) and (4) leave the statutory trigger conditions empty.
- **Overrides:** 1 missing (220.09(4), exception to the 220.09(1) filing duty); 1 contestable (220.06(1), edge quotes “notwithstanding paragraph (a)” but targets the whole subsection).
- **Definition links:** 1 missing: 220.07(1) relies on the value rule in 220.07(3), but carries no link to it.

Bilingual comparison found shared-meaning differences at 220.02 (French passive phrasing still identifies the other person as the deemed bringer) and 220.07(1) (French makes the import-time customs-duty qualifier express). I escalated the unresolved 220.03 and 220.06(1) divergences. French 220.09(2) reverses the order of the return relief and payment proviso but retains both outcomes.

## Against prior runs

- The 2026-12-13 same-family second reading and 2026-12-14 Gemini run both identified the missing 220.09(4) override and the kind/actor concern in 220.09(2).
- This run adds the six kind findings, the 220.06(1) arm’s-length condition, the 220.07(1) definition link, and actor/condition findings at 220.09(4).
- Gemini resolved the 220.03 and 220.06(1) language differences; this run escalates both. The 2026-12-13 run described 220.06(1) B(b) as a shared delegated valuation meaning; this run records the explicit Minister wording difference for adjudication.

## Gap calls and not checked

Gap calls: external ETA definitions and provincial tax statutes; Schedules VII and X; Customs Act s. 32; ETA ss. 172.1, 212, 212.1, 215, 225.1, 234(3), and 238; and regulations prescribing taxes, amounts, values, manners, property, or circumstances. These limits affect the calculations and exclusions in the affected provisions.

Mandatory not-checked menu:

- French version: checked in full at the operative-provision level.
- Case law: not checked; bilingual escalations require adjudication.
- Guidance divergence: no CRA guidance consulted.
- Provisions outside the closure: listed above; not independently reviewed beyond cited text in the packet.
- Versions after the pinned date: not checked.

No CBCA or Securities Act intersection was identified in this federal GST/HST block.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-14.json](openai-codex-gpt-6-luna-2026-12-14.json)
- Packets: [openai-codex-gpt-6-luna-2026-12-14-packets.json](openai-codex-gpt-6-luna-2026-12-14-packets.json)
