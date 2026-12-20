# Second Reading: `cc-theft-robbery`

- **Block:** `cc-theft-robbery` (Criminal Code `C-46`, ss. 321, 322, 333.1, 334, 343, 344, 346, 348, 349, 350, 354, 355)
- **Layer:** `second-reading`
- **Reader:** Muse Spark, a separate same-family bilingual pass over the draft data, filed openly as a second reading (not a cross-family judge)
- **Drafter:** Muse Spark
- **Source:** Justice Canada `C-46.xml` EN and FR from the repo `src-data/laws-lois-xml` snapshot

## Summary

- **Rules checked:** 43 of 43, every encoded rule against the statute in both languages
- **Fields checked:** 344 (43 rules x 8 fields: kind, actor, statement, conditions, amounts, formula, overrides, defLinks)
- **Tallies:** 342 `ok`, 0 `wrong`, 0 `missing`, 2 `contestable`
- **Bilingual pass:** 42 agree, 1 divergence noted at CC-346-1 (shared meaning, below)

## Contestable items

| Rule | Field | Finding |
| :--- | :--- | :--- |
| `CC-346-1` | `statement` | EN s. 346(1) lists four means: "threats, accusations, menaces or violence". FR lists three: "menaces, accusations ou violence", folding threats into menaces. Under R. v. Daoust Step 1 the shared meaning covers threats and menaces as one concept. The EN text is encoded; the point is marked contestable, not escalated. |
| `CC-349-1` | `kind` | S. 349(1) carries the offence and its penalty in one subsection. The rule is kinded `prohibition` with the penalty in its statement. A `penalty` kinding is also defensible; the block splits offence and penalty only where the statute splits them (ss. 334, 344, 346, 355). |

## Adjudicated scan items (not second-reading findings)

- Accounting (tools/accounting.py): 43 rules, 4 unaccounted items after two D1 fixes were applied during drafting (CC-348-1D and CC-348-1E gained the CC-321-BREAK definition link). The 4 remaining items are all the trigger phrase "in the absence of" in the presumption rules CC-348-2 (x2), CC-349-2 and CC-354-2. Adjudication: a rebuttable evidentiary presumption is encoded as the rule itself; it overrides no provision and no override kind covers presumptions, so no edge is owed.
- Comparator accounting (tools/comparators.py): 0 formula rules, 0 unaccounted items. Not applicable: the block carries no typed formulas.

## Not checked

- Case law: colour of right, fraudulent intent, reasonable justification or excuse, and lawful excuse are recorded in the block as named gaps.
- Guidance divergence: none consulted; the Code has no administrative guidance counterpart in the packet.
- Provisions outside the scope sections, and versions after the pinned XML snapshot.
- Lean build: not run locally (memory limits on the drafting machine); the slice kernel theorems are checked by repository CI.
