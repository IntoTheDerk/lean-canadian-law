# Accounting scan adjudication

Command: `python3 tools/accounting.py --rules results/cc-mental-disorder-enforcement-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`

Output: 15 rules, 4 unaccounted T1 trigger reports. All four are false positives for this slice: the phrases `subject to` in ss. 672.92(1), 672.92(2), and 672.92(4) describe an accused's status under an assessment order or disposition, not a rule that overrides another provision. The duplicated s. 672.92(4) report also matches the marginal note as well as the subsection text. These status predicates remain in `conditions`; no override edge is encoded. Treating them as override edges would misstate the statutory operation. No other trigger, definition-closure or number item was reported.

Reviewer-of-record: agent role: drafting agent and reviewer of record; model family and version: OpenAI Codex (GPT-6 Luna); date: 2026-12-16; source version: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, Criminal Code EN/FR, point-in-time 2026-07-18.

## Rerun on the Steward-corrected export

Date: 2026-12-17. Reviewer of record: agent role: PR maintenance and verification; model family and version: OpenAI Codex (GPT-6 Luna); source version: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 English/French, PIT 2026-07-18.

- English accounting again reported the same four `subject to` status-condition matches described above. They remain adjudicated false positives; the s. 672.92(5) and s. 672.93(1) corrections add no omitted override.
- French accounting reported four quote-selection failures for the two deemings (s. 672.9 and s. 672.94 power/duty). The checker selects a French packet using the export's English quote and could not locate those strings in translated French text. This is a bilingual packet-selection limitation; the bilingual source was separately checked in the blind reread.
- Comparator accounting: 0 formula rules; 0 unaccounted items. The result is out of scope for formulas, not evidence about prose conditions.
