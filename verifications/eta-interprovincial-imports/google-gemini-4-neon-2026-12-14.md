# Cross-Family Blind Bilingual Verification: `eta-interprovincial-imports`

- **Act:** Excise Tax Act (`E-15`), pinned XML (`lims:pit-date=2026-10-29`, `lims:current-date=2026-10-29`)
- **Reviewer:** `google/gemini-4-neon` (family: `google`, independent of drafter `anthropic/claude`)
- **Date:** 2026-12-14
- **Protocol:** Blind field-by-field bilingual (`EN` / `FR`, *R. v. Daoust*) audit without reading prior verification reports; 0/62 anchor verification failures against pinned `E-15.xml`.

## Summary

- **Rules audited:** 31 (29 all-ok, 2 with findings)
- **Fields audited:** 248 (`ok`: 245, `wrong`: 0, `missing`: 1, `unclear`: 2)
- **Bilingual (`EN`/`FR`):** `agree`: 28, `diverge-shared-meaning`: 3, `diverge-unresolved`: 0

## Field Findings (`missing`: 1, `unclear`: 2, `wrong`: 0)

- **`IPI-220.09-4` (`220.09(4)`) — `overrides: missing`:** Carves out an explicit exemption from the return-filing duty in `s. 220.09(1)` (`"the person is not required to file a return under this Division"` / `"Aucune déclaration n'est à produire"`). Unlike all 11 other `exemption` rules in this block, `IPI-220.09-4` leaves `overrides` empty.
- **`IPI-220.09-2` (`220.09(2)`) — `kind: unclear`, `actor: unclear`:** Mixed rule imposing an affirmative payment duty (`"the person shall pay the tax to the provincial authority"` / `"la taxe doit être payée à l'autorité provinciale"`) while overriding `s. 220.09(1)`'s return-filing requirement. Encoding it as `applicationGate` / `"the Act"` captures the routing override but understates the affirmative payment duty on the registering person.

## Bilingual (`EN`/`FR`, *R. v. Daoust*) Notes

- **`IPI-220.02-1` (`220.02`):** EN expressly excludes the carrier (`"the other person and not the particular person is deemed..."`), whereas FR frames the deeming passively on the property without an explicit exclusion clause. Shared meaning attributes the bringing exclusively to the principal; encoding matches.
- **`IPI-220.06-1` (`220.06(1)`):** In description `B` para. `(b)`, EN delegates valuation to regulations (`"in the prescribed manner"`), whereas FR delegates to the Minister (`"selon les modalités déterminées par le ministre"`). Both delegate valuation externally; encoding matches.
- **`IPI-220.07-1` (`220.07(1)`):** FR adds an explicit temporal qualifier (`"de payer des droits à ce moment"`), implicit in EN. Shared meaning is identical; encoding matches.

## Formula & Debt Notes

- All 3 typed formulas (`IPI-220.06-1` para. (a) branch, `IPI-220.07-1`, `IPI-220.09-3`) accurately represent the statutory arithmetic. In `IPI-220.09-3`, `excess(taxPayable, prescribedDeduction)` is exact on the statutory domain because the prescribed deduction is by definition `"all or any portion of that tax"`.
