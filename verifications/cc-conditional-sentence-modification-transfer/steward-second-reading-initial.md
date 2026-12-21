# Steward blind initial reading · Conditional sentence modification and transfer #1455

Independent OpenAI Codex GPT-6 Steward, same model family and separate context. December 17, 2026, America/Toronto. Read exact draft against the operative bilingual Criminal Code as pinned July 18, 2026, the project rule shape and my source-only preseal. Author cases and notes were withheld.

## Exact inputs

- `generator-initial.py` SHA-256 `7baa1219500f63739543d946b4bade700537bc89f3536dcad53e17eafbd5ef23`
- `export-initial.json` SHA-256 `c9907e0bd9a3d5ffe2c74d75d99f6eaa357e72db5538c50510de6c433e60745b`
- `packet-en.xml` SHA-256 `70270e5588c26b60ac6d4678398409f7121097a167daf10dfca61394616b94bb`
- `packet-fr.xml` SHA-256 `79981ffd650fefa5ed59528b866f2a2745d0495973273a864d2717a3486727f8`
- `steward-source-only-preseal.md` SHA-256 `e7711dc158f1a28aa477c35142f21d60b5ec902400937e0ce2665fb7149e070c`


## Findings

- T1 · Subsection 742.4(1) should preserve English desirability and French justification in the supervisor’s view, with a reserve for the outcome-sensitive difference.
- T2 · Add the existing definition of court for Part XXIII where the operative record uses that actor or role. In the subsection 742.5(1) transfer-power record, remove the out-of-scope Attorney General definition link because the separate consent provisions own that term.
- T3 · Both subsection 742.4(3) statements should preserve application at a subsection (2) hearing and the adapted application under subsection (5), consistently with their current conditions.
- T4 · Specify which different territorial division qualifies for subsection 742.5(1), namely a division other than where the order was made. Under subsection (1.1), state the separately framed French consent requirements and explicitly reserve the dual-trigger case, while preserving each common single-trigger branch. The reverse exception edge must target the originating court’s transfer power, without also naming the same-numbered receiving court enforcement rule.
- T5 · The subsection 742.5(2) fallback court must be in the same province as the unable issuing or transferee court. Make the condition explicit where an order already crossed provinces.

The initial reading preserved the shared seven-day routes and 30-day hearing deadline, including the English continued subsection text. The automatic-effect timing and request-versus-order reserve, mandatory hearing on a party proposal, chambers permission and separate as-if enforcement effect remain properly distinct. This report does not apply those rules to a particular proceeding.

## Seven-field matrix

P means the field passes. Finding codes identify fields requiring change. 99 of 119 fields and three of 17 complete records pass.

| Rule | Kind | Actor | Statement | Conditions | Edges | Definition links | Quote |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CC-742.4-1 | P | P | T1 | P | P | T2 | P |
| CC-742.4-2-a | P | P | P | P | P | T2 | P |
| CC-742.4-2-b | P | P | P | P | P | T2 | P |
| CC-742.4-2-HEAR | P | P | P | P | P | T2 | P |
| CC-742.4-3-a | P | P | T3 | P | P | T2 | P |
| CC-742.4-3-b | P | P | T3 | P | P | T2 | P |
| CC-742.4-4-EFFECT | P | P | P | P | P | T2 | P |
| CC-742.4-4-NOTICE | P | P | P | P | P | T2 | P |
| CC-742.4-5-APPLY | P | P | P | P | P | P | P |
| CC-742.4-5-HEAR | P | P | P | P | P | T2 | P |
| CC-742.4-6 | P | P | P | P | P | T2 | P |
| CC-742.5-1-TRANSFER | P | P | P | T4 | P | T2 | P |
| CC-742.5-1-ENFORCE | P | P | P | P | P | T2 | P |
| CC-742.5-1.1 | P | P | T4 | P | T4 | P | P |
| CC-742.5-1.1-a | P | P | P | P | P | P | P |
| CC-742.5-1.1-b | P | P | P | P | P | P | P |
| CC-742.5-2 | P | P | P | T5 | P | T2 | P |

**Verdict** · Changes required on exact initial export.
