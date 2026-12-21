# Targeted blind second reading — `ita-administration`

- **Scope:** Changed rules `ITA-164-1A` and `ITA-164-1B` only; 16 fields (eight per rule).
- **Reviewer of record:** independent blind second reader, OpenAI Codex GPT-6 Luna.
- **Date:** 2026-12-13.
- **Source version:** Income Tax Act (I-3.3), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `lims:pit-date=2026-06-18`, `lims:current-date=2026-10-29`; English and French files available, English text read for this pass.
- **Method:** isolated reader saw only the two draft records, official statutory text, and `docs/rule-shape.md`; did not inspect the Lean source, generator, earlier verification conclusions, or PR discussion.

## Findings

The split and the rules' IDs, provisions, kinds, actors, conditions, override, and definition gaps are supported by ITA 164(1)(a) and (b). `ITA-164-1B` accurately carries the chapeau's three-year return condition and paragraph (b)'s written application within the adjusted subsection 152(4) period. The non-formula status is correct.

One correction was made to `ITA-164-1A.statement`: subparagraphs (i) and (ii) permit specified refunds before the notice of assessment, while subparagraph (iii) permits a post-notice refund only to the extent the overpayment was not refunded under (i) or (ii). The statement now records those timing and limitation details. Its quote now anchors the operative limitation in subparagraph (iii). The amount label was also clarified as the three-year return-filing condition for refunds under subsection (1).

## Tallies and checks

- The slice and JSON export each contain 24 rules; the section has 20 override edges (9 encoded, 11 unencoded), 1 definition link, 4 typed formulas, and 13 golden cases plus 4 worked fact-pattern theorems.
- This change adds no formula, override edge, definition link, or golden case. The recorded comparator flags remain the seven previously adjudicated duration/currency flags; accounting remains the two previously adjudicated `ITA-164-1A` external-deeming triggers. The boundary suite remains 23 theorems over four formula rules.
- No CBCA or provincial Securities Act intersection is implicated. This is a federal ITA administration rule.

## Not checked

- French full-text independent legal reading.
- Case law, CRA guidance, cross-referenced provisions outside the encoded slice, and versions after the pinned source snapshot.
