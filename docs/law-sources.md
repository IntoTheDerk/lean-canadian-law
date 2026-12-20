# Source versions and legal applicability

Use `sh tools/fetch-source.sh` for the audited release. The source pin in
[source-commit.txt](source-commit.txt) identifies both Justice Canada files.
The [comparison](../results/law-history.json) records each file's SHA-256,
path and current-to date. A source date describes a consolidation. The
review date describes a particular examination of the rules. A correction
date records a change in our reporting.

## Build and judge

Before encoding, and again independently before judging, include the
following in the rule packet. Cite the full commit in the registry's
`sourceVersion` and record the date of examination in `date`.

- Record each instrument, section, definition, exception, override and
  incorporated dependency. Include both XML paths, SHA-256 digests,
  current-to dates and the pinpoint wording supporting the rule.
- Record the target facts and applicable interval as [start, end), with
  evidence for each boundary. Use an open end only when supported.
  Distinguish unknown dates, commencement by order, expiry, repeal and
  saved rights. When a transition depends on an event or tax year, encode
  that condition. Use the historical version governing those facts.
- Check the instrument and the individual provisions in both languages.
  Inspect direct repeal notices even when the root says in-force=yes.
  Check the amending law and commencement order. Consider applicable
  savings, including [Interpretation Act s. 43](https://laws-lois.justice.gc.ca/eng/acts/I-21/section-43.html).
  A consolidated file alone cannot establish applicability.
- Test just before and on each boundary, including saved cases. Record
  out-of-window encodings as wrong. Escalate missing evidence, mismatches
  or uncertain transitions and withhold a current-law conclusion.
- Record additional cross-instrument sections in [law-dependencies.json](law-dependencies.json).
  Check the relevant provisions manually when the automatic mapping is incomplete.

## Refresh and review

The weekly Compare legislative sources workflow resolves upstream HEAD to
a commit and creates a review artifact. To reproduce it, download the two
GitHub commit archives from
`https://codeload.github.com/justicecanada/laws-lois-xml/tar.gz/COMMIT`.
Run `python3 tools/law_history.py baseline.tar.gz candidate.tar.gz`.
Inspect the review lists before accepting an update. Re-run affected
builder checks and independent reviews. Retain the previous registry runs.
Update the baseline pin only with a reviewed corpus regeneration.

The comparison covers completed blocks, their mapped sections, direct
internal references and declared external sections. Schedule references
use the whole schedule collection. Ambiguous or unmapped sources require
manual inspection. Text, structure and reference changes are triage signals.
A quiet comparison establishes no legal conclusion. Older runs that cite
the baseline are identified by their recorded source version. Other runs
retain their dates without assigning a guessed version.

Add material events to [law-events.json](law-events.json) with a stable id,
chapter, ISO date, kind, bilingual title and explanation, and evidence URL.
Keep legislative dates separate from project corrections. From the site
checkout run `python3 scripts/law-dates.py /path/to/lean-canadian-law` to
bake the reviewed comparison, events, open flags and historical rows together.
Routine source refreshes stay in Git.
