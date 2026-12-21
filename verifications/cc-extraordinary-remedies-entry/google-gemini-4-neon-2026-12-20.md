# Cross-Family Blind Bilingual Audit — `cc-extraordinary-remedies-entry`

- **Block:** `cc-extraordinary-remedies-entry` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XXVI, ss. 774, 774.1, 775 and 776)
- **Original Drafter:** `richardsondx` (OpenAI Codex GPT-6 family)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-20
- **Overall Verdict:** **PASS** (clears judgement queue)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced (no prior verification files, registry notes, or git history were read by the judge). All four packet files matched their expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
3. `CaLaw/Rules/ExtraordinaryRemediesEntry.lean`: `05543dda98f2f2ebc35dfe7f8458ec6a4892b44e7041bf9967960f4223c19eeb` (**MATCH**)
4. `results/cc-extraordinary-remedies-entry-rules.json`: `b1baba77e21508c0cad8ffab1f98131b05e1542fd555e6a0fcaec77d36346871` (**MATCH**)

---

## 2. Completeness & Lean–JSON 1-to-1 Parity
- **Completeness:** Complete. Both EN and FR XML contain exactly 4 sections in range (`774`, `774.1`, `775`, `776(a)`–`(b)`) with no repealed subsections or paragraphs. All live provisions are encoded across 6 rules (`CC-774`, `CC-774.1`, `CC-775-DETENTION`, `CC-775-DIRECTION`, `CC-776-a`, `CC-776-b`). Splitting s. 775 into two linked powers while explicitly preserving the conjunctive `"and"` / `"et"` coupling in both statements and in `CC-775-DIRECTION`'s conditions is faithful to the statutory structure.
- **Lean–JSON 1-to-1 Parity:** Exact match across all 6 rules on every field (`id`, `provision`, `section`/`sectionLabel`, `kind`, `actor`, `statement`, `conditions`, `overrides`, `quote`, `defLinks`, `amounts`, `formula`, `extraordinaryRemedyCond`).
- **Quote & Override Anchoring:** 6/6 `quote` strings and 1/1 override `words` strings are verified exact verbatim substrings of the corresponding EN XML body text (excluding marginal and historical notes).

---

## 3. Summary Counts
- **Core 8 fields** (`provision`, `section`, `kind`, `actor`, `statement`, `conditions`, `overrides`, `quote` — 48 checks): **48 `ok`**, **0 `wrong`**, **0 `missing`**, **0 `contestable`**.
- **Extended fields** (`amounts`, `defLinks`, `formula`, `extraordinaryRemedyCond` — 24 checks): **22 `ok`**, **0 `wrong`**, **0 `missing`**, **2 `contestable`** (`defLinks` on `CC-775-DETENTION` and `CC-775-DIRECTION`).
- **Combined (12 fields × 6 rules = 72 checks):** **70 `ok`**, **0 `wrong`**, **0 `missing`**, **2 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts:** **5 `agree`**, **0 `diverge-shared-meaning`**, **1 `diverge-escalate`** (`CC-774.1` — properly surfaced and reserved).

| Rule ID | Prov. | Core 8 Fields | `amounts` | `defLinks` | `formula` | `extraordinaryRemedyCond` | Bilingual (*Daoust*) |
|---|---|---|---|---|---|---|---|
| `CC-774` | `774` | 8/8 `ok` | `ok` | `ok` | `ok` | `ok` (`partScope`) | `agree` |
| `CC-774.1` | `774.1` | 8/8 `ok` | `ok` | `ok` | `ok` | `ok` (`none`, reserved) | `diverge-escalate` (reserved) |
| `CC-775-DETENTION` | `775` | 8/8 `ok` | `ok` | `contestable` | `ok` | `ok` (`furtherDetention`) | `agree` |
| `CC-775-DIRECTION` | `775` | 8/8 `ok` | `ok` | `contestable` | `ok` | `ok` (`judicialDirection`) | `agree` |
| `CC-776-a` | `776(a)` | 8/8 `ok` | `ok` | `ok` | `ok` | `ok` (`priorAppeal`) | `agree` |
| `CC-776-b` | `776(b)` | 8/8 `ok` | `ok` | `ok` | `ok` | `ok` (`availableAppealNotTaken`) | `agree` |

---

## 4. Override Edge Audit
Only one override clause exists in ss. 774–776, in `CC-774.1`:
- `kind`: `notwithstanding` (`ok`)
- `target`: `"any other provision of this Act"` (`ok`), `targetEncoded`: `false` (`ok`)
- `words`: `"Despite any other provision of this Act"` (`ok`, verbatim EN XML substring; FR: `"Malgré les autres dispositions de la présente loi"`)
- `note`: `"Gives this appearance duty priority over contrary provisions of the Criminal Code."` (`ok`)
- Remaining 5 rules carry `overrides: []` (`ok`).

---

## 5. Non-Blocking Observations
1. **Bilingual Divergence (`diverge-escalate`, properly reserved) — `CC-774.1` (s. 774.1):**
   - EN (`2022, c. 17, s. 50(E)`): `"Despite any other provision of this Act, the person who is the subject of a writ of habeas corpus must appear in court in person."`
   - FR (`2002, c. 13, s. 77`): `"Malgré les autres dispositions de la présente loi, la personne à l’égard de laquelle une demande de bref d’habeas corpus a été présentée doit se présenter en personne devant le tribunal."`
   - The encoded rule documents both triggers in `statement` and `conditions`, reserves applications without an issued writ, and withholds a boolean predicate (`extraordinaryRemedyCond = none`). No defect.
2. **`defLinks` (`contestable`) — `CC-775-DETENTION` & `CC-775-DIRECTION` (s. 775):**
   - `ExtraordinaryRemediesEntry.lean` lists `"CC-774"` in `definitionIds` and both s. 775 rules reference `"A proceeding to which Part XXVI applies"` in `conditions[0]`, yet leave `defLinks := []`. Because s. 774 is a Part-application rule rather than a lexical definition, omitting `"CC-774"` from `defLinks` is defensible (`contestable`, non-blocking).
3. **Minor Lexical Nuances (Confirmed `agree`):**
   - s. 775 EN `"take any proceedings, hear such evidence"` vs. FR `"prenne les mesures, entende les témoignages"` (subsumed by identical catch-all `"or do any other thing"` / `"ou accomplisse toute autre chose"`).
   - s. 776 EN `"removed by certiorari"` vs. FR `"écartée par certiorari"` (functionally equivalent statutory bar).

---

## 6. Mandatory `notChecked` List
- Upstream Lean definitions and evaluator logic in `CaLaw/Rules.lean` (`Rule`, `ExtraordinaryRemedyCase`, `ExtraordinaryRemedyCond.eval`, kernel checkers) and actual `lake build` execution.
- Generator script `tools/rules_cc-extraordinary-remedies-entry.py`.
- Remaining sections of Part XXVI (`ss. 777–784`) and other *Criminal Code* provisions (e.g., s. 2 definitions; Part XXII.01 remote-appearance rules affected by s. 774.1).
- Extrinsic legislative history (e.g., S.C. 2022, c. 17, s. 50(E)) and judicial jurisprudence (e.g., jurisdictional-error exceptions to s. 776).
- `verifications/`, `docs/rules-blocks.json`, git log, and prior reviews/notes (excluded per strict packet-only blindness).
