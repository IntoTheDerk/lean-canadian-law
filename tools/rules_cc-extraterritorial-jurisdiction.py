#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, bilingual EN/FR second reading)
"""Rules block cc-extraterritorial-jurisdiction: Criminal Code (C-46), Part I,
s. 7 (extraterritorial jurisdiction: aircraft and hijacking, cultural property,
fixed platforms and maritime navigation, nuclear terrorism, Space Station and
Lunar Gateway, internationally protected persons, hostage taking, torture,
UN and associated personnel, explosive or lethal devices, financing of
terrorism, terrorism offences and terrorist activity, Public Service employees,
sexual offences against children, trafficking in persons, organ trafficking,
Attorney General consent bars, territorial-division jurisdiction, appearance
at trial, foreign double jeopardy, non-citizen 8-day consent bar, definitions
of flight, in flight, in service, and Ministerial certificates).

Split from cc-foundations per Steward's decision on claim issue #888.
Statement hash: stmt-619e39ee (inherited from parent cc-foundations).
Claim issue: #1011.

Repealed subsections omitted: s. 7(2.32) (2019, c. 25, s. 4), ss. 7(3.2)-(3.6)
(2013, c. 13, s. 3), and ss. 7(3.76)-(3.77) (2000, c. 24, s. 42).

No provision in s. 7 computes a numeric amount from inputs; no rule carries a
typed formula and no worked fact patterns are owed. Statutory age and time
constants (age 18 in s. 7(4.1), 8 days in s. 7(7), 24 hours in s. 7(9)) are
recorded in `amounts`. Prose conditions in `conditions` are recorded as marked
debt under Design Plan v2.

Marked gaps (definition closure = 32 terms: 18 encoded in-block, 14 named
external/statute gaps):
  - Encoded in-block (18): Convention (s. 7(2.02)), ISS Agreement / Canadian
    crew member / crew member of a Partner State / flight element / Partner
    State / space flight / Space Station (s. 7(2.34)), Lunar Gateway
    Agreement / Canadian crew member / crew member of a Partner State /
    flight element / Lunar Gateway / Partner State / space flight (s. 7(2.38)),
    flight and in flight (s. 7(8)), and in service (s. 7(9)).
  - Named external gaps (14): Canadian citizen (Citizenship Act), permanent
    resident (IRPA s. 2(1)), Aeronautics Act aircraft registration/leasing
    regulations, Cultural Property Export and Import Act Schedule Article 1,
    Civil International Space Station Agreement Implementation Act s. 2,
    Civil Lunar Gateway Agreement Implementation Act s. 2, internationally
    protected person (s. 2, cc-foundations-general), terrorism offence &
    terrorist activity (s. 2 / s. 83.01(1)), Public Service Employment Act
    employee, Attorney General & Attorney General of Canada (s. 2),
    territorial division (s. 2), autrefois acquit / autrefois convict /
    pardon / Expungement of Historically Unjust Convictions Act,
    United Nations personnel & associated personnel (s. 2 / Convention),
    and referenced substantive offence sections (ss. 76, 77, 78.1, 82.3-82.6,
    83.02, 151-173, 235-286.1, 322-434).

Run: python3 tools/rules_cc-extraterritorial-jurisdiction.py
Then: lake env lean CaLaw/Rules/ExtraterritorialJurisdiction.lean
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-46"
BLOCK = "cc-extraterritorial-jurisdiction"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "ExtraterritorialJurisdiction.lean")
JSON_OUT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")


def E(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def R(id, provision, section, kind, actor, statement, conditions, quote,
      overrides=(), amounts=(), defLinks=()):
    return {
        "id": id,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": None,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(defLinks),
    }


DATA = [
    # ---- s. 7(1)-(2): Aircraft and international civil aviation ----
    R(
        "CC-7-1",
        "7(1)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits an indictable act or omission in or outside Canada (a) on "
        "or in respect of a Canadian-registered or Canadian-qualified "
        "dry-leased aircraft while in flight, or (b) on any aircraft while in "
        "flight if the flight terminated in Canada, is deemed to have committed "
        "it in Canada. External gap: Aeronautics Act regulations. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "commits an act or omission in or outside Canada that if committed in Canada would be an offence punishable by indictment",
            "(a) on or in respect of an aircraft registered in Canada under Aeronautics Act regulations, or leased without crew and operated by a person qualified to be registered as owner of a Canadian aircraft, while the aircraft is in flight; OR (b) on any aircraft while in flight if the flight terminated in Canada",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who (a) on or in respect of an aircraft (i) registered in Canada under regulations made under the Aeronautics Act , or (ii) leased without crew and operated by a person who is qualified under regulations made under the Aeronautics Act to be registered as owner of an aircraft registered in Canada under those regulations, while the aircraft is in flight, or (b) on any aircraft, while the aircraft is in flight if the flight terminated in Canada, commits an act or omission in or outside Canada that if committed in Canada would be an offence punishable by indictment shall be deemed to have committed that act or omission in Canada.",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act",
              "Overrides territorial limits in the Criminal Code and other Acts."),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to have committed that act or omission in Canada"),
        ],
        defLinks=["CC-7-8-INFLIGHT"],
    ),
    R(
        "CC-7-2",
        "7(2)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding the Criminal Code or any other Act, anyone who commits "
        "outside Canada an act or omission described in paras. (a)-(e) (hijacking "
        "or endangering aircraft in flight under s. 76 or 77(a); endangering an "
        "aircraft in service under s. 77(c)/(d)/(g); international air navigation "
        "facilities under s. 77(e); international civil aviation airports under "
        "s. 77(b)/(f); or conspiracy, attempt, accessory after the fact, or "
        "counselling in relation to those offences) is deemed to have committed "
        "it in Canada if present in Canada after its commission. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "commits an act or omission outside Canada within any of paras. (a) s. 76 or 77(a) on an aircraft in flight, (b) s. 77(c)/(d)/(g) in relation to an aircraft in service, (c) s. 77(e) in relation to an international air navigation facility, (d) s. 77(b)/(f) at or in relation to an international civil aviation airport, or (e) conspiracy, attempt, accessory after the fact, or counselling in relation to such an offence",
            "the person is, after the commission of the act or omission, present in Canada",
        ],
        "Notwithstanding this Act or any other Act, every one who (a) on an aircraft, while the aircraft is in flight, commits an act or omission outside Canada that if committed in Canada or on an aircraft registered in Canada under regulations made under the Aeronautics Act would be an offence against section 76 or paragraph 77(a)",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to have committed that act or omission in Canada"),
        ],
        defLinks=["CC-7-8-INFLIGHT", "CC-7-9-INSERVICE"],
    ),
    # ---- s. 7(2.01)-(2.02): Cultural property ----
    R(
        "CC-7-2.01",
        "7(2.01)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, a person who "
        "commits outside Canada an act or omission constituting an offence under "
        "s. 322, 341, 344, 380, 430 or 434 in relation to Article 1 cultural "
        "property (or conspiracy, attempt, accessory after the fact, or "
        "counselling) is deemed to have committed it in Canada if the person is "
        "(a) a Canadian citizen, (b) stateless and ordinarily resident in Canada, "
        "or (c) an IRPA permanent resident present in Canada after the commission. "
        "External gaps: IRPA s. 2(1), Hague Convention Art. 1. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "commits an act or omission outside Canada that would constitute an offence under s. 322, 341, 344, 380, 430 or 434 in relation to cultural property as defined in Article 1 of the Convention, or conspiracy, attempt, accessory after the fact, or counselling in relation to it",
            "the person is (a) a Canadian citizen, (b) not a citizen of any state and ordinarily resides in Canada, or (c) an IRPA s. 2(1) permanent resident who is present in Canada after the commission",
        ],
        "Despite anything in this Act or any other Act, a person who commits an act or omission outside Canada that if committed in Canada would constitute an offence under section 322, 341, 344, 380, 430 or 434 in relation to cultural property as defined in Article 1 of the Convention",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to have committed that act or omission in Canada"),
        ],
        defLinks=["CC-7-2.02-CONV"],
    ),
    R(
        "CC-7-2.02-CONV",
        "7(2.02)",
        "7",
        "definition",
        "the Act",
        "For s. 7(2.01), Convention means the Convention for the Protection of "
        "Cultural Property in the Event of Armed Conflict (The Hague, May 14, "
        "1954), whose Article 1 is set out in the schedule to the Cultural "
        "Property Export and Import Act.",
        [],
        "For the purpose of subsection (2.01), Convention means the Convention for the Protection of Cultural Property in the Event of Armed Conflict, done at The Hague on May 14, 1954.",
    ),
    # ---- s. 7(2.1)-(2.21): Fixed platforms, maritime navigation, nuclear terrorism ----
    R(
        "CC-7-2.1",
        "7(2.1)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada against or on board a continental-shelf fixed "
        "platform or a ship navigating beyond the territorial sea of any state a "
        "s. 78.1 offence (or conspiracy, attempt, accessory after the fact, or "
        "counselling) is deemed to commit it in Canada if any nexus in paras. "
        "(a)-(g) is met (Canadian continental-shelf platform, Canadian ship, "
        "Canadian citizen offender, stateless resident offender, offender later "
        "present in Canada, seizing/injuring/killing or threatening a Canadian "
        "citizen, or attempting to compel the Government of Canada). Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada against or on board a fixed platform attached to the continental shelf of any state or a ship navigating or scheduled to navigate beyond the territorial sea of any state a s. 78.1 offence (or conspiracy, attempt, accessory after the fact, or counselling)",
            "committed under any of paras. (a)-(g): Canadian continental-shelf fixed platform, Canadian registered/licensed/numbered ship, Canadian citizen, stateless ordinary resident in Canada, person later present in Canada, seizing/injuring/killing or threatening a Canadian citizen, or attempting to compel the Government of Canada",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who commits an act or omission outside Canada against or on board a fixed platform attached to the continental shelf of any state or against or on board a ship navigating or scheduled to navigate beyond the territorial sea of any state",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-2.2",
        "7(2.2)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada a s. 78.1 offence (or conspiracy, attempt, "
        "accessory after the fact, or counselling) against or on board a fixed "
        "platform not attached to a continental shelf or a ship not navigating "
        "beyond the territorial sea of any state is deemed to commit it in Canada "
        "if (a) any nexus in s. 7(2.1)(b)-(g) is met AND (b) the offender is "
        "found in another state that is a party to the 1988 Rome Maritime "
        "Convention (for a ship) or 1988 Rome Fixed Platforms Protocol (for a "
        "fixed platform). Prose conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada a s. 78.1 offence (or conspiracy, attempt, accessory after the fact, or counselling) against or on board a fixed platform not attached to a continental shelf or a ship not navigating or scheduled to navigate beyond the territorial sea of any state",
            "(a) committed as described in any of paras. 7(2.1)(b) to (g)",
            "(b) the offender is found in a state other than the state of commission that is party to the 1988 Rome Maritime Navigation Convention (ship) or 1988 Rome Fixed Platforms Protocol (fixed platform)",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who commits an act or omission outside Canada against or on board a fixed platform not attached to the continental shelf of any state or against or on board a ship not navigating or scheduled to navigate beyond the territorial sea of any state",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-2.21",
        "7(2.21)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, anyone who "
        "commits outside Canada an act or omission constituting a nuclear "
        "terrorism offence under ss. 82.3-82.6 (or conspiracy, attempt, accessory "
        "after the fact, or counselling) is deemed to have committed it in Canada "
        "if committed (a) on a Canadian ship, (b) on a Canadian-registered or "
        "Canadian-qualified dry-leased aircraft, (c) by a Canadian citizen, or "
        "(d) by a person later present in Canada. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "commits outside Canada an act or omission that if committed in Canada would constitute an offence under any of ss. 82.3 to 82.6 (or conspiracy, attempt, accessory after the fact, or counselling)",
            "(a) on a Canadian registered/licensed/numbered ship, (b) on a Canadian-registered or Canadian-qualified dry-leased aircraft, (c) by a Canadian citizen, or (d) by a person present in Canada after the commission",
        ],
        "Despite anything in this Act or any other Act, everyone who commits an act or omission outside Canada that if committed in Canada would constitute an offence under any of sections 82.3 to 82.6",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to have committed that act or omission in Canada"),
        ],
    ),
    # ---- s. 7(2.3)-(2.34): International Space Station ----
    R(
        "CC-7-2.3",
        "7(2.3)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, a Canadian crew "
        "member who during a space flight commits outside Canada an indictable "
        "act or omission (a) on or in relation to a flight element of the Space "
        "Station, or (b) on any means of transportation to or from the Space "
        "Station, is deemed to have committed it in Canada. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "a Canadian crew member commits outside Canada during a space flight an act or omission that if committed in Canada would constitute an indictable offence",
            "(a) on, or in relation to, a flight element of the Space Station, or (b) on any means of transportation to or from the Space Station",
        ],
        "Despite anything in this Act or any other Act, a Canadian crew member who, during a space flight, commits an act or omission outside Canada that if committed in Canada would constitute an indictable offence is deemed to have committed that act or omission in Canada",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to have committed that act or omission in Canada"),
        ],
        defLinks=[
            "CC-7-2.34-CCM",
            "CC-7-2.34-SF",
            "CC-7-2.34-FE",
            "CC-7-2.34-SS",
        ],
    ),
    R(
        "CC-7-2.31",
        "7(2.31)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, a crew member of "
        "a Partner State who during a space flight commits outside Canada on or "
        "in relation to a Space Station flight element or transportation to and "
        "from the Space Station an indictable act or omission is deemed to have "
        "committed it in Canada if it (a) threatens the life or security of a "
        "Canadian crew member, or (b) is committed on or in relation to, or "
        "damages, a flight element provided by Canada. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "a crew member of a Partner State commits outside Canada during a space flight on or in relation to a Space Station flight element or transportation to and from the Space Station an act or omission that if committed in Canada would constitute an indictable offence",
            "(a) threatens the life or security of a Canadian crew member, or (b) is committed on or in relation to, or damages, a flight element provided by Canada",
        ],
        "Despite anything in this Act or any other Act, a crew member of a Partner State who commits an act or omission outside Canada during a space flight on, or in relation to, a flight element of the Space Station or on any means of transportation to and from the Space Station",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to have committed that act or omission in Canada"),
        ],
        defLinks=[
            "CC-7-2.34-CMPS",
            "CC-7-2.34-CCM",
            "CC-7-2.34-SF",
            "CC-7-2.34-FE",
            "CC-7-2.34-SS",
        ],
    ),
    R(
        "CC-7-2.33",
        "7(2.33)",
        "7",
        "prohibition",
        "any prosecutor or person instituting proceedings",
        "No proceedings in relation to an offence referred to in s. 7(2.3) or "
        "7(2.31) may be instituted without the consent of the Attorney General "
        "of Canada. Prose conditions marked debt (Design Plan v2).",
        [
            "the proceedings are in relation to an offence referred to in subsection 7(2.3) or 7(2.31)",
            "the consent of the Attorney General of Canada has not been obtained",
        ],
        "No proceedings in relation to an offence referred to in subsection (2.3) or (2.31) may be instituted without the consent of the Attorney General of Canada.",
        overrides=[
            E("subjectTo", "7(2.3)", "an offence referred to in subsection (2.3) or (2.31)",
              "Gates institution of proceedings under s. 7(2.3) on AG Canada consent."),
            E("subjectTo", "7(2.31)", "an offence referred to in subsection (2.3) or (2.31)",
              "Gates institution of proceedings under s. 7(2.31) on AG Canada consent."),
        ],
    ),
    R(
        "CC-7-2.34-AGR",
        "7(2.34)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.3), (2.31) and (2.34), Agreement has the same meaning as in "
        "s. 2 of the Civil International Space Station Agreement Implementation "
        "Act.",
        [],
        "Agreement has the same meaning as in section 2 of the Civil International Space Station Agreement Implementation Act .",
    ),
    R(
        "CC-7-2.34-CCM",
        "7(2.34)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.3), (2.31) and (2.34), Canadian crew member means a crew "
        "member of the Space Station who is (a) a Canadian citizen, or (b) a "
        "citizen of a foreign state other than a Partner State authorized by "
        "Canada to act as a crew member for a space flight on or in relation to "
        "a flight element. Prose conditions marked debt (Design Plan v2).",
        [
            "is a crew member of the Space Station",
            "(a) is a Canadian citizen, or (b) is a citizen of a foreign state other than a Partner State authorized by Canada to act as a crew member for a space flight on or in relation to a flight element",
        ],
        "Canadian crew member means a crew member of the Space Station who is (a) a Canadian citizen; or (b) a citizen of a foreign state, other than a Partner State, who is authorized by Canada to act as a crew member for a space flight on, or in relation to, a flight element.",
        defLinks=["CC-7-2.34-SS", "CC-7-2.34-PS", "CC-7-2.34-SF", "CC-7-2.34-FE"],
    ),
    R(
        "CC-7-2.34-CMPS",
        "7(2.34)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.3), (2.31) and (2.34), crew member of a Partner State means "
        "a crew member of the Space Station who is (a) a citizen of a Partner "
        "State, or (b) a citizen of a state other than Canada or a Partner State "
        "authorized by a Partner State to act as a crew member for a space flight "
        "on or in relation to a flight element. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "is a crew member of the Space Station",
            "(a) is a citizen of a Partner State, or (b) is a citizen of a state other than Canada or a Partner State authorized by a Partner State to act as a crew member for a space flight on or in relation to a flight element",
        ],
        "crew member of a Partner State means a crew member of the Space Station who is (a) a citizen of a Partner State; or (b) a citizen of a state, other than Canada or a Partner State, who is authorized by a Partner State to act as a crew member for a space flight on, or in relation to, a flight element.",
        defLinks=["CC-7-2.34-SS", "CC-7-2.34-PS", "CC-7-2.34-SF", "CC-7-2.34-FE"],
    ),
    R(
        "CC-7-2.34-FE",
        "7(2.34)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.3), (2.31) and (2.34), flight element means a Space Station "
        "element provided by Canada or by a Partner State under the Agreement "
        "and under any MOU or other implementing arrangement.",
        [],
        "flight element means a Space Station element provided by Canada or by a Partner State under the Agreement and under any memorandum of understanding or other implementing arrangement entered into to carry out the Agreement.",
        defLinks=["CC-7-2.34-SS", "CC-7-2.34-PS", "CC-7-2.34-AGR"],
    ),
    R(
        "CC-7-2.34-PS",
        "7(2.34)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.3), (2.31) and (2.34), Partner State means a State other "
        "than Canada that contracted to enter into the Agreement and for which "
        "the Agreement has entered into force under article 25.",
        [],
        "Partner State means a State, other than Canada, who contracted to enter into the Agreement and for which the Agreement has entered into force in accordance with article 25 of the Agreement.",
        defLinks=["CC-7-2.34-AGR"],
    ),
    R(
        "CC-7-2.34-SF",
        "7(2.34)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.3), (2.31) and (2.34), space flight means the period "
        "beginning with launching of a Space Station crew member, continuing "
        "during their stay in orbit, and ending with their landing on earth.",
        [],
        "space flight means the period that begins with the launching of a crew member of the Space Station, continues during their stay in orbit and ends with their landing on earth.",
        defLinks=["CC-7-2.34-SS"],
    ),
    R(
        "CC-7-2.34-SS",
        "7(2.34)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.3), (2.31) and (2.34), Space Station means the civil "
        "international Space Station that is a multi-use facility in low-earth "
        "orbit, with flight elements and dedicated ground elements provided by "
        "or on behalf of Canada or the Partner States.",
        [],
        "Space Station means the civil international Space Station that is a multi-use facility in low-earth orbit, with flight elements and dedicated ground elements provided by, or on behalf of, Canada or the Partner States.",
        defLinks=["CC-7-2.34-FE", "CC-7-2.34-PS"],
    ),
    # ---- s. 7(2.35)-(2.38): Lunar Gateway ----
    R(
        "CC-7-2.35",
        "7(2.35)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, a Canadian crew "
        "member who during a space flight commits outside Canada an indictable "
        "act or omission (a) on or in relation to a flight element of the Lunar "
        "Gateway, (b) on any means of transportation to or from the Lunar "
        "Gateway, or (c) on the surface of the Moon, is deemed to have committed "
        "it in Canada. Prose conditions marked debt (Design Plan v2).",
        [
            "a Canadian crew member commits outside Canada during a space flight an act or omission that if committed in Canada would constitute an indictable offence",
            "(a) on or in relation to a flight element of the Lunar Gateway, (b) on any means of transportation to or from the Lunar Gateway, or (c) on the surface of the Moon",
        ],
        "Despite anything in this Act or any other Act, a Canadian crew member who, during a space flight, commits an act or omission outside Canada that if committed in Canada would constitute an indictable offence is deemed to have committed that act or omission in Canada, if that act or omission is committed (a) on, or in relation to, a flight element of the Lunar Gateway",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to have committed that act or omission in Canada"),
        ],
        defLinks=[
            "CC-7-2.38-CCM",
            "CC-7-2.38-SF",
            "CC-7-2.38-FE",
            "CC-7-2.38-LG",
        ],
    ),
    R(
        "CC-7-2.36",
        "7(2.36)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, a crew member of "
        "a Partner State who during a space flight commits outside Canada on or "
        "in relation to a Lunar Gateway flight element, transportation to and "
        "from the Lunar Gateway, or on the surface of the Moon an indictable act "
        "or omission is deemed to have committed it in Canada if it (a) threatens "
        "the life or security of a Canadian crew member, or (b) is committed on "
        "or in relation to, or damages, a flight element provided by Canada. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "a crew member of a Partner State commits outside Canada during a space flight on or in relation to a Lunar Gateway flight element, transportation to and from the Lunar Gateway, or on the surface of the Moon an act or omission that if committed in Canada would constitute an indictable offence",
            "(a) threatens the life or security of a Canadian crew member, or (b) is committed on or in relation to, or damages, a flight element provided by Canada",
        ],
        "Despite anything in this Act or any other Act, a crew member of a Partner State who commits an act or omission outside Canada during a space flight on, or in relation to, a flight element of the Lunar Gateway, on any means of transportation to and from the Lunar Gateway or on the surface of the Moon",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to have committed that act or omission in Canada"),
        ],
        defLinks=[
            "CC-7-2.38-CMPS",
            "CC-7-2.38-CCM",
            "CC-7-2.38-SF",
            "CC-7-2.38-FE",
            "CC-7-2.38-LG",
        ],
    ),
    R(
        "CC-7-2.37",
        "7(2.37)",
        "7",
        "prohibition",
        "any prosecutor or person instituting proceedings",
        "No proceedings in relation to an offence referred to in s. 7(2.35) or "
        "7(2.36) may be instituted without the consent of the Attorney General "
        "of Canada. Prose conditions marked debt (Design Plan v2).",
        [
            "the proceedings are in relation to an offence referred to in subsection 7(2.35) or 7(2.36)",
            "the consent of the Attorney General of Canada has not been obtained",
        ],
        "No proceedings in relation to an offence referred to in subsection (2.35) or (2.36) may be instituted without the consent of the Attorney General of Canada.",
        overrides=[
            E("subjectTo", "7(2.35)", "an offence referred to in subsection (2.35) or (2.36)"),
            E("subjectTo", "7(2.36)", "an offence referred to in subsection (2.35) or (2.36)"),
        ],
    ),
    R(
        "CC-7-2.38-AGR",
        "7(2.38)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.35), (2.36) and (2.38), Agreement has the same meaning as in "
        "s. 2 of the Civil Lunar Gateway Agreement Implementation Act.",
        [],
        "Agreement has the same meaning as in section 2 of the Civil Lunar Gateway Agreement Implementation Act .",
    ),
    R(
        "CC-7-2.38-CCM",
        "7(2.38)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.35), (2.36) and (2.38), Canadian crew member means a crew "
        "member of the Lunar Gateway who is (a) a Canadian citizen, or (b) a "
        "citizen of a foreign state other than a Partner State authorized by "
        "Canada to act as a crew member for a space flight on or in relation to "
        "a flight element. Prose conditions marked debt (Design Plan v2).",
        [
            "is a crew member of the Lunar Gateway",
            "(a) is a Canadian citizen, or (b) is a citizen of a foreign state other than a Partner State authorized by Canada to act as a crew member for a space flight on or in relation to a flight element",
        ],
        "Canadian crew member means a crew member of the Lunar Gateway who is (a) a Canadian citizen; or (b) a citizen of a foreign state, other than a Partner State, who is authorized by Canada to act as a crew member for a space flight on, or in relation to, a flight element.",
        defLinks=["CC-7-2.38-LG", "CC-7-2.38-PS", "CC-7-2.38-SF", "CC-7-2.38-FE"],
    ),
    R(
        "CC-7-2.38-CMPS",
        "7(2.38)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.35), (2.36) and (2.38), crew member of a Partner State means "
        "a crew member of the Lunar Gateway who is (a) a citizen of a Partner "
        "State, or (b) a citizen of a state other than Canada or a Partner State "
        "authorized by a Partner State to act as a crew member for a space flight "
        "on or in relation to a flight element. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "is a crew member of the Lunar Gateway",
            "(a) is a citizen of a Partner State, or (b) is a citizen of a state other than Canada or a Partner State authorized by a Partner State to act as a crew member for a space flight on or in relation to a flight element",
        ],
        "crew member of a Partner State means a crew member of the Lunar Gateway who is (a) a citizen of a Partner State; or (b) a citizen of a state, other than Canada or a Partner State, who is authorized by a Partner State to act as a crew member for a space flight on, or in relation to, a flight element.",
        defLinks=["CC-7-2.38-LG", "CC-7-2.38-PS", "CC-7-2.38-SF", "CC-7-2.38-FE"],
    ),
    R(
        "CC-7-2.38-FE",
        "7(2.38)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.35), (2.36) and (2.38), flight element means a Lunar Gateway "
        "element provided by Canada or by a Partner State under the Agreement "
        "and under any MOU or implementing arrangement.",
        [],
        "flight element means a Lunar Gateway element provided by Canada or by a Partner State under the Agreement and under any memorandum of understanding or implementing arrangement entered into to carry out the Agreement.",
        defLinks=["CC-7-2.38-LG", "CC-7-2.38-PS", "CC-7-2.38-AGR"],
    ),
    R(
        "CC-7-2.38-LG",
        "7(2.38)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.35), (2.36) and (2.38), Lunar Gateway means the civil Lunar "
        "Gateway that is a multi-use facility in orbit around the Moon, with "
        "flight elements and dedicated ground elements provided by or on behalf "
        "of Canada or the Partner States.",
        [],
        "Lunar Gateway means the civil Lunar Gateway that is a multi-use facility in orbit around the Moon, with flight elements and dedicated ground elements provided by, or on behalf of, Canada or the Partner States.",
        defLinks=["CC-7-2.38-FE", "CC-7-2.38-PS"],
    ),
    R(
        "CC-7-2.38-PS",
        "7(2.38)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.35), (2.36) and (2.38), Partner State means a State other "
        "than Canada that is a Gateway Partner as defined in Article 3.1 of the "
        "Agreement.",
        [],
        "Partner State means a State, other than Canada, that is a Gateway Partner as defined in Article 3.1 of the Agreement.",
        defLinks=["CC-7-2.38-AGR"],
    ),
    R(
        "CC-7-2.38-SF",
        "7(2.38)",
        "7",
        "definition",
        "the Act",
        "In ss. 7(2.35), (2.36) and (2.38), space flight means a flight spanning "
        "the period beginning with launching of a Lunar Gateway crew member, "
        "continuing during their stay in orbit around or on the surface of the "
        "Moon, and ending with their landing on earth.",
        [],
        "space flight means a flight that spans the period beginning with the launching of a crew member of the Lunar Gateway, continuing during their stay in orbit around or on the surface of the Moon and ending with their landing on earth.",
        defLinks=["CC-7-2.38-LG"],
    ),
    # ---- s. 7(3)-(3.75): International crimes & terrorism ----
    R(
        "CC-7-3",
        "7(3)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada against an internationally protected person "
        "or s. 431 property an offence against ss. 235, 236, 266-269.1, 271-273, "
        "279, 279.1, 280-283, 424 or 431 is deemed to commit it in Canada if (a) "
        "on a Canadian ship, (b) on a Canadian-registered or Canadian-qualified "
        "dry-leased aircraft, (c) committed by a Canadian citizen or person later "
        "present in Canada, or (d) against a person enjoying internationally "
        "protected status on behalf of Canada or a qualifying family member. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada against the person of an internationally protected person or s. 431 property used by them an act or omission that would be an offence against any of ss. 235, 236, 266, 267, 268, 269, 269.1, 271, 272, 273, 279, 279.1, 280 to 283, 424 and 431",
            "(a) on a Canadian ship, (b) on a Canadian-registered or Canadian-qualified dry-leased aircraft, (c) by a Canadian citizen or person present in Canada after the act or omission, or (d) against a Canadian-function internationally protected person or qualifying family member under s. 2 para. (b) or (d)",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who, outside Canada, commits an act or omission against the person of an internationally protected person or against any property referred to in section 431 used by that person",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-3.1",
        "7(3.1)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada a hostage-taking offence against s. 279.1 is "
        "deemed to commit it in Canada if any nexus in paras. (a)-(f) is met "
        "(Canadian ship, Canadian aircraft, Canadian citizen or stateless ordinary "
        "resident in Canada, intent to induce Canada or a province, Canadian "
        "citizen hostage, or offender later present in Canada). Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "commits outside Canada an act or omission that if committed in Canada would be an offence against s. 279.1",
            "(a) on a Canadian ship, (b) on a Canadian-registered or Canadian-qualified dry-leased aircraft, (c) by a Canadian citizen or stateless ordinary resident in Canada, (d) with intent to induce Her Majesty in right of Canada or a province, (e) a hostage is a Canadian citizen, or (f) the offender is later present in Canada",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who, outside Canada, commits an act or omission that if committed in Canada would be an offence against section 279.1 shall be deemed to commit that act or omission in Canada",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-3.7",
        "7(3.7)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada a torture offence against s. 269.1 (or "
        "conspiracy, attempt, accessory after the fact, or counselling) is deemed "
        "to commit it in Canada if (a) on a Canadian ship, (b) on a Canadian "
        "aircraft, (c) offender is a Canadian citizen, (d) complainant is a "
        "Canadian citizen, or (e) offender is later present in Canada. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada an act or omission that would constitute an offence against s. 269.1 (or conspiracy, attempt, accessory after the fact, or counselling)",
            "(a) on a Canadian ship, (b) on a Canadian-registered or Canadian-qualified dry-leased aircraft, (c) offender is a Canadian citizen, (d) complainant is a Canadian citizen, or (e) offender is later present in Canada",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who, outside Canada, commits an act or omission that, if committed in Canada, would constitute an offence against, a conspiracy or an attempt to commit an offence against, being an accessory after the fact in relation to an offence against, or any counselling in relation to an offence against, section 269.1",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-3.71",
        "7(3.71)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada against UN or associated personnel or s. 431.1 "
        "property a listed violent/attack offence (ss. 235, 236, 266-269.1, "
        "271-273, 279, 279.1, 424.1 or 431.1, or inchoate/party form) is deemed "
        "to commit it in Canada if any nexus in paras. (a)-(f) is met (Canadian "
        "ship, Canadian aircraft, Canadian citizen or stateless resident, later "
        "present in Canada, against a Canadian citizen, or intent to compel "
        "Canada or a province). Prose conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada against a member of UN or associated personnel or s. 431.1 property a listed offence (ss. 235, 236, 266-269.1, 271-273, 279, 279.1, 424.1 or 431.1, or conspiracy, attempt, accessory after the fact, or counselling)",
            "(a) on a Canadian ship, (b) on a Canadian aircraft, (c) by a Canadian citizen or stateless ordinary resident in Canada, (d) later present in Canada, (e) against a Canadian citizen, or (f) with intent to compel the Government of Canada or of a province",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who, outside Canada, commits an act or omission against a member of United Nations personnel or associated personnel or against property referred to in section 431.1",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-3.72",
        "7(3.72)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada a s. 431.2 explosive or lethal device offence "
        "(or conspiracy, attempt, accessory after the fact, or counselling) is "
        "deemed to commit it in Canada if any nexus in paras. (a)-(g) is met "
        "(Canadian ship, Canadian aircraft or aircraft operated for/on behalf of "
        "Government of Canada, Canadian citizen or stateless resident, later "
        "present in Canada, against a Canadian citizen, intent to compel Canada "
        "or a province, or against a Canadian government or public facility "
        "located outside Canada). Prose conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada an act or omission that would constitute an offence against s. 431.2 (or conspiracy, attempt, accessory after the fact, or counselling)",
            "(a) on a Canadian ship, (b) on a Canadian-registered, Canadian-qualified dry-leased, or Government-of-Canada-operated aircraft, (c) by a Canadian citizen or stateless ordinary resident in Canada, (d) later present in Canada, (e) against a Canadian citizen, (f) intent to compel Canada or a province, or (g) against a Canadian government or public facility located outside Canada",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who, outside Canada, commits an act or omission that, if committed in Canada, would constitute an offence against, a conspiracy or an attempt to commit an offence against, or being an accessory after the fact or counselling in relation to an offence against, section 431.2",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-3.73",
        "7(3.73)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada a s. 83.02 financing-of-terrorism offence "
        "(or conspiracy, attempt, accessory after the fact, or counselling) is "
        "deemed to commit it in Canada if any nexus in paras. (a)-(g) is met "
        "(Canadian ship, Canadian aircraft, Canadian citizen or stateless resident, "
        "later present in Canada, or purpose of committing a s. 83.02(a)/(b) act "
        "to compel Canada/a province, against a Canadian government/public "
        "facility abroad, or in Canada / against a Canadian citizen). Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada an act or omission that would constitute an offence against s. 83.02 (or conspiracy, attempt, accessory after the fact, or counselling)",
            "(a) on a Canadian ship, (b) on a Canadian aircraft, (c) by a Canadian citizen or stateless ordinary resident in Canada, (d) later present in Canada, or (e)-(g) purpose of committing a s. 83.02(a)/(b) act to compel Canada/a province, against a Canadian government/public facility abroad, or in Canada / against a Canadian citizen",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who, outside Canada, commits an act or omission that, if committed in Canada, would constitute an offence against, a conspiracy or an attempt to commit an offence against, or being an accessory after the fact or counselling in relation to an offence against, section 83.02",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-3.74",
        "7(3.74)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada a terrorism offence (other than s. 83.02 or a "
        "s. 83.01(1)(a) terrorist activity offence) is deemed to have committed it "
        "in Canada if (a) a Canadian citizen, (b) stateless and ordinarily "
        "resident in Canada, or (c) an IRPA permanent resident present in Canada "
        "after the commission. Prose conditions marked debt (Design Plan v2).",
        [
            "commits an act or omission outside Canada that if committed in Canada would be a terrorism offence, other than an offence under s. 83.02 or referred to in para. (a) of the s. 83.01(1) definition of terrorist activity",
            "(a) is a Canadian citizen, (b) is not a citizen of any state and ordinarily resides in Canada, or (c) is an IRPA s. 2(1) permanent resident present in Canada after the commission",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who commits an act or omission outside Canada that, if committed in Canada, would be a terrorism offence, other than an offence under section 83.02 or an offence referred to in paragraph (a) of the definition terrorist activity in subsection 83.01(1)",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to have committed that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-3.75",
        "7(3.75)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, anyone "
        "who commits outside Canada an indictable offence that also constitutes "
        "a s. 83.01(1)(b) terrorist activity is deemed to commit it in Canada if "
        "committed (a) against a Canadian citizen, (b) against a Canadian "
        "government or public facility located outside Canada, or (c) with intent "
        "to compel the Government of Canada or of a province. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "commits an act or omission outside Canada that if committed in Canada would be an indictable offence and would also constitute a terrorist activity under para. (b) of s. 83.01(1)",
            "(a) against a Canadian citizen, (b) against a Canadian government or public facility located outside Canada, or (c) with intent to compel the Government of Canada or of a province",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who commits an act or omission outside Canada that, if committed in Canada, would be an indictable offence and would also constitute a terrorist activity referred to in paragraph (b) of the definition terrorist activity in subsection 83.01(1)",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to commit that act or omission in Canada"),
        ],
    ),
    # ---- s. 7(4)-(4.3): Public service, child sex tourism, trafficking, organ trafficking ----
    R(
        "CC-7-4",
        "7(4)",
        "7",
        "definition",
        "the Act",
        "Anyone who, while employed as an employee within the meaning of the "
        "Public Service Employment Act outside Canada, commits an act or omission "
        "in that place that is an offence under local law and would be an "
        "indictable offence in Canada is deemed to have committed it in Canada. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "employed as an employee within the meaning of the Public Service Employment Act in a place outside Canada",
            "commits an act or omission in that place that is an offence under the laws of that place and that, if committed in Canada, would be an offence punishable by indictment",
        ],
        "Every one who, while employed as an employee within the meaning of the Public Service Employment Act in a place outside Canada, commits an act or omission in that place that is an offence under the laws of that place and that, if committed in Canada, would be an offence punishable by indictment shall be deemed to have committed that act or omission in Canada.",
        overrides=[
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to have committed that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-4.1",
        "7(4.1)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, a Canadian "
        "citizen or IRPA permanent resident who commits outside Canada against a "
        "person under 18 a listed sexual offence (ss. 151, 152, 153, 155, 160(2), "
        "160(3), 163.1, 170, 171, 171.1, 172.1, 172.2, 173, 271, 272, 273 or "
        "286.1(2)) is deemed to commit it in Canada. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "commits outside Canada against a person under the age of 18 an act or omission that would be an offence under s. 151, 152, 153, 155, 160(2), 160(3), 163.1, 170, 171, 171.1, 172.1, 172.2, 173, 271, 272, 273 or 286.1(2)",
            "the offender is a Canadian citizen or an IRPA s. 2(1) permanent resident",
        ],
        "Despite anything in this Act or any other Act, every one who, outside Canada, commits an act or omission against a person who is under the age of 18, that, if committed in Canada, would be an offence under section 151, 152, 153 or 155, subsection 160(2) or (3), section 163.1, 170, 171, 171.1, 172.1, 172.2, 173, 271, 272 or 273 or subsection 286.1(2) shall be deemed to commit that act or omission in Canada",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to commit that act or omission in Canada"),
        ],
        amounts=[("maximum age of victim (under), years", 18, 1)],
    ),
    R(
        "CC-7-4.11",
        "7(4.11)",
        "7",
        "definition",
        "the Act",
        "Notwithstanding anything in the Criminal Code or any other Act, a "
        "Canadian citizen or IRPA permanent resident who commits outside Canada "
        "a human-trafficking offence against s. 279.01, 279.011, 279.02 or 279.03 "
        "is deemed to commit it in Canada. Prose conditions marked debt (Design "
        "Plan v2).",
        [
            "commits outside Canada an act or omission that if committed in Canada would be an offence against s. 279.01, 279.011, 279.02 or 279.03",
            "the offender is a Canadian citizen or an IRPA s. 2(1) permanent resident",
        ],
        "Notwithstanding anything in this Act or any other Act, every one who, outside Canada, commits an act or omission that if committed in Canada would be an offence against section 279.01, 279.011, 279.02 or 279.03 shall be deemed to commit that act or omission in Canada",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Notwithstanding anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "shall be deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-4.2",
        "7(4.2)",
        "7",
        "definition",
        "the Act",
        "Despite anything in the Criminal Code or any other Act, a Canadian "
        "citizen or IRPA permanent resident who commits outside Canada an organ-"
        "trafficking offence under s. 240.1 is deemed to commit it in Canada. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "commits outside Canada an act or omission that if committed in Canada would be an offence under s. 240.1",
            "the offender is a Canadian citizen or an IRPA s. 2(1) permanent resident",
        ],
        "Despite anything in this Act or any other Act, a person who commits an act or omission outside Canada that, if committed in Canada, would be an offence under section 240.1 is deemed to commit that act or omission in Canada if the person is a Canadian citizen or a permanent resident within the meaning of subsection 2(1) of the Immigration and Refugee Protection Act.",
        overrides=[
            E("notwithstanding", "this Act or any other Act",
              "Despite anything in this Act or any other Act"),
            E("deeming", "commission of the act or omission in Canada",
              "is deemed to commit that act or omission in Canada"),
        ],
    ),
    R(
        "CC-7-4.3",
        "7(4.3)",
        "7",
        "prohibition",
        "any prosecutor or person instituting proceedings",
        "Proceedings with respect to an act or omission deemed committed in "
        "Canada under s. 7(4.1) or 7(4.2) may only be instituted with the "
        "consent of the Attorney General (prohibiting institution without AG "
        "consent). Prose conditions marked debt (Design Plan v2).",
        [
            "the proceedings are with respect to an act or omission deemed to have been committed in Canada under subsection 7(4.1) or 7(4.2)",
            "the consent of the Attorney General has not been obtained",
        ],
        "Proceedings with respect to an act or omission deemed to have been committed in Canada under subsection (4.1) or (4.2) may only be instituted with the consent of the Attorney General.",
        overrides=[
            E("subjectTo", "7(4.1)", "under subsection (4.1) or (4.2)"),
            E("subjectTo", "7(4.2)", "under subsection (4.1) or (4.2)"),
        ],
    ),
    # ---- s. 7(5)-(7): Venue, appearance, double jeopardy, non-citizen consent ----
    R(
        "CC-7-5",
        "7(5)",
        "7",
        "permission",
        "a court or prosecutor in any territorial division in Canada",
        "Where a person is alleged to have committed an offence by virtue of "
        "s. 7, proceedings may be commenced in any territorial division in "
        "Canada whether or not the person is in Canada, and the accused may be "
        "tried and punished as if the offence had been committed in that "
        "territorial division. Prose conditions marked debt (Design Plan v2).",
        [
            "a person is alleged to have committed an act or omission that is an offence by virtue of section 7 (whether or not the person is in Canada)",
        ],
        "Where a person is alleged to have committed an act or omission that is an offence by virtue of this section, proceedings in respect of that offence may, whether or not that person is in Canada, be commenced in any territorial division in Canada",
    ),
    R(
        "CC-7-5.1",
        "7(5.1)",
        "7",
        "definition",
        "the Act",
        "For greater certainty, Criminal Code provisions relating to (a) "
        "requirements that an accused appear at and be present during "
        "proceedings and (b) exceptions to those requirements apply to "
        "proceedings commenced in any territorial division pursuant to s. 7(5). "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "proceedings are commenced in a territorial division pursuant to subsection 7(5)",
        ],
        "For greater certainty, the provisions of this Act relating to (a) requirements that an accused appear at and be present during proceedings, and (b) the exceptions to those requirements, apply to proceedings commenced in any territorial division pursuant to subsection (5).",
        overrides=[
            E("forGreaterCertainty", "7(5)", "For greater certainty"),
        ],
    ),
    R(
        "CC-7-6",
        "7(6)",
        "7",
        "definition",
        "the Act",
        "If a person alleged to have committed an offence by virtue of s. 7 has "
        "been tried and dealt with outside Canada in a manner that, if in Canada, "
        "would allow pleading autrefois acquit, autrefois convict, pardon, or an "
        "expungement order under the Expungement of Historically Unjust "
        "Convictions Act, the person is deemed to have been so tried and dealt "
        "with in Canada. Prose conditions marked debt (Design Plan v2).",
        [
            "a person is alleged to have committed an act or omission that is an offence by virtue of section 7",
            "the person has been tried and dealt with outside Canada in a manner that, if tried and dealt with in Canada, would allow pleading autrefois acquit, autrefois convict, pardon, or an expungement order under the Expungement of Historically Unjust Convictions Act",
        ],
        "If a person is alleged to have committed an act or omission that is an offence by virtue of this section and that person has been tried and dealt with outside Canada in respect of the offence",
        overrides=[
            E("deeming", "tried and dealt with in Canada",
              "that person shall be deemed to have been so tried and dealt with in Canada"),
        ],
    ),
    R(
        "CC-7-7",
        "7(7)",
        "7",
        "prohibition",
        "any court or prosecutor continuing proceedings",
        "If the accused is not a Canadian citizen, no proceedings in respect of "
        "which courts have jurisdiction by virtue of s. 7 may be continued unless "
        "the consent of the Attorney General of Canada is obtained not later than "
        "eight days after the proceedings are commenced. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the accused is not a Canadian citizen",
            "courts have jurisdiction over the proceedings by virtue of section 7",
            "the consent of the Attorney General of Canada is not obtained within 8 days after the proceedings are commenced",
        ],
        "If the accused is not a Canadian citizen, no proceedings in respect of which courts have jurisdiction by virtue of this section shall be continued unless the consent of the Attorney General of Canada is obtained not later than eight days after the proceedings are commenced.",
        amounts=[("deadline for AG Canada consent after commencement, days", 8, 1)],
    ),
    # ---- s. 7(8)-(9): Aircraft flight, in flight, and in service definitions ----
    R(
        "CC-7-8-FLIGHT",
        "7(8)",
        "7",
        "definition",
        "the Act",
        "For s. 7, the s. 2 definition of peace officer, and ss. 27.1, 76 and 77, "
        "flight means the act of flying or moving through the air.",
        [],
        "flight means the act of flying or moving through the air",
    ),
    R(
        "CC-7-8-INFLIGHT",
        "7(8)",
        "7",
        "definition",
        "the Act",
        "For s. 7, the s. 2 definition of peace officer, and ss. 27.1, 76 and 77, "
        "an aircraft is deemed to be in flight from when all external doors are "
        "closed following embarkation until the later of (a) when any such door "
        "is opened for disembarkation, and (b) after a forced landing where the "
        "owner/operator is not in control, when control is restored. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "all external doors are closed following embarkation",
            "the time has not passed the later of (a) opening of any external door for disembarkation, and (b) restoration of control to the owner or operator following a forced landing where they were not in control",
        ],
        "an aircraft is deemed to be in flight from the time when all external doors are closed following embarkation until the later of (a) the time at which any such door is opened for the purpose of disembarkation",
        overrides=[
            E("deeming", "aircraft is in flight",
              "an aircraft is deemed to be in flight"),
        ],
    ),
    R(
        "CC-7-9-INSERVICE",
        "7(9)",
        "7",
        "definition",
        "the Act",
        "For s. 7 and s. 77, an aircraft is deemed to be in service from when "
        "pre-flight preparation by ground personnel or crew begins for a specific "
        "flight until the latest of (a) cancellation before the aircraft is in "
        "flight, (b) 24 hours after landing, or (c) when the aircraft ceases to "
        "be in flight. Prose conditions marked debt (Design Plan v2).",
        [
            "pre-flight preparation of the aircraft by ground personnel or crew has begun for a specific flight",
            "the time has not passed the latest of (a) cancellation before the aircraft is in flight, (b) 24 hours after the aircraft lands, or (c) when the aircraft ceases to be in flight",
        ],
        "For the purposes of this section and section 77, an aircraft shall be deemed to be in service from the time when pre-flight preparation of the aircraft by ground personnel or the crew thereof begins for a specific flight until (a) the flight is cancelled before the aircraft is in flight, (b) twenty-four hours after the aircraft, having commenced the flight, lands, or (c) the aircraft, having commenced the flight, ceases to be in flight, whichever is the latest.",
        overrides=[
            E("deeming", "aircraft is in service",
              "an aircraft shall be deemed to be in service"),
        ],
        amounts=[("post-landing in-service window, hours", 24, 1)],
        defLinks=["CC-7-8-INFLIGHT"],
    ),
    # ---- s. 7(10)-(11): Ministerial certificates as evidence ----
    R(
        "CC-7-10",
        "7(10)",
        "7",
        "definition",
        "the Act",
        "In any proceedings under the Criminal Code, a certificate purporting to "
        "be issued by or under the authority of the Minister of Foreign Affairs "
        "is admissible without proof of signature or authority and, in the "
        "absence of evidence to the contrary, is proof of facts relevant to "
        "whether a person is UN personnel, associated personnel, or entitled "
        "under international law to protection. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "proceedings are under the Criminal Code",
            "the certificate purports to have been issued by or under the authority of the Minister of Foreign Affairs and states facts relevant to UN personnel, associated personnel, or international-law protected status",
            "for proof of stated facts: there is no evidence to the contrary",
        ],
        "In any proceedings under this Act, a certificate purporting to have been issued by or under the authority of the Minister of Foreign Affairs is admissible in evidence without proof of the signature or authority of the person appearing to have signed it",
    ),
    R(
        "CC-7-11",
        "7(11)",
        "7",
        "definition",
        "the Act",
        "A certificate purporting to be issued by or under the authority of the "
        "Minister of Foreign Affairs stating (a) armed conflict against or alliance "
        "with Canada, (b) whether a convention, treaty or international agreement "
        "was in force and whether Canada was a party, or (c) whether Canada "
        "agreed to accept and apply a convention/treaty in an armed conflict, is "
        "admissible in any proceedings without proof of signature or authority "
        "and is proof of the facts stated. Prose conditions marked debt (Design "
        "Plan v2).",
        [
            "the certificate purports to have been issued by or under the authority of the Minister of Foreign Affairs",
            "it states a fact within para. (a) armed conflict/alliance, (b) treaty/convention in force and Canadian party status, or (c) Canadian agreement to apply a treaty/convention in an armed conflict",
        ],
        "A certificate purporting to have been issued by or under the authority of the Minister of Foreign Affairs stating (a) that at a certain time any state was engaged in an armed conflict against Canada or was allied with Canada in an armed conflict",
    ),
]


KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}

COMBOS = [
    ("CC-7-1", "this Act or any other Act", "notwithstanding"),
    ("CC-7-2.33", "7(2.3)", "subjectTo"),
    ("CC-7-2.33", "7(2.31)", "subjectTo"),
    ("CC-7-2.37", "7(2.35)", "subjectTo"),
    ("CC-7-2.37", "7(2.36)", "subjectTo"),
    ("CC-7-4.3", "7(4.1)", "subjectTo"),
    ("CC-7-4.3", "7(4.2)", "subjectTo"),
    ("CC-7-5.1", "7(5)", "forGreaterCertainty"),
]

GOLDEN = [
    (
        "golden_7_aircraft_and_service_closure",
        '(rule_CC_7_1.defLinks.contains "CC-7-8-INFLIGHT" && '
        'rule_CC_7_2.defLinks.contains "CC-7-8-INFLIGHT" && '
        'rule_CC_7_2.defLinks.contains "CC-7-9-INSERVICE" && '
        'rule_CC_7_9_INSERVICE.defLinks.contains "CC-7-8-INFLIGHT") = true',
    ),
    (
        "golden_7_space_and_lunar_ag_consent_gates",
        '(rule_CC_7_2_33.kind == .prohibition && '
        'rule_CC_7_2_37.kind == .prohibition && '
        'edgeExists rules "CC-7-2.33" "7(2.3)" .subjectTo && '
        'edgeExists rules "CC-7-2.33" "7(2.31)" .subjectTo && '
        'edgeExists rules "CC-7-2.37" "7(2.35)" .subjectTo && '
        'edgeExists rules "CC-7-2.37" "7(2.36)" .subjectTo) = true',
    ),
    (
        "golden_7_child_sex_organ_consent_and_non_citizen_8day_bar",
        '(rule_CC_7_4_3.kind == .prohibition && '
        'rule_CC_7_7.kind == .prohibition && '
        'edgeExists rules "CC-7-4.3" "7(4.1)" .subjectTo && '
        'edgeExists rules "CC-7-4.3" "7(4.2)" .subjectTo && '
        'edgeExists rules "CC-7-5.1" "7(5)" .forGreaterCertainty) = true',
    ),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    xml = open(path, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", xml, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm:
            label = lm.group(1).strip()
            if label not in out:
                out[label] = strip_tags(body)
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Criminal Code (C-46): rules block cc-extraterritorial-jurisdiction (Part I, s. 7).",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 8192",
        "set_option maxHeartbeats 0",
        "",
        "namespace CaLaw.Rules.ExtraterritorialJurisdiction",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in labels)}]",
        "",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
        "",
    ]
    names = []
    for r in rules:
        name = "rule_" + r["id"].replace("-", "_").replace(".", "_")
        names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        conds = ", ".join(lean_str(c) for c in r["conditions"])
        lines.append(f"    conditions := [{conds}],")
        if r["overrides"]:
            lines.append("    overrides := [")
            for o in r["overrides"]:
                lines.append(
                    f"      {{ kind := .{o['kind']}, "
                    f"target := {lean_str(o['target'])}, "
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},"
                )
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"]
        )
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines += [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
    ]
    for i, (rid, target, kind) in enumerate(COMBOS):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide"
        )
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines += ["", "end CaLaw.Rules.ExtraterritorialJurisdiction", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines)


def main():
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    lean_names = [
        "rule_" + r["id"].replace("-", "_").replace(".", "_") for r in rules
    ]
    if len(lean_names) != len(set(lean_names)):
        failures.append("duplicate generated Lean rule names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"] or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or r["quote"] not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming" and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(o["target"] == target and o["kind"] == kind for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, SLICE)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    total_edges = sum(len(r["overrides"]) for r in rules)
    encoded_edges = sum(1 for r in rules for o in r["overrides"] if o["targetEncoded"])
    unencoded_edges = total_edges - encoded_edges
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{total_edges} override edges ({encoded_edges} resolved inside the block, "
        f"{unencoded_edges} marked unencoded), {sum(len(r['defLinks']) for r in rules)} defLinks, "
        f"{len(COMBOS)} combination theorems"
    )
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
