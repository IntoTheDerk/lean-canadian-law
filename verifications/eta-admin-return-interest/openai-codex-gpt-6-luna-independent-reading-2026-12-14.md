# Verification: eta-admin-return-interest

- **Reviewer of record:** Independent lawyer agent, second reading; OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-14
- **Layer:** second-reading. `upstream/main` does not record the drafter model family.
- **Statement hash:** `stmt-4f0fd5bf`
- **Source:** Excise Tax Act (E-15), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; EN+FR; consolidation 2026-10-30 (`lims:pit-date 2026-10-29`).
- **Scope:** 22/22 rules; 176/176 fields; English and French statutory text read rule by rule.

## Findings

- `ETA-279-A.actor`: contestable. The non-individual maker may bear the duty to ensure signature; the authorized individual is the person who signs. The provision says “shall be signed on behalf of the person by an individual duly authorized to do so.”
- `ETA-279-A.overrides`: missing. The text excludes “a return (other than a return filed by way of electronic filing under section 278.1)”; an exception edge to the encoded filing provision is absent.
- `ETA-280p2.amounts`: wrong. The amount label says “$25 minimum interest and penalty,” while the text says “is not more than $25” and French says « n’excède pas 25 $ ».
- Other field results: 174 ok. No rules were modified.

## Mechanical layers

- Golden and counts checks passed.
- Accounting: five T1 flags match the scanner limits already adjudicated on `main`.
- Comparator accounting: two ETA-280p1 duration-cap flags match the documented scanner limit on `main`.
- Boundary generator: 10 checks over two formula rules; the cap flip and shift are discriminated.
- Targeted boundary Lean compile and full `lake build CaLaw` are in progress; status will be updated after completion.

## Differences from earlier readings

Each row gives the present verdict and the earlier verdict. These are all differing field verdicts across the three earlier raw records.

| Earlier run | Rule | Field | This run | Earlier |
|---|---|---|---|---|
| 2026-12-13 Google Gemini 4 Neon | ETA-278-3 | statement | ok | contestable |
| 2026-12-13 Google Gemini 4 Neon | ETA-278-3 | conditions | ok | wrong |
| 2026-12-13 Google Gemini 4 Neon | ETA-279-A | actor | contestable | ok |
| 2026-12-13 Google Gemini 4 Neon | ETA-279-A | overrides | ok | missing |
| 2026-12-13 Google Gemini 4 Neon | ETA-279-B | conditions | ok | contestable |
| 2026-12-13 Google Gemini 4 Neon | ETA-279-B | defLinks | ok | wrong |
| 2026-12-13 Google Gemini 4 Neon | ETA-280-41 | conditions | ok | wrong |
| 2026-12-13 Google Gemini 4 Neon | ETA-280-7 | conditions | ok | contestable |
| 2026-12-13 Google Gemini 4 Neon | ETA-280p2 | amounts | wrong | ok |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278-1 | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278-2 | overrides | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278-3 | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278-3 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278-3 | overrides | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278p1-2 | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278p1-21 | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278p1-3 | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-278p1-3 | overrides | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-279-A | actor | contestable | ok |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-279-A | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-279-B | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-279-B | defLinks | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280-1 | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280-11 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280-2 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280-3 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280-401 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280-41 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280-7 | statement | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280p1 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280p3-1 | conditions | ok | wrong |
| 2026-12-13 OpenAI Codex gpt-6-luna | ETA-280p3-2 | conditions | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278-1 | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278-2 | overrides | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278-3 | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278-3 | conditions | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278-3 | overrides | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278p1-2 | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278p1-21 | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278p1-3 | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-278p1-3 | overrides | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-279-A | actor | contestable | ok |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-279-A | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-279-A | overrides | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-279-B | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-279-B | defLinks | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280-1 | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280-11 | conditions | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280-2 | conditions | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280-3 | conditions | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280-401 | conditions | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280-41 | conditions | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280-7 | statement | ok | wrong |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280p1 | conditions | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280p3-1 | conditions | ok | missing |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280p3-2 | kind | ok | contestable |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280p3-2 | statement | ok | contestable |
| 2026-12-14 OpenAI Codex gpt-6-luna earlier run | ETA-280p3-2 | conditions | ok | missing |

## Not checked

- French version was checked for all rules.
- Case law, guidance divergence, provisions outside the closure (apart from named gap calls), and versions after the pinned date were not checked.

## Gap calls and scope

External statutory dependencies named in the block include ETA ss. 221, 225, 228(2.1), 237(1), 238(2.1), 264 and 281; Bank Act s. 524(2); Financial Administration Act s. 155.1; Interest and Administrative Charges Regulations, Part II; and prescribed rates, classes and procedures.

Corporate and insolvency intersection: this block concerns federal GST/HST filing and remittance compliance. No CBCA or provincial securities provision is in the packet; the Bank Act and Financial Administration Act dependencies are named gaps.

## Escalation

The ETA-279-A actor question is recorded as contestable with both readings. On the separate override question, an isolated second look concluded that the filing carve-out is a condition, not an override; its basis and source limitation are in the raw JSON.

## Raw record

See `openai-codex-gpt-6-luna-independent-reading-2026-12-14.json`.
