# Steward blind initial reading · Protected premises and film recording #1456

Independent OpenAI Codex GPT-6 Steward, same model family and separate context. December 17, 2026, America/Toronto. Read exact initial draft against the operative bilingual Criminal Code as pinned July 18, 2026, the rule shape and my implementation-free preseal. Author expectations and response were withheld. Offence cases use abstract legal predicates without operational details.

## Exact inputs

- `generator-initial.py` SHA-256 `5f75cf3fb575ea94205da65208d92d96fcecd8b3a610bb71c460743d0e38ca31`
- `export-initial.json` SHA-256 `29146622db54225b63343da9ebfa3ff0d6bdd591168169ffdfd1e268fe7a977b`
- `packet-en.xml` SHA-256 `d20521368276d6cbe2ba53ae76f4f7970e8c26d5834db73053540c2f881237fe`
- `packet-fr.xml` SHA-256 `167e5dfe484b179eedd7335c072f17941796241105d0647759ef8fc0d6f39001`
- `dependencies-en.xml` SHA-256 `91a637f8b30d26ba1c5863e6f1441dfdbbd53be5f31b652dcb3b906a7bd9d63d`
- `dependencies-fr.xml` SHA-256 `bde2b3fcb374a391a3357cba7f9e6bb3a0d80e055f6df2921659234ef08c894f`
- `steward-source-only-preseal.md` SHA-256 `7b94b0c16beb429be273f02f70a7451164bcf0ce303f6958d160d8c817e218ba`


## Findings

- P1 · Sections 431 and 431.1 use “such a person” in English and “cette personne” in French. The same protected person is within the common case. Preserve both formulations and reserve a case turning on whether a different protected person faces the likely danger.
- P2 · Subsection 431.2(2)'s major-economic-loss relationship belongs to the extensive-destruction intent branch. The statement and conditions should preserve the actual-or-likely loss formulation and reserve an outcome-sensitive case if the intended result remains unrealized, rather than implying completed destruction is universally prerequisite.
- P3 · Subsection 431.2(3) contains two alternative non-application relationships. Use an exception edge on each for the explicit operative “does not apply” direction and preserve the introductory greater-certainty language in the quote or note.
- P4 · Subsections 432(1) and (2) should make clear that English locates the making of the recording inside the theatre while French refers to the work shown in a theatre. Reserve an outcome-sensitive case of recording from outside the venue. Keep the shared in-theatre recording facts and distinct commercial-purpose requirement intact.

The two raw D1 results on the subsection 431.2(2) penalty repeat venue terms accounted for on both underlying offence predicates. The penalty's operative condition is the established offence. Inserting venue links on the penalty itself is unnecessary.

## Seven-field matrix

P means the field passes. A finding code identifies fields requiring correction. 153 of 161 fields and 16 of 23 complete records pass.

| Rule | Kind | Actor | Statement | Conditions | Edges | Definition links | Quote |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CC-431-OFFENCE | P | P | P1 | P | P | P | P |
| CC-431-PENALTY | P | P | P | P | P | P | P |
| CC-431.1-OFFENCE | P | P | P1 | P | P | P | P |
| CC-431.1-PENALTY | P | P | P | P | P | P | P |
| CC-431.2-1-DEVICE | P | P | P | P | P | P | P |
| CC-431.2-1-INFRASTRUCTURE | P | P | P | P | P | P | P |
| CC-431.2-1-MILITARY | P | P | P | P | P | P | P |
| CC-431.2-1-PUBLIC-USE | P | P | P | P | P | P | P |
| CC-431.2-1-PUBLIC-TRANSPORT | P | P | P | P | P | P | P |
| CC-431.2-2-HARM | P | P | P | P | P | P | P |
| CC-431.2-2-DESTRUCTION | P | P | P2 | P2 | P | P | P |
| CC-431.2-2-PENALTY | P | P | P | P | P | P | P |
| CC-431.2-3-ARMED-CONFLICT | P | P | P | P | P3 | P | P |
| CC-431.2-3-OFFICIAL-DUTIES | P | P | P | P | P3 | P | P |
| CC-432-1 | P | P | P4 | P | P | P | P |
| CC-432-1-a | P | P | P | P | P | P | P |
| CC-432-1-b | P | P | P | P | P | P | P |
| CC-432-2 | P | P | P4 | P | P | P | P |
| CC-432-2-a | P | P | P | P | P | P | P |
| CC-432-2-b | P | P | P | P | P | P | P |
| CC-432-3-FORFEITURE | P | P | P | P | P | P | P |
| CC-432-3-DISPOSAL | P | P | P | P | P | P | P |
| CC-432-4 | P | P | P | P | P | P | P |

**Verdict** · Changes required on exact initial export.
