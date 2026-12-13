# cpp-survivor-death-entitlement: cross-family-judge run, 2026-12-13

- **Block:** `cpp-survivor-death-entitlement` (Canada Pension Plan (C-8))
- **Judge:** @muzammilrahimi (Anthropic Claude Fable 5.2, independent blind bilingual cross-family judge)
- **Layer:** `cross-family-judge` — The block's registry entry on main explicitly records 'same model family as the drafter, Grok'; this judge is Anthropic Claude Fable 5.2 (different family).
- **Date:** 2026-12-13
- **Source version:** Canada Pension Plan (C-8), C-8.xml, English and French, lims:pit-date 2024-12-17, lims:current-date 2026-10-19, src-data/laws-lois-xml
- **Scope:** 28 of 28 rules, 224 of 224 fields (all 8 fields per rule), English and French bilingual pass on all 28 rules (checkout `d876e6a`).
- **Raw verdicts:** `anthropic-claude-fable-5-2-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 216 |
| wrong | 0 |
| missing | 1 |
| contestable | 7 |

Rules right on all 8 fields: **21 of 28**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 2 contestable; actor: 2 contestable; amounts: 1 missing, 1 contestable; formula: 2 contestable.

Bilingual pass (28 rules): **21** agree, **7** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **11**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CPP-44-3` | `amounts` | `missing` | The fraction 1/3 is a statutory amount with comparator 'at least' and is representable as [label,1,3], but is not listed; only 3, 10 and 65 are. The statement discloses the one-third count is inside an opaque status, but the amounts accounting is still incomplete. |
| `CPP-44p1-4` | `kind` | `contestable` | Carried as definition (deeming convention), but the provision also imposes a mandatory recovery duty on the Minister and creates a Crown debt. One record hides the duty limb; a split (deeming + duty) or kind duty is at least as defensible. |
| `CPP-44p1-4` | `actor` | `contestable` | Actor 'the Act' fits the deeming limb only; the operative recovery norm is borne by the Minister (FR 'le ministre doit recouvrer ces montants'). |
| `CPP-63-1` | `actor` | `contestable` | The other non-payability rules in the slice (44.1(1), 44.2, 63(6), 63(7)) carry actor 'the Minister'. Here the actor is the claimant. Defensible (the person bears the disability and the deeming) but inconsistent within the slice. |
| `CPP-63-3` | `formula` | `contestable` | A greater-of two named amounts is expressible in the typed Expr (greater over two variables). It is left in prose, disclosed in the statement. Acceptable as marked debt, but new blocks that compute amounts are meant to use the typed form. |
| `CPP-63-6` | `formula` | `contestable` | Greatest-of is expressible with the typed greater operation; left in prose and disclosed. Same marked debt as 63(3). |
| `CPP-63-7` | `amounts` | `contestable` | The provision has two one-year figures with different comparators: death 'within one year' after marriage, and expectation of surviving 'at least one year'. Only the first is listed. |
| `CPP-63p1-3` | `kind` | `contestable` | Carried as definition/the Act (commencement computation). But the text makes a pension payable on Ministerial approval, and the parallel 63(4) ('shall thereupon become payable') is encoded as duty/the Minister. Either reading is defensible; the slice is not consistent. |

## Bilingual escalations

None.

## Gap calls

- Block scope vs coverage: s. 44(1)(a),(b),(e),(g),(h), 44(2), 44(2.1), 44(2.2), 44(4) and 44(5) are in section 44 of the packet but carry no rule here. The statements say they belong to other blocks (retirement, disability); that cannot be confirmed from the packet.
- Kind 'applicationGate' is used on 7 rules (44.1(5), 44.1(8), 63(7.1), 63(8), 63(9), 63(10), 63.1(1)). docs/rule-shape.md lists seven kinds, says the gate kind does not exist yet and that a gate is carried as 'definition' with a subjectTo edge on the gate provision. The legal characterisation as a gate is right in every case, so those kind fields are marked ok; whether the kind and the 'exception' edges are permitted by the current contract needs a check against the Lean core, which I did not run.
- Fields 'amounts' and 'defLinks' and the 'typed BenefitCond' named in every statement are not described in docs/rule-shape.md. I judged amounts as a list of [label, numerator, denominator] and defLinks as in-slice definition links. The typed BenefitCond is not in the packet, so the executable conditions are unjudged.
- Definitions used but not in the slice, all named in statements as gaps and not checkable here: survivor, survivor with dependent children, orphan, disabled (s. 42); contributor, base contributions, contributory period (s. 49), basic exemption, base unadjusted pensionable earnings; division under ss. 55 to 55.3; s. 58 amounts; s. 59; s. 60(1); s. 66; s. 71; provincial pension plan (cited as CPP-3-PPP but absent from defLinks of CPP-63-6); prescribed person (Regulations); Criminal Code ss. 231 and 731(1)(a).
- CPP-44-3: the one-third fraction is absent from amounts, and the one-third test, its post-65 exclusion and the three-year floor sit inside an opaque status rather than a typed computation.
- CPP-44p1-2: the 'required time period' (FR 'délai prescrit') is not defined in the Act; it is the Criminal Code recommencement period for stayed proceedings. Named as a gap in the statement; correct.
- CPP-44p1-4: the Minister's mandatory recovery duty and the s. 66 Crown debt are folded into a definition-kind rule with actor 'the Act'.
- CPP-63-3 and CPP-63-6: greater-of and greatest-of computations stay in prose though the typed Expr has a greater operation.
- CPP-63-1 states that the s. 2 definition of 'spouse' is repealed, and CPP-63-5 states the basic amount is s. 45(1). Neither can be verified from the five sections in the packet.
- ss. 63(8), 63(9) and 63.1 turn on 'the coming into force of section 63.1'. The date is not in the packet text and is not recorded in any rule; every transitional gate depends on it.
- Quotes use straight apostrophes where the packet section text uses typographic ones (for example in the possessive of survivor). I did not run the substring checker; if it does not normalise apostrophes, quotes in 44(1)(d), 44(1)(f), 44(3), 44.1, 44.2, 63 and 63.1 would fail it.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 0): `accounting: 28 rules, 0 unaccounted items`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2024-12-17)
