# Cross-Family Blind Bilingual Verification: `cpp-admin-core`

- **Act:** Canada Pension Plan (`C-8`), pinned XML (`lims:pit-date=2024-12-17`, `lims:current-date=2026-10-19`)
- **Reviewer:** `google/gemini-4-neon` (family: `google`, independent of drafter `anthropic/claude`)
- **Date:** 2026-12-14
- **Protocol:** Blind field-by-field bilingual (`EN` / `FR`, *R. v. Daoust*) audit without reading prior verification reports; 0/94 anchor verification failures against pinned `C-8.xml`.

## Summary

- **Rules audited:** 47 (42 all-ok, 5 with findings)
- **Fields audited:** 376 (`ok`: 370, `wrong`: 2, `missing`: 4, `unclear`: 0)
- **Bilingual (`EN`/`FR`):** `agree`: 40, `diverge-shared-meaning`: 7, `diverge-unresolved`: 0

## Field Findings (`wrong`: 2, `missing`: 4, `unclear`: 0)

1. **Out-of-scope `defLinks` violating `ss. 104(1)–(2)` (`wrong`: 2):**
   - **`CPP-106-1` (`106(1)`) & `CPP-106-2` (`106(2)`) — `defLinks: wrong`:** Both link `CPP-104-ADMIN` (`"administration"`), but `s. 104(1)` restricts its definitions strictly to `ss. 104, 104.1 and 105`, and `s. 104(2)` expressly provides that those definitions do not affect the interpretation of those words in any other provision of the Act.
2. **Missing `overrides` edges (`missing`: 4):**
   - **`CPP-92-3` (`92(3)`):** Opens with `"Despite any other Act or law"` / `"Malgré toute autre loi ou règle de droit"` (`notwithstanding` omitted).
   - **`CPP-103-3` (`103(3)`):** Expressly modifies how `s. 41(6)` is read (`"as though for the reference therein ... there were substituted"` / `"comme si la mention ... était remplacée"`; `deeming` targeting `"41(6)"` omitted).
   - **`CPP-104p1-1` (`104.1(1)`):** Opens with `"Despite any other Act or law"` / `"Malgré toute autre loi ou règle de droit"` (`notwithstanding` omitted).
   - **`CPP-106-1` (`106(1)`):** Expressly subordinates the power via `"subject to any other Act of Parliament or any Act of the legislature of a province"` / `"sous réserve de toute autre loi fédérale et de toute loi provinciale"` (`subjectTo` omitted).

## Bilingual (`EN`/`FR`, *R. v. Daoust*) Notes

- **`CPP-97-2` (`97(2)`):** EN prints a typographical slip (`"in respect of this self-employed earnings"`), whereas FR cleanly prints `"sur ses gains provenant du travail qu'elle exécute pour son propre compte"`.
- **`CPP-103-1` (`103(1)`):** EN measures the 5-year limitation from `"when the subject-matter of the prosecution arose"`, whereas FR measures from commission (`"à compter de sa perpétration"`).
- **`CPP-104-ADMIN` (`104(1)`):** EN lists four items (`development, operation, evaluation and enforcement`), whereas FR lists three (`conception, l'évaluation et le contrôle d'application`) because the defined term `mise en oeuvre` itself carries `operation`.
- **`CPP-104p1-2` (`104.1(2)`):** EN says `"obtained under this section"`, whereas FR specifies `"obtenus au titre du paragraphe (1)"`.
- **`CPP-106-1` (`106(1)`):** FR adds `"exigés par l'application de la présente loi ou de ses règlements"`, implicit in EN's `"in the course of their employment"`.
- **`CPP-106-2` (`106(2)`):** Stark statutory divergence: EN permits `accept[ing]` an oath/affidavit administered/given by an officer of a Schedule I/IV/V federal or provincial department, whereas FR says `"faire prêter les serments et recevoir les affidavits ... de tout agent"`.
- **`CPP-107p1` (`107.1`):** EN uses mandatory `"shall dispose of"`, whereas FR uses permissive `"peut ... les employer, gérer ou aliéner, pourvu qu'il respecte les conditions"` (power to use, manage, or dispose subject to terms).
