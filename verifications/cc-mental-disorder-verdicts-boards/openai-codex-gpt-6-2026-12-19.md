# Blind second reading: CC mental-disorder verdicts and Review Boards

Reviewer: `openai-codex-gpt-6`  
Date: 2026-12-19  
Source pin: `855cdfc65207a6906c414e09a77d7f93267c5356`

## Source and applicability

The permitted English and French XML files were readable and their SHA-256 hashes matched the supplied values:

- English: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`
- French: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`

Both XML roots give `current-date=2026-07-21`, `pit-date=2026-07-18`, and root in-force start `2018-12-18`. Section-level in-force dates are 2003-01-01 for ss. 672.34, 672.36–672.39, 672.4, 672.41–672.42 and 672.44; 2013-02-28 for s. 672.35; and 2006-01-02 for s. 672.43. The review covers this supplied snapshot, not subsequent amendments.

## Mechanical and Lean review

Mechanical checks run in this worktree:

- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/rules_cc-mental-disorder-verdicts-boards.py`: 26 rules, 8 edges (3 resolved, 5 marked unencoded), 47 definition links, 28 prose conditions, 4 combinations, 13 golden theorems; quote, override-word and section checks passed.
- `python3 tools/accounting.py --rules results/cc-mental-disorder-verdicts-boards-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: one `CC-672.37-2` T1 hit for “no longer subject to any disposition.” The hit is the status predicate itself, not an override; this is the documented false positive in the block's mechanical record. No typed formulas or accounting-vars file exist for this block, so comparator and boundary scans do not apply.
- The block's Lean slice and its structural, link, quote, combo and golden theorems were inspected. The throttled Lake shim waited behind an unrelated build in another checkout; this run did not claim a new Lean execution. The existing block mechanical record reports the targeted Lean check passed on the corrected slice, and its exact-tree CI links are recorded there.

The review covers 234 fields (26 rules × kind, actor, statement, conditions, amounts, formula, overrides, defLinks and quote), plus the bilingual pass. Counts: 219 `ok`, 1 `wrong`, 14 `contestable`, 0 missing. By field, contestable counts are actor 4, statement 5, conditions 3 and overrides 2; the wrong field is overrides (1). The JSON has each rule's individual reasons and anchors. These checks verify encoded facts, not statutory meaning.

## Findings

- **Wrong / incomplete:** `CC-672.44-2-APPLICATION` has no edge to encoded s. 672.44(1), though EN says “The rules made by a Review Board under subsection (1) apply” and FR says “Les règles d’une commission d’examen s’appliquent.”
- **Contestable bilingual scope:** `CC-672.37-1` summarizes EN’s “application form relating to” but does not capture FR’s “l’un des documents suivants” and repeated “une demande” formulation.
- **Contestable actor and bilingual wording:** `CC-672.37-2` assigns the actor as the person responsible for the form, while EN says “No application … shall contain any question” and FR says “Il est interdit d’inscrire dans une demande … une question.” EN’s “charge or finding” wording also differs from FR’s verdict-or-charge formulation.
- **Contestable phrase scope:** `CC-672.35-b` reserves whether “for any other offence” reaches the release branch. The statement’s language analysis and reserved-case text is reviewer commentary and should move out of the operative statement.
- **Contestable exception edge:** `CC-672.38-3` accurately encodes immunity as an exemption, but the source directly says “No member … is personally liable” and does not identify an overridden rule for the exception edge.
- **Contestable saving edge and bilingual condition:** `CC-672.4-2` follows EN “at least one other member,” while FR says “au moins un membre.” The saving concerns the qualification rule in encoded s. 672.4(1), but the edge targets descriptive continued service as non-encoded. Its bilingual caveat and reservation are reviewer commentary, not operative text.
- **Contestable scope:** `CC-672.43` encodes EN’s hearing “to make a disposition or review a disposition in respect of an accused”; FR says “Lors d’une audience de la commission d’examen.” Preserve the reservation. The statement’s explanation of the difference is reviewer commentary and should move to notes.
- **Contestable inferred actors:** `CC-672.38-1-ESTABLISH` and `CC-672.44-2-PUBLICATION` name responsible authorities although the statutory provisions use passive voice. These are inferential choices, not clear source-assigned actors.

Every other field judgment, with rule-specific reasons, source anchors for contested fields, and the English/French result per rule, is in the accompanying JSON.

## Disagreement

The prior same-family final reading (`second-reading-final.md`, 2026-12-16) records 182/182 fields passed. This run disagrees on contestable or wrong fields for CC-672.35-b (statement and condition), CC-672.37-1 (statement and bilingual scope), CC-672.37-2 (actor, statement and bilingual scope), CC-672.38-3 (override edge), CC-672.4-2 (statement, condition, override edge and bilingual scope), CC-672.43 (statement and hearing condition), and CC-672.44-2-APPLICATION (missing gate edge). It also records inferred-actor concerns for CC-672.38-1-ESTABLISH and CC-672.44-2-PUBLICATION. Rule-by-rule details are in the JSON.

## Not checked

- **French version:** checked for all 26 rules; the unresolved bilingual questions above remain recorded.
- **Case law:** not checked, including authority resolving the bilingual scope questions.
- **Guidance divergence:** not checked.
- **Provisions outside the closure:** not checked, including external statutes named in rules and complete definition closure beyond the listed links.
- **Versions after the pinned date:** not checked. Commencement, transitional and amendment materials outside the inspected Criminal Code XML sections were not audited, so this run makes no broader current-law conclusion.
