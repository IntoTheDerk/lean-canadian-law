# Source-only pre-seal: CC mental-disorder enforcement

- **Role:** independent source-first steward
- **Model family/version:** OpenAI Codex
- **Date:** 2026-12-16
- **Source version:** Justice Canada laws-lois-xml commit `855cdfc65207a6906c414e09a77d7f93267c5356`; C-46 English/French PIT 2026-07-18
- **Basis:** supplied statutory text and `docs/rule-shape.md` only

Expectations below are sealed before inspecting any rule encoding, golden case, or review comment. Cases state expected outcomes for direct mechanical comparison; `MUST`/`MAY` describe the statutory result on the stated facts.

## Expected rules and cases

### CC 672.9 — cross-province execution or service

- **Kind:** permission.
- **Actor / core:** Any warrant or process related to an assessment order or disposition in respect of an accused may be executed or served anywhere in Canada outside the province where that order or disposition was made, as if issued in the province of execution/service.
- **Edge:** `deeming` to the subject matter “issued in the province where executed or served”; words: “as if it had been issued in that province.”
- **Cases:** (1) Related process, execution in another Canadian province: **MAY**, with local-province-as-issued deeming. (2) Same province as order: provision supplies no cross-province authorization. (3) Place outside Canada: **MAY not** under this provision. (4) No relation to an assessment order or disposition concerning the accused: **MAY not** under this provision.

### CC 672.92(3) — bring unreleased arrested accused before local justice

- **Kind:** duty.
- **Actor / core:** If a peace officer does not release the accused, take the accused before a justice with jurisdiction in the arrest territorial division without unreasonable delay and no later than 24 hours after arrest.
- **Cases:** (1) Accused not released; local justice available; 23 hours elapsed: **MUST** take before that justice without unreasonable delay. (2) Same, 24 hours elapsed: deadline has been reached; the duty required appearance by then. (3) Accused released: this subsection’s bring-before duty is not triggered. (4) Accused arrested in a different division from the justice’s jurisdiction: that justice does not satisfy the stated territorial condition.

### CC 672.92(4) — special arrest/disposition route

- **Kind:** duty.
- **Actor / core:** When a peace officer arrests under s. 672.91 an accused subject to a s. 672.54(c) disposition, take the accused before a justice with jurisdiction in the arrest territorial division without unreasonable delay and within 24 hours.
- **Cases:** (1) Both arrest-under-672.91 and 672.54(c) disposition hold: **MUST** bring before a justice in the arrest division within 24 hours, without unreasonable delay. (2) Arrest is not under 672.91: this subsection’s duty is not triggered. (3) No 672.54(c) disposition: this subsection’s duty is not triggered. (4) Justice is not in arrest division: stated destination condition is unsatisfied.

### CC 672.92(5) — unavailable justice fallback

- **Kind:** duty.
- **Actor / core:** If a justice described in (3) or (4) is unavailable within 24 hours after arrest, take the accused before a justice as soon as practicable.
- **Cases:** (1) Described justice unavailable within 24 hours: **MUST** take before a justice as soon as practicable. (2) Described justice available within 24 hours: fallback is not triggered; ordinary subsection (3) or (4) timing/destination applies. (3) Fallback justice need not be described as territorially local by this subsection’s English text; French says “un tel juge de paix” (such a justice), so preserve and flag this bilingual scope edge rather than silently narrowing or broadening it.
- **Edge/exception:** This is a conditional fallback to the 24-hour path in (3)/(4), triggered by non-availability; encode the trigger as a condition/exception edge only if the edge represents a provision-level relation. Do not treat it as permission to delay when a described justice is available.

### CC 672.93(1) — release unless reasonable grounds

- **Kind:** duty.
- **Actor / core:** A justice before whom an accused is brought under s. 672.92 shall release the accused unless satisfied there are reasonable grounds to believe the accused contravened or failed to comply with a disposition or assessment order.
- **Cases:** (1) Brought under 672.92; no such reasonable-grounds satisfaction: **MUST release**. (2) Brought under 672.92; justice is satisfied of reasonable grounds of contravention/failure concerning a disposition or assessment order: release duty’s stated exception applies. (3) Grounds concern conduct other than contravention/failure to comply with either named type of order: exception does not apply. (4) Not brought under 672.92: this subsection’s release rule is not triggered.
- **Edge:** `exception` from the release duty, keyed to “unless the justice is satisfied that there are reasonable grounds to believe…”; preserve both the required satisfaction and the specified contravention/failure subject matter.

### CC 672.94 — Review Board authority and duties after notice

- **Kinds:** two rules: **power** (may exercise powers) and **duty** (shall perform duties).
- **Actor / core:** Where a Review Board receives notice under 672.93(1.1) or (2), it may exercise powers and shall perform duties mentioned in 672.5 and 672.81–672.83 as if reviewing a disposition.
- **Edges:** Each rule has a `deeming` edge to the subject matter “the Review Board is reviewing a disposition”; words: “as if the Review Board were reviewing a disposition.”
- **Cases:** (1) Board receives notice under 672.93(1.1): **MAY** exercise specified powers and **MUST** perform specified duties, under the disposition-review deeming. (2) Notice under 672.93(2): same. (3) No notice under either cited subsection: neither norm is activated by this section. (4) Action/power/duty outside 672.5 and 672.81–672.83: not authorized or required by this provision. (5) French says “à l’égard de l’accusé” (with respect to the accused), an express scope phrase to retain in the actor/conditions expectation.
