# cc-theft-devices-misappropriation: adversarial EN/FR parity pass, 16 Dec 2026

- **Layer:** 5 adversarial re-reading
- **Reviewer of record:** Layer 5 adversarial and bilingual EN/FR parity reviewer; OpenAI Codex, GPT-6 Luna; 2026-12-16
- **Source:** Criminal Code (C-46), Justice Canada laws-lois-xml commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` and `fra/lois/C-46.xml`; `lims:pit-date` 2026-07-18, `lims:current-date` 2026-07-21
- **Scope:** all 60 rules / 480 fields; ss. 333.11, 333.2 and 335-342.2; error patterns 1-98. English and French XML were read side by side.

Applicability checked against the block source record: s. 333.11 is in force from 15 Jul 2026; s. 333.2 from 20 Jul 2024; the other live sections predate these dates. Repealed s. 337 has no rule. The checked consolidation has pit-date 18 Jul 2026 and current-date 21 Jul 2026. No corporate tax, GST/HST, insolvency, CBCA or provincial securities statute intersects this Criminal Code scope.

## Findings

Eight bilingual scope points are contestable: `CC-333.11-1.conditions`, `CC-333.11-2.conditions`, `CC-335-1.1.conditions`, `CC-342-3.conditions`, `CC-342.1-1-d.conditions`, `CC-342.1-2-CPASS.statement`, `CC-342.01-2.conditions`, and `CC-342.2-2.conditions`. The quoted English/French pairs and reasons are in the JSON record. They concern “same event or series” / “mêmes faits”; “second or subsequent” / “en état de récidive”; the leaving test in s. 335(1.1); the services enabled by credit-card data; access versus use of a computer password; the password definition; and forfeiture things “in relation to” versus “by means of” the offence. No wrong or missing encoding field was established.

The independent fresh reading raised three points. I did not sustain its s. 335 override concern because the current data carries the `subjectTo` edge on both split branches and the reciprocal exception edge. I did not sustain its s. 342(1)(c) authenticity concern: the English “a credit card” limb includes an authentic card, consistent with French “authentique”. I sustained the s. 342.1(2) password-definition divergence as a contestable point.

The accounting scan reported 11 items. They match the prior block notes’ adjudicated false positives: device/traffic terms with limited statutory scope and “in the absence of” in evidentiary presumptions. Comparator accounting and boundary suites are not applicable (no typed formulas). Golden and counts checks passed. `lake build CaLaw` completed successfully (159 jobs).

Patterns 1-12 concern structural reference indexing and do not apply to these rule records. Patterns 13-98 were checked individually. No seeded defects were in the packet. The relevant adversarial checks included pattern 18: all six subjectTo/exception relationships alleged by the independent scan are present in the current draft; pattern 24: bilingual scope differences are recorded above; pattern 40: the proposed “authentic card” omission was not sustained because English “a credit card” includes an authentic card; pattern 48: both s. 335(1) branches carry the shared subjectTo edge; and pattern 95: earlier statement commentary has been removed. No other pattern yielded an applicable defect in the checked rules.

## Not checked

- Case law (including authority needed to settle the shared meanings above)
- Guidance divergence
- Provisions outside the definition closure
- Versions after the pinned source date

Full machine-readable verdicts and quoted evidence: `openai-codex-gpt-6-luna-2026-12-16.json`.
