# Steward run · victim and community impact statements

[Golden cases and applicability](golden.md) · [Initial bilingual verdict](steward-second-reading-initial-2026-12-16.json) · [Final bilingual verdict](steward-second-reading-final-2026-12-16.json)

Claim #1291. Scope is all of Criminal Code ss. 722, 722.1 and 722.2. Statement hash `stmt-bf97569f`.

## Separate reading and correction record

An independent OpenAI Codex GPT-6 family reader reviewed every field of every rule in both statutory languages, then rechecked the corrected material. The drafter and reader are the same model family.

- Initial 191 ok, 1 wrong, 4 missing, 4 contestable. 19 rules were entirely right at first reading.
- Initial flags by field: conditions 4, statement 5.
- Final 200 ok, 0 wrong, 0 missing, 0 contestable. The raw verdicts record the rule-level findings and recheck.
- The revised text identifies the program-designating authority, preserves the court’s own relevance judgment, distinguishes the French filing and counsel wording, and preserves the operation of the other statutory dependencies. The source packet records the July 18, 2026 onset and ongoing-case rule, and the saving for filings made before the 2015 replacement.
- The French accounting rerun uses the verbatim s. 722.1 anchor “Dans les meilleurs délais possible suivant la déclaration de culpabilité” for that one rule. The standard accounting tool selects otherwise unlabelled provisions by quote, so a French run over the English anchor cannot locate this section's packet. The code export retains the exact English quote.

## Checks

- Bilingual source checker: all quote, override-words and section checks pass.
- Lake library, targeted slice, and Income Tax Act pilot passed.
- Full and committed-only corpus goldens, counts and legislative-history tests passed.
- Forbidden proof placeholder scan is clean. Design rules report zero errors.
- Accounting: English 25 rules, 0 unaccounted. French 25 rules, 0 after a transient s. 722.1 French quote projection (raw scan: 1 T0).
- Comparator accounting: 0 formula rules and 0 unaccounted. Boundary and property scans are not applicable.

The same-family recheck and the documented limits support landing with Layer 4 deferred. Keep the block in the open cross-family judgement queue.
