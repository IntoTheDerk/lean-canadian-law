# Source adjudication of the final review

The final export changes the following records after independent source review.

- CC-562.1-1 names the judge. Its judge definition remains linked through CC-552-JUDGE. The subsection does not name a justice of the peace, so the CC-2-JUSTICE link was removed.
- CC-561-3-a-FR inherits the French subsection (3) chapeau, which names *le juge de paix*. Its actor, statement and notice condition now retain that designation. The notice and conditional written consent are expressed in one condition, and the prosecutor definition is linked.
- CC-561.1-1, CC-561.1-2 and CC-561.1-3 refer to an election already made or deemed made. They do not direct that one thing be treated as another. The eligibility alternatives remain in their statements and conditions. The three former deeming edges were removed.
- CC-561-7-put and CC-561.1-9-put use the passive and do not name the actor in those subsections. Their actor fields now identify that limit, and the inferred CC-2-JUSTICE links were removed. The indictment links remain.

The English accounting scan reports three T1 flags for the word "deemed" in 561.1(1)–(3). These are references to the status of an election, not deeming directions. The same wording in 561(1) is treated consistently. Adding edges would misstate the provision under docs/rule-shape.md. The French scan reports zero flags. The English scan's three lexical flags remain visible in the accounting output and are adjudicated here.

Original export SHA-256 250c98cdfb5c0f47cc6504b5b8f877988ade63e8d3692b08cd5a55d86818028f. Revised export SHA-256 e1103139d8110456cf59e55a3ea8c06c90f597580fc031a9440e0e84fcb17a22.

Scoped Lean compilation, committed-only golden checks and counts pass. Design checks report 104 existing warnings and zero errors.
