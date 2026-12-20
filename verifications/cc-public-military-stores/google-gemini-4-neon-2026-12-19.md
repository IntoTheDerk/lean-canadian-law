# Blind Bilingual Second Reading — `cc-public-military-stores`

- **Block:** `cc-public-military-stores` (*Criminal Code*, R.S.C., 1985, c. C-46, Part X, ss. 416–421)
- **Claim issue:** `#1774` (Steward-approved eight-way split recorded on `#1671`, Ref `#976`)
- **Statement hash:** `stmt-464bad8c`
- **Drafting model:** `google/gemini-4-neon` (Antigravity)
- **Second-reading model:** `google/gemini-4-neon` (independent blind bilingual subagent)
- **Date:** 2026-12-19
- **Verdict:** **PASS** (15/15 rules, 120/120 core fields / 180 total fields, 4/4 LF SHA-256 digests matched; 0 Lean–JSON mismatches; 0 defects)

## Verified Pinned Source Digests (LF-Normalized, Git Pin)
- **Primary Statute:** *Criminal Code*, R.S.C., 1985, c. C-46, Part X, ss. 416–421 (`pit-date` / `lastAmendedDate`: **2026-07-18**, `current-date`: **2026-07-21**):
  - EN `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**)
  - FR `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**)

## Verified Output Digests (LF-Normalized)
- `CaLaw/Rules/CcPublicMilitaryStores.lean`: `4d318b93e8bc7ed0a9b1fa810038a35f463ea2c852e93939692bd6b9fdf8ae81` (**MATCH**)
- `results/cc-public-military-stores-rules.json`: `9bb6fd5c80cb236b808a081d137faa685f9949e0d51fd0e433ccc4444819dcc8` (**MATCH**)

## Audit Findings
1. **Completeness:** 100% coverage of all 6 sections and every live subsection/paragraph across `ss. 416–421` (`416`, `417(1)(a)`, `417(1)(b)`, `417(2)`, `417(3)`, `418(1)`, `418(2)`, `419(a)–(d)`, `420(1)`, `420(2)`, `421(1)`, `421(2)`).
2. **Export Schema & Parity:** Top-level JSON array of 15 objects with exact standard keys (`id`, `provision`, `section`, `kind`, `actor`, `statement`, `conditions`, `overrides`, `quote`, `defLinks`, `amounts`, `formula: null`), matching the 15 Lean `Rule` definitions 1-to-1 (0 mismatches).
3. **Override Edges (9/9 verified) & Imprisonment Caps (6/6 verified):**
   - 6 scoped `"without lawful authority"` `.exception` edges (`417(1)(a)`, `417(2)`, `419(a)–(d)`).
   - 1 internal encoded `.exception` edge (`CC-420-2 -> 420(1)`, `targetEncoded: true`, statutory defence/bar to conviction).
   - 2 `.deeming` edges (`CC-421-1` regular enrolment proof in absence of evidence to the contrary; `CC-421-2` presumption of knowledge for s. 417(2) charges).
   - 6 exact `Amount` imprisonment caps (`2 yr` × 3 on `417(1)(a)`, `417(1)(b)`, `417(2)`; `14 yr` × 2 on `418(1)`, `418(2)`; `5 yr` × 1 on `420(1)`).
4. **Landed Definition Providers & Closure:**
   - Wired directly in Lean: `CC-2-PERSON` (`CcAppealsSupremeCourt`), `CC-2-ORG` & `CC-2-REP` (`PartiesDefences`), `CC-2-PROP` (`FoundationsGeneral`), and local `CC-417-3` (`distinguishing mark`).
   - External closure gaps noted: `public stores`, `military`, and `Canadian Forces` (s. 2 definitions not yet landed).
5. **Amendment History & Bilingual (*R. v. Daoust*) Alignment:**
   - Recorded verbatim `<HistoricalNote>` entries (`s. 416`: R.S., c. C-34, s. 374; `s. 417`: 2018, c. 29, s. 48; 2019, c. 25, s. 158; `s. 418`: 2003, c. 21, s. 6.1; `s. 419`: 2018, c. 29, s. 49; `s. 420`: R.S., c. C-34, s. 378; `s. 421`: R.S., c. C-34, s. 379).
   - EN/FR alignment verified across all 15 rules (drafting nuance in `s. 419(b)` FR *l'une de ces distinctions honorifiques* recorded in `CC-419-b.statement`; all 15 `quote` strings and 9 `overrides[].words` anchors verified verbatim against EN XML).
