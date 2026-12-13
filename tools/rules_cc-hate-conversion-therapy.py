#!/usr/bin/env python3
# Drafter: Google Gemini (Antigravity, Gemini 4 Neon)
# Reader: Google Gemini (fresh isolated same-family second reading; same
# family as the drafter, so the reading stands as a second reading and
# earns no cross-family credit)
"""Rules block cc-hate-conversion-therapy: Criminal Code (C-46), Part VIII,
ss. 318 to 320.104: advocating genocide (s. 318), public incitement of
hatred, wilful promotion of hatred, wilful promotion of antisemitism,
terrorism/hate symbols, defences, forfeiture, clarification, consent and
definitions (s. 319), warrants of seizure and forfeiture of hate
propaganda (s. 320), electronic hate propaganda orders and deletion
(s. 320.1), hate-motivated offences and tiered maximum penalties
(s. 320.1001), and conversion therapy definition and offences
(ss. 320.101 to 320.104). Split from cc-offences-person per Steward's
decision on claim issue #180; claimed whole as issue #999 (untriggered:
9 live sections, ~54-61 rules, ~30 closure terms).

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180, carried by its sibling sub-blocks).
Claim issue: #999.

No provision computes a numeric formula from inputs; no rule carries a
typed formula (comparators, boundary, properties: not-applicable).
Statutory imprisonment ceilings and the seven-day summons deadline in
s. 320(2) are recorded in `amounts`, and the tool checks that each
number and its unit appear verbatim in the rule's quote. Prose
conditions in `conditions` are recorded as marked debt under Design
Plan v2 until a later lift types them.

Marked gaps (definition closure, 30 terms):
- Encoded in-block (14 term-definition rules + 2 clarification
  definitions = 16 definition rules, plus inline "included offence"):
  genocide (s. 318(2), cross-ref s. 320(8)), identifiable group
  (s. 318(4), cross-ref s. 319(7)), communicating (s. 319(7)), hatred
  (s. 319(7), cross-ref s. 320.1001(2)), Holocaust (s. 319(7)), public
  place (s. 319(7)), statements (s. 319(7)), court (s. 320(8)), hate
  propaganda (s. 320(8)), judge (s. 320(8)), conversion therapy
  (s. 320.101).
- Relied on by reference to other sections of the Criminal Code (7):
  Attorney General and provincial court judge (s. 2), listed entity
  (s. 83.01(1)), computer data and computer system (s. 342.1(2)),
  incorporated seizure exemptions (ss. 199(6)-(7)), Part XXI appeal
  provisions (ss. 673-696), and the s. 787(1) summary conviction
  penalty.
- Named gaps (no statutory definition or fixed by case law): wilfully,
  knowingly, breach of the peace, private conversation, antisemitism,
  good faith, public interest, public benefit, reasonable grounds,
  balance of probabilities, and mental elements fixed by case law.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/HateConversionTherapy.lean and
results/cc-hate-conversion-therapy-rules.json.

Run: python3 tools/rules_cc-hate-conversion-therapy.py
Then: lake env lean CaLaw/Rules/HateConversionTherapy.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "HateConversionTherapy.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-hate-conversion-therapy-rules.json")


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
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


KINDS = {
    "duty",
    "prohibition",
    "permission",
    "power",
    "definition",
    "penalty",
    "exemption",
    "applicationGate",
    "saving",
}
OKINDS = {
    "subjectTo",
    "notwithstanding",
    "forGreaterCertainty",
    "exception",
    "deeming",
}

DEBT = " Prose conditions marked debt (Design Plan v2)."

# ---------------------------------------------------------------------------
# Rule data: Criminal Code (C-46), Part VIII, ss. 318 to 320.104
# ---------------------------------------------------------------------------

DATA = [
    # ===== Section 318: Advocating genocide =====
    R(
        "CC-318-1",
        "318(1)",
        "318",
        "prohibition",
        "every person",
        "Advocating or promoting genocide is an indictable offence punishable "
        "by imprisonment for a term of not more than five years. Any mental "
        "element beyond the statutory text lives in case law and is a named "
        "gap." + DEBT,
        [
            "the person advocates or promotes genocide",
        ],
        "Every person who advocates or promotes genocide is guilty of an "
        "indictable offence and liable to imprisonment for a term of not more "
        "than five years.",
        amounts=[
            ("maximum term of imprisonment for advocating or promoting genocide, years", 5, 1),
        ],
        defLinks=["CC-318-2"],
    ),
    R(
        "CC-318-2",
        "318(2)",
        "318",
        "definition",
        "the Act",
        "For section 318, genocide means killing members of an identifiable "
        "group, or deliberately inflicting on the group conditions of life "
        "calculated to bring about its physical destruction, committed with "
        "intent to destroy the group in whole or in part.",
        [],
        "In this section, genocide means any of the following acts committed "
        "with intent to destroy in whole or in part any identifiable group, "
        "namely, (a) killing members of the group; or (b) deliberately "
        "inflicting on the group conditions of life calculated to bring about "
        "its physical destruction.",
        defLinks=["CC-318-4"],
    ),
    R(
        "CC-318-3",
        "318(3)",
        "318",
        "applicationGate",
        "a prosecutor or person instituting a proceeding under section 318",
        "No proceeding may be instituted under section 318 without the "
        "consent of the Attorney General (defined in s. 2, outside this "
        "block)." + DEBT,
        [
            "the Attorney General has not consented to instituting the proceeding",
        ],
        "No proceeding shall be instituted under this section without the "
        "consent of the Attorney General.",
        overrides=[
            E(
                "exception",
                "318(1)",
                "without the consent of the Attorney General",
                "Consent of the Attorney General is a precondition to "
                "instituting any proceeding under s. 318.",
            ),
        ],
    ),
    R(
        "CC-318-4",
        "318(4)",
        "318",
        "definition",
        "the Act",
        "For section 318, identifiable group means any section of the public "
        "distinguished by colour, race, religion, national or ethnic origin, "
        "age, sex, sexual orientation, gender identity or expression, or "
        "mental or physical disability.",
        [],
        "In this section, identifiable group means any section of the public "
        "distinguished by colour, race, religion, national or ethnic origin, "
        "age, sex, sexual orientation, gender identity or expression, or "
        "mental or physical disability.",
    ),

    # ===== Section 319: Public incitement & wilful promotion of hatred =====
    R(
        "CC-319-1",
        "319(1)",
        "319",
        "prohibition",
        "every one",
        "Public incitement of hatred against an identifiable group, where "
        "likely to lead to a breach of the peace, is a hybrid offence "
        "punishable on indictment by up to two years imprisonment or on "
        "summary conviction (s. 787(1) penalty outside this block). Breach of "
        "the peace and case-law mental elements are named gaps." + DEBT,
        [
            "the person communicates statements in a public place",
            "the communication incites hatred against an identifiable group",
            "such incitement is likely to lead to a breach of the peace",
        ],
        "Every one who, by communicating statements in any public place, "
        "incites hatred against any identifiable group where such incitement "
        "is likely to lead to a breach of the peace is guilty of (a) an "
        "indictable offence and is liable to imprisonment for a term not "
        "exceeding two years; or (b) an offence punishable on summary "
        "conviction.",
        amounts=[
            ("maximum indictable term of imprisonment for public incitement of hatred, years", 2, 1),
        ],
        defLinks=[
            "CC-319-7-COMM",
            "CC-319-7-STMT",
            "CC-319-7-PUB",
            "CC-319-7-HATRED",
            "CC-319-7-IG",
        ],
    ),
    R(
        "CC-319-2",
        "319(2)",
        "319",
        "prohibition",
        "every one",
        "Wilfully promoting hatred against an identifiable group by "
        "communicating statements, other than in private conversation, is a "
        "hybrid offence punishable on indictment by up to two years "
        "imprisonment or on summary conviction (s. 787(1) penalty outside "
        "this block). Private conversation and wilfully (case-law mental "
        "element) are named gaps." + DEBT,
        [
            "the person communicates statements other than in private conversation",
            "the person wilfully promotes hatred against an identifiable group",
        ],
        "Every one who, by communicating statements, other than in private "
        "conversation, wilfully promotes hatred against any identifiable "
        "group is guilty of (a) an indictable offence and is liable to "
        "imprisonment for a term not exceeding two years; or (b) an offence "
        "punishable on summary conviction.",
        amounts=[
            ("maximum indictable term of imprisonment for wilful promotion of hatred, years", 2, 1),
        ],
        defLinks=[
            "CC-319-7-COMM",
            "CC-319-7-STMT",
            "CC-319-7-HATRED",
            "CC-319-7-IG",
        ],
    ),
    R(
        "CC-319-2.1",
        "319(2.1)",
        "319",
        "prohibition",
        "everyone",
        "Wilfully promoting antisemitism by condoning, denying or "
        "downplaying the Holocaust through communicating statements, other "
        "than in private conversation, is a hybrid offence punishable on "
        "indictment by up to two years imprisonment or on summary conviction "
        "(s. 787(1) penalty outside this block). Antisemitism, private "
        "conversation, and wilfully are named gaps." + DEBT,
        [
            "the person communicates statements other than in private conversation",
            "the person wilfully promotes antisemitism by condoning, denying or downplaying the Holocaust",
        ],
        "Everyone who, by communicating statements, other than in private "
        "conversation, wilfully promotes antisemitism by condoning, denying "
        "or downplaying the Holocaust (a) is guilty of an indictable offence "
        "and liable to imprisonment for a term not exceeding two years; or "
        "(b) is guilty of an offence punishable on summary conviction.",
        amounts=[
            ("maximum indictable term of imprisonment for wilful promotion of antisemitism, years", 2, 1),
        ],
        defLinks=[
            "CC-319-7-COMM",
            "CC-319-7-STMT",
            "CC-319-7-HOL",
        ],
    ),
    R(
        "CC-319-2.2",
        "319(2.2)",
        "319",
        "prohibition",
        "everyone",
        "Wilfully promoting hatred against an identifiable group by "
        "displaying in a public place a symbol principally used by, or "
        "principally associated with, a listed entity (s. 83.01(1), outside "
        "this block), the Nazi Hakenkreuz, the Nazi double Sig-Rune (SS "
        "bolts), a noose, or a closely resembling symbol is an offence "
        "(punishment in s. 319(2.3)). Wilfully is a named gap." + DEBT,
        [
            "the person wilfully promotes hatred against an identifiable group",
            "the person displays the symbol in a public place",
            "the symbol is (a) principally used by, or principally associated with, a listed entity under s. 83.01(1), (b) the Nazi Hakenkreuz, the Nazi double Sig-Rune (SS bolts), or a noose, or (c) a symbol so nearly resembling one in (a) or (b) that it is likely to be one",
        ],
        "Everyone commits an offence who wilfully promotes hatred against "
        "any identifiable group by displaying, in any public place, (a) a "
        "symbol that is principally used by, or principally associated with, "
        "a listed entity , as defined in subsection 83.01(1); (b) the Nazi "
        "Hakenkreuz, the Nazi double Sig-Rune, also known as the SS bolts, "
        "or a noose; or (c) a symbol that so nearly resembles a symbol "
        "described in paragraph (a) or (b) that it is likely to be a symbol "
        "described in paragraph (a) or (b).",
        defLinks=[
            "CC-319-7-HATRED",
            "CC-319-7-IG",
            "CC-319-7-PUB",
        ],
    ),
    R(
        "CC-319-2.3",
        "319(2.3)",
        "319",
        "penalty",
        "everyone who commits an offence under subsection 319(2.2)",
        "A person who commits an offence under subsection 319(2.2) is guilty "
        "of an indictable offence liable to imprisonment for up to two years, "
        "or an offence punishable on summary conviction (s. 787(1) penalty "
        "outside this block)." + DEBT,
        [
            "the person commits an offence under subsection 319(2.2)",
        ],
        "Everyone who commits an offence under subsection (2.2) (a) is guilty "
        "of an indictable offence and liable to imprisonment for a term not "
        "exceeding two years; or (b) is guilty of an offence punishable on "
        "summary conviction.",
        amounts=[
            ("maximum indictable term of imprisonment for subsection 319(2.2) offence, years", 2, 1),
        ],
    ),
    # Defences to s. 319(2): (3)(b) repealed by 2026, c. 15, s. 4
    R(
        "CC-319-3-a",
        "319(3)(a)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2)",
        "No person shall be convicted under subsection 319(2) if the person "
        "establishes that the statements communicated were true. Paragraph "
        "319(3)(b) is repealed (2026, c. 15, s. 4)." + DEBT,
        [
            "the accused establishes that the statements communicated were true",
        ],
        "No person shall be convicted of an offence under subsection (2) (a) "
        "if he establishes that the statements communicated were true;",
        overrides=[
            E(
                "exception",
                "319(2)",
                "No person shall be convicted of an offence under subsection (2)",
                "Truth defence to wilful promotion of hatred under s. 319(2).",
            ),
        ],
        defLinks=["CC-319-7-STMT", "CC-319-7-COMM"],
    ),
    R(
        "CC-319-3-c",
        "319(3)(c)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2)",
        "No person shall be convicted under subsection 319(2) if the "
        "statements were relevant to a subject of public interest whose "
        "discussion was for the public benefit and the person believed them "
        "true on reasonable grounds. Public interest, public benefit, and "
        "reasonable grounds are named gaps." + DEBT,
        [
            "the statements were relevant to a subject of public interest",
            "the discussion of that subject was for the public benefit",
            "on reasonable grounds the person believed the statements to be true",
        ],
        "if the statements were relevant to any subject of public interest, "
        "the discussion of which was for the public benefit, and if on "
        "reasonable grounds he believed them to be true; or",
        overrides=[
            E(
                "exception",
                "319(2)",
                "No person shall be convicted of an offence under subsection (2)",
                "Public interest and reasonable belief in truth defence to s. 319(2).",
            ),
        ],
        defLinks=["CC-319-7-STMT"],
    ),
    R(
        "CC-319-3-d",
        "319(3)(d)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2)",
        "No person shall be convicted under subsection 319(2) if, in good "
        "faith, the person intended to point out, for the purpose of "
        "removal, matters producing or tending to produce feelings of hatred "
        "toward an identifiable group in Canada. Good faith is a named gap."
        + DEBT,
        [
            "the person acted in good faith",
            "the person intended to point out, for the purpose of removal, matters producing or tending to produce feelings of hatred toward an identifiable group in Canada",
        ],
        "if, in good faith, he intended to point out, for the purpose of "
        "removal, matters producing or tending to produce feelings of hatred "
        "toward an identifiable group in Canada.",
        overrides=[
            E(
                "exception",
                "319(2)",
                "No person shall be convicted of an offence under subsection (2)",
                "Good-faith pointing-out for removal defence to s. 319(2).",
            ),
        ],
        defLinks=["CC-319-7-HATRED", "CC-319-7-IG"],
    ),
    # Defences to s. 319(2.1): (3.1)(b) repealed by 2026, c. 15, s. 4
    R(
        "CC-319-3.1-a",
        "319(3.1)(a)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2.1)",
        "No person shall be convicted under subsection 319(2.1) if they "
        "establish that the statements communicated were true. Paragraph "
        "319(3.1)(b) is repealed (2026, c. 15, s. 4)." + DEBT,
        [
            "the accused establishes that the statements communicated were true",
        ],
        "No person shall be convicted of an offence under subsection (2.1) "
        "(a) if they establish that the statements communicated were true;",
        overrides=[
            E(
                "exception",
                "319(2.1)",
                "No person shall be convicted of an offence under subsection (2.1)",
                "Truth defence to wilful promotion of antisemitism under s. 319(2.1).",
            ),
        ],
        defLinks=["CC-319-7-STMT", "CC-319-7-COMM"],
    ),
    R(
        "CC-319-3.1-c",
        "319(3.1)(c)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2.1)",
        "No person shall be convicted under subsection 319(2.1) if the "
        "statements were relevant to a subject of public interest whose "
        "discussion was for the public benefit and they believed them true "
        "on reasonable grounds. Public interest, public benefit, and "
        "reasonable grounds are named gaps." + DEBT,
        [
            "the statements were relevant to a subject of public interest",
            "the discussion of that subject was for the public benefit",
            "on reasonable grounds they believed the statements to be true",
        ],
        "if the statements were relevant to any subject of public interest, "
        "the discussion of which was for the public benefit, and if on "
        "reasonable grounds they believed them to be true; or",
        overrides=[
            E(
                "exception",
                "319(2.1)",
                "No person shall be convicted of an offence under subsection (2.1)",
                "Public interest and reasonable belief in truth defence to s. 319(2.1).",
            ),
        ],
        defLinks=["CC-319-7-STMT"],
    ),
    R(
        "CC-319-3.1-d",
        "319(3.1)(d)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2.1)",
        "No person shall be convicted under subsection 319(2.1) if, in good "
        "faith, they intended to point out, for the purpose of removal, "
        "matters producing or tending to produce feelings of antisemitism "
        "toward Jews. Good faith and antisemitism are named gaps." + DEBT,
        [
            "the person acted in good faith",
            "the person intended to point out, for the purpose of removal, matters producing or tending to produce feelings of antisemitism toward Jews",
        ],
        "if, in good faith, they intended to point out, for the purpose of "
        "removal, matters producing or tending to produce feelings of "
        "antisemitism toward Jews.",
        overrides=[
            E(
                "exception",
                "319(2.1)",
                "No person shall be convicted of an offence under subsection (2.1)",
                "Good-faith pointing-out for removal defence to s. 319(2.1).",
            ),
        ],
    ),
    # Defences to s. 319(2.2)
    R(
        "CC-319-3.2-a",
        "319(3.2)(a)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2.2)",
        "No person shall be convicted under subsection 319(2.2) if the "
        "display of the symbol was for a legitimate purpose, including one "
        "related to journalism, education or art, that is not contrary to "
        "the public interest. Legitimate purpose and public interest are "
        "named gaps." + DEBT,
        [
            "the display of the symbol was for a legitimate purpose, including a legitimate purpose related to journalism, education or art",
            "the purpose is not contrary to the public interest",
        ],
        "No person shall be convicted of an offence under subsection (2.2) "
        "(a) if the display of the symbol was for a legitimate purpose, "
        "including a legitimate purpose related to journalism, education or "
        "art, that is not contrary to the public interest; or",
        overrides=[
            E(
                "exception",
                "319(2.2)",
                "No person shall be convicted of an offence under subsection (2.2)",
                "Legitimate purpose defence to hate/terrorism symbol display under s. 319(2.2).",
            ),
        ],
    ),
    R(
        "CC-319-3.2-b",
        "319(3.2)(b)",
        "319",
        "exemption",
        "a person charged with an offence under subsection 319(2.2)",
        "No person shall be convicted under subsection 319(2.2) if, in good "
        "faith, the display of the symbol was intended to point out, for the "
        "purpose of removal, matters producing or tending to produce "
        "feelings of hatred toward an identifiable group in Canada. Good "
        "faith is a named gap." + DEBT,
        [
            "the display of the symbol was in good faith",
            "the display was intended to point out, for the purpose of removal, matters producing or tending to produce feelings of hatred toward an identifiable group in Canada",
        ],
        "if, in good faith, the display of the symbol was intended to point "
        "out, for the purpose of removal, matters producing or tending to "
        "produce feelings of hatred toward an identifiable group in Canada.",
        overrides=[
            E(
                "exception",
                "319(2.2)",
                "No person shall be convicted of an offence under subsection (2.2)",
                "Good-faith pointing-out for removal defence to s. 319(2.2).",
            ),
        ],
        defLinks=["CC-319-7-HATRED", "CC-319-7-IG"],
    ),
    R(
        "CC-319-4",
        "319(4)",
        "319",
        "power",
        "the presiding provincial court judge or judge",
        "On conviction of an offence under subsection 319(1), (2), (2.1) or "
        "(2.2) or section 318, the presiding provincial court judge or judge "
        "may order anything by means of or in relation to which the offence "
        "was committed forfeited to His Majesty in right of the province of "
        "conviction, in addition to any other punishment, for disposal as "
        "the Attorney General directs (provincial court judge and Attorney "
        "General defined in s. 2, outside this block)." + DEBT,
        [
            "a person is convicted of an offence under subsection 319(1), (2), (2.1) or (2.2) or section 318",
            "the thing is one by means of or in relation to which the offence was committed",
        ],
        "If a person is convicted of an offence under subsection (1), (2), "
        "(2.1) or (2.2) or section 318, anything by means of or in relation "
        "to which the offence was committed, on such conviction, may, in "
        "addition to any other punishment imposed, be ordered by the "
        "presiding provincial court judge or judge to be forfeited to His "
        "Majesty in right of the province in which that person is convicted, "
        "for disposal as the Attorney General may direct.",
    ),
    R(
        "CC-319-5",
        "319(5)",
        "319",
        "applicationGate",
        "the Act",
        "Subsections 199(6) and (7) (exemption from seizure of communication "
        "facilities, outside this block) apply, with any modifications that "
        "the circumstances require, to subsections 319(1), (2), (2.1) and "
        "(2.2) and section 318.",
        [],
        "Subsections 199(6) and (7) apply, with any modifications that the "
        "circumstances require, to subsection (1), (2), (2.1) or (2.2) or "
        "section 318.",
    ),
    R(
        "CC-319-6",
        "319(6)",
        "319",
        "definition",
        "the Act",
        "For greater certainty, communicating a statement does not incite or "
        "promote hatred for section 319 solely because it discredits, "
        "humiliates, hurts or offends.",
        [],
        "For greater certainty, the communication of a statement does not "
        "incite or promote hatred, for the purposes of this section, solely "
        "because it discredits, humiliates, hurts or offends.",
        overrides=[
            E(
                "forGreaterCertainty",
                "section 319",
                "For greater certainty",
                "Clarifies that discrediting, humiliating, hurting or "
                "offending alone does not amount to inciting or promoting "
                "hatred under s. 319.",
            ),
        ],
        defLinks=["CC-319-7-COMM", "CC-319-7-STMT", "CC-319-7-HATRED"],
    ),
    R(
        "CC-319-6.1",
        "319(6.1)",
        "319",
        "applicationGate",
        "a prosecutor or person instituting a proceeding under subsection 319(2), (2.1) or (2.2)",
        "No proceeding for an offence under subsection 319(2), (2.1) or "
        "(2.2) shall be instituted without the consent of the Attorney "
        "General (defined in s. 2, outside this block). Section 319(1) "
        "requires no Attorney General consent." + DEBT,
        [
            "the Attorney General has not consented to instituting the proceeding",
        ],
        "No proceeding for an offence under subsection (2), (2.1) or (2.2) "
        "shall be instituted without the consent of the Attorney General.",
        overrides=[
            E(
                "exception",
                "319(2)",
                "without the consent of the Attorney General",
                "Consent of the Attorney General is a precondition to "
                "proceedings under ss. 319(2), (2.1) and (2.2).",
            ),
            E(
                "exception",
                "319(2.1)",
                "without the consent of the Attorney General",
                "",
            ),
            E(
                "exception",
                "319(2.2)",
                "without the consent of the Attorney General",
                "",
            ),
        ],
    ),
    # s. 319(7) definitions (6)
    R(
        "CC-319-7-COMM",
        "319(7)",
        "319",
        "definition",
        "the Act",
        "For section 319, communicating includes communicating by telephone, "
        "broadcasting or other audible or visible means.",
        [],
        "communicating includes communicating by telephone, broadcasting or "
        "other audible or visible means;",
    ),
    R(
        "CC-319-7-HATRED",
        "319(7)",
        "319",
        "definition",
        "the Act",
        "For section 319, hatred means an emotion of an intense and extreme "
        "nature that is clearly associated with vilification and detestation.",
        [],
        "hatred means an emotion of an intense and extreme nature that is "
        "clearly associated with vilification and detestation;",
    ),
    R(
        "CC-319-7-HOL",
        "319(7)",
        "319",
        "definition",
        "the Act",
        "For section 319, Holocaust means the planned and deliberate "
        "state-sponsored persecution and annihilation of European Jewry by "
        "the Nazis and their collaborators from 1933 to 1945.",
        [],
        "Holocaust means the planned and deliberate state-sponsored "
        "persecution and annihilation of European Jewry by the Nazis and "
        "their collaborators from 1933 to 1945;",
    ),
    R(
        "CC-319-7-IG",
        "319(7)",
        "319",
        "definition",
        "the Act",
        "For section 319, identifiable group has the same meaning as in "
        "section 318.",
        [],
        "identifiable group has the same meaning as in section 318;",
        defLinks=["CC-318-4"],
    ),
    R(
        "CC-319-7-PUB",
        "319(7)",
        "319",
        "definition",
        "the Act",
        "For section 319, public place includes any place to which the "
        "public have access as of right or by invitation, express or implied.",
        [],
        "public place includes any place to which the public have access as "
        "of right or by invitation, express or implied;",
    ),
    R(
        "CC-319-7-STMT",
        "319(7)",
        "319",
        "definition",
        "the Act",
        "For section 319, statements includes words spoken or written or "
        "recorded electronically or electro-magnetically or otherwise, and "
        "gestures, signs or other visible representations.",
        [],
        "statements includes words spoken or written or recorded "
        "electronically or electro-magnetically or otherwise, and gestures, "
        "signs or other visible representations.",
    ),

    # ===== Section 320: Warrant of seizure of hate propaganda =====
    R(
        "CC-320-1",
        "320(1)",
        "320",
        "duty",
        "a judge",
        "A judge satisfied by information on oath that there are reasonable "
        "grounds to believe that a publication kept for sale or distribution "
        "in premises within the court's jurisdiction is hate propaganda "
        "shall issue a warrant under hand authorizing seizure of the copies. "
        "Reasonable grounds is a named gap." + DEBT,
        [
            "the judge is satisfied by information on oath",
            "there are reasonable grounds for believing that a publication is hate propaganda",
            "copies of the publication are kept for sale or distribution in premises within the jurisdiction of the court",
        ],
        "A judge who is satisfied by information on oath that there are "
        "reasonable grounds for believing that any publication, copies of "
        "which are kept for sale or distribution in premises within the "
        "jurisdiction of the court, is hate propaganda shall issue a warrant "
        "under his hand authorizing seizure of the copies.",
        defLinks=["CC-320-8-JUDGE", "CC-320-8-COURT", "CC-320-8-HP"],
    ),
    R(
        "CC-320-2",
        "320(2)",
        "320",
        "duty",
        "the judge",
        "Within seven days of issuing a warrant under subsection 320(1), the "
        "judge shall issue a summons to the occupier of the premises "
        "requiring appearance before the court to show cause why the seized "
        "matter should not be forfeited to Her Majesty." + DEBT,
        [
            "a warrant has been issued under subsection 320(1)",
            "within seven days of the issue of the warrant",
        ],
        "Within seven days of the issue of a warrant under subsection (1), "
        "the judge shall issue a summons to the occupier of the premises "
        "requiring him to appear before the court and show cause why the "
        "matter seized should not be forfeited to Her Majesty.",
        amounts=[
            ("summons period after issue of seizure warrant, days", 7, 1),
        ],
        defLinks=["CC-320-8-JUDGE", "CC-320-8-COURT"],
    ),
    R(
        "CC-320-3",
        "320(3)",
        "320",
        "permission",
        "the owner and the author of matter seized under subsection 320(1)",
        "The owner and the author of matter seized under subsection 320(1) "
        "and alleged to be hate propaganda may appear and be represented in "
        "the proceedings to oppose a forfeiture order." + DEBT,
        [
            "matter has been seized under subsection 320(1) and is alleged to be hate propaganda",
        ],
        "The owner and the author of the matter seized under subsection (1) "
        "and alleged to be hate propaganda may appear and be represented in "
        "the proceedings in order to oppose the making of an order for the "
        "forfeiture of the matter.",
        defLinks=["CC-320-8-HP"],
    ),
    R(
        "CC-320-4",
        "320(4)",
        "320",
        "duty",
        "the court",
        "If satisfied that the publication referred to in subsection 320(1) "
        "is hate propaganda, the court shall order the matter forfeited to "
        "Her Majesty in right of the province in which the proceedings take "
        "place, for disposal as the Attorney General may direct." + DEBT,
        [
            "the court is satisfied that the publication referred to in subsection 320(1) is hate propaganda",
        ],
        "If the court is satisfied that the publication referred to in "
        "subsection (1) is hate propaganda, it shall make an order declaring "
        "the matter forfeited to Her Majesty in right of the province in "
        "which the proceedings take place, for disposal as the Attorney "
        "General may direct.",
        defLinks=["CC-320-8-COURT", "CC-320-8-HP"],
    ),
    R(
        "CC-320-5",
        "320(5)",
        "320",
        "duty",
        "the court",
        "If not satisfied that the publication referred to in subsection "
        "320(1) is hate propaganda, the court shall order the matter restored "
        "to the person from whom it was seized forthwith after the time for "
        "final appeal has expired." + DEBT,
        [
            "the court is not satisfied that the publication referred to in subsection 320(1) is hate propaganda",
        ],
        "If the court is not satisfied that the publication referred to in "
        "subsection (1) is hate propaganda, it shall order that the matter "
        "be restored to the person from whom it was seized forthwith after "
        "the time for final appeal has expired.",
        defLinks=["CC-320-8-COURT", "CC-320-8-HP"],
    ),
    R(
        "CC-320-6",
        "320(6)",
        "320",
        "permission",
        "any person who appeared in the proceedings",
        "Any person who appeared in the proceedings may appeal an order "
        "under subsection 320(4) or (5) on a question of law alone, fact "
        "alone, or mixed law and fact, deemed treated as an appeal against "
        "conviction or acquittal on a question of law alone under Part XXI, "
        "with sections 673 to 696 (outside this block) applying with "
        "modifications." + DEBT,
        [
            "an order has been made under subsection 320(4) or (5)",
            "the appellant appeared in the proceedings",
            "the ground of appeal involves (a) a question of law alone, (b) a question of fact alone, or (c) a question of mixed law and fact",
        ],
        "An appeal lies from an order made under subsection (4) or (5) by "
        "any person who appeared in the proceedings (a) on any ground of "
        "appeal that involves a question of law alone, (b) on any ground of "
        "appeal that involves a question of fact alone, or (c) on any ground "
        "of appeal that involves a question of mixed law and fact, as if it "
        "were an appeal against conviction or against a judgment or verdict "
        "of acquittal, as the case may be, on a question of law alone under "
        "Part XXI, and sections 673 to 696 apply with such modifications as "
        "the circumstances require.",
        overrides=[
            E(
                "deeming",
                "an appeal from an order under s. 320(4) or (5), treated as an appeal against conviction or acquittal on a question of law alone under Part XXI",
                "as if it were an appeal against conviction or against a judgment or verdict of acquittal, as the case may be, on a question of law alone under Part XXI",
                "Deems the s. 320(6) appeal to follow the Part XXI conviction/acquittal law-alone appeal route.",
            ),
        ],
    ),
    R(
        "CC-320-7",
        "320(7)",
        "320",
        "applicationGate",
        "a prosecutor or person instituting a proceeding under section 320",
        "No proceeding under section 320 shall be instituted without the "
        "consent of the Attorney General (defined in s. 2, outside this "
        "block)." + DEBT,
        [
            "the Attorney General has not consented to instituting the proceeding",
        ],
        "No proceeding under this section shall be instituted without the "
        "consent of the Attorney General.",
        overrides=[
            E(
                "exception",
                "320(1)",
                "without the consent of the Attorney General",
                "Consent of the Attorney General is a precondition to "
                "instituting any seizure/forfeiture proceeding under s. 320.",
            ),
        ],
    ),
    # s. 320(8) definitions (4)
    R(
        "CC-320-8-COURT",
        "320(8)",
        "320",
        "definition",
        "the Act",
        "For section 320, court means the Court of Quebec (QC), Superior "
        "Court of Justice (ON), Court of Queen's Bench (NB, MB, SK, AB), "
        "Supreme Court (NS, BC, PE, NL, YT, NT), and Nunavut Court of "
        "Justice (NU). Paragraphs (c) and (c.1) are repealed.",
        [],
        "court means (a) in the Province of Quebec, the Court of Quebec, "
        "(a.1) in the Province of Ontario, the Superior Court of Justice, "
        "(b) in the Provinces of New Brunswick, Manitoba, Saskatchewan and "
        "Alberta, the Court of Queen’s Bench, (c) [Repealed, 2026, c. 11, "
        "s. 7] (c.1) [Repealed, 1992, c. 51, s. 36] (d) in the Provinces of "
        "Nova Scotia, British Columbia, Prince Edward Island and "
        "Newfoundland and Labrador, in Yukon and in the Northwest "
        "Territories, the Supreme Court, and (e) in Nunavut, the Nunavut "
        "Court of Justice;",
    ),
    R(
        "CC-320-8-GEN",
        "320(8)",
        "320",
        "definition",
        "the Act",
        "For section 320, genocide has the same meaning as in section 318.",
        [],
        "genocide has the same meaning as in section 318;",
        defLinks=["CC-318-2"],
    ),
    R(
        "CC-320-8-HP",
        "320(8)",
        "320",
        "definition",
        "the Act",
        "For section 320, hate propaganda means any writing, sign or visible "
        "representation that advocates or promotes genocide or whose "
        "communication by any person would constitute an offence under "
        "section 319.",
        [],
        "hate propaganda means any writing, sign or visible representation "
        "that advocates or promotes genocide or the communication of which "
        "by any person would constitute an offence under section 319;",
        defLinks=["CC-320-8-GEN"],
    ),
    R(
        "CC-320-8-JUDGE",
        "320(8)",
        "320",
        "definition",
        "the Act",
        "For section 320, judge means a judge of a court.",
        [],
        "judge means a judge of a court.",
        defLinks=["CC-320-8-COURT"],
    ),

    # ===== Section 320.1: Warrant of seizure — computer system =====
    R(
        "CC-320.1-1",
        "320.1(1)",
        "320.1",
        "power",
        "a judge",
        "If satisfied by information on oath of reasonable grounds to "
        "believe publicly available hate propaganda (s. 320(8)) or computer "
        "data making it available (s. 342.1(2), outside this block) is "
        "stored on a computer system (s. 342.1(2)) within the court's "
        "jurisdiction, a judge may order the custodian to provide an "
        "electronic copy of the material to the court, stop storing/making it "
        "available, and provide information to identify and locate the "
        "poster. Reasonable grounds is a named gap." + DEBT,
        [
            "the judge is satisfied by information on oath",
            "there are reasonable grounds to believe material is hate propaganda under s. 320(8) or computer data under s. 342.1(2) making hate propaganda available",
            "the material is stored on and made available to the public through a computer system under s. 342.1(2) within the jurisdiction of the court",
        ],
        "If a judge is satisfied by information on oath that there are "
        "reasonable grounds to believe that there is material that is hate "
        "propaganda within the meaning of subsection 320(8) or computer data "
        "within the meaning of subsection 342.1(2) that makes hate "
        "propaganda available, that is stored on and made available to the "
        "public through a computer system within the meaning of subsection "
        "342.1(2) that is within the jurisdiction of the court, the judge "
        "may order the custodian of the computer system to (a) give an "
        "electronic copy of the material to the court; (b) ensure that the "
        "material is no longer stored on and made available through the "
        "computer system; and (c) provide the information necessary to "
        "identify and locate the person who posted the material.",
        defLinks=["CC-320-8-JUDGE", "CC-320-8-COURT", "CC-320-8-HP"],
    ),
    R(
        "CC-320.1-2-A",
        "320.1(2)",
        "320.1",
        "duty",
        "the judge",
        "Within a reasonable time after receiving the identifying and "
        "locating information under paragraph 320.1(1)(c), the judge shall "
        "cause notice to be given to the person who posted the material, "
        "giving an opportunity to appear, be represented, and show cause why "
        "the material should not be deleted." + DEBT,
        [
            "the judge has received the information referred to in paragraph 320.1(1)(c)",
            "within a reasonable time after receiving that information",
        ],
        "Within a reasonable time after receiving the information referred "
        "to in paragraph (1)(c), the judge shall cause notice to be given to "
        "the person who posted the material, giving that person the "
        "opportunity to appear and be represented before the court and show "
        "cause why the material should not be deleted.",
        defLinks=["CC-320-8-JUDGE", "CC-320-8-COURT"],
    ),
    R(
        "CC-320.1-2-B",
        "320.1(2)",
        "320.1",
        "power",
        "the judge",
        "If the person who posted the material cannot be identified or "
        "located or does not reside in Canada, the judge may order the "
        "custodian of the computer system to post the text of the notice at "
        "the prior storage location until the time set for appearance." + DEBT,
        [
            "the person who posted the material cannot be identified or located, or does not reside in Canada",
        ],
        "If the person cannot be identified or located or does not reside in "
        "Canada, the judge may order the custodian of the computer system to "
        "post the text of the notice at the location where the material was "
        "previously stored and made available, until the time set for the "
        "appearance.",
        defLinks=["CC-320-8-JUDGE", "CC-320-8-COURT"],
    ),
    R(
        "CC-320.1-3",
        "320.1(3)",
        "320.1",
        "permission",
        "the person who posted the material",
        "The person who posted the material may appear and be represented in "
        "the proceedings to oppose the making of a deletion order under "
        "subsection 320.1(5).",
        [],
        "The person who posted the material may appear and be represented in "
        "the proceedings in order to oppose the making of an order under "
        "subsection (5).",
    ),
    R(
        "CC-320.1-4",
        "320.1(4)",
        "320.1",
        "power",
        "the court",
        "If the person who posted the material does not appear for the "
        "proceedings, the court may proceed ex parte to hear and determine "
        "the proceedings in their absence as fully and effectually as if "
        "they had appeared." + DEBT,
        [
            "the person who posted the material does not appear for the proceedings",
        ],
        "If the person who posted the material does not appear for the "
        "proceedings, the court may proceed ex parte to hear and determine "
        "the proceedings in the absence of the person as fully and "
        "effectually as if the person had appeared.",
        overrides=[
            E(
                "deeming",
                "an ex parte hearing and determination under s. 320.1(4), treated as fully and effectually as if the person had appeared",
                "as fully and effectually as if the person had appeared",
                "Treats an ex parte determination on non-appearance as having full effect.",
            ),
        ],
        defLinks=["CC-320-8-COURT"],
    ),
    R(
        "CC-320.1-5",
        "320.1(5)",
        "320.1",
        "power",
        "the court",
        "If satisfied on a balance of probabilities that the material is "
        "available to the public and is hate propaganda (s. 320(8)) or "
        "computer data (s. 342.1(2)) making hate propaganda available, the "
        "court may order the custodian to delete the material. Balance of "
        "probabilities is a named gap." + DEBT,
        [
            "the court is satisfied on a balance of probabilities",
            "the material is available to the public",
            "the material is hate propaganda under s. 320(8) or computer data under s. 342.1(2) that makes hate propaganda available",
        ],
        "If the court is satisfied, on a balance of probabilities, that the "
        "material is available to the public and is hate propaganda within "
        "the meaning of subsection 320(8) or computer data within the "
        "meaning of subsection 342.1(2) that makes hate propaganda "
        "available, it may order the custodian of the computer system to "
        "delete the material.",
        defLinks=["CC-320-8-COURT", "CC-320-8-HP"],
    ),
    R(
        "CC-320.1-6",
        "320.1(6)",
        "320.1",
        "power",
        "the court",
        "When the court makes an order for the deletion of the material "
        "under subsection 320.1(5), it may order the destruction of the "
        "electronic copy in the court's possession." + DEBT,
        [
            "the court makes an order for the deletion of the material under subsection 320.1(5)",
        ],
        "When the court makes the order for the deletion of the material, it "
        "may order the destruction of the electronic copy in the court’s "
        "possession.",
        defLinks=["CC-320-8-COURT"],
    ),
    R(
        "CC-320.1-7",
        "320.1(7)",
        "320.1",
        "duty",
        "the court",
        "If not satisfied that the material is publicly available hate "
        "propaganda (s. 320(8)) or computer data (s. 342.1(2)) making it "
        "available, the court shall order the electronic copy returned to "
        "the custodian and terminate the order under paragraph 320.1(1)(b)."
        + DEBT,
        [
            "the court is not satisfied that the material is available to the public and is hate propaganda under s. 320(8) or computer data under s. 342.1(2) making hate propaganda available",
        ],
        "If the court is not satisfied that the material is available to the "
        "public and is hate propaganda within the meaning of subsection "
        "320(8) or computer data within the meaning of subsection 342.1(2) "
        "that makes hate propaganda available, the court shall order that "
        "the electronic copy be returned to the custodian and terminate the "
        "order under paragraph (1)(b).",
        defLinks=["CC-320-8-COURT", "CC-320-8-HP"],
    ),
    R(
        "CC-320.1-8",
        "320.1(8)",
        "320.1",
        "applicationGate",
        "the Act",
        "Subsections 320(6) to (8) (appeals, Attorney General consent, and "
        "definitions) apply, with any modifications that the circumstances "
        "require, to section 320.1.",
        [],
        "Subsections 320(6) to (8) apply, with any modifications that the "
        "circumstances require, to this section.",
    ),
    R(
        "CC-320.1-9",
        "320.1(9)",
        "320.1",
        "applicationGate",
        "the court and custodian",
        "No order made under subsections 320.1(5) to (7) takes effect until "
        "the time for final appeal has expired." + DEBT,
        [
            "the time for final appeal has not yet expired",
        ],
        "No order made under subsections (5) to (7) takes effect until the "
        "time for final appeal has expired.",
        overrides=[
            E(
                "exception",
                "320.1(5)",
                "No order made under subsections (5) to (7) takes effect until the time for final appeal has expired.",
                "Stays the effect of deletion, copy-destruction, and return "
                "orders under ss. 320.1(5) to (7) until the final appeal "
                "period expires.",
            ),
            E(
                "exception",
                "320.1(6)",
                "No order made under subsections (5) to (7) takes effect until the time for final appeal has expired.",
                "",
            ),
            E(
                "exception",
                "320.1(7)",
                "No order made under subsections (5) to (7) takes effect until the time for final appeal has expired.",
                "",
            ),
        ],
    ),

    # ===== Section 320.1001: Offence motivated by hatred =====
    R(
        "CC-320.1001-1",
        "320.1001(1)",
        "320.1001",
        "prohibition",
        "everyone",
        "Committing an offence under the Criminal Code or any other Act of "
        "Parliament (the 'included offence') motivated by hatred based on "
        "race, national or ethnic origin, language, colour, religion, sex, "
        "age, mental or physical disability, sexual orientation, or gender "
        "identity or expression is a hybrid offence punishable on indictment "
        "under subsection 320.1001(5) or on summary conviction (s. 787(1) "
        "penalty outside this block). Cross-Act included offences and "
        "case-law mental elements are named gaps." + DEBT,
        [
            "the person commits an included offence under the Criminal Code or any other Act of Parliament",
            "the commission of the included offence is motivated by hatred based on race, national or ethnic origin, language, colour, religion, sex, age, mental or physical disability, sexual orientation, or gender identity or expression",
        ],
        "Everyone who commits an offence — referred to in this section as "
        "the “included offence” — under this Act or any other Act of "
        "Parliament, if the commission of the included offence is motivated "
        "by hatred based on race, national or ethnic origin, language, "
        "colour, religion, sex, age, mental or physical disability, sexual "
        "orientation or gender identity or expression, is (a) guilty of an "
        "indictable offence and liable to the punishment provided for in "
        "subsection (5); or (b) guilty of an offence punishable on summary "
        "conviction.",
        defLinks=["CC-320.1001-2"],
    ),
    R(
        "CC-320.1001-2",
        "320.1001(2)",
        "320.1001",
        "definition",
        "the Act",
        "For section 320.1001, hatred has the same meaning as in subsection "
        "319(7).",
        [],
        "In this section, hatred has the same meaning as in subsection 319(7).",
        defLinks=["CC-319-7-HATRED"],
    ),
    R(
        "CC-320.1001-3",
        "320.1001(3)",
        "320.1001",
        "definition",
        "the Act",
        "For greater certainty, committing an offence under the Criminal "
        "Code or another Act of Parliament is not motivated by hatred based "
        "on any factor in subsection 320.1001(1) solely because it "
        "discredits, humiliates, hurts or offends.",
        [],
        "For greater certainty, the commission of an offence under this Act "
        "or any other Act of Parliament is not, for the purposes of this "
        "section, motivated by hatred based on any of the factors mentioned "
        "in subsection (1) solely because it discredits, humiliates, hurts "
        "or offends.",
        overrides=[
            E(
                "forGreaterCertainty",
                "320.1001(1)",
                "For greater certainty",
                "Clarifies that discrediting, humiliating, hurting or "
                "offending alone does not establish hate motivation under "
                "s. 320.1001(1).",
            ),
        ],
        defLinks=["CC-320.1001-2"],
    ),
    R(
        "CC-320.1001-4",
        "320.1001(4)",
        "320.1001",
        "applicationGate",
        "a prosecutor",
        "No proceedings shall be commenced under subsection 320.1001(1) by "
        "way of indictment if the included offence may be prosecuted only by "
        "way of summary conviction proceedings." + DEBT,
        [
            "the included offence may be prosecuted only by way of summary conviction proceedings",
        ],
        "No proceedings shall be commenced under subsection (1) by way of "
        "indictment if the included offence may be prosecuted only by way of "
        "summary conviction proceedings.",
        overrides=[
            E(
                "exception",
                "320.1001(1)",
                "No proceedings shall be commenced under subsection (1) by way of indictment",
                "Bars indictable prosecution under s. 320.1001(1) when the "
                "included offence is summary-conviction-only.",
            ),
        ],
    ),
    R(
        "CC-320.1001-5-a",
        "320.1001(5)(a)",
        "320.1001",
        "penalty",
        "everyone found guilty of an indictable offence under subsection 320.1001(1)",
        "A person found guilty of an indictable offence under subsection "
        "320.1001(1) is liable to imprisonment for not more than five years "
        "if the included offence's maximum term of imprisonment is two years "
        "or more but less than five years (French: 'de deux ans à cinq ans "
        "moins un jour')." + DEBT,
        [
            "the person is found guilty of an indictable offence under subsection 320.1001(1)",
            "the maximum term of imprisonment for the included offence is two years or more but less than five years",
        ],
        "Everyone who is found guilty of an indictable offence under "
        "subsection (1) is liable to a term of imprisonment of not more than "
        "(a) five years, if the maximum term of imprisonment for the "
        "included offence is two years or more but less than five years;",
        amounts=[
            ("maximum term of imprisonment under paragraph 320.1001(5)(a), years", 5, 1),
            ("lower bound of included offence maximum under paragraph 320.1001(5)(a), years", 2, 1),
        ],
    ),
    R(
        "CC-320.1001-5-b",
        "320.1001(5)(b)",
        "320.1001",
        "penalty",
        "everyone found guilty of an indictable offence under subsection 320.1001(1)",
        "A person found guilty of an indictable offence under subsection "
        "320.1001(1) is liable to imprisonment for not more than 10 years if "
        "the included offence's maximum term of imprisonment is five years "
        "or more but less than 10 years (French: 'de cinq ans à dix ans "
        "moins un jour')." + DEBT,
        [
            "the person is found guilty of an indictable offence under subsection 320.1001(1)",
            "the maximum term of imprisonment for the included offence is five years or more but less than 10 years",
        ],
        "(b) 10 years, if the maximum term of imprisonment for the included "
        "offence is five years or more but less than 10 years;",
        amounts=[
            ("maximum term of imprisonment under paragraph 320.1001(5)(b), years", 10, 1),
            ("lower bound of included offence maximum under paragraph 320.1001(5)(b), years", 5, 1),
        ],
    ),
    R(
        "CC-320.1001-5-c",
        "320.1001(5)(c)",
        "320.1001",
        "penalty",
        "everyone found guilty of an indictable offence under subsection 320.1001(1)",
        "A person found guilty of an indictable offence under subsection "
        "320.1001(1) is liable to imprisonment for not more than 14 years if "
        "the included offence's maximum term of imprisonment is 10 years or "
        "more but less than 14 years (French: 'de dix ans à quatorze ans "
        "moins un jour')." + DEBT,
        [
            "the person is found guilty of an indictable offence under subsection 320.1001(1)",
            "the maximum term of imprisonment for the included offence is 10 years or more but less than 14 years",
        ],
        "(c) 14 years, if the maximum term of imprisonment for the included "
        "offence is 10 years or more but less than 14 years; or",
        amounts=[
            ("maximum term of imprisonment under paragraph 320.1001(5)(c), years", 14, 1),
            ("lower bound of included offence maximum under paragraph 320.1001(5)(c), years", 10, 1),
        ],
    ),
    R(
        "CC-320.1001-5-d",
        "320.1001(5)(d)",
        "320.1001",
        "penalty",
        "everyone found guilty of an indictable offence under subsection 320.1001(1)",
        "A person found guilty of an indictable offence under subsection "
        "320.1001(1) is liable to imprisonment for life if the included "
        "offence's maximum term of imprisonment is 14 years or more and up "
        "to imprisonment for life (French: 'de quatorze ans à la "
        "perpétuité')." + DEBT,
        [
            "the person is found guilty of an indictable offence under subsection 320.1001(1)",
            "the maximum term of imprisonment for the included offence is 14 years or more and up to imprisonment for life",
        ],
        "(d) life, if the maximum term of imprisonment for the included "
        "offence is 14 years or more and up to imprisonment for life.",
        amounts=[
            ("lower bound of included offence maximum under paragraph 320.1001(5)(d), years", 14, 1),
        ],
    ),
    R(
        "CC-320.1001-6",
        "320.1001(6)",
        "320.1001",
        "applicationGate",
        "the Act",
        "Subject to paragraphs 320.1001(1)(a) and (b) and subsections "
        "320.1001(4) and (5), any provision of the Criminal Code or another "
        "Act of Parliament (including procedure, orders or consequences) "
        "applicable to the included offence applies to an offence under "
        "subsection 320.1001(1). The subsection (5) target is encoded across "
        "paragraphs 320.1001(5)(a) to (d)." + DEBT,
        [
            "the provision of the Criminal Code or other Act of Parliament would have been applicable in relation to the included offence",
        ],
        "Subject to paragraphs (1)(a) and (b) and subsections (4) and (5), "
        "any provision of this Act or any other Act of Parliament — "
        "including one in respect of procedure, orders or consequences — "
        "that would have been applicable in relation to the included offence "
        "applies in relation to an offence under subsection (1).",
        overrides=[
            E(
                "subjectTo",
                "320.1001(1)",
                "Subject to paragraphs (1)(a) and (b) and subsections (4) and (5)",
                "Carry-over of included-offence provisions yields to the "
                "hybrid classification in s. 320.1001(1)(a)-(b), the "
                "summary-only bar in (4), and the tiered penalties in (5).",
            ),
            E(
                "subjectTo",
                "320.1001(4)",
                "Subject to paragraphs (1)(a) and (b) and subsections (4) and (5)",
                "",
            ),
            E(
                "subjectTo",
                "320.1001(5)(a)",
                "Subject to paragraphs (1)(a) and (b) and subsections (4) and (5)",
                "",
            ),
            E(
                "subjectTo",
                "320.1001(5)(b)",
                "Subject to paragraphs (1)(a) and (b) and subsections (4) and (5)",
                "",
            ),
            E(
                "subjectTo",
                "320.1001(5)(c)",
                "Subject to paragraphs (1)(a) and (b) and subsections (4) and (5)",
                "",
            ),
            E(
                "subjectTo",
                "320.1001(5)(d)",
                "Subject to paragraphs (1)(a) and (b) and subsections (4) and (5)",
                "",
            ),
        ],
    ),

    # ===== Sections 320.101 to 320.104: Conversion therapy =====
    R(
        "CC-320.101",
        "320.101",
        "320.101",
        "definition",
        "the Act",
        "For sections 320.102 to 320.104, conversion therapy means a "
        "practice, treatment or service designed to change a person's sexual "
        "orientation to heterosexual, change gender identity to cisgender, "
        "change gender expression to conform to sex assigned at birth, "
        "repress or reduce non-heterosexual attraction or sexual behaviour, "
        "repress a person's non-cisgender gender identity, or repress or "
        "reduce gender expression that does not conform to the sex assigned "
        "at birth; for greater certainty, it excludes practices, treatments "
        "or services relating to exploring or developing an integrated "
        "personal identity (such as gender transition) not based on "
        "preferring one sexual orientation, gender identity or gender "
        "expression over another.",
        [],
        "In sections 320.102 to 320.104, conversion therapy means a "
        "practice, treatment or service designed to (a) change a person’s "
        "sexual orientation to heterosexual; (b) change a person’s gender "
        "identity to cisgender; (c) change a person’s gender expression so "
        "that it conforms to the sex assigned to the person at birth; (d) "
        "repress or reduce non-heterosexual attraction or sexual behaviour; "
        "(e) repress a person’s non-cisgender gender identity; or (f) repress "
        "or reduce a person’s gender expression that does not conform to the "
        "sex assigned to the person at birth. For greater certainty, this "
        "definition does not include a practice, treatment or service that "
        "relates to the exploration or development of an integrated personal "
        "identity — such as a practice, treatment or service that relates to "
        "a person’s gender transition — and that is not based on an "
        "assumption that a particular sexual orientation, gender identity or "
        "gender expression is to be preferred over another.",
        overrides=[
            E(
                "forGreaterCertainty",
                "320.101",
                "For greater certainty, this definition does not include",
                "Excludes non-preferential identity exploration/development "
                "(including gender transition) from the definition of "
                "conversion therapy.",
            ),
        ],
    ),
    R(
        "CC-320.102",
        "320.102",
        "320.102",
        "prohibition",
        "everyone",
        "Knowingly causing another person to undergo conversion therapy "
        "(including by providing it) is a hybrid offence punishable on "
        "indictment by up to five years imprisonment or on summary "
        "conviction (s. 787(1) penalty outside this block). Knowingly is a "
        "named gap." + DEBT,
        [
            "the person knowingly causes another person to undergo conversion therapy, including by providing conversion therapy to that other person",
        ],
        "Everyone who knowingly causes another person to undergo conversion "
        "therapy — including by providing conversion therapy to that other "
        "person — is (a) guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than five years; or (b) guilty "
        "of an offence punishable on summary conviction.",
        amounts=[
            ("maximum indictable term of imprisonment for causing conversion therapy, years", 5, 1),
        ],
        defLinks=["CC-320.101"],
    ),
    R(
        "CC-320.103",
        "320.103",
        "320.103",
        "prohibition",
        "everyone",
        "Knowingly promoting or advertising conversion therapy is a hybrid "
        "offence punishable on indictment by up to two years imprisonment or "
        "on summary conviction (s. 787(1) penalty outside this block). "
        "Knowingly is a named gap." + DEBT,
        [
            "the person knowingly promotes or advertises conversion therapy",
        ],
        "Everyone who knowingly promotes or advertises conversion therapy is "
        "(a) guilty of an indictable offence and liable to imprisonment for "
        "a term of not more than two years; or (b) guilty of an offence "
        "punishable on summary conviction.",
        amounts=[
            ("maximum indictable term of imprisonment for promoting or advertising conversion therapy, years", 2, 1),
        ],
        defLinks=["CC-320.101"],
    ),
    R(
        "CC-320.104",
        "320.104",
        "320.104",
        "prohibition",
        "everyone",
        "Receiving a financial or other material benefit knowing that it is "
        "obtained or derived directly or indirectly from the provision of "
        "conversion therapy is a hybrid offence punishable on indictment by "
        "up to two years imprisonment or on summary conviction (s. 787(1) "
        "penalty outside this block). Knowing is a named gap." + DEBT,
        [
            "the person receives a financial or other material benefit",
            "the person knows that the benefit is obtained or derived directly or indirectly from the provision of conversion therapy",
        ],
        "Everyone who receives a financial or other material benefit, "
        "knowing that it is obtained or derived directly or indirectly from "
        "the provision of conversion therapy, is (a) guilty of an indictable "
        "offence and liable to imprisonment for a term of not more than two "
        "years; or (b) guilty of an offence punishable on summary conviction.",
        amounts=[
            ("maximum indictable term of imprisonment for material benefit from conversion therapy, years", 2, 1),
        ],
        defLinks=["CC-320.101"],
    ),
]


# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-318-3", "318(1)", "exception"),
    ("CC-319-3-a", "319(2)", "exception"),
    ("CC-319-3.1-a", "319(2.1)", "exception"),
    ("CC-319-3.2-a", "319(2.2)", "exception"),
    ("CC-319-6.1", "319(2)", "exception"),
    ("CC-320-6", "an appeal from an order under s. 320(4) or (5), treated as an appeal against conviction or acquittal on a question of law alone under Part XXI", "deeming"),
    ("CC-320.1-9", "320.1(5)", "exception"),
    ("CC-320.1001-4", "320.1001(1)", "exception"),
    ("CC-320.1001-6", "320.1001(4)", "subjectTo"),
    ("CC-320.101", "320.101", "forGreaterCertainty"),
]


# Pre-drafting golden cases fixed from the XML text before drafting (13 Dec 2026).
GOLDEN = [
    (
        "golden_318_genocide_and_consent",
        '(rule_CC_318_1.kind == .prohibition && '
        'rule_CC_318_1.amounts.map (·.2) == [⟨5, 1⟩] && '
        'rule_CC_318_1.defLinks == ["CC-318-2"] && '
        'rule_CC_318_3.kind == .applicationGate && '
        'edgeExists rules "CC-318-3" "318(1)" .exception) = true',
    ),
    (
        "golden_319_defences_and_consent",
        '([rule_CC_319_3_a, rule_CC_319_3_c, rule_CC_319_3_d].all '
        '(fun r => r.kind == .exemption && r.overrides.all '
        '(fun o => o.target == "319(2)" && o.kind == .exception && o.targetEncoded)) && '
        '[rule_CC_319_3_1_a, rule_CC_319_3_1_c, rule_CC_319_3_1_d].all '
        '(fun r => r.kind == .exemption && r.overrides.all '
        '(fun o => o.target == "319(2.1)" && o.kind == .exception && o.targetEncoded)) && '
        '[rule_CC_319_3_2_a, rule_CC_319_3_2_b].all '
        '(fun r => r.kind == .exemption && r.overrides.all '
        '(fun o => o.target == "319(2.2)" && o.kind == .exception && o.targetEncoded)) && '
        'rule_CC_319_6_1.kind == .applicationGate && '
        'edgeExists rules "CC-319-6.1" "319(2)" .exception && '
        'edgeExists rules "CC-319-6.1" "319(2.1)" .exception && '
        'edgeExists rules "CC-319-6.1" "319(2.2)" .exception) = true',
    ),
    (
        "golden_320_seizure_summons_appeal",
        '(rule_CC_320_1.kind == .duty && '
        'rule_CC_320_2.kind == .duty && '
        'rule_CC_320_2.amounts.map (·.2) == [⟨7, 1⟩] && '
        'rule_CC_320_6.kind == .permission && '
        'rule_CC_320_6.overrides.all (fun o => o.kind == .deeming && !o.targetEncoded)) = true',
    ),
    (
        "golden_320_1001_hate_motivated_tiers",
        '(rule_CC_320_1001_1.kind == .prohibition && '
        'rule_CC_320_1001_4.kind == .applicationGate && '
        'edgeExists rules "CC-320.1001-4" "320.1001(1)" .exception && '
        '[rule_CC_320_1001_5_a, rule_CC_320_1001_5_b, rule_CC_320_1001_5_c, rule_CC_320_1001_5_d].all '
        '(fun r => r.kind == .penalty) && '
        'rule_CC_320_1001_6.kind == .applicationGate && '
        'edgeExists rules "CC-320.1001-6" "320.1001(1)" .subjectTo && '
        'edgeExists rules "CC-320.1001-6" "320.1001(4)" .subjectTo) = true',
    ),
    (
        "golden_conversion_therapy_offences",
        '(rule_CC_320_101.kind == .definition && '
        'edgeExists rules "CC-320.101" "320.101" .forGreaterCertainty && '
        '[rule_CC_320_102, rule_CC_320_103, rule_CC_320_104].all '
        '(fun r => r.kind == .prohibition && r.defLinks == ["CC-320.101"]) && '
        'rule_CC_320_102.amounts.map (·.2) == [⟨5, 1⟩] && '
        'rule_CC_320_103.amounts.map (·.2) == [⟨2, 1⟩] && '
        'rule_CC_320_104.amounts.map (·.2) == [⟨2, 1⟩]) = true',
    ),
]


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 5: "five", 7: "seven", 10: "ten", 14: "fourteen"}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First Section element per label, in document order (the
    body section; schedules come later in the file)."""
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
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-hate-conversion-therapy.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-hate-conversion-therapy "
        "(ss. 318 to 320.104)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.HateConversionTherapy")
    lines.append("")
    lines.append("open CaLaw.Rules")
    lines.append("")
    lines.append(
        f"def sectionLabels : List String := "
        f"[{', '.join(lean_str(x) for x in labels)}]"
    )
    lines.append("")
    lines.append(
        f"def definitionIds : List String := "
        f"[{', '.join(lean_str(x) for x in definition_ids)}]"
    )
    lines.append("")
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
                    f"targetEncoded := "
                    f"{'true' if o['targetEncoded'] else 'false'}, "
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
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append(
        "theorem sections_exist : sectionsExist sectionLabels rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem provisions_match_sections : provisionsMatchSections rules "
        "= true := by decide"
    )
    lines.append(
        "theorem quotes_present : quotesPresent rules = true := by decide"
    )
    lines.append(
        "theorem overrides_resolve : overridesResolve rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem def_links_resolve : defLinksResolve definitionIds rules "
        "= true := by decide"
    )
    for i, (rid, target, kind) in enumerate(COMBOS):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules "
            f"{lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.HateConversionTherapy")
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines)


def main():
    cache = json.load(open(CACHE))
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
            failures.append(
                f"{r['id']}: section {r['section']} not in the "
                f"structural layer for {CHAPTER}"
            )
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if r["quote"] not in text:
            failures.append(
                f"{r['id']}: quote is not a verbatim substring of "
                f"s. {r['section']} text"
            )
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(
                    f"{r['id']}: override words for target {o['target']} "
                    f"not a verbatim substring of s. {r['section']} text"
                )
            o["targetEncoded"] = (
                o["kind"] != "deeming" and o["target"] in provisions
            )
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(
                    f"{r['id']}: defLink {link} is not an encoded "
                    f"definition rule"
                )
        for a in r["amounts"]:
            unit = a[0].rsplit(", ", 1)[-1]
            printed = f"{a[1]:,} " + unit
            forms = [printed]
            if a[1] in NUMBER_WORDS:
                forms.append(NUMBER_WORDS[a[1]] + " " + unit)
            if a[2] != 1 or not any(f in r["quote"] for f in forms):
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote as {printed!r}"
                )
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, SLICE)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
    total_edges = sum(len(r["overrides"]) for r in rules)
    encoded_edges = sum(
        1 for r in rules for o in r["overrides"] if o["targetEncoded"]
    )
    unencoded_edges = total_edges - encoded_edges
    print(
        f"{CHAPTER} cc-hate-conversion-therapy: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered HateConversionTherapy.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, and defLink checks pass"
    )


if __name__ == "__main__":
    main()
