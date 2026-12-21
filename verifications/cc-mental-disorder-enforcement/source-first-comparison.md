# Source-first expectation comparison — enforcement rules

- **Reviewer of record:** independent source-first reader; OpenAI Codex, GPT-6 Luna. Date: 2026-12-16.
- **Source version:** Justice Canada laws-lois-xml `855cdfc65207a6906c414e09a77d7f93267c5356`, Criminal Code C-46 English/French, point-in-time 2026-07-18.
- **Sealed expectations:** `steward-source-only-preseal.md`, SHA-256 `45289a57c0f817c317808a44fd7cc65e83359a1f0fcac851d6aade0da83cd10f`.
- **Compared rule data:** `results/cc-mental-disorder-enforcement-rules.json`, SHA-256 `df827c21550c6a90e71bcb07dd5d2f7c0be6f78566b33c6f8e60101416dd4dcd`.

The seal was prepared in an isolated fresh context from statutory text and `docs/rule-shape.md` only, before its author saw the rules. The sealed expectations were rerun against the corrected export and exact pinned English/French XML on 2026-12-17. The pre-seal remains unchanged (same SHA-256 above).

## Results

All six sealed provision groupings match the generated rules' kind, operative trigger, core conditions, and result:

- **672.9:** cross-province execution/service is a permission; the edge deems the process issued in the province of execution/service. The underlying order/disposition is not deemed issued there.
- **672.92(3)–(4):** both appearance duties retain their separate predicates and the arrest-territorial-division destination.
- **672.92(5):** the fallback applies only where the otherwise applicable subsection (3) or (4) appearance duty is triggered and its described justice is unavailable within 24 hours. The subsection (4) route expressly retains the s. 672.91 arrest and s. 672.54(c) disposition triggers. Exception edges point to both appearance duties. The English/French difference about the fallback justice is expressly reserved.
- **672.93(1):** release remains mandatory absent the specified reasonable-grounds satisfaction. The exception edge now names the descriptive target `duty to release an accused brought under section 672.92`, is marked unencoded, and preserves the precise condition without a self-edge or separate detention power.
- **672.94:** receipt of either specified notice triggers the two distinct listed powers/duties; each rule carries the deeming edge, limited to its listed functions. The English statements and targets do not impose the French-only “in respect of the accused” wording; the French wording is disclosed as a reserved difference.

The sealed outcome cases are covered by the respective rule kinds, conditions, exception/deeming edges, and statements. The corrected export contains 15 rules, 17 prose conditions, 38 definition links, and 6 edges (2 internal). Every sealed case still matches after the corrections. The s. 672.93(1) exception is encoded with the required descriptive unencoded target; no self-edge is emitted. The s. 672.92(5) French reference is preserved with the jurisdictional consequence reserved. The s. 672.94 English conditions and deeming targets follow the English wording, while the French-only scope phrase remains disclosed. No outcome conflict was found. The pre-existing five golden fact patterns remain separately disclosed as drafted after the initial generator pass; this source-first comparison does not recast them as pre-draft work.

Rerun reviewer of record: agent role: PR maintenance and source-first comparison; model family and version: OpenAI Codex (GPT-6 Luna); date: 2026-12-17; source version: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 EN/FR, PIT 2026-07-18. Final export SHA-256: `fb33944d089f10e18dc90c01063de69dcb1acebf98eabcff5bc0f7414e2f4f5c`.
