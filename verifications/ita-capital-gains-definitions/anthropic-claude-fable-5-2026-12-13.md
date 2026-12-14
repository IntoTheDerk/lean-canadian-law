# Second reading: ita-capital-gains-definitions

- Layer: second-reading
- Who: Muse Spark (anthropic/claude-fable-5), a separate pass over the
  finished encoding, filed openly as a second reading. The drafter was
  the same model family (Muse Spark), so this is a same-family
  second reading, not a cross-family judge.
- Date: 2026-12-13
- Source version: Income Tax Act (I-3.3) as consolidated 2026-10-30
  (lims:pit-date 2026-06-18, lims:current-date 2026-11-12), from the
  justicecanada/laws-lois-xml snapshot, English and French.
- Scope: 82 of 82 rules, 656 of 656 fields (kind, actor, statement,
  conditions, amounts, formula, overrides, defLinks), English and
  French, with verbatim XML anchor verification by the generator
  (0 failures) and a bilingual date, year and percentage comparison
  of every encoded section in both languages.

## Tallies

- Rules right on all 8 fields: 77 of 82.
- Fields: 651 ok, 0 wrong, 0 missing, 5 contestable of 656.
- Anchor failures: 0.
- Bilingual pass (R. v. Daoust): 81 agree, 1 diverge-shared-meaning,
  0 diverge-escalate.

## Contestable items (all the formula field, all prose formula debt)

1. ITA-55-2.3: the separate taxable dividend amount is the lesser of
   the stock dividend amount and the safe-income amount; the typed
   lesser node is carried by ITA-55-5F for the parallel s. 55(5)(f)
   split and the computation here is stated in prose, with the reason
   recorded in the statement.
2. ITA-55-5B: the deemed income of a resident non-private corporation
   is a five-part total with two windowed conditional branches
   (the V + W and X + Y formulas of subparas. (iv) and (v)); the Expr
   type cannot state the branches, and each branch formula is named
   in the statement.
3. ITA-89-PUC: paid-up capital is a multi-branch historical
   computation; carried in prose.
4. ITA-89-CDA: the capital dividend account is a running total of
   many components over the corporation's history; carried in prose
   with the components named.
5. ITA-248-TCP: the 60-month 50% derivation tests in paras. (c) and
   (d) of the definition taxable Canadian property are totals over a
   time window; carried in prose.

## Bilingual finding

- s. 54, definition exemption threshold, description of A,
  para. (b)(i)(B): English reads "made a contribution of capital to
  the partnership on or after August 16, 2011"; French reads
  "effectué un apport de capital à la société de personnes après le
  15 août 2011". "After August 15" and "on or after August 16" are
  the same day boundary: diverge-shared-meaning, no correction.
- Section-level date and percentage differences elsewhere in
  ss. 248, 89, 66, 110.6 and 132 sit in provisions this block does
  not encode; every date, year and percentage inside the encoded
  definitions matches across the two languages.

## Not checked

- Case law.
- Guidance divergence (CRA Folios / Interpretation Bulletins).
- Provisions outside the closure (including the s. 131(8) and
  s. 132(6) meanings incorporated by reference in ITA-248-MFC and
  ITA-248-MFT, and "principal-business corporation" in s. 66(15)).
- Versions after the pinned consolidation date (2026-10-30;
  lims:pit-date 2026-06-18).
