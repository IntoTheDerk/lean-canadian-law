# Independent blind bilingual second reading — Criminal Code mental-disorder enforcement

- **Reviewer of record:** independent blind bilingual second reader; OpenAI Codex (GPT-6 Luna).
- **Date:** 2026-12-17.
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, Criminal Code C-46 EN/FR, PIT 2026-07-18.
- **Authorized inputs:** final rules export, official English and French C-46 XML, and `docs/rule-shape.md`.
- **Final export SHA-256:** `fb33944d089f10e18dc90c01063de69dcb1acebf98eabcff5bc0f7414e2f4f5c`.
- **Result artifact SHA-256:** `9807aa464c0927c7f3a844a1e171687f9ff98c87d7aa5014ffe43af4405d9a65`.

## Tally

All 15 records were checked field by field, including definition links. The reader assessed 180 record fields and 30 override-edge attributes: **210/210 passed; 0 field-level defects**. The export has 17 prose conditions, 6 override edges, and 38 definition links.

| Rule | Field checks | Result |
|---|---:|---|
| `CC-672.9` | 17 | pass |
| `CC-672.91` | 12 | pass |
| `CC-672.92-1` | 12 | pass |
| `CC-672.92-2` | 12 | pass |
| `CC-672.92-3` | 12 | pass |
| `CC-672.92-4` | 12 | pass |
| `CC-672.92-5` | 22 | pass |
| `CC-672.93-1` | 17 | pass |
| `CC-672.93-1.1` | 12 | pass |
| `CC-672.93-2` | 12 | pass |
| `CC-672.93-2-NOTICE` | 12 | pass |
| `CC-672.94` | 17 | pass |
| `CC-672.94-DUTY` | 17 | pass |
| `CC-672.95-a` | 12 | pass |
| `CC-672.95-b` | 12 | pass |

## Findings and focused checks

No unresolved defects. The s. 672.92(5) fallback includes both applicable routes, expressly preserving arrest under s. 672.91 and the s. 672.54(c) disposition on the subsection (4) route; its two exception edges point to subsections (3) and (4). The s. 672.93(1) exception uses a descriptive unencoded target and source-matching words. Both s. 672.94 records have one intact condition triggered by receipt of either specified notice; their English statements and deeming targets omit the French-only scope phrase, while their statements disclose the French wording difference.

All quotes and override words were checked against the English text. All 38 definition links were checked against the exported records and rule shape; no link defect was found. The reader identified bilingual differences in ss. 672.9, 672.91, 672.92–672.93, 672.92(4), and 672.94, and confirmed that the records preserve them as limitations.

## Limitations

This was a textual bilingual review of the permitted inputs, not a legal opinion. Definition closure beyond exported links, referenced definition-rule contents, case law, provisions outside ss. 672.9–672.95, generated Lean compilation, and registry completeness were not checked.
