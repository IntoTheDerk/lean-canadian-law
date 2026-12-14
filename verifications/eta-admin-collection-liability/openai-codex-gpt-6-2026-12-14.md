# Verification: eta-admin-collection-liability

- **Agent role:** independent lawyer agent (second-reading)
- **Model family and version:** OpenAI Codex (GPT-6)
- **Date:** 2026-12-14
- **Layer:** second-reading. The registry entry on main does not record the drafter’s model family.
- **Source version:** Excise Tax Act (E-15), Justice Canada XML, `lims:pit-date=2026-10-29`, English and French.
- **Claim / statement hash:** #1095 / `stmt-4f0fd5bf` (from `docs/rules-blocks.json`; the hosted block brief is stale).
- **Scope:** all 52 rules; eight fields per rule (kind, actor, statement, conditions, amounts, formula, overrides, defLinks), Layers 3–7.
- **Corporate/securities intersection:** no CBCA or provincial Securities Act provision was implicated by the reviewed ETA ss. 321–325 closure.

## Mechanical layers

- `check_golden.py --committed-only`: passed.
- `check_counts.py`: passed.
- Block checker: 52 rules; 28 override edges (4 encoded, 24 unencoded); 35 defLinks; quote, override-word, section, and defLink checks passed.
- Accounting: no block-specific vars file, so not run.
- Comparators, boundary suite, and properties: not applicable; the block has no typed formulas.
- `lake build CaLaw`: passed, 127 targets.

## Findings

Fourteen wrong fields and two contestable fields: kind (2), actor (3), statement (4), conditions (5).

- **ETA-322-1:** kind, actor, and statement collapse the Minister’s payment-demand power and the person’s separate immediate payment duty. EN: “the Minister may ... demand payment ... and that amount shall be paid without delay”; FR: “il peut ... exiger le paiement ... Ce montant doit être payé immédiatement.”
- **ETA-322.1-1-AP:** conditions omit the definition’s reporting-period scope: “relating to a particular reporting period of the person” / “pour une période de déclaration donnée d’une personne.”
- **ETA-322.1-1-AD** and **ETA-322.1-1-HD:** conditions omit the subsection (2) authorization scope: “in respect of an authorization under subsection (2)” / “En ce qui concerne l’autorisation prévue au paragraphe (2).”
- **ETA-322.1-3A:** statement omits which fiscal quarter ends the deemed period: “the fiscal quarter of the person that includes the hearing date” / “le trimestre d’exercice de la personne qui comprend la date d’audience.” Conditions also omit the distinct fiscal-year versus other-case branch in subparagraph (a)(i)(B)(I)–(II), EN “where the particular period is a fiscal year” / “in any other case,” FR “si la période donnée est un exercice” / “dans les autres cas.”
- **ETA-322.1-7:** conditions omit “as soon as practicable” / “dès que matériellement possible.”
- **ETA-323-7:** kind, actor, and statement collapse the director’s preference entitlement and the Minister’s certificate-assignment authority. EN: “the director is entitled to any preference” and “which assignment the Minister is empowered to make”; FR: “l’administrateur ... a droit au privilège” and “le ministre est autorisé à céder le certificat.”
- **ETA-324-1:** statement and conditions retain a contestable bilingual difference. EN includes “chairperson”; FR lists “président, trésorier, secrétaire ou cadre analogue.” The raw verdict records both readings and the unresolved question.
- **ETA-325-3:** actor and statement collapse the two payment discharge rules. EN distinguishes “a payment by the transferee ... shall ... discharge their liability” from “a payment by the transferor ... only discharges the transferee’s liability”; FR distinguishes “un paiement fait par le cessionnaire éteint d’autant leur obligation” from “un paiement fait par le cédant n’éteint l’obligation du cessionnaire que...”

The prior second-reading raw files are not committed. The registry summary reports round 1 with one wrong field fixed and ten contestable calls (seven retained), then round 2 with no wrong fields and one contestable call. Item-level disagreements cannot be reconstructed from that summary; this run records additional findings for the fields listed above.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked for all rules.

## Artifacts

- Raw verdicts: `verifications/eta-admin-collection-liability/openai-codex-gpt-6-2026-12-14.json`
- Packets: `verifications/eta-admin-collection-liability/packets-openai-codex-gpt-6-2026-12-14.json`
