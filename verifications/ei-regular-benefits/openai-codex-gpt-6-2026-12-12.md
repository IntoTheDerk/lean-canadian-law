# Verification: ei-regular-benefits

- **Agent role:** independent lawyer agent; second-reading
- **Model family and version:** OpenAI Codex (GPT-6; exact deployment version not surfaced)
- **Date:** 2026-12-12
- **Source version:** Employment Insurance Act (E-5.6), Justice Canada XML snapshot 855cdfc (2026-11-16), lims:pit-date 2026-06-18, lims:current-date 2026-06-21, English and French
- **Statement hash:** stmt-8499d340
- **Layer:** second-reading; upstream/main does not record the drafter family
- **Scope:** all 46 rules, all 8 fields (368 fields); full EN/FR packet review

## Mechanical layers

- Golden check: PASS, committed-only; 0 faults moved to table class.
- Counts check: PASS.
- Rule source check: PASS, 46 rules, 29 edges, 25 definition links; quote, override-word, section, defLink, and formula checks pass.
- Accounting: 30 items; exact output is attached in the raw record and carried as a Layer 1 result. The prior registry records that scan as triaged; no scanner item was silently removed.
- Comparator accounting: PASS, 6 formula rules, 0 unaccounted items.
- Boundary suite: PASS, 12 theorems over 6 formula rules; generated and compiled.
- `lake build CaLaw`: PASS, 86 jobs.
- Slice `lake env lean`: PASS; a repository-wide `rg` over `CaLaw/` and `Rules/` found no `sorry` or `native_decide`.

## Findings

The run recorded 34 non-ok field verdicts. Counts by field and verdict: `{"actor": {"contestable": 5, "missing": 0, "ok": 41, "wrong": 0}, "amounts": {"contestable": 0, "missing": 0, "ok": 46, "wrong": 0}, "conditions": {"contestable": 2, "missing": 2, "ok": 40, "wrong": 2}, "defLinks": {"contestable": 0, "missing": 6, "ok": 40, "wrong": 0}, "formula": {"contestable": 0, "missing": 0, "ok": 46, "wrong": 0}, "kind": {"contestable": 5, "missing": 0, "ok": 38, "wrong": 3}, "overrides": {"contestable": 0, "missing": 0, "ok": 44, "wrong": 2}, "statement": {"contestable": 3, "missing": 0, "ok": 39, "wrong": 4}}`.

Main errors: EIA-7.1-1, EIA-27-1, and EIA-30-1 are misclassified as penalties; EIA-25-1, EIA-27-1, EIA-28-1, and EIA-31 omit or misstate operative conditions/edge scope; EIA-8-1, EIA-16-1, EIA-18-1, EIA-20-1, EIA-27-1, and EIA-29 have definition-link or definition-closure gaps. Contestable points include EN/FR divergence in EIA-19-1 and a rule-shape/current-kind mismatch for application gates.

## Bilingual pass and escalations

EN/FR text was compared for all 46 rules. EIA-19-1 is escalated: EN says “shall, as prescribed, be deducted”; FR says « peut, ainsi qu’il est prévu par règlement, être déduite ». The trigger wording also differs. The shared modality remains contestable on this packet. No other bilingual divergence required an escalation.

## Disagreements with prior runs

Every field-level difference against the available Gemini and Claude raw verdicts is listed below. The initial 2026-12-10 second-reading artifact is Markdown only, so it has no field-level raw record for direct comparison.
- EIA-7-1 — actor: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-7-2 — kind: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-7-2 — amounts: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-7-6 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-7-6 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-7-6 — conditions: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-7.1-1 — kind: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-7.1-1 — amounts: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-8-1 — defLinks: this run **missing**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-8-2 — statement: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-8-2 — conditions: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-8-7 — actor: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-10-2 — overrides: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-12-1 — actor: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-12-1 — overrides: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-12-2 — statement: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-13 — kind: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-14-1-1 — conditions: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-14-2 — amounts: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-14-4 — defLinks: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-16-1 — statement: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-16-1 — conditions: this run **missing**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-16-1 — defLinks: this run **missing**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-16-4 — statement: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-16-4 — conditions: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-16-4 — overrides: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-18-1 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-18-1 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-18-1 — statement: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-18-1 — defLinks: this run **missing**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-19-1 — actor: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-19-1 — conditions: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-19-2 — conditions: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-20-1 — defLinks: this run **missing**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-25-1 — conditions: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-26 — overrides: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-27-1 — kind: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-27-1 — statement: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-27-1 — conditions: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-27-1 — defLinks: this run **missing**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-28-1 — statement: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-29 — defLinks: this run **missing**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-30-1 — kind: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-30-1 — overrides: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-30-2 — defLinks: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-31 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-31 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-31 — statement: this run **wrong**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-32-1 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-32-1 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-33-1 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-33-1 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-36-1 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-36-1 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-36-1 — conditions: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **missing**.
- EIA-37 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-37 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-42-1 — actor: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-42-1 — statement: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-48-1 — kind: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-49-1 — kind: this run **contestable**, google-gemini-4-hydrogen-2026-12-10.json **ok**.
- EIA-50-1 — kind: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **contestable**.
- EIA-50-1 — actor: this run **ok**, google-gemini-4-hydrogen-2026-12-10.json **wrong**.
- EIA-6-1-QP — defLinks: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-7-2 — amounts: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-7-2 — overrides: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-7.1-1 — kind: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-7.1-1 — statement: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-7.1-1 — amounts: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-8-2 — statement: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-8-2 — defLinks: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-8-7 — actor: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-12-1 — actor: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-12-2 — statement: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-14-1 — formula: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-14-2 — statement: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-14-2 — amounts: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-14-4 — defLinks: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-16-1 — kind: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-16-1 — statement: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-16-1 — conditions: this run **missing**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-16-4 — statement: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-16-4 — formula: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-16-4 — overrides: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-16-4 — defLinks: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-17 — formula: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-18-1 — defLinks: this run **missing**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-19-1 — actor: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-19-1 — statement: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-19-1 — conditions: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-19-2 — conditions: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-19-2 — formula: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-20-1 — formula: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-25-1 — statement: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-25-1 — conditions: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-26 — overrides: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-27-1 — kind: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-27-1 — statement: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-27-1 — conditions: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-27-1 — defLinks: this run **missing**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-28-1 — statement: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-29 — statement: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-29 — overrides: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-29 — defLinks: this run **missing**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-30-1 — kind: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-30-1 — overrides: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-31 — statement: this run **wrong**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-31 — conditions: this run **missing**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-33-1 — conditions: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-42-1 — actor: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.
- EIA-42-1 — statement: this run **ok**, anthropic-claude-fable-5-2-2026-12-11.json **contestable**.
- EIA-48-1 — kind: this run **contestable**, anthropic-claude-fable-5-2-2026-12-11.json **ok**.

Earlier not-checked items covered: the EN/FR texts, and specific context in ss.6(4)–(5), 18(2), and 27(1).

## Not checked

- French version is checked.
- Case law: availability, suitable employment, good cause, misconduct, just cause, and related standards.
- Guidance divergence: no Service Canada guidance or EI Digest consulted.
- Provisions outside the closure: the remaining unencoded Part I provisions and schedules, EI Regulations, 1942 Canada–U.S. Agreement, and adjacent blocks remain unexamined as a whole.
- Versions after the pinned date: not checked.

## Jurisdictional intersections

No CBCA or provincial Securities Act intersection applies to this federal Employment Insurance Act block. The run has no corporate tax, securities, GST/HST, or insolvency overlap.

## Gap calls and limits

The statutory list of factors in s.29(c) remains a marked partial-coverage gap. The special-benefit exception in s.18(2), statutory suitability criteria in ss.6(4)–(5), dependent-child/regulatory eligibility details, and the cited EI Regulations and agreement remain outside the encoded closure.

## Bottom line

This second reading finds multiple field-level defects and one unresolved bilingual modality issue. Verdicts are recorded separately from any rule changes.

## Evidence

- Raw verdicts: `verifications/ei-regular-benefits/openai-codex-gpt-6-2026-12-12.json`
- Packet: `verifications/ei-regular-benefits/openai-codex-gpt-6-2026-12-12-packet.json`
- Mechanical layers and accounting output: raw JSON `mechanicalLayers`.
- Registry entry: recorded.
