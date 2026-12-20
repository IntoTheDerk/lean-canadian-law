# Layer 5 adversarial bilingual verification — ETA objections and appeals

- **Block:** `eta-admin-objections-appeals` — Administration: objections and appeals
- **Reviewer of record:** Layer 5 adversarial bilingual verifier, OpenAI Codex, GPT-6 Luna
- **Date:** 2026-12-15
- **Jurisdiction:** Federal (Canada)
- **Source:** Justice Canada XML baseline `855cdfc65207a6906c414e09a77d7f93267c5356`; Excise Tax Act (E-15), `lims:pit-date` 2026-10-29, English and French. XML hashes and full source details are in the JSON record.
- **Claim:** #1190; registry statement hash `stmt-85ac70cd`
- **Scope:** 46/46 rules and 368/368 field verdicts; both official languages; all error patterns screened. The raw JSON contains each field verdict.
- **Field totals:** 343 ok, 15 wrong, 9 missing, and 1 contestable.
- **Prior artifacts:** No files existed under `verifications/eta-admin-objections-appeals/` before this run. The registry contains one prior same-family second-reading summary but no raw verdict file.

## Checks

- Generator / Layer 0: pass, 46 rules; quote, override-word, section, and definition-link checks pass.
- Golden corpus: pass (`check_golden.py --committed-only`).
- Counts: pass (`check_counts.py`).
- Accounting: four flags reviewed. The negative scope phrase in AOA-301-1.21 and endpoint phrase in AOA-311-7 do not require override edges; the AOA-307 and AOA-312 T0 quote-unavailable results are packet-selection/normalization misses, while the generator's quote checks pass.
- Comparators, boundary, and properties: not applicable; the block has no typed formulas.
- Targeted Lake build: pass (`CaLaw.Rules.EtaAdminObjectionsAppeals`, 3 jobs).

## Findings

- **Mixed modalities / actors (pattern 39):** AOA-301-1.3 combines the Minister’s request power with a deemed-compliance effect; AOA-303-1 combines the person’s application permission with the Minister’s grant power; AOA-305-1 combines the person’s permission to apply with the Court’s order-making power.
- **Missing carve-out representation (patterns 18, 32):** AOA-301-1.4 omits the court-order carve-out from `conditions`, and the exception edge to s. 274(8) also needs a separate target edge for the court-order clause.
- **Deeming classification (pattern 15):** AOA-303-6 deems the filing date (“shall be considered to have been filed” / “est réputé produit”) and is best classified as `definition`, not `applicationGate`.
- **Application gates (patterns 13, 31, 36, 45, 50):** AOA-303-7, AOA-304-5, and AOA-305-5 gate existing grant/order powers. Their `kind` should be `applicationGate`; their `conditions` omit the statutory criteria; and each lacks an edge to the gated rule (ss. 303(1), 304(4), and 305(1), respectively).
- **Bilingual divergence (patterns 40, 70):** AOA-304-4’s English text includes a deemed-valid request limb; the French text includes only a notice of objection. The shared text supports the notice limb only, so the statement and s. 274(6) deeming edge are wrong on the bilingual reading.
- **Timing divergence (pattern 74):** AOA-310-2 starts the period when proceedings are instituted in English and when the question is submitted to the Court in French. The equivalence of those dates is contestable on the provision text alone.
- **Missing conditions (patterns 30, 31):** AOA-311-6 has an empty conditions list although it applies to parties bound by a s. 311(4) determination who are parties to an appeal under s. 311(5).

An independent adjudication of the s. 304(4) quotations held that the request limb is unsupported by the French text absent further contextual evidence. A separate kind adjudication selected `applicationGate` for ss. 303(7), 304(5), and 305(5). The s. 310(2) timing issue remains a gap requiring Tax Court procedural or interpretive material.

## Applicability and scope limits

The report checks the 2026-10-29 consolidation only. That snapshot says the Act is in force, but it does not establish the commencement and savings/transition evidence needed to fix an applicable interval for each provision. Current-law applicability is therefore a gap. No CBCA or provincial Securities Act intersection was identified; the block is limited to ETA Part IX procedural administration.

## Against prior runs

No earlier raw verification file was present. The registry’s prior second-reading summary states that its s. 304(4) bilingual asymmetry was resolved in favour of shared meaning; the quoted bilingual text and this run’s adjudication support only the notice-of-objection limb. Because the prior raw evidence is absent, this report records the discrepancy without treating the prior summary as an adjudicated evidence set.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

French version was checked. No guidance was used.
