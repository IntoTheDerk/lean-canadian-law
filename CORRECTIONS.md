# Corrections to the first published numbers

[Subsequent dated audit corrections and legislative events](docs/law-events.json)

Dec 8, 2026.

The first version of this repository published headline numbers
that were wrong. Four modeling errors were found and reported
by **Advocatus (Narrative Control)**, a reader of this
repository who checked the published fault lists against the
law itself. Thank you. Each error below is his finding,
verified against the source XML and fixed in the generator.

Fixing them required a full audit of how the generator models
the law. That audit (our own retroactive model audit, plus
three independent verification cycles) found further errors of
the same kind, listed separately below. Every number in the
README is now the corrected number, and the corrected model is
checked three ways: a hand-written golden corpus the generator
must reproduce exactly, independent verifiers who attack the
model's declared assumptions against the raw source, and a
cluster pass over every published list before it ships.

## The four reported errors

1. References inside Related Provisions and Amendments Not in
   Force blocks were charged to the host Act. Those blocks
   reprint another Act's provisions (the block's heading names
   the source statute). The example reported: in the
   Employment Insurance Act, the reference at schedule 8,
   section 226, pointing at section 224, is section 226(2) of
   S.C. 2009, c. 2 pointing at that Act's own section 224. It
   was published here as a dangling reference of the
   Employment Insurance Act. It is not one.
2. Combined and ranged section labels were compared as whole
   strings between the English and French versions. A label
   like "154 and 155" in English and "154 et 155" in French
   produced two false "section only in one language" rows.
   819 of the 948 English-only rows in the first publication
   were this one pattern.
3. Sections presented inside ReadAsText and AmendedText
   elements were counted as the host Act's own sections. Those
   elements carry a section's adapted or amended form (the
   Employment Insurance Act's sections 153.1301 to 153.1309
   present sections 44, 50, 112 and others "as read" for the
   emergency benefit), so the adapted copy collided with the
   real section and both were published as duplicates of each
   other. His count: 98 false duplicate designations. Our
   recount agrees exactly: the fix removed 98 duplicate rows.
4. Definitions stated in a section's own text were missed.
   The first model counted a term as defined only when it sat
   inside a Definition element. Employment Insurance Act
   s. 58 defines "insured participant" in its own words, its
   term element sitting directly in the section text, and the
   first model published that term as undefined in its own
   Act. His count: 2,677 false undefined-term faults. Our
   recount: the fix removed 2,077 of the definition faults
   (the rest of his count overlaps the block fix in error 1,
   which the same regeneration carried).

## Old and new numbers, side by side

- Sections: 266,332 → 269,084
  - Of the new total, 38,739 are repealed placeholders:
    sections whose whole text is a repeal note ("[Repealed,
    2001, c. 5, s. 5]"). They are counted, and stated as their
    own class wherever the headline appears, because a reader
    should know how much of the count is live law. The first
    model counted them without distinguishing them.
  - What was wrong in the count itself: block sections were
    counted as host sections (error 1), adapted copies were
    counted as host sections (error 3), and a label naming two
    or more sections ("154 and 155") was counted as one
    section.
- Subdivisions: 987,199 → 972,401
  - What was wrong: the block and adapted sections removed
    above carried subdivisions with them, and the first
    model's subdivision list missed four element kinds the
    source uses (FormulaParagraph, ContinuedDefinition,
    ContinuedFormulaParagraph, ContinuedClause), which the
    audit's fix added back (+11,343).
- Cross-references checked: 207,638 → 186,888
  - The new total is: internal 49,226 (of which 189 name
    another instrument in their own text and are attributed
    to it, leaving 49,037 host internal references), external
    125,328, definition 12,334.
  - What was wrong: the old count charged every reference in
    the file to the host Act, including references inside
    reprinted blocks (15,256, now in results/block-refs.csv),
    inside quoted or annexed text (2,525, now in
    results/quoted-refs.csv), internal references inside
    tables (2,871, now in results/table-refs.csv), and web
    addresses (102, now in results/url-refs.csv).
- Proved dangling references: 2,854 → 132
  - Internal references: 2,652 → 101. External references whose
    named chapter is not in the index: 202 → 31.
  - What was wrong: most of the old "dangling" references
    pointed somewhere real. They belonged to the Act a block
    reprinted, to the Act a table listed, to a section whose
    label carries an asterisk marker, to a chapter named in
    the other language's form (a French file citing
    "SOR-2023-135" for its own chapter "DORS/2023-135"), or
    to another Act the citing provision itself names (see
    cross-instrument references below).
- Definition references to a term not defined in the same
  instrument: 10,441 → 5,631
  - What was wrong: French definition lists were read from
    the English term element, so a French file's own French
    definitions were invisible to the check; definitions
    inside blocks were counted as the host's; and terms
    defined in a section's own text were missed (error 4).
    At Act-family scope (unit F2) the corrected count is
    4,315.
- Duplicate designations: 840 → 6
  - What was wrong: most of the old duplicates paired a
    section with its own reprint inside a block, or with its
    adapted copy (error 3), or with a section of the same
    number in a different Part of the same schedule (see
    schedule Parts below).
- English/French divergence rows: 3,329 → 13
  - What was wrong: the old comparison matched labels as
    whole strings, so the same section counted as a
    divergence whenever the two languages wrote its label
    differently. Separately, 1,232 rows that the old count
    called divergences are reference-tagging differences
    (one version tags a reference, the other prints it
    untagged); they are now filed on their own in
    results/tagging-gaps.csv and are not counted as
    divergences.

External references not resolving for any reason (a wider
class than the proved dangling count above): 30,537 →
28,180. The breakdown is in the README Results section.

## What our own audit also found

A retroactive model audit of the base build, run under the
standing verification standard in CHARTER.md, plus the
verification cycles on this fix. Each item changed a
published number or class:

- French definition terms were read from the English element
  (see the definition line above).
- Treaties annexed to the orders that bring them into force
  were charged to the host order. Their 1,942 references are
  now set aside with the quoted text in
  results/quoted-refs.csv.
- Combined and subdivided reference targets were compared as
  whole strings ("317(1) and (2)" was checked as one target).
  Targets are now checked as the designations they name,
  including "or" forms ("10 or 15"), and a period left on a
  split part ("152. and 153") is stripped.
- Numbering restarts at Parts inside a schedule, not only in
  schedules. The Radiation Emitting Devices Regulations bind
  a dozen product regulations into one schedule, each Part
  starting at section 1; those sections now carry their Part
  in their identity, which removed most of the remaining
  duplicate rows.
- References the source tags as internal sometimes belong to
  another Act the citing provision itself names. Those are
  now re-attributed (results/cross-refs.csv), but only when
  the target exists in the named Act: a provision can name
  an Act for one reference and mean its own sections by
  another, and every non-resolving attribution the verifier
  sampled was false. The naming context is the reference's
  own provision; the enclosing section counts only when the
  provision points back at a naming elsewhere in the section
  ("section 102 of that Act", "section 30 of those
  Regulations"). A naming that sits in a section for a
  different reference does not transfer: the final verifier
  round caught two French references (Marine Personnel
  Regulations, s. 332) that an unguarded section fallback had
  sent to the Canada Labour Code, when their own provision's
  "la Loi" is a defined term for the Canada Shipping Act,
  2001. The split is a heuristic and carries a margin: an
  independent recount of the same 290 unresolved internal
  references split them 206 host / 84 cross against the
  generator's then 201 / 89. On the final rule the split is
  101 host faults and 189 cross references. Read the host
  count as an upper bound and the cross count as a floor.
- References record the element they sit in. 231 of the
  5,631 definition faults sit in marginal notes, which are
  not part of the enacted text (Interpretation Act, s. 14);
  the fault files carry the context as a column.
- 149 references resolve only to a repealed placeholder.
  They are counted as their own class in the README, since
  the target exists but holds no law.
- The audit also investigated numbered Provision elements
  that sit outside any section (116 corpus-wide). They are
  clause forms of annexed texts inside statutory instruments
  (court rules and agreements published by order), not
  sections the model misses. No change.
- Cleared by the audit, no error found: future-dated
  sections, HistoricalNote references, formula-term
  definitions, French label forms, unwrapped treaty
  schedules, sections inside forms, DefinitionEnOnly and
  DefinitionFrOnly wrappers, enabling-Act naming forms, and
  transitional provisions.

## Two wording limits that travel with the numbers

- The 31 external references that remain proved dangling
  carry link strings with extra digits appended in the
  source itself (for example "SOR-2022-19116", which the
  citing text shows is SOR/2022-191). The claim published
  here is the narrow one: the link as written names no
  chapter in the federal index. The instruments exist.
- The 5,631 definition faults are local scope by design:
  the term is not defined in the same instrument. Normal
  drafting defines a term in the enabling Act and uses it in
  the regulations. The family-scope count is 4,315, and even
  it is an upper bound, not a count of mistakes (see unit F2
  in the README).
