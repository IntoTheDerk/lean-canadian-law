# Re-reading: re-judging the corrected rules of sub-block pcmltfr-msb-vasp-reporting-a

A separate re-reading pass after the fix pass: a re-judgment of every
rule the fix pass changed and every correction it marked not
sustained. The reader judges; it does not fix.

The fix pass changed six rules and added none (scope derived by script, below):
PCMLTFR-D-EFT, PCMLTFR-D-FINANCIAL-ENTITY,
PCMLTFR-D-LARGE-CASH-RECORD, PCMLTFR-D-LARGE-VC-RECORD,
PCMLTFR-D-PUBLIC-BODY and PCMLTFR-D-VIRTUAL-CURRENCY. fixes-1.md
marks no correction not sustained: both its "Not sustained" sections
(the second-reading corrections and the independent-check corrections)
read "None." There is therefore no correction awaiting an upheld or
reinstated verdict, and this reading records none.

Every changed rule was re-read field by field against the official
English XML text of SOR/2002-184 s. 1(2). Every correction the fix
pass applied is sustained: the corrected conditions now carry the limits
the source states, no corrected condition states a limit the source
does not, and no new error was introduced by the rewrite. No verdict
is reinstated, so no reinstated correction carries a source quote in
the verdict list; the source quotes that the sustained corrections
carry are the verbatim words in `zai-glm-5-3-2026-12-14.json` and
`fixes-1.md`, which this reading verified against the XML.

## Reviewer of record

- Agent role: second reader (re-judgment)
- Model family: GLM (Z.ai)
- Model version: glm-5.3
- Date: 2026-12-14
- Source XML version: justicecanada/laws-lois-xml at commit
  37bd482b1bbcff2da542853f6b14c7cf5b6f836f (cloned fresh 2026-12-14 by
  `sh tools/fetch-source.sh`; same commit as the second reading
  recorded);
  English text layer of `eng/regulations/SOR-2002-184.xml`
- No credential was used or recorded.

Inputs read before the verdict list was written:
`verifications/pcmltfr-msb-vasp-reporting-a/zai-glm-5-3-2026-12-14.json`,
`fixes-1.md`, `tools/rules_pcmltfr-msb-vasp-reporting-a.py`,
`docs/rule-shape.md`, the diff of the fix pass's commit against its
parent, and the XML text of SOR/2002-184 s. 1(2). The
rendered Lean slice and the golden file were not opened until after
the verdict list was written.

## Method

The changed-rule scope was derived by script, never typed: the
exported rule JSON at the fix pass's parent commit was compared rule by
rule with the exported JSON at the pushed head, and every rule whose
record differs was listed. That list is exactly the six rules above;
no rule was added or removed. Each of those six rules was then judged
field by field (kind, actor, statement, conditions, overrides, quote,
defLinks) against the source text, with every condition compared word
by word to its source paragraph or subparagraph. The generator was
re-run and the working tree stayed clean, confirming the rendered Lean
slice and exported JSON match the rule data this reading judged.
fixes-1.md's not-sustained sections were read for corrections needing
a final verdict; both are empty.

## Counts (script-derived)

Derived from `zai-glm-5-3-2026-12-14-reread.json` and the git history, never typed.
The scripts are pasted as run from the repo root, with their output.
In the second script `FIX_PARENT` stands for the fix pass's parent
commit on the contributor's branch, which is not part of the landed
history, since the work lands as one commit.

```
python3 -I - <<'EOF'
import json
d = json.load(open('verifications/pcmltfr-msb-vasp-reporting-a/zai-glm-5-3-2026-12-14-reread.json'))
total = len(d)
verdicts = {v: sum(1 for r in d if r['verdict'] == v) for v in ('sustained','upheld','reinstated')}
fields = {}
for r in d:
    for val in r['fields'].values():
        fields[val] = fields.get(val, 0) + 1
ncorr = sum(len(r['corrections']) for r in d)
amounts = [a for r in d for a in r['amounts']]
print(f"total={total} verdicts={verdicts}")
print(f"field_verdicts: right={fields.get('right',0)} wrong={fields.get('wrong',0)} total={sum(fields.values())}")
print(f"correction_items={ncorr} amount_entries={len(amounts)} all_10000_over_1={all(a['value']==10000 and a['denominator']==1 for a in amounts)}")
print("conditions_judged:", sum(len(r['conditions']) if 'conditions' in r else 0 for r in json.load(open('results/pcmltfr-msb-vasp-reporting-a-rules.json')) if r['id'] in [e['id'] for e in d]))
EOF
total=6 verdicts={'sustained': 6, 'upheld': 0, 'reinstated': 0}
field_verdicts: right=42 wrong=0 total=42
correction_items=0 amount_entries=2 all_10000_over_1=True
conditions_judged: 54
```

```
python3 -I - <<'EOF'
import json, subprocess
old = json.loads(subprocess.run(['git','show','FIX_PARENT:results/pcmltfr-msb-vasp-reporting-a-rules.json'],capture_output=True,text=True).stdout)
new = json.load(open('results/pcmltfr-msb-vasp-reporting-a-rules.json'))
o = {r['id']: r for r in old}; n = {r['id']: r for r in new}
changed = sorted(i for i in o if o[i] != n[i])
added = [i for i in n if i not in o]
removed = [i for i in o if i not in n]
print('rules_changed_by_fix_pass:', changed)
print('rules_added_by_fix_pass:', added)
print('rules_removed_by_fix_pass:', removed)
print('total_rules:', len(n))
cond = {r['id']: len(r['conditions']) for r in new if r['id'] in changed}
print('conditions_per_changed_rule:', cond)
EOF
rules_changed_by_fix_pass: ['PCMLTFR-D-EFT', 'PCMLTFR-D-FINANCIAL-ENTITY', 'PCMLTFR-D-LARGE-CASH-RECORD', 'PCMLTFR-D-LARGE-VC-RECORD', 'PCMLTFR-D-PUBLIC-BODY', 'PCMLTFR-D-VIRTUAL-CURRENCY']
rules_added_by_fix_pass: []
rules_removed_by_fix_pass: []
total_rules: 44
conditions_per_changed_rule: {'PCMLTFR-D-EFT': 7, 'PCMLTFR-D-FINANCIAL-ENTITY': 8, 'PCMLTFR-D-LARGE-CASH-RECORD': 19, 'PCMLTFR-D-LARGE-VC-RECORD': 13, 'PCMLTFR-D-PUBLIC-BODY': 3, 'PCMLTFR-D-VIRTUAL-CURRENCY': 4}
```

Restated from the pasted output above: 6 changed rules re-judged, all
6 sustained, 0 upheld, 0 reinstated; 42 field verdicts, all right; 0
new correction items; 2 amount entries among the changed rules, both
$10,000 with denominator 1; 54 conditions judged across the six rules;
44 rules in the block, none added or removed by the fix pass. No other
tallies appear in this file.

## Re-judged corrections

### PCMLTFR-D-EFT (SOR/2002-184 s. 1(2), "electronic funds transfer")

Sustained. Both second-reading corrections are applied as the source states
them. Paragraph (e) now excludes only a transmission "that is both
initiated and finally received by persons or entities that are acting
to clear or settle payment obligations between themselves", restoring
the both-ends requirement. Paragraph (f) now excludes only a
transmission "that is initiated or finally received by a person or
entity referred to in paragraphs 5(a) to (h.1) of the Act for the
purpose of internal treasury management, including the management of
their financial assets and liabilities, if one of the parties to the
transaction is a subsidiary of the other or if they are subsidiaries
of the same corporation", restoring the listed-person limit, the
treasury purpose, and the subsidiary relationship. The rewritten
paragraphs (b), (c) and (d), the same-person inclusion, and the SWIFT
MT-103 limitation were re-read word by word and are faithful.

### PCMLTFR-D-FINANCIAL-ENTITY (SOR/2002-184 s. 1(2), "financial entity")

Sustained. All four second-reading corrections are applied. Paragraph (c)
now carries the offers-to-the-public and accounts-maintained limits;
exclusion (i) now requires the insurer-to-policy-holder loan, the
terminal illness that significantly reduces the insured person's life
expectancy, and the policy-value security; exclusion (ii) now limits
the exclusion to insurer-to-policy-holder loans made solely to fund
the policy; exclusion (iii) now requires advance payments made to the
entitled policy holder by the insurer. The source introduces the
exclusions with "other than"; each condition carries this as
"excludes", which loses no limit. The independent-check rewording of
paragraphs (a), (d) and (e) was re-read word by word: paragraph (d)
preserves the non-member limit on the entity side of the credit union
central test, and paragraph (e) preserves the full government-body
wording and the section 76 activity limit.

### PCMLTFR-D-LARGE-CASH-RECORD (SOR/2002-184 s. 1(2), "large cash transaction record")

Sustained. The itemized conditions were compared one by one to the
source's paragraphs (a) to (k) and subparagraphs (j)(i) to (iv) and
(k)(i) to (iii). Every paragraph and subparagraph of the source
definition has a condition, each carrying the source's own qualifiers:
the account number, account holders and night-deposit-box alternative
in (b); the person date-of-birth carve-in in (c); the if-applicable
limit on exchange rates in (f); the funds and not-in-funds split in
(j)(ii) and (iii); the identifying-number fallback in (j)(iv); and
the dealer-in-precious-metals circumstance in (k). No condition states
a limit the source does not.

### PCMLTFR-D-LARGE-VC-RECORD (SOR/2002-184 s. 1(2), "large virtual currency transaction record")

Sustained. The itemized conditions were compared one by one to the
source's paragraphs (a) to (i) and subparagraphs (i)(i) to (iii).
Every paragraph and subparagraph has a condition with the source's own
qualifiers, including the account-holder-only content of (b), the
sending and receiving addresses inside (h), and the dealer
circumstance in (i). One difference from the cash record was checked
deliberately: the source's paragraph (e) exchange-rate requirement
carries no if-applicable qualifier, unlike the cash record's paragraph
(f), and the condition correctly carries none.

### PCMLTFR-D-PUBLIC-BODY (SOR/2002-184 s. 1(2), "public body")

Sustained. Paragraph (b) now enumerates every incorporated municipal
body the source lists, with the in-Canada limit applying both to the
body and to its agent or mandatary, and paragraph (c) now states the
operates-a-public-hospital designation and the agent-or-mandatary
tail. Both were re-read word by word against the source and are
faithful. Paragraph (a) and the quote are unchanged from the
sustained second-reading verdict and were re-checked.

### PCMLTFR-D-VIRTUAL-CURRENCY (SOR/2002-184 s. 1(2), "virtual currency")

Sustained. Both second-reading corrections are applied. The paragraph (b)
condition now carries the source's person-or-entity enablement
verbatim: "a private key of a cryptographic system that enables a
person or entity to have access to a digital representation of value
referred to in paragraph (a)". defLinks now carries PCMLTFR-D-PERSON
and PCMLTFR-D-ENTITY, matching the block's linking convention for the
defined terms the definition uses; fiat currency and funds stay
unlinked and are named as gaps in the statement, which is correct
since neither is encoded in this block. The reworded paragraph (a)
conditions preserve the payment-or-investment use, the
not-fiat-currency limit, and the two-step readily-exchanged
requirement.

## Not-sustained corrections awaiting a final verdict

None. fixes-1.md records no correction as not sustained in either its
second-reading section or its independent-check section, so no upheld
or reinstated verdict exists to give, and no correction is reinstated.

## Omissions

The fix pass added no rule (derived by script above), so no new rule is
without a verdict. The re-read of the six changed definitions found no
omitted paragraph or subparagraph inside them: every paragraph and
subparagraph of each source definition is carried in a condition.

## Verdict table

| Rule | Provision | Kind | Verdict | Wrong fields |
|---|---|---|---|---|
| PCMLTFR-D-EFT | 1(2) | definition | sustained | - |
| PCMLTFR-D-FINANCIAL-ENTITY | 1(2) | definition | sustained | - |
| PCMLTFR-D-LARGE-CASH-RECORD | 1(2) | definition | sustained | - |
| PCMLTFR-D-LARGE-VC-RECORD | 1(2) | definition | sustained | - |
| PCMLTFR-D-PUBLIC-BODY | 1(2) | definition | sustained | - |
| PCMLTFR-D-VIRTUAL-CURRENCY | 1(2) | definition | sustained | - |

## Kernel and generator consistency

`python3 tools/rules_pcmltfr-msb-vasp-reporting-a.py` was re-run after
the verdict list was written; the working tree stayed clean, so the
rendered Lean slice and the exported JSON in this branch are exactly
what the rule data produces, and what this reading judged. The updated
`golden_eft_treasury_exclusion` theorem asserts the corrected paragraph
(f) condition string, which this reading verified against the source;
the kernel's mechanical verification of it is the fix pass's own
record, and the fix pass's test proof shows the theorem fails against the old condition
string.
