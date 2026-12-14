# Layer 1 scan adjudication: ita-capital-gains-definitions

Scans run 2026-12-13 against the pinned XML (lims:pit-date
2026-06-18), after two fix rounds driven by the first scan run
(87 items down to 22):

- Comparator accounting (tools/comparators.py, EN + FR):
  6 formula rules, 0 unaccounted items. The one comparator finding
  (ITA-54-ET bare subtraction under the s. 257 nil floor) was fixed
  by carrying the formula as an excess node.
- Layer 1 accounting (tools/accounting.py): 82 rules, 22 unaccounted
  items, all adjudicated below. Raw output:
  accounting-2026-12-13.json in this folder.

## Adjudication of the 22 items

Definition-closure (D1), 9 items, all scanner artifacts:

- 7 items flag the term "period" (ITA-55-5B, ITA-55-5D,
  ITA-248-TCP, ITA-66-FTS, ITA-249-TY, ITA-110.6-QSBC,
  ITA-110.6-FFFC). The scanner's term table maps the ordinary word
  "period" to ITA-89-CDA because the capital dividend account
  definition contains in-definition labels; "period" is not a
  defined term of the Act in these texts and the word is used in
  its ordinary sense (a period of time) in every flagged text.
- 2 items flag the term "distribution" (ITA-248-GFS, ITA-89-CDA).
  In the grandfathered share definition the word is "a distribution
  to the public" of shares; in the capital dividend account
  definition it appears inside historical component paragraphs.
  Neither is the s. 55(1) term "distribution".

Trigger accounting (T1), 8 items, all covered by the encoding as
noted:

- ITA-54-ET: the flagged "deemed" is subsection 66(18)'s deeming,
  which is a condition of the definition's para. (b) test and is
  carried in the rule's conditions and statement, not an override
  of the definition itself.
- ITA-55-2.2: the flagged "as if (provision)" is the rule's own
  read-as direction; the rule's statement carries the read-in text
  verbatim and its defLinks link the definition it rewrites
  (ITA-248-AMT). There is no target provision for an edge.
- ITA-248-AMT: the flagged "notwithstanding paragraph (b)" is
  internal to the definition's own exception structure and is
  carried in the statement.
- ITA-248-GFS (2 items): the flagged "deemed" occurrences sit in
  the tail paragraphs of the definition (shares deemed issued under
  the short-term and taxable preferred share definitions and under
  subsection 112(2.22)); the statement encodes paras. (a) and (b)
  and names the remaining paragraphs as part of the definition.
- ITA-89-PUC: the flagged "deemed" sits deep inside the
  multi-branch paid-up capital computation carried as prose debt
  (see the second reading file).
- ITA-89-CDA: the flagged "in the absence of" sits inside a
  historical component paragraph of the account (the s. 257
  interaction in the adjusted cost basis component), part of the
  prose-debt total.
- ITA-89-PUBCORP: the flagged "deemed" sits in the
  election-revocation tail of the public corporation definition,
  summarized in the statement's para. (b) branch.

Number accounting (N1), 5 items:

- ITA-55-5B fractions 1/2 and 1/3: carried in the rule's amounts
  entries as the rational pairs (1, 2) and (1, 3) and named in the
  statement ("one half", "one third"); the scanner's carried set
  does not combine an amounts pair into a fraction.
- ITA-89-CDA fractions 1/2, 1/3 and 10/8: fractions inside the
  historical component paragraphs of the running total carried as
  prose debt; the components are named in the statement.
