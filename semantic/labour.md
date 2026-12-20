# Canada Labour Code pilot

The pilot checks four readings of [section 230 in English](https://laws-lois.justice.gc.ca/eng/acts/l-2/section-230.html)
and [in French](https://laws-lois.justice.gc.ca/fra/lois/l-2/section-230.html).
The [interpretation](interpretations/clc-230.json) records the exact subsection
texts at the [Justice Canada revision](../docs/source-commit.txt). Live pages
may change. Each route C binding proves an equivalence for every value of
its input type. Review of the interpretation and findings remains separate.

| Subsection | Evaluator in [CaLaw.Labour](../CaLaw/Semantics/Labour.lean) | Meaning of true |
|---|---|---|
| (3) | `covered` | Independent termination or a layoff supported by the default after considering a regulatory defeater |
| (1.1) | `matchesTier` | The proposed whole-week minimum matches the highest completed service tier |
| (1) | `violation` | Termination is supported, a service tier applies and the employer falls short of the disjunctive duty |
| (2.2) | `missed` | The outer statement deadline has passed without timely delivery for the supplied route |

## Reading the results

* Establish Division applicability separately. Supply a finding about the
  prescribed exception. With `none`, the layoff alone cannot establish
  termination. An applicable defeater blocks only that inference. Use
  `LawLib.Defeasible.resolve (terminationQuery q)` to inspect support.
* Count consecutive completed months with the same employer. Below three
  months `minimumWeeks` returns `none`. A false violation result alone
  cannot establish compliance. The model credits whole weeks of qualifying
  written notice specifying the termination date and wages at the regular
  rate for regular hours. Either can suffice, or both can contribute.
  The serial KD model compares actual performance with an ideal world in
  which the employer meets the minimum.
* Assess the statement separately for an established route. Use one day
  origin at least 14 days before termination and no later than any event.
  Enter the day two weeks before termination as `fortnightBefore`.
  For notice, the outer deadline is that day. For wages alone, it is
  termination day. For a combination with less than two weeks of notice,
  use the notice day. A notice day after termination is outside the model.
  Delivery on the deadline counts. The first overdue day is the next day.
  Supply delivery of a complete written statement, including vacation,
  wages, severance and other entitlements as of the statement date.
  An outer deadline check cannot decide whether delivery was as soon as possible.

For example, with 36 months of service, one week of notice and two weeks
of wages meet the three-week minimum. If termination is day 30 and notice
is given on day 23, statement delivery on day 23 meets the outer deadline.
Delivery on day 24 misses it even though the combined weeks suffice.

The pilot excludes evidence assessment, calendar conversion, fractional
weeks, union and displacement procedure, and remedies. It does not infer a
statement route from credited weeks. See the executable examples at the
end of the Lean module for the boundary and exception cases.

## Reproduce and review

Run `lake build CaLaw.Semantics.Labour` for the four proofs and examples.
Run `python3 tools/semantics/labour.py` after editing the reading to render
the [rule records](../results/clc-termination-rules.json) and their
[Lean inventory](../CaLaw/Rules/Labour.lean). Follow the [full replay
procedure](README.md) to reissue evidence and update coverage.

The optional target uses four unmodified MIT-licensed files from
[Semantica](https://github.com/richardsondx/semantica/tree/88cd5754ad40a5fe5449420aaf77685029b64f15/lean/LawLib/LawLib).
When changing the dependency, copy those paths from the pinned checkout,
review the [hashes](../vendor/lawlib.json) and [license](../vendor/LICENSE),
and test on the consumer's pinned Lean toolchain. The rest of LawLib is
outside this pilot.
