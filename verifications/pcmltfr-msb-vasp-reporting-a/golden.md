# Golden expectations: pcmltfr-msb-vasp-reporting-a

Written from the official XML before any rule data was drafted. Source: SOR/2002-184, sections 29.1 to 35.1 in the stated scope.

## G1: domestic large cash record and requested transport

### Section 31

- Expected kind: `duty`.
- Expected actor: a money services business.
- Expected operative result: keep a large cash transaction record for each amount of at least $10,000 in cash received from a person or entity in a single transaction.
- Expected conditions: the $10,000 inclusive threshold; cash; receipt from a person or entity; a single transaction; the source exclusion for a financial entity or public body, including receipt from a person acting for such a client.
- Expected override edges on section 31: one `exception` edge for the excluded source category, with no encoded provision target.
- Typed representation expectation: the current `Cond` type has no money services transaction domain and cannot express this threshold. Keep the threshold in prose conditions as marked debt, and carry $10,000 as an exact amount. Do not invent a formula.

### Section 32.1(a), combined with section 31

- Expected kind: `exemption`.
- Expected conditions: cash or virtual currency is received only for transport to or from a person or entity referred to in section 5 of the Act; that person or entity requested the transport; the amount is not declared to the money services business and cannot readily be determined by it.
- Expected override edges: `exception` edges to `30(1)(a)`, `30(1)(f)`, `31`, and `32`, all resolved inside this block.
- Expected combination: when all paragraph (a) conditions hold, the section 31 record duty and the section 30 cash and virtual currency report duties are displaced, as is the section 32 record duty.

## G2: domestic large virtual currency record and Bank of Canada transport

### Section 32

- Expected kind: `duty`.
- Expected actor: a money services business.
- Expected operative result: keep a large virtual currency transaction record for each amount of at least $10,000 in virtual currency received from a person or entity in a single transaction.
- Expected conditions: the $10,000 inclusive threshold; virtual currency; receipt from a person or entity; a single transaction; the same excluded source category as section 31.
- Expected override edges on section 32: one `exception` edge for the excluded source category, with no encoded provision target.
- Typed representation expectation: prose threshold as marked debt for the same reason as G1, with $10,000 carried as an exact amount and no invented formula.

### Section 32.1(b), combined with section 32

- Expected kind: `exemption`.
- Expected conditions: cash or virtual currency is received only for transport between the Bank of Canada and a person or entity in Canada.
- Expected override edges: `exception` edges to `30(1)(a)`, `30(1)(f)`, `31`, and `32`, all resolved inside this block.
- Expected combination: qualifying Bank of Canada transport displaces the large virtual currency record duty, the large cash record duty, and both domestic receipt report duties.

## G3: one international transfer with initiation and final receipt

### Section 30(1)(d) and section 30(1)(e)

- Expected kind for each rule: `duty`.
- Expected actor for each rule: a money services business.
- Expected conditions for paragraph (d): initiation at the request of a person or entity; an international electronic funds transfer of at least $10,000 in a single transaction; the business also finally receives or is to finally receive it; report with Schedule 2 information.
- Expected conditions for paragraph (e): final receipt of an international electronic funds transfer of at least $10,000 in a single transaction; the business also initiated it; report with Schedule 3 information.
- Expected override edges: none on either paragraph.
- Expected combination: a business that both initiates and finally receives the same qualifying international transfer has both report duties. The encoding must not collapse paragraphs (d) and (e) into one duty or silently omit the duplicate report in paragraphs (b) and (c).

## G4: electronic funds transfer definition

### Regulation section 1(2), electronic funds transfer

- Expected kind: `definition`.
- Expected operative result: capture transmission of instructions for the transfer of funds, including initiation and final receipt by the same person or entity, with only SWIFT MT-103 messages and their equivalent included for SWIFT.
- Expected conditions: exclude beneficiary cash withdrawals, direct deposits and pre-authorized debits, cheque imaging and presentment, clearing or settlement transmissions between the parties, and the stated internal treasury management transmissions. Repealed paragraph (a) carries no rule.
- Expected override edges: none. The exclusions are conditions inside the definition, not overrides of another provision.
- Expected definition links: `PCMLTFR-D-ACT`, `PCMLTFR-D-ENTITY`, and `PCMLTFR-D-PERSON` where their terms are used. `funds` and `SWIFT` remain named nested definition gaps rather than dangling definition links.

## Kernel checks planned from these expectations

- Golden kind and exact-amount checks for sections 31 and 32.
- Combination edge checks for section 32.1(a) and (b), each reaching all four domestic duties.
- A coexistence check for the distinct paragraph 30(1)(d) and (e) duty rules.
- A kind and exclusion-condition check for the electronic funds transfer definition.
- Equivalent foreign business transport checks for section 35.1 are also planned so the domestic and foreign patterns cannot diverge accidentally.
