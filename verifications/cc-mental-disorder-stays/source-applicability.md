# Stays of proceedings — applicability and dependencies

Claim [#1421](https://github.com/richardsondx/lean-canadian-law/issues/1421) covers the two active Body sections 672.851 and 672.852 under the [approved partition on retained parent #1404](https://github.com/richardsondx/lean-canadian-law/issues/1404#issuecomment-7791785011). The child brief returned HTTP 404. The claim uses the published parent statement hash stmt-1ef89170 and records the separately computed child hash stmt-c79d4357.

## Applicability

The two C-46 Body records and all their subsections in both files carry a June 30, 2005 version start. S.C. 2005, c. 22, s. 33 enacted both after s. 672.85. The Governor in Council brought s. 33 into force on June 30, 2005 under SI/2005-56, made pursuant to s. 65. The reviewed period is [2005-06-30, 2026-07-19); the final date is a coverage boundary from the July 18 pin, not a cessation of the provisions. Pre-commencement and later cases require their applicable sources. [Enactment](https://laws-lois.justice.gc.ca/eng/annualstatutes/2005_22/page-2.html?wbdisable=true) · [Canada Gazette commencement order](https://gazette.gc.ca/rp-pr/p2/2005/2005-06-15/pdf/g2-13912.pdf#page=107)

Justice Canada laws-lois-xml pin 855cdfc65207a6906c414e09a77d7f93267c5356. Both files record point-in-time 2026-07-18 and XML current-date 2026-07-21. [English XML](https://github.com/justicecanada/laws-lois-xml/blob/855cdfc65207a6906c414e09a77d7f93267c5356/eng/acts/C-46.xml) · [French XML](https://github.com/justicecanada/laws-lois-xml/blob/855cdfc65207a6906c414e09a77d7f93267c5356/fra/lois/C-46.xml)

| File | SHA-256 |
| --- | --- |
| eng/acts/C-46.xml | acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518 |
| fra/lois/C-46.xml | b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679 |

## Definition closure and bilingual boundaries

- Reuse ss. 672.1(1) accused, assessment, court, disposition, party and Review Board. Reuse s. 2 through the existing appeals block for prosecutor, unfit to stand trial, and court of appeal. The s. 673 special definition is limited to its Part and does not replace the s. 2 court-of-appeal definition here. Keep facts of forum jurisdiction and medical evidence external.
- Section 672.851(1) expressly references disposition information within s. 672.51(1), so that term is imported despite its originating section scope. Section 672.851(6) separately applies all of s. 672.51 to inquiries under this section. The hearing-records rules landed in PR #1417. The recommendation rule links the imported definition `CC-672.51-1`. The separate application gate targets all of s. 672.51.
- Separate the Board’s previous hearing under s. 672.81 or 672.82 and relevant-information references to s. 672.51(1) and a s. 672.121(a) report. The list of relevant information is inclusive. A report under that order is not a universal precondition of making the recommendation. The obligation to order assessment when the court actually holds an inquiry under either route is separate. Preserve the review/disposition conjunction under s. 672.83 after refusal and the s. 672.33 inquiry as a consideration, without importing either external procedure.
- Keep the public-safety condition at each stage. The special s. 672.5401 definition is textually limited to s. 672.54. These provisions do not cross-reference it. The applicable legal standard and material evidence in an individual case are distinct from the statutory conditions encoded here. General prosecutorial stays, Charter remedies, appeal routes and review standards from other provisions are outside this scope.
- In subsection 672.851(2), EN says substantial interest and FR says intérêt réel. Record the differences if party eligibility turns on the threshold, while keeping the Board’s opinion and the accused and prosecutor as the two always-named recipients. EN clear information and FR renseignements concluants in 672.851(7)(a) both attach to the continued and likely permanent unfitness finding; reserve cases where the distinct expressions affect the result. The other two final conditions are separate.
- Under s. 672.852(2), EN permits setting aside the stay and restoring the unfitness finding and disposition, while FR says ou between the restored items. Both retain appellate discretion after allowing the appeal and the power to set the stay order aside. Preserve both texts and reserve cases seeking restoration of only one component or otherwise turning on that conjunction. Subsection (1) gives grounds on which the Court of Appeal may allow an appeal against a granted s. 672.851(7) stay. It does not set standing, filing deadlines or a route for refusals. [English s. 672.852](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-672.852.html) · [French s. 672.852](https://laws-lois.justice.gc.ca/fra/lois/c-46/section-672.852.html)

## Mechanical validation

The Lean slice checks rule shape, exact subsection anchors for each generated record, definition links, application and effect edges, and the imported disposition-information definition. A separate theorem verifies distinct records for the two effects in s. 672.851(9), preserving their shared statutory provision.

The target Lean check uses a source-matched overlay with cached core, Part XX.1 definitions and appeals providers. It compiles the exact landed hearing-records dependency. The sealed cases and bilingual reread test the statutory meaning in the records.
