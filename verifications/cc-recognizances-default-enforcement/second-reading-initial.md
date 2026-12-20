# Steward first bilingual reading

OpenAI GPT-6 Codex, fresh context independent of the author, same model family. December 16, 2026, America/Toronto. Claim #1409. First-round inputs were the draft generator and export, the pinned Justice Canada English and French scope packets for Criminal Code ss. 770–773, and the project rule-shape and error-pattern guidance. The read preceded the author response and sealed scenarios. This is a same-family source judgment.

- Generator SHA-256: `c77b134ed5d3c07c64a8740ac23d6b2076ba0976613bdb39cfb235299dffaa3b`
- Export SHA-256: `73e4103b68df763f5680469952a5f50ea3ea6e455e4419e634987849c647d1d2`
- English scope-packet SHA-256: `208c8e3bb6f76cfd624765fa38116380f145f9602f399af2fec1a36a325ea980`
- French scope-packet SHA-256: `3c7b481de009f29ffb9eed42ab878880ef26d6cf37bb580e84bbe75c939143dc`

155/161 fields pass, 19/23 rules fully pass. The matrix includes ID/provision/section matching for every row, all pass. Pass means checked against the texts and contract, including absent edges or links.

| Rule | Kind | Actor | Statement | Conditions | Overrides | Definition links | Quote | Source read |
|---|---|---|---|---|---|---|---|---|
| CC-770-1 | Pass | Pass | Pass | R1 | Pass | Pass | Pass | Form 33 endorsement after default; all four contents and court actor present |
| CC-770-2-SEND | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Endorsed instrument must be sent to the clerk |
| CC-770-2-KEEP | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Clerk keeps endorsed instrument with the record |
| CC-770-3 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Endorsed certificate is evidence of its identified default |
| CC-770-4 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Security deposit sent with defaulted instrument under Part XXV |
| CC-771-1-a | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Mandatory hearing upon a qualifying request; additional EN-only counsel wording reserved; special AG definition linked |
| CC-771-1-b | Pass | Pass | R2 | R2 | Pass | Pass | Pass | Registered mail or prescribed service to every principal/surety; state timing in performance |
| CC-771-2 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Complied-with notice and opportunity to be heard precede discretion |
| CC-771-3 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Principal and sureties are judgment debtors each for the ordered amount |
| CC-771-3.1-FILE | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Filing of subsection (2) order is permitted |
| CC-771-3.1-ISSUE | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Filed order triggers Form 34 issuance subject to depositor bar |
| CC-771-3.1-DELIVER | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Issued writ delivered to each sheriff in qualifying territorial divisions |
| CC-771-4-NO-WRIT | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Depositor-specific prohibition and encoded issuance exception |
| CC-771-4-TRANSFER | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Custodian transfers deposit to person entitled by law |
| CC-772-1 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Receiving sheriff follows provincial superior-court civil writ practice for execution and proceeds |
| CC-772-2 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Crown cost entitlement, correct tariff and judge direction |
| CC-773-1 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Insufficient property/proceeds certified by sheriff and qualifying AG application precede judicial power |
| CC-773-2 | Pass | Pass | R3 | R3 | Pass | Pass | Pass | Sureties receive notice of fixed hearing with seven clear days expressed in duty |
| CC-773-3 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Judicial inquiry obligatory at hearing |
| CC-773-3-a | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Discretionary discharge of amount for which surety liable |
| CC-773-3-b | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Discretionary proper order and writ of committal in Form 27 |
| CC-773-4 | Pass | Pass | Pass | R4 | Pass | Pass | Pass | Warrant authorizes custody in one of two statutory locations until satisfaction or sentence expiry |
| CC-773-5 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Federal Attorney General in sections 771 and 773 where subsection 734.4(2) applies |

## Required changes

- R1. Subsection 770(1)(b) limits the information the certificate gives. The reason is supplied if known. The standalone recital condition can read as making an already compliant certificate a prerequisite to endorsement. Keep the content in the duty statement.
- R2. Paragraph 771(1)(b) sets the minimum time for sending or serving notice. State the ten-day minimum in the duty statement. The actual duty triggers are endorsement and receipt, plus a fixed hearing time for the count.
- R3. Subsection 773(2) requires seven clear days’ notice to sureties. State the minimum in the duty statement. Once the hearing is fixed, giving notice is the required performance.
- R4. Subsection 773(4) makes satisfaction and expiry alternative terminating events for confinement. State in the power that confinement ends at the earlier event. Warrant issuance with respect to the person is the authority trigger.

The accounting T1 hit in subsection 770(1) describes the person being subject to the instrument and has no priority target. The special AG definition links preserve its conditional scope. The additional English wording in paragraph 771(1)(a) is transparently reserved because the French text refers to counsel acting on behalf of the Attorney General. The one priority edge in subsection 771(4) targets subsection 771(3.1) and its note limits the conflict to writ issuance against the depositor.
