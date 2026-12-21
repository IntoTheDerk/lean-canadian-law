#!/usr/bin/env python3
"""Generate CaLaw/Rules/CcPublicMilitaryStores.lean and results/cc-public-military-stores-rules.json.

Criminal Code (R.S.C., 1985, c. C-46), Part X, ss. 416-421.
Pinned Criminal Code XML: pit-date / lastAmendedDate 2026-07-18, current-date 2026-07-21
  (EN src-data/laws-lois-xml/eng/acts/C-46.xml LF sha256:acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518;
   FR src-data/laws-lois-xml/fra/lois/C-46.xml LF sha256:b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679).
Amendment history:
  - s. 416: R.S., c. C-34, s. 374.
  - s. 417: R.S., 1985, c. C-46, s. 417; S.C. 2018, c. 29, s. 48; S.C. 2019, c. 25, s. 158.
  - s. 418: R.S., 1985, c. C-46, s. 418; S.C. 2003, c. 21, s. 6.1.
  - s. 419: R.S., 1985, c. C-46, s. 419; S.C. 2018, c. 29, s. 49.
  - s. 420: R.S., c. C-34, s. 378.
  - s. 421: R.S., c. C-34, s. 379.
Landed definition providers:
  - CC-2-PERSON: CaLaw.Rules.CcAppealsSupremeCourt (rule_CC_2_PERSON)
  - CC-2-ORG: CaLaw.Rules.PartiesDefences (rule_CC_2_ORG)
  - CC-2-REP: CaLaw.Rules.PartiesDefences (rule_CC_2_REP)
  - CC-2-PROP: CaLaw.Rules.FoundationsGeneral (rule_CC_2_PROP)
  - CC-417-3: local (rule_CC_417_3)
Claim #1774 (Steward-approved eight-way split recorded on #1671, Ref #976).
Statement hash: stmt-464bad8c.
"""

from __future__ import annotations

import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEAN_OUT = ROOT / "CaLaw" / "Rules" / "CcPublicMilitaryStores.lean"
JSON_OUT = ROOT / "results" / "cc-public-military-stores-rules.json"
EN_XML = ROOT / "src-data" / "laws-lois-xml" / "eng" / "acts" / "C-46.xml"
FR_XML = ROOT / "src-data" / "laws-lois-xml" / "fra" / "lois" / "C-46.xml"

EXPECTED_EN_SHA256 = "acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518"
EXPECTED_FR_SHA256 = "b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"

SECTION_LABELS = ["416", "417", "418", "419", "420", "421"]

DEFINITION_PROVIDER_REFS = [
    "CcAppealsSupremeCourt.rule_CC_2_PERSON.id",
    "PartiesDefences.rule_CC_2_ORG.id",
    "PartiesDefences.rule_CC_2_REP.id",
    "FoundationsGeneral.rule_CC_2_PROP.id",
    "rule_CC_417_3.id",
]

RULES = [
    {
        "id": "CC-416",
        "provision": "416",
        "section": "416",
        "kind": "power",
        "actor": "the Governor in Council",
        "statement": (
            "The Governor in Council may, by notice to be published in the Canada Gazette, "
            "prescribe distinguishing marks that are appropriated for use on public stores to "
            "denote the property of Her Majesty therein, whether the stores belong to Her Majesty "
            "in right of Canada or to Her Majesty in any other right."
        ),
        "conditions": [
            "Notice is to be published in the Canada Gazette."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "The Governor in Council may, by notice to be published in the Canada Gazette, prescribe distinguishing marks that are appropriated for use on public stores to denote the property of Her Majesty therein, whether the stores belong to Her Majesty in right of Canada or to Her Majesty in any other right.",
        "defLinks": ["CC-2-PROP"],
        "formula": None,
    },
    {
        "id": "CC-417-3",
        "provision": "417(3)",
        "section": "417",
        "kind": "definition",
        "actor": "the Act",
        "statement": (
            "For the purposes of section 417, distinguishing mark means a distinguishing mark "
            "that is appropriated for use on public stores pursuant to section 416."
        ),
        "conditions": [],
        "amounts": [],
        "overrides": [],
        "quote": "For the purposes of this section, distinguishing mark means a distinguishing mark that is appropriated for use on public stores pursuant to section 416.",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-417-1-a",
        "provision": "417(1)(a)",
        "section": "417",
        "kind": "prohibition",
        "actor": "every person",
        "statement": (
            "Every person who, without lawful authority, applies a distinguishing mark to "
            "anything is guilty of an indictable offence and liable to imprisonment for a term "
            "of not more than two years, or is guilty of an offence punishable on summary conviction."
        ),
        "conditions": [
            "The person applies a distinguishing mark to anything.",
            "The person acts without lawful authority."
        ],
        "amounts": [
            ["maximum imprisonment on indictment, years", 2, 1]
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "417(1)(a) prohibition on applying a distinguishing mark",
                "targetEncoded": False,
                "words": "without lawful authority",
                "note": "Lawful-authority carve-out scoped to applying a distinguishing mark under s. 417(1)(a)."
            }
        ],
        "quote": "without lawful authority applies a distinguishing mark to anything",
        "defLinks": ["CC-2-PERSON", "CC-417-3"],
        "formula": None,
    },
    {
        "id": "CC-417-1-b",
        "provision": "417(1)(b)",
        "section": "417",
        "kind": "prohibition",
        "actor": "every person",
        "statement": (
            "Every person who, with intent to conceal the property of Her Majesty in public "
            "stores, removes, destroys, or obliterates, in whole or in part, a distinguishing "
            "mark is guilty of an indictable offence and liable to imprisonment for a term of "
            "not more than two years, or is guilty of an offence punishable on summary conviction."
        ),
        "conditions": [
            "The person removes, destroys, or obliterates, in whole or in part, a distinguishing mark.",
            "The person acts with intent to conceal the property of Her Majesty in public stores."
        ],
        "amounts": [
            ["maximum imprisonment on indictment, years", 2, 1]
        ],
        "overrides": [],
        "quote": "with intent to conceal the property of Her Majesty in public stores, removes, destroys or obliterates, in whole or in part, a distinguishing mark.",
        "defLinks": ["CC-2-PERSON", "CC-2-PROP", "CC-417-3"],
        "formula": None,
    },
    {
        "id": "CC-417-2",
        "provision": "417(2)",
        "section": "417",
        "kind": "prohibition",
        "actor": "every person",
        "statement": (
            "Every person who, without lawful authority, receives, possesses, keeps, sells, or "
            "delivers public stores that they know bear a distinguishing mark is guilty of an "
            "indictable offence and liable to imprisonment for a term not exceeding two years, "
            "or an offence punishable on summary conviction."
        ),
        "conditions": [
            "The person receives, possesses, keeps, sells, or delivers public stores.",
            "The person knows the public stores bear a distinguishing mark.",
            "The person acts without lawful authority."
        ],
        "amounts": [
            ["maximum imprisonment on indictment, years", 2, 1]
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "417(2) prohibition on unlawful transactions in marked public stores",
                "targetEncoded": False,
                "words": "without lawful authority",
                "note": "Lawful-authority carve-out scoped to receiving, possessing, keeping, selling, or delivering marked public stores under s. 417(2)."
            }
        ],
        "quote": "Every person who, without lawful authority, receives, possesses, keeps, sells or delivers public stores that they know bear a distinguishing mark is guilty of",
        "defLinks": ["CC-2-PERSON", "CC-417-3"],
        "formula": None,
    },
    {
        "id": "CC-418-1",
        "provision": "418(1)",
        "section": "418",
        "kind": "prohibition",
        "actor": "every one",
        "statement": (
            "Every one who knowingly sells or delivers defective stores to Her Majesty, or "
            "commits fraud in connection with the sale, lease, or delivery of stores to Her "
            "Majesty or the manufacture of stores for Her Majesty, is guilty of an indictable "
            "offence and liable to imprisonment for a term not exceeding fourteen years."
        ),
        "conditions": [
            "The person either knowingly sells or delivers defective stores to Her Majesty, or commits fraud in connection with the sale, lease, or delivery of stores to Her Majesty or the manufacture of stores for Her Majesty."
        ],
        "amounts": [
            ["maximum imprisonment on indictment, years", 14, 1]
        ],
        "overrides": [],
        "quote": "Every one who knowingly sells or delivers defective stores to Her Majesty or commits fraud in connection with the sale, lease or delivery of stores to Her Majesty or the manufacture of stores for Her Majesty is guilty of an indictable offence and liable to imprisonment for a term not exceeding fourteen years.",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-418-2",
        "provision": "418(2)",
        "section": "418",
        "kind": "prohibition",
        "actor": "a representative of an organization that commits, by fraud, an offence under subsection 418(1)",
        "statement": (
            "Every one who, being a representative of an organization that commits, by fraud, "
            "an offence under subsection 418(1), either (a) knowingly takes part in the fraud, "
            "or (b) knows or has reason to suspect that the fraud is being committed or has been "
            "or is about to be committed and does not inform the responsible government, or a "
            "department thereof, of Her Majesty, is guilty of an indictable offence and liable to "
            "imprisonment for a term not exceeding fourteen years."
        ),
        "conditions": [
            "The person is a representative of an organization that commits, by fraud, an offence under subsection 418(1).",
            "Either the person knowingly takes part in the fraud, or the person knows or has reason to suspect that the fraud is being committed or has been or is about to be committed and does not inform the responsible government, or a department thereof, of Her Majesty."
        ],
        "amounts": [
            ["maximum imprisonment on indictment, years", 14, 1]
        ],
        "overrides": [],
        "quote": "Every one who, being a representative of an organization that commits, by fraud, an offence under subsection (1)",
        "defLinks": ["CC-2-PERSON", "CC-2-ORG", "CC-2-REP"],
        "formula": None,
    },
    {
        "id": "CC-419-a",
        "provision": "419(a)",
        "section": "419",
        "kind": "prohibition",
        "actor": "every person",
        "statement": (
            "Every person who, without lawful authority, wears a uniform of the Canadian Forces "
            "or any other naval, army, or air force, or a uniform that is so similar to the "
            "uniform of any of those forces that it is likely to be mistaken therefor, is guilty "
            "of an offence punishable on summary conviction."
        ),
        "conditions": [
            "The person wears a uniform of the Canadian Forces or another naval, army, or air force, or a uniform so similar as to be likely to be mistaken therefor.",
            "The person acts without lawful authority."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": "419(a) prohibition on wearing military uniforms",
                "targetEncoded": False,
                "words": "without lawful authority",
                "note": "Lawful-authority carve-out scoped to s. 419(a)."
            }
        ],
        "quote": "wears a uniform of the Canadian Forces or any other naval, army or air force or a uniform that is so similar to the uniform of any of those forces that it is likely to be mistaken therefor",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-419-b",
        "provision": "419(b)",
        "section": "419",
        "kind": "prohibition",
        "actor": "every person",
        "statement": (
            "Every person who, without lawful authority, wears a distinctive mark relating to "
            "wounds received or service performed in war, or a military medal, ribbon, badge, "
            "chevron, or any decoration or order awarded for war services, or any imitation "
            "thereof, or any mark, device, or thing likely to be mistaken for any such mark, "
            "medal, ribbon, badge, chevron, decoration, or order (French: l'une de ces "
            "distinctions honorifiques), is guilty of an offence punishable on summary conviction."
        ),
        "conditions": [
            "The person wears a listed war-wound/service mark, military medal, ribbon, badge, chevron, war-service decoration or order, an imitation thereof, or a mark, device, or thing likely to be mistaken therefor.",
            "The person acts without lawful authority."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": "419(b) prohibition on wearing military marks or decorations",
                "targetEncoded": False,
                "words": "without lawful authority",
                "note": "Lawful-authority carve-out scoped to s. 419(b)."
            }
        ],
        "quote": "wears a distinctive mark relating to wounds received or service performed in war, or a military medal, ribbon, badge, chevron or any decoration or order that is awarded for war services, or any imitation thereof",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-419-c",
        "provision": "419(c)",
        "section": "419",
        "kind": "prohibition",
        "actor": "every person",
        "statement": (
            "Every person who, without lawful authority, has in their possession a certificate "
            "of discharge, certificate of release, statement of service, or identity card from "
            "the Canadian Forces or any other naval, army, or air force that has not been issued "
            "to and does not belong to them is guilty of an offence punishable on summary conviction."
        ),
        "conditions": [
            "The person possesses a listed military service certificate, statement of service, or identity card that was not issued to and does not belong to them.",
            "The person acts without lawful authority."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": "419(c) prohibition on possessing another person's military service document",
                "targetEncoded": False,
                "words": "without lawful authority",
                "note": "Lawful-authority carve-out scoped to s. 419(c)."
            }
        ],
        "quote": "has in his possession a certificate of discharge, certificate of release, statement of service or identity card from the Canadian Forces or any other naval, army or air force that has not been issued to and does not belong to him",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-419-d",
        "provision": "419(d)",
        "section": "419",
        "kind": "prohibition",
        "actor": "every person",
        "statement": (
            "Every person who, without lawful authority, has in their possession a commission "
            "or warrant or a certificate of discharge, certificate of release, statement of "
            "service, or identity card, issued to an officer or a person in or who has been in "
            "the Canadian Forces or any other naval, army, or air force, that contains any "
            "alteration that is not verified by the initials of the officer who issued it or by "
            "the initials of an officer thereto lawfully authorized, is guilty of an offence "
            "punishable on summary conviction."
        ),
        "conditions": [
            "The person possesses a listed military commission, warrant, certificate, statement of service, or identity card containing an alteration not verified by the initials of the issuing officer or a lawfully authorized officer.",
            "The person acts without lawful authority."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": "419(d) prohibition on possessing unverified altered military document",
                "targetEncoded": False,
                "words": "without lawful authority",
                "note": "Lawful-authority carve-out scoped to s. 419(d)."
            }
        ],
        "quote": "has in his possession a commission or warrant or a certificate of discharge, certificate of release, statement of service or identity card, issued to an officer or a person in or who has been in the Canadian Forces or any other naval, army or air force, that contains any alteration that is not verified by the initials of the officer who issued it, or by the initials of an officer thereto lawfully authorized.",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-420-1",
        "provision": "420(1)",
        "section": "420",
        "kind": "prohibition",
        "actor": "every one",
        "statement": (
            "Every one who buys, receives, or detains from a member of the Canadian Forces, or "
            "a deserter or an absentee without leave therefrom, any military stores that are "
            "owned by Her Majesty or for which the member, deserter, or absentee without leave "
            "is accountable to Her Majesty is guilty of an indictable offence and liable to "
            "imprisonment for a term not exceeding five years, or an offence punishable on "
            "summary conviction."
        ),
        "conditions": [
            "The person buys, receives, or detains military stores from a member of the Canadian Forces or a deserter or absentee without leave therefrom.",
            "The military stores are owned by Her Majesty or are stores for which the member, deserter, or absentee without leave is accountable to Her Majesty."
        ],
        "amounts": [
            ["maximum imprisonment on indictment, years", 5, 1]
        ],
        "overrides": [],
        "quote": "Every one who buys, receives or detains from a member of the Canadian Forces or a deserter or an absentee without leave therefrom any military stores that are owned by Her Majesty or for which the member, deserter or absentee without leave is accountable to Her Majesty is guilty of",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-420-2",
        "provision": "420(2)",
        "section": "420",
        "kind": "exemption",
        "actor": "the accused",
        "statement": (
            "No person may be convicted of an offence under section 420 where the person "
            "establishes that they did not know and had no reason to suspect that the military "
            "stores in respect of which the offence was committed were owned by Her Majesty or "
            "were military stores for which the member, deserter, or absentee without leave was "
            "accountable to Her Majesty."
        ),
        "conditions": [
            "The accused establishes that they did not know and had no reason to suspect that the military stores were owned by Her Majesty or were military stores for which the member, deserter, or absentee without leave was accountable to Her Majesty."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": "420(1)",
                "targetEncoded": True,
                "words": "No person shall be convicted of an offence under this section where he establishes that he did not know and had no reason to suspect that the military stores in respect of which the offence was committed were owned by Her Majesty or were military stores for which the member, deserter or absentee without leave was accountable to Her Majesty.",
                "note": "Statutory defence/bar to conviction under s. 420(1) when the accused establishes both absence of knowledge and absence of reason to suspect Crown ownership or accountability."
            }
        ],
        "quote": "No person shall be convicted of an offence under this section where he establishes that he did not know and had no reason to suspect that the military stores in respect of which the offence was committed were owned by Her Majesty or were military stores for which the member, deserter or absentee without leave was accountable to Her Majesty.",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-421-1",
        "provision": "421(1)",
        "section": "421",
        "kind": "definition",
        "actor": "the court",
        "statement": (
            "In proceedings under sections 417 to 420, evidence that a person was at any time "
            "performing duties in the Canadian Forces is, in the absence of any evidence to the "
            "contrary, proof that their enrolment in the Canadian Forces prior to that time was regular."
        ),
        "conditions": [
            "The proceedings are under sections 417 to 420.",
            "There is evidence that a person was at any time performing duties in the Canadian Forces.",
            "There is no evidence to the contrary."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "deeming",
                "target": "regular enrolment in the Canadian Forces prior to the time of duty",
                "targetEncoded": False,
                "words": "is, in the absence of any evidence to the contrary, proof that his enrolment in the Canadian Forces prior to that time was regular.",
                "note": "Rebuttable evidentiary proof rule applying in proceedings under ss. 417-420 in the absence of any evidence to the contrary."
            }
        ],
        "quote": "In proceedings under sections 417 to 420, evidence that a person was at any time performing duties in the Canadian Forces is, in the absence of any evidence to the contrary, proof that his enrolment in the Canadian Forces prior to that time was regular.",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-421-2",
        "provision": "421(2)",
        "section": "421",
        "kind": "definition",
        "actor": "the court",
        "statement": (
            "An accused who is charged with an offence under subsection 417(2) is presumed to "
            "have known that the stores in respect of which the offence is alleged to have been "
            "committed bore a distinguishing mark within the meaning of subsection 417(2) at the "
            "time the offence is alleged to have been committed if the accused was, at that time, "
            "in the service or employment of Her Majesty or was a dealer in marine stores or in "
            "old metals."
        ),
        "conditions": [
            "The accused is charged with an offence under subsection 417(2).",
            "At the time the offence is alleged to have been committed, the accused was in the service or employment of Her Majesty or was a dealer in marine stores or in old metals."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "deeming",
                "target": "knowledge that stores bore a distinguishing mark under subsection 417(2)",
                "targetEncoded": False,
                "words": "shall be presumed to have known that the stores in respect of which the offence is alleged to have been committed bore a distinguishing mark within the meaning of that subsection",
                "note": "Statutory presumption of knowledge on a s. 417(2) charge when the accused was in Her Majesty's service/employment or a dealer in marine stores or old metals."
            }
        ],
        "quote": "An accused who is charged with an offence under subsection 417(2) shall be presumed to have known that the stores in respect of which the offence is alleged to have been committed bore a distinguishing mark within the meaning of that subsection at the time the offence is alleged to have been committed if he was, at that time, in the service or employment of Her Majesty or was a dealer in marine stores or in old metals.",
        "defLinks": ["CC-417-3"],
        "formula": None,
    },
]


def verify_source_pins() -> None:
    en_raw = EN_XML.read_bytes().replace(b"\r\n", b"\n")
    fr_raw = FR_XML.read_bytes().replace(b"\r\n", b"\n")
    en_sha = hashlib.sha256(en_raw).hexdigest()
    fr_sha = hashlib.sha256(fr_raw).hexdigest()
    if en_sha != EXPECTED_EN_SHA256:
        raise RuntimeError(f"EN XML sha256 mismatch: got {en_sha}, expected {EXPECTED_EN_SHA256}")
    if fr_sha != EXPECTED_FR_SHA256:
        raise RuntimeError(f"FR XML sha256 mismatch: got {fr_sha}, expected {EXPECTED_FR_SHA256}")

    root = ET.fromstring(en_raw)
    sec_text: dict[str, str] = {}
    for sec in root.iter("Section"):
        lbl = sec.find("Label")
        if lbl is not None and lbl.text in SECTION_LABELS:
            body_parts = [
                " ".join("".join(c.itertext()).split())
                for c in sec
                if c.tag not in ("HistoricalNote", "MarginalNote", "Label")
            ]
            sec_text[lbl.text] = " ".join(body_parts)

    for r in RULES:
        body = sec_text[r["section"]]
        if r["quote"] not in body:
            raise RuntimeError(f"Quote mismatch in {r['id']}: {r['quote']!r}")
        for ov in r["overrides"]:
            if ov["words"] not in body:
                raise RuntimeError(f"Override anchor mismatch in {r['id']}: {ov['words']!r}")


def lean_name(rule_id: str) -> str:
    return "rule_" + rule_id.replace("-", "_").replace(".", "p")


def lean_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def lean_str_list(items: list[str]) -> str:
    if not items:
        return "[]"
    return "[" + ", ".join(lean_str(x) for x in items) + "]"


def lean_amounts(items: list[list]) -> str:
    if not items:
        return "[]"
    parts = []
    for name, num, den in items:
        if den == 1:
            parts.append(f"({lean_str(name)}, Amount.ofInt {num})")
        else:
            parts.append(f"({lean_str(name)}, ⟨{num}, {den}⟩)")
    return "[" + ", ".join(parts) + "]"


def lean_overrides(items: list[dict]) -> str:
    if not items:
        return "[]"
    parts = []
    for ov in items:
        parts.append(
            "{ "
            f"kind := .{ov['kind']}, "
            f"target := {lean_str(ov['target'])}, "
            f"targetEncoded := {'true' if ov['targetEncoded'] else 'false'}, "
            f"words := {lean_str(ov['words'])}, "
            f"note := {lean_str(ov['note'])} "
            "}"
        )
    return "[" + ", ".join(parts) + "]"


def build_lean() -> str:
    lines = [
        "-- Generated by tools/rules_cc-public-military-stores.py. Do not edit by hand.",
        "-- Criminal Code Part X, ss. 416-421 (pinned XML 2026-07-18 / current-date 2026-07-21;",
        "-- EN LF sha256:acfbc183b0281f0e; FR LF sha256:b55a7f16c667b5fb).",
        "-- Claim #1774 (Ref #1671, Ref #976), statement hash stmt-464bad8c.",
        "import CaLaw.Rules",
        "import CaLaw.Rules.CcAppealsSupremeCourt",
        "import CaLaw.Rules.FoundationsGeneral",
        "import CaLaw.Rules.PartiesDefences",
        "",
        "set_option maxRecDepth 16384",
        "",
        "namespace CaLaw.Rules.CcPublicMilitaryStores",
        "open CaLaw.Rules",
        "",
    ]

    rule_names = []
    for r in RULES:
        name = lean_name(r["id"])
        rule_names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        lines.append(f"    conditions := {lean_str_list(r['conditions'])},")
        lines.append(f"    amounts := {lean_amounts(r['amounts'])},")
        lines.append(f"    overrides := {lean_overrides(r['overrides'])},")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append(f"    defLinks := {lean_str_list(r['defLinks'])} }}")
        lines.append("")

    lines.append(f"def sectionLabels : List String := {lean_str_list(SECTION_LABELS)}")
    lines.append(f"def definitionIds : List String := [{', '.join(DEFINITION_PROVIDER_REFS)}]")
    lines.append(f"def rules : List Rule := [{', '.join(rule_names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    lines.append("")
    lines.append("theorem military_stores_defence_carves_out_offence :")
    lines.append('  edgeExists rules "CC-420-2" "420(1)" .exception = true := by decide')
    lines.append("")
    lines.append("theorem evidentiary_presumptions_encoded :")
    lines.append('  edgeExists rules "CC-421-1" "regular enrolment in the Canadian Forces prior to the time of duty" .deeming = true ∧')
    lines.append('  edgeExists rules "CC-421-2" "knowledge that stores bore a distinguishing mark under subsection 417(2)" .deeming = true := by decide')
    lines.append("")
    lines.append("theorem distinguishing_mark_definition_linked :")
    lines.append('  rule_CC_417_1_a.defLinks.contains rule_CC_417_3.id = true ∧')
    lines.append('  rule_CC_417_1_b.defLinks.contains rule_CC_417_3.id = true ∧')
    lines.append('  rule_CC_417_2.defLinks.contains rule_CC_417_3.id = true ∧')
    lines.append('  rule_CC_421_2.defLinks.contains rule_CC_417_3.id = true := by decide')
    lines.append("")
    lines.append("end CaLaw.Rules.CcPublicMilitaryStores")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    verify_source_pins()
    LEAN_OUT.write_text(build_lean(), encoding="utf-8", newline="\n")
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    export_keys = [
        "id",
        "provision",
        "section",
        "kind",
        "actor",
        "statement",
        "conditions",
        "overrides",
        "quote",
        "defLinks",
        "amounts",
        "formula",
    ]
    export_rules = [{k: r[k] for k in export_keys} for r in RULES]
    JSON_OUT.write_text(
        json.dumps(export_rules, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Verified pinned EN/FR XML + verbatim quotes/anchors; wrote {LEAN_OUT} ({len(RULES)} rules) and {JSON_OUT}")


if __name__ == "__main__":
    main()
