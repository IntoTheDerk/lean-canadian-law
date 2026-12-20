# Layer 5 adversarial rereading: cc-fraud-sentencing-orders

**Reviewer:** lawyer agent, independent Layer 5 adversarial rereading  
**Model family/version:** OpenAI Codex, GPT-6 Luna  
**Date:** 2026-12-19 (America/Edmonton)  
**Source:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Criminal Code C-46 EN/FR point-in-time 2026-07-18, XML current-date 2026-07-21. The source digests match `corrective-source.md`.  
**Statement hash:** `stmt-072ffc30`  
**Scope:** all 23 rule records and all eight fields; English/French comparison of all in-scope provisions; adversarial patterns in `docs/error-patterns.md` applied where relevant.

## Result

The block's mechanical checks remain clean. This reread found actor errors in all five penalty rules and bilingual statement/condition errors in two paired aggravating-factor rules. It also found a kind classification error in the aggregate subsection 380.1(1) rule. Those are verification findings; no rule files were changed.

### Findings

1. **Kind — `CC-380.1-1`: wrong (`duty`; pattern 13/14 kind distinction).** The rule's operative command is that the court “shall consider the following as aggravating circumstances.” That imposes a sentencing duty. “Without limiting the generality of section 718.2” is recorded separately by the for-greater-certainty edge; it does not change the kind of the command. A fresh independent reading treated that phrase as a saving and gave the same text as its basis. Adjudication on the quoted text: the mandatory “shall consider” norm is the provision's operative effect, while the preservation relationship is already captured by the edge. The rule-shape definition of `saving` requires preservation of a right, power, status, or liability otherwise affected; the quoted command does not do that.

2. **Actor — `CC-380-2`, `CC-380.2-4-A`, `CC-380.2-4-B`, `CC-381-A`, `CC-381-B`: wrong (pattern 46).** The statutory liable subject is “Every one” / « Quiconque »; the conduct's subject is “is guilty” / « est coupable » and “liable to imprisonment” / « passible d’un emprisonnement ». The actor field instead names “the court determining guilt or imposing punishment,” which adjudicates or sentences but is not the person liable under these penalty provisions.

3. **Statement and conditions — `CC-380.1-1-C`: wrong (patterns 23/24).** English says “the offence involved a large number of victims”; French says « l’infraction a causé des dommages à un nombre élevé de victimes ». Under the shared-meaning rule, the encoding must retain the French harm/damage qualifier; the draft statement and condition permit a large number of victims without that qualification.

4. **Statement and conditions — `CC-380.1-1-D`: wrong (patterns 23/24).** English says the offender “took advantage of the high regard” in the community; French says « a indûment tiré parti de la réputation d’intégrité ». The shared meaning must retain undue exploitation of a reputation for integrity. The draft records the French difference but states the broader English wording in its operative condition.

### Bilingual pass

For subsection 380.1(1)(c), versions diverge; shared meaning includes damage to a large number of victims, as required by the French wording. For paragraph (d), versions diverge; shared meaning includes undue exploitation of community reputation for integrity, as required by the French wording. Paragraph (e) versions agree in the material requirement: non-compliance with a licensing requirement or professional standard normally applicable to the relevant activity or conduct. An independent reader also found no material divergence in paragraph (e). Other provisions were compared in English and French; no further divergence changing the encoded rule was identified in this pass.

### Prior evidence and disagreements

The prior full corrective reread is contributor-authored, and the registry also records a separate Steward approval limited to the revised 380.2(3) court condition. This run found no contrary result on that targeted scope. The aggregate 380.1(1) kind issue was independently escalated for a second reading; the independent reader preferred `saving` based on “Without limiting the generality of section 718.2.” I adjudicate `duty` from the same supplied statutory wording: “it shall consider” is the mandatory operative norm, and the edge separately records the relationship to section 718.2. There are no two prior independent verification records disagreeing on this field.

### Error-pattern review

Applied the rule-layer patterns 13–19, 23–24, 28–32, 39–40, 46, 48–52, 63–67, 70, 74–76, 79–80, 84, 93–95, 98, 100–106 where their stated structures were present. Pattern 46 produced the penalty actor finding; patterns 23–24 produced the bilingual findings. The block has no typed formula, deeming rule, application gate, paired carryforward/carryback bar, schedule, or source feature for the remaining specialized patterns. Structural-layer patterns 1–12 are inapplicable to these rule encodings: this run judged statutory provisions rather than the structural reference corpus. No additional applicable pattern finding arose.

### Mechanical layers

- `python3 tools/check_golden.py`: PASS.
- `python3 tools/check_counts.py`: PASS.
- `python3 tools/accounting.py --rules results/cc-fraud-sentencing-orders-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: 23 rules, 0 unaccounted items.
- `python3 tools/comparators.py` against C-46 English and French: 0 formula rules; no typed-formula comparator work applies.
- `python3 tools/boundary.py`: 0 theorems over 0 formula rules; not applicable.
- XML SHA-256 digests for C-46 and S.C. 2015, c. 13 EN/FR match the pinned source record.

### Gap calls and limits

- Whether subsection 380.2(3) permits an appearance or variation application after the prohibition period expires remains reserved by the rule text; the subsection does not expressly state an in-force condition. This limits the temporal reach of `CC-380.2-3-APPEAR` and `CC-380.2-3-VARY`.
- Case law is not checked; no case extracts were in the packet. This run makes no claim about judicially supplied meanings beyond the quoted statutory text.
- No target facts or transaction period were supplied. Applicability is assessed only against the pinned consolidated snapshot and the encoded 2015 transitional savings. Later versions after the pinned date are not checked.

### Not checked

Case law; guidance divergence; provisions outside the closure; versions after the pinned date. The French version was checked.
