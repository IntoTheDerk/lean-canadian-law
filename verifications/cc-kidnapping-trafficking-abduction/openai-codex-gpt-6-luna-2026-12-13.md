# cc-kidnapping-trafficking-abduction: second-reading run, 2026-12-13

- **Reviewer of record:** independent lawyer agent, OpenAI Codex (GPT-6 Luna)
- **Layer:** `second-reading`. The block entry on `upstream/main` does not record the drafter's model family, so the layer rule requires second-reading.
- **Same family as drafter:** not determinable from the block entry on main.
- **Source version:** Criminal Code (C-46), English and French; lims point-in-time date 2026-07-18, current date 2026-07-21; Justice Canada laws-lois-xml snapshot `855cdfc65207a6906c414e09a77d7f93267c5356` (2026-11-16), files `eng/acts/C-46.xml` and `fra/lois/C-46.xml`.
- **Claim / statement hash:** issue #963; `stmt-fc509f1b` (recorded in `docs/rules-blocks.json`).
- **Scope:** all 40 rules, all 320 fields, and the EN/FR text for all 40 rules.

## Result

| Verdict | Fields |
|---|---:|
| ok | 306 |
| wrong | 4 |
| missing | 4 |
| contestable | 6 |

Findings by field: actor wrong ×4; conditions missing ×2 and contestable ×4; defLinks missing ×2; statement contestable ×2. No amount, formula, or override field defects were found. The raw JSON has the per-rule rationales and gap calls.

Error-pattern 46 was added to record the actor mismatch found here.

The four actor findings are the penalty rules `CC-279-1.1-a`, `CC-279-1.1-a.1`, `CC-279-1.1-a.2`, and `CC-279-1.1-b`: the statutory person liable is “Every person who commits an offence under subsection (1) ... liable to imprisonment”, while the encoded actor is the sentencing court.

Two condition fields omit statutory scope language: `CC-283-1` omits “whether or not there is an order referred to in subsection 282(1) in respect of the child”; `CC-286` leaves conditions empty although the rule applies “in proceedings in respect of an offence under sections 280 to 283”. Two defLinks fields omit the interpretive rules expressly governing the rule: s. 279(1.3) says “For the purposes of subsection (1.2)”, and s. 279.1(2.2) governs s. 279.1(2.1).

Four bilingual issues remain escalated: the exact ten-year cutoff in ss. 279(1.2) and 279.1(2.1) (English “if 10 years have elapsed”; French “de plus de dix ans”); the recipient and threat alternatives in s. 279.1(1) (English “other than the hostage” and “causes any person to receive a threat” are absent in French); and s. 284 (English “young person” and “lawful possession” versus the French under-fourteen phrasing and omission of lawful possession). The EN/FR differences in ss. 279.03(1)–(2) and 281 were reviewed as shared meaning in their statutory context.

The sentence maxima in prose rules are carried in their statements, consistent with `docs/rule-shape.md`; the block's notes list the fixed amounts carried in `amounts` as minimum terms and the recidivism lapse. The `amounts` flags in the prior cross-family run for those prose maxima and age cutoffs were therefore not counted as defects here. The block's s. 279.01(3) accounting flag is a rebuttable presumption, not an override, as recorded in its notes. The two guardian flags are outside s. 280(2)'s stated scope.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed; 0 faults.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/rules_cc-kidnapping-trafficking-abduction.py --check`: 40 rules; 10 override edges (8 encoded, 2 unencoded); 23 defLinks; quote, override-word, section, and defLink checks passed.
- `python3 tools/accounting.py --rules results/cc-kidnapping-trafficking-abduction-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: 3 flags; all match the three items already adjudicated in the block notes.
- Comparator accounting, boundary suite, and properties: not applicable (0 typed formulas).
- `rg` scan for `sorry` / `native_decide` in `CaLaw` and `Rules`: clean.
- Targeted slice check and one full `lake build CaLaw` were invoked through the LeanLawBar shim. They were still queued for the single build slot when this record was assembled; result pending.

## Disagreements with earlier runs

Compared with Google Gemini 4 Neon’s 2026-12-13 cross-family run:

- **Actor:** its four penalty actors were contestable; this run finds them wrong because the statutory liability is on the offender.
- **Amounts:** this run does not adopt the maximum-term and age-threshold omissions as `amounts` defects; the prose statements/conditions carry those figures under the rule-shape contract and the block’s fixed-amount convention.
- **s. 279.01(3) override:** this run agrees with the block's adjudication that the rebuttable-presumption wording is not an override edge.
- **Definition links:** this run agrees that ss. 279(1.3) and 279.1(2.2) are missing from the respective defLinks fields.
- **s. 286 kind:** this run accepts the block's recorded definition convention for no-defence rules; it finds the separate conditions scope field missing.
- **Conditions:** this run finds the order-independence condition in s. 283(1) missing and also finds the proceeding-scope condition in s. 286 missing.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

French was checked for every rule. No human sign-off or credential is recorded.
