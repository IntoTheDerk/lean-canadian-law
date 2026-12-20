# Blind Cross-Family Bilingual Verification: `cc-forgery-documents`

- **Block:** `cc-forgery-documents` (*Criminal Code*, R.S.C., 1985, c. C-46, Part IX, `ss. 366–378`, 12 live sections; `ss. 370, 371, 373` repealed)
- **Statement hash:** `stmt-6f9f8b01` (claim issue `#1244`, split `#1139`, parent `#976`)
- **Drafting family:** OpenAI Codex (`GPT-6 Luna`)
- **Judging family (cross-family):** Google Gemini (`google/gemini-4-neon`, independent blind bilingual Lawyer Agent subagent, operated by `@djennings016`)
- **Date:** 2026-12-16
- **Source version:** Justice Canada consolidated *Criminal Code* XML (`C-46.xml`, EN & FR, `lims:pit-date="2026-10-29"`)
- **Packet authority:** Strict packet-only blindness — read ONLY `results/cc-forgery-documents-rules.json` and the extracted EN & FR `C-46.xml` text for `ss. 366–378` (no generator, Lean file, prior verification, git log, or registry file read).

---

## 1. Summary & Tallies

| Metric | Count |
|---|---:|
| Completeness (`ss. 366–378`) | **PASS** (12/12 live sections covered; 3 repealed sections `370, 371, 373` omitted) |
| Rules audited | **55** |
| Fields audited (`55 × 8`) | **440** |
| `ok` | **426** |
| `wrong` | **5** |
| `missing` | **6** |
| `contestable` | **3** |
| Rules all-`ok` | **44 / 55** |
| Bilingual (*R. v. Daoust*): `agree` | **51** |
| Bilingual (*R. v. Daoust*): `diverge-shared-meaning` | **4** |
| Bilingual (*R. v. Daoust*): `diverge-escalate` | **0** |

---

## 2. Findings (14 Non-`ok` Fields Across 11 Rules)

### `wrong` (5)

1. **`CC-366-3` (`366(3)`) — `overrides` & `defLinks` (`wrong`)**
   - **EN:** `"Forgery is complete as soon as a document is made with the knowledge and intent referred to in subsection (1), notwithstanding that the person who makes it does not intend that any particular person should use or act on it as genuine or be induced, by the belief that it is genuine, to do or refrain from doing anything."`
   - **FR:** `"Le faux est consommé dès qu’un document est fait avec la connaissance et l’intention mentionnées au paragraphe (1), bien que la personne qui le fait n’ait pas l’intention qu’une personne en particulier s’en serve ou y donne suite comme authentique ou soit persuadée, le croyant authentique, de faire ou de s’abstenir de faire quelque chose."`
   - **Issue:** Encodes `"notwithstanding that..."` as two `"notwithstanding"` overrides targeting `366(1)(a)` and `366(1)(b)`. Both EN syntax and FR `"bien que"` (concessive, not `"malgré"`/`"nonobstant"`) confirm this is a concessive completion rule that *requires* `366(1)` knowledge and intent, not a statutory override.

2. **`CC-366-4` (`366(4)`) — `overrides` & `defLinks` (`wrong`)**
   - **EN:** `"Forgery is complete notwithstanding that the false document is incomplete or does not purport to be a document that is binding in law, if it is such as to indicate that it was intended to be acted on as genuine."`
   - **FR:** `"Le faux est consommé, bien que le document faux soit incomplet ou ne soit pas donné comme étant un document qui lie légalement, s’il est de nature à indiquer qu’on avait l’intention d’y faire donner suite comme authentique."`
   - **Issue:** Same false-positive override error as `CC-366-3`: `"notwithstanding that..."` / `"bien que..."` is concessive, not a statutory override of `366(1)(a)` or `366(1)(b)`.

3. **`CC-368.2` (`368.2`) — `overrides` & `defLinks` (`wrong`)**
   - **EN:** `"No public officer, as defined in subsection 25.1(1), is guilty of an offence under any of sections 366 to 368.1 if the acts alleged to constitute the offence were committed by the public officer for the sole purpose of establishing or maintaining a covert identity for use in the course of the public officer’s duties or employment."`
   - **FR:** `"Le fonctionnaire public, au sens du paragraphe 25.1(1), ne peut être reconnu coupable d’une infraction prévue à l’un des articles 366 à 368.1 si les actes qui constitueraient l’infraction ont été accomplis dans le seul but d’établir ou de préserver une identité cachée pour son utilisation dans le cadre de ses fonctions ou de son emploi."`
   - **Issue:** Marks `"offences under ss. 366 to 368.1"` as `targetEncoded: false`, whereas every offence in `ss. 366–368.1` (`366(1)(a)–(b)`, `368(1)(a)–(d)`, `368.1`) is encoded in this block and can be linked atomically with `targetEncoded: true`.

4. **`CC-372-1` (`372(1)`) — `conditions` (`wrong`)**
   - **EN:** `"Everyone commits an offence who, with intent to injure or alarm a person, conveys information that they know is false, or causes such information to be conveyed by letter or any means of telecommunication."`
   - **FR:** `"Commet une infraction quiconque, avec l’intention de nuire à quelqu’un ou de l’alarmer, transmet ou fait en sorte que soient transmis par lettre ou tout moyen de télécommunication des renseignements qu’il sait être faux."`
   - **Issue:** Third condition restricts `"by letter or any means of telecommunication"` to `"if causing another to convey information"`. Under *R. v. Daoust*, the unambiguous FR text establishes the shared meaning that the medium requirement applies to **both** direct conveyance and causing conveyance.

5. **`CC-377-1-B` (`377(1)(b)`) — `conditions` (`wrong`)**
   - **EN:** `"inserts or causes to be inserted in a register or copy referred to in paragraph (a) an entry, that he knows is false, of any matter relating to a birth, baptism, marriage, death or burial, or erases any material part from that register or copy,"`
   - **FR:** `"insère ou fait insérer, dans un registre ou une copie que mentionne l’alinéa a), une inscription qu’il sait être fausse au sujet d’une naissance, d’un baptême, d’un mariage, d’un décès ou d’une sépulture, ou efface de ce registre ou de cette copie toute partie essentielle;"`
   - **Issue:** Lists `"the entry is known to be false"` as a conjunctive condition for the whole rule, even though `377(1)(b)` has two disjunctive branches (inserting a known false entry **or** erasing any material part), and omits the `"material part"` requirement for erasure from `conditions`.

### `missing` (6)

6. **`CC-366-1-A` (`366(1)(a)`) — `citation/quote` (`missing`)**
   - **EN:** `"Every one commits forgery who makes a false document, knowing it to be false, with intent (a) that it should in any way be used or acted on as genuine, to the prejudice of any one whether within Canada or not;"`
   - **FR:** `"Commet un faux quiconque fait un faux document le sachant faux, avec l’intention, selon le cas: a) qu’il soit employé ou qu’on y donne suite, de quelque façon, comme authentique, au préjudice de quelqu’un, soit au Canada, soit à l’étranger;"`
   - **Issue:** `quote` contains only the `366(1)` chapeau and omits the operative text of paragraph `(a)`.

7. **`CC-377-1-B` (`377(1)(b)`) — `statement` (`missing`)**
   - **EN:** `"inserts or causes to be inserted..."` / **FR:** `"insère ou fait insérer..."`
   - **Issue:** `statement` omits `"or causes to be inserted"`.

8. **`CC-378-A` (`378(a)`) — `actor/subject` (`missing`)**
   - **EN:** `"being authorized or required by law to make or issue a certified copy..."` / **FR:** `"ayant, d’après la loi, l’autorisation ou l’obligation de faire ou d’émettre..."`
   - **Issue:** `actor` omits `"make or"` before `"issue"`.

9. **`CC-378-A` (`378(a)`) — `conditions` (`missing`)**
   - **EN / FR:** Same anchor as #8.
   - **Issue:** First condition omits `"make or"` before `"issue"`.

10. **`CC-378-B` (`378(b)`) — `actor/subject` (`missing`)**
    - **EN:** `"not being authorized or required by law to make or issue a certified copy..."` / **FR:** `"n’ayant, d’après la loi, ni l’autorisation ni l’obligation de faire ou d’émettre..."`
    - **Issue:** `actor` omits `"make or"` before `"issue"`.

11. **`CC-378-B` (`378(b)`) — `conditions` (`missing`)**
    - **EN / FR:** Same anchor as #10.
    - **Issue:** First condition omits `"make or"` before `"issue"`.

### `contestable` (3)

12. **`CC-368.1` (`368.1`) — `statement` (`contestable`)**
    - **EN:** `"exports from Canada, imports into Canada"` / **FR:** `"exporte du Canada ou importe au Canada"`
    - **Issue:** `statement` compresses to `"exporting, importing"`, dropping the Canadian territorial nexus (preserved in `quote`).

13. **`CC-376-2-B` (`376(2)(b)`) — `statement` (`contestable`)**
    - **EN:** `"sells, or exposes for sale, or has in his possession a counterfeit mark"` / **FR:** `"vend ou expose en vente ou a en sa possession une marque contrefaite"`
    - **Issue:** Paraphrases `"exposes for sale"` as `"offering for sale"`, which is broader than physical exposure.

14. **`CC-377-1-A` (`377(1)(a)`) — `conditions` (`contestable`)**
    - **EN:** `"a register... required or authorized by law to be kept in Canada, or a copy... required by law to be transmitted to a registrar or other officer"` / **FR:** `"un registre... que la loi oblige ou autorise à tenir au Canada, ou une copie... que la loi prescrit de transmettre à un registrateur ou autre fonctionnaire"`
    - **Issue:** Conflates the two branches into `"required or authorized by law to be kept or transmitted in Canada"`, slightly broadening the copy branch.

---

## 3. Bilingual *R. v. Daoust* Observations

- **`agree`:** 51 rules.
- **`diverge-shared-meaning`:** 4 rules:
  1. `CC-368.1` (`368.1`): EN `"adapted"` vs. FR `"modifié"` (narrower shared meaning: modified).
  2. `CC-372-1` (`372(1)`): EN medium phrase ambiguous vs. FR unambiguous application to both conveyance and causing conveyance (shared meaning contradicts condition 3; Finding #4).
  3. `CC-375-CONDUCT` (`375`): EN `"demands"` vs. FR `"demande formellement"` (narrower shared meaning: formal demand).
  4. `CC-376-3-MARK` (`376(3)`): EN `"brand"` vs. FR `"signe"`, and EN `"board, commission or agent"` vs. FR `"un office, un bureau, un conseil, une commission, un agent ou un mandataire"`.
- **`diverge-escalate`:** 0 rules.

---

## 4. Not Checked

- External statutory definitions outside `ss. 366–378` (`s. 321` `"false document"`, `"document"`, `"exchequer bill paper"`, `"revenue paper"`; `s. 25.1(1)` `"public officer"`; `s. 4(3)` `"possession"`).
- General sentencing, party-liability, attempt, and burden-of-proof rules outside `ss. 366–378` (`ss. 21, 24, 787(1), 794`).
- Case-law interpretations of statutory terms (`"prejudice"`, `"material"`, `"intent to defraud"`, `"fraudulently"`, `"indecent"`, `"harass"`, `"telecommunication"`).
- Lean formalization files, generator scripts, registry files, git history, and prior verification artifacts (excluded per strict packet-only blindness constraint).
