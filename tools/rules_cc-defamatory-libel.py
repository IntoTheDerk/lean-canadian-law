#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
# Drafting family: Google Gemini (Stage 4 condition lift, Claim #1085, Google Gemini 4 Neon)
# Reading family: Anthropic Claude (independent cross-family review of Stage 4 condition lift, Claude Code CLI, Fable 5.2)
"""Rules block cc-defamatory-libel: Criminal Code (C-46), Part VIII,
ss. 296 to 317: the definitions of newspaper, defamatory libel and
publishing (ss. 297 to 299), the offences of publishing a libel known
to be false, publishing a defamatory libel and extortion by libel
(ss. 300 to 302), the newspaper proprietor's and sellers' rules
(ss. 303 and 304), the defences that negate publication (ss. 305 to
315), and the legislature-paper and jury verdict rules (ss. 316 and
317). Section 296 is repealed. Split from cc-offences-person per
Steward's decision on claim issue #180; claimed whole as issue #964
(Steward approved whole, 13 Dec 2026).

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180, accepted for this sub-block on claim issue #964).
Claim issue: #964.

No provision computes an amount from inputs; no rule carries a typed
formula. The thirty-one-day publication interval in s. 297 is recorded
in `amounts`, and the tool checks that the number and its unit are
printed in the rule's quote. Prose conditions in `conditions` are
recorded as marked debt under Design Plan v2.

Courts in some provinces have found s. 301 inconsistent with the
Canadian Charter of Rights and Freedoms. The rules follow the enacted
text; that case law is not encoded and is listed as not checked.

Marked gaps (definition closure): encoded in-block: newspaper (s. 297),
defamatory libel and its mode of expression (s. 298), publishing
(s. 299), and the deemed-publication rules of ss. 303 and 304 (deeming
edges, never marked encoded). Relied on by reference: justice and
provincial court judge (s. 2). Named gaps: lawful justification or
excuse, reputation, hatred, contempt or ridicule, insult, insinuation
or irony, extort, appointment or office of profit or trust,
proprietor, general authority, negligence, servant, judicial
authority, good faith, ill-will, fair report, fair comment, public
meeting, public interest, public benefit, reasonable grounds,
reasonably sufficient in the circumstances, every intent or knowledge
element (case law), and the s. 787(1) summary conviction penalty.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/DefamatoryLibel.lean and
results/cc-defamatory-libel-rules.json.

Run: python3 tools/rules_cc-defamatory-libel.py
Then: lake env lean CaLaw/Rules/DefamatoryLibel.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "DefamatoryLibel.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-defamatory-libel-rules.json")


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

LIBEL = ["CC-298-1", "CC-299"]
NEWSPAPER = ["CC-297"]
NOT_PUBLISH = "No person shall be deemed to publish a defamatory libel"
DEFENCE_ACTOR = "a person said to publish a defamatory libel"

# s. 303(3), 304(1), 305 to 310, 312 to 315: "by reason only that". The
# protection holds only where the described act is the sole ground of
# publication.
ONLY = {'CC-303-3': 'the sale of that number or part is the only ground on which the person would be treated as publishing the defamatory libel', 'CC-304-1': 'the sale is the only ground on which the person would be treated as publishing the defamatory libel', 'CC-305-a': 'publishing the matter in that proceeding is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-305-b': 'publishing the matter in that inquiry is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-306-a': 'that publication to the Senate, House of Commons or legislature is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-306-b': 'publishing that paper by order or under that authority is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-306-c': 'publishing that extract or abstract is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-307-1': 'publishing that report or comment is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-308': 'publishing that report in the newspaper is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-309': 'publishing that matter is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-310-a': 'publishing those comments is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-310-b': 'publishing those comments is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-312': 'publishing that matter on the invitation or challenge, or to refute, is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-313': 'publishing that matter in answer to the inquiries is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-314': 'publishing that matter to the other person is the only ground on which the person would be treated as publishing a defamatory libel', 'CC-315': 'publishing that matter to seek remedy or redress is the only ground on which the person would be treated as publishing a defamatory libel'}


def defence(id, provision, section, statement, conditions, quote,
            note="", defLinks=()):
    """A provision that negates publication of a defamatory libel: an
    exemption carved out of the s. 299 meaning of publishing, which every
    offence in ss. 300 to 302 uses."""
    return R(
        id,
        provision,
        section,
        "exemption",
        DEFENCE_ACTOR,
        statement + DEBT,
        list(conditions) + ([ONLY[id]] if id in ONLY else []),
        quote,
        overrides=[
            E(
                "exception",
                "299",
                NOT_PUBLISH,
                note
                or "Takes the described publication out of what counts as "
                "publishing a defamatory libel, and so out of the offences "
                "in ss. 300 to 302. The same defences answer publication "
                "deemed by s. 303(1). The \"only ground\" condition is read "
                "one publication at a time, so a person with two "
                "publications each covered by a different defence is "
                "protected for both.",
            )
        ],
        defLinks=["CC-298-1"] + list(defLinks),
    )


D1 = [
    # ---------------- ss. 297 to 299: definitions ----------------
    R(
        "CC-297",
        "297",
        "297",
        "definition",
        "the Act",
        "In ss. 303, 304 and 308, newspaper means any paper, magazine or "
        "periodical containing public news, intelligence or reports of "
        "events, or any remarks or observations on them, printed for sale "
        "and published periodically or in parts or numbers, at intervals not "
        "exceeding thirty-one days between the publication of any two such "
        "papers, parts or numbers; and any paper, magazine or periodical "
        "printed in order to be dispersed and made public, weekly or more "
        "often, or at intervals not exceeding thirty-one days, that contains "
        "advertisements, exclusively or principally." + DEBT,
        [
            "for the first branch: the paper, magazine or periodical "
            "contains public news, intelligence or reports of events, or "
            "remarks or observations on them, is printed for sale, and is "
            "published periodically or in parts or numbers at intervals not "
            "exceeding thirty-one days",
            "for the second branch: the paper, magazine or periodical is "
            "printed to be dispersed and made public, weekly or more often or "
            "at intervals not exceeding thirty-one days, and contains "
            "advertisements, exclusively or principally",
        ],
        "In sections 303, 304 and 308, newspaper means any paper, magazine "
        "or periodical containing public news, intelligence or reports of "
        "events, or any remarks or observations thereon, printed for sale "
        "and published periodically or in parts or numbers, at intervals "
        "not exceeding thirty-one days between the publication of any two "
        "such papers, parts or numbers, and any paper, magazine or "
        "periodical printed in order to be dispersed and made public, weekly "
        "or more often, or at intervals not exceeding thirty-one days, that "
        "contains advertisements, exclusively or principally.",
        amounts=[("maximum interval between publications, days", 31, 1)],
    ),
    R(
        "CC-298-1",
        "298(1)",
        "298",
        "definition",
        "the Act",
        "A defamatory libel is matter published, without lawful "
        "justification or excuse, that is likely to injure the reputation of "
        "any person by exposing them to hatred, contempt or ridicule, or "
        "that is designed to insult the person of or concerning whom it is "
        "published. Gaps: lawful justification or excuse, reputation, "
        "hatred, contempt or ridicule, and insult (no statutory definition; "
        "case law)." + DEBT,
        [
            "the matter is published without lawful justification or excuse",
            "the matter is likely to injure the reputation of any person by "
            "exposing them to hatred, contempt or ridicule, or is designed to "
            "insult the person of or concerning whom it is published",
        ],
        "(1) A defamatory libel is matter published, without lawful "
        "justification or excuse, that is likely to injure the reputation of "
        "any person by exposing him to hatred, contempt or ridicule, or that "
        "is designed to insult the person of or concerning whom it is "
        "published.",
        defLinks=["CC-299"],
    ),
    R(
        "CC-298-2",
        "298(2)",
        "298",
        "definition",
        "the Act",
        "A defamatory libel may be expressed directly or by insinuation or "
        "irony, (a) in words legibly marked on any substance, or (b) by any "
        "object signifying a defamatory libel otherwise than by words.",
        [],
        "(2) A defamatory libel may be expressed directly or by insinuation "
        "or irony (a) in words legibly marked on any substance; or (b) by any "
        "object signifying a defamatory libel otherwise than by words.",
        defLinks=["CC-298-1"],
    ),
    R(
        "CC-299",
        "299",
        "299",
        "definition",
        "the Act",
        "A person publishes a libel when they (a) exhibit it in public, (b) "
        "cause it to be read or seen, or (c) show or deliver it, or cause it "
        "to be shown or delivered, with intent that it should be read or "
        "seen by any person other than the person whom it defames. The "
        "defences in ss. 303(3), 304(1) and 305 to 315 carve exceptions out "
        "of this meaning. Gap: the intent in paragraph (c) lives in case law."
        + DEBT,
        [
            "the person exhibits the libel in public, causes it to be read or "
            "seen, or shows or delivers it or causes it to be shown or "
            "delivered with intent that it should be read or seen by any "
            "person other than the person whom it defames",
        ],
        "A person publishes a libel when he (a) exhibits it in public; (b) "
        "causes it to be read or seen; or (c) shows or delivers it, or "
        "causes it to be shown or delivered, with intent that it should be "
        "read or seen by any person other than the person whom it defames.",
    ),
    # ---------------- ss. 300 to 302: offences ----------------
    R(
        "CC-300",
        "300",
        "300",
        "prohibition",
        "every person",
        "Every person who publishes a defamatory libel that they know is "
        "false is guilty of an indictable offence and liable to imprisonment "
        "for not more than five years, or of an offence punishable on "
        "summary conviction. Gap: the knowledge element lives in case law."
        + DEBT,
        [
            "the person publishes a defamatory libel",
            "the person knows the defamatory libel is false",
        ],
        "Every person who publishes a defamatory libel that they know is "
        "false is guilty of (a) an indictable offence and liable to "
        "imprisonment for a term of not more than five years; or (b) an "
        "offence punishable on summary conviction.",
        defLinks=LIBEL,
    ),
    R(
        "CC-301",
        "301",
        "301",
        "prohibition",
        "every person",
        "Every person who publishes a defamatory libel is guilty of an "
        "indictable offence and liable to imprisonment for not more than two "
        "years, or of an offence punishable on summary conviction. Courts in "
        "some provinces have found this section inconsistent with the "
        "Charter; the rule follows the enacted text (case law not encoded)."
        + DEBT,
        ["the person publishes a defamatory libel"],
        "Every person who publishes a defamatory libel is guilty of (a) an "
        "indictable offence and liable to imprisonment for a term of not "
        "more than two years; or (b) an offence punishable on summary "
        "conviction.",
        defLinks=LIBEL,
    ),
    R(
        "CC-302-1",
        "302(1)",
        "302",
        "prohibition",
        "every one",
        "Every one commits an offence who, with intent (a) to extort money "
        "from any person, or (b) to induce a person to confer on or procure "
        "for another person an appointment or office of profit or trust, "
        "publishes or threatens to publish or offers to abstain from "
        "publishing or to prevent the publication of a defamatory libel; "
        "the punishment is in s. 302(3). Gaps: extort, and appointment or "
        "office of profit or trust (no statutory definition); the intent "
        "element lives in case law." + DEBT,
        [
            "the person publishes, threatens to publish, offers to abstain "
            "from publishing, or offers to prevent the publication of, a "
            "defamatory libel",
            "the person intends to extort money from any person, or to "
            "induce a person to confer on or procure for another person an "
            "appointment or office of profit or trust",
        ],
        "(1) Every one commits an offence who, with intent (a) to extort "
        "money from any person, or (b) to induce a person to confer on or "
        "procure for another person an appointment or office of profit or "
        "trust, publishes or threatens to publish or offers to abstain from "
        "publishing or to prevent the publication of a defamatory libel.",
        defLinks=LIBEL,
    ),
    R(
        "CC-302-2",
        "302(2)",
        "302",
        "prohibition",
        "every one",
        "Every one commits an offence who, as the result of the refusal of "
        "any person to permit money to be extorted or to confer or procure "
        "an appointment or office of profit or trust, publishes or threatens "
        "to publish a defamatory libel; the punishment is in s. 302(3). Gaps: "
        "extort, and appointment or office of profit or trust (no statutory "
        "definition); the causal link (\"as the result of\") lives in case "
        "law." + DEBT,
        [
            "a person has refused to permit money to be extorted or to "
            "confer or procure an appointment or office of profit or trust",
            "as the result of that refusal, the person publishes or threatens "
            "to publish a defamatory libel",
        ],
        "(2) Every one commits an offence who, as the result of the refusal "
        "of any person to permit money to be extorted or to confer or "
        "procure an appointment or office of profit or trust, publishes or "
        "threatens to publish a defamatory libel.",
        defLinks=LIBEL,
    ),
    R(
        "CC-302-3",
        "302(3)",
        "302",
        "penalty",
        "a court sentencing a person who commits an offence under s. 302",
        "Every person who commits an offence under s. 302 is guilty of an "
        "indictable offence and liable to imprisonment for not more than "
        "five years, or of an offence punishable on summary conviction."
        + DEBT,
        ["the person commits an offence under s. 302(1) or (2)"],
        "(3) Every person who commits an offence under this section is "
        "guilty of (a) an indictable offence and liable to imprisonment for "
        "a term of not more than five years; or (b) an offence punishable on "
        "summary conviction.",
    ),
    # ---------------- ss. 303 and 304: newspapers and sellers ----------------
    R(
        "CC-303-1",
        "303(1)",
        "303",
        "definition",
        "the Act",
        "The proprietor of a newspaper is deemed to publish defamatory "
        "matter that is inserted and published in it, unless the proprietor "
        "proves that the defamatory matter was inserted without their "
        "knowledge and without negligence on their part. Gaps: proprietor, "
        "negligence, and defamatory matter (no statutory definition; close "
        "to, but not the same as, defamatory libel in s. 298(1))." + DEBT,
        [
            "the person is the proprietor of a newspaper",
            "defamatory matter is inserted and published in the newspaper",
            "the proprietor does not prove that the defamatory matter was "
            "inserted without their knowledge and without negligence on "
            "their part",
        ],
        "(1) The proprietor of a newspaper shall be deemed to publish "
        "defamatory matter that is inserted and published therein, unless he "
        "proves that the defamatory matter was inserted in the newspaper "
        "without his knowledge and without negligence on his part.",
        overrides=[
            E(
                "deeming",
                "the proprietor of a newspaper, deemed to publish defamatory "
                "matter inserted and published in it",
                "shall be deemed to publish",
                "Treats the proprietor as publishing what appears in the "
                "newspaper, beyond the s. 299 meaning of publishing. A "
                "deeming edge is never marked encoded.",
            )
        ],
        defLinks=NEWSPAPER,
    ),
    R(
        "CC-303-2",
        "303(2)",
        "303",
        "definition",
        "the Act",
        "Where the proprietor of a newspaper gives a person general "
        "authority to manage or conduct the newspaper as editor or otherwise, "
        "that person's insertion of defamatory matter is deemed, for "
        "s. 303(1), not to be negligence on the proprietor's part, unless it "
        "is proved that (a) the proprietor intended the general authority to "
        "include authority to insert defamatory matter, or (b) the "
        "proprietor continued to confer general authority after knowing it "
        "had been exercised by inserting defamatory matter. Gap: general "
        "authority (no statutory definition)." + DEBT,
        [
            "the proprietor of a newspaper gives a person general authority "
            "to manage or conduct the newspaper as editor or otherwise",
            "that person inserts defamatory matter in the newspaper",
            "it is not proved that the proprietor intended the general "
            "authority to include authority to insert defamatory matter, or "
            "that the proprietor continued to confer general authority after "
            "knowing it had been exercised by the insertion of defamatory "
            "matter",
        ],
        "(2) Where the proprietor of a newspaper gives to a person general "
        "authority to manage or conduct the newspaper as editor or otherwise, "
        "the insertion by that person of defamatory matter in the newspaper "
        "shall, for the purposes of subsection (1), be deemed not to be "
        "negligence on the part of the proprietor unless it is proved that "
        "(a) he intended the general authority to include authority to "
        "insert defamatory matter in the newspaper; or (b) he continued to "
        "confer general authority after he knew that it had been exercised "
        "by the insertion of defamatory matter in the newspaper.",
        overrides=[
            E(
                "deeming",
                "303(1)",
                "be deemed not to be negligence",
                "Treats a manager's insertion as not negligent for the "
                "proprietor's s. 303(1) proof. A deeming edge is never "
                "marked encoded.",
            )
        ],
        defLinks=NEWSPAPER,
    ),
    defence(
        "CC-303-3",
        "303(3)",
        "303",
        "No person is deemed to publish a defamatory libel only because they "
        "sell a number or part of a newspaper that contains a defamatory "
        "libel, unless they know that the number or part contains defamatory "
        "matter or that defamatory matter is habitually contained in the "
        "newspaper.",
        [
            "the person sells a number or part of a newspaper that contains "
            "a defamatory libel",
            "the person does not know that the number or part contains "
            "defamatory matter or that defamatory matter is habitually "
            "contained in the newspaper",
        ],
        "(3) No person shall be deemed to publish a defamatory libel by "
        "reason only that he sells a number or part of a newspaper that "
        "contains a defamatory libel, unless he knows that the number or "
        "part contains defamatory matter or that defamatory matter is "
        "habitually contained in the newspaper.",
        defLinks=NEWSPAPER,
    ),
    defence(
        "CC-304-1",
        "304(1)",
        "304",
        "No person is deemed to publish a defamatory libel only because they "
        "sell a book, magazine, pamphlet or other thing, other than a "
        "newspaper, that contains defamatory matter, if at the time of the "
        "sale they do not know that it contains the defamatory matter.",
        [
            "the person sells a book, magazine, pamphlet or other thing, "
            "other than a newspaper, that contains defamatory matter",
            "at the time of the sale, the person does not know that it "
            "contains the defamatory matter",
        ],
        "(1) No person shall be deemed to publish a defamatory libel by "
        "reason only that he sells a book, magazine, pamphlet or other thing, "
        "other than a newspaper that contains defamatory matter, if, at the "
        "time of the sale, he does not know that it contains the defamatory "
        "matter.",
        defLinks=NEWSPAPER,
    ),
    R(
        "CC-304-2",
        "304(2)",
        "304",
        "exemption",
        "an employer whose servant sells a book, magazine, pamphlet or other "
        "thing",
        "Where a servant, in the course of their employment, sells a book, "
        "magazine, pamphlet or other thing, other than a newspaper, the "
        "employer is deemed not to publish any defamatory matter contained "
        "in it unless it is proved that the employer authorized the sale "
        "knowing that (a) defamatory matter was contained in it, or (b) in "
        "the case of a periodical, defamatory matter was habitually "
        "contained in it. Gap: servant (no statutory definition)." + DEBT,
        [
            "a servant, in the course of employment, sells a book, magazine, "
            "pamphlet or other thing, other than a newspaper",
            "it is not proved that the employer authorized the sale knowing "
            "that defamatory matter was contained in it or, in the case of a "
            "periodical, that defamatory matter was habitually contained in "
            "it",
        ],
        "(2) Where a servant, in the course of his employment, sells a book, "
        "magazine, pamphlet or other thing, other than a newspaper, the "
        "employer shall be deemed not to publish any defamatory matter "
        "contained therein unless it is proved that the employer authorized "
        "the sale knowing that (a) defamatory matter was contained therein; "
        "or (b) defamatory matter was habitually contained therein, in the "
        "case of a periodical.",
        overrides=[
            E(
                "deeming",
                "the employer of a servant who sells a book or other thing "
                "other than a newspaper, deemed not to publish defamatory "
                "matter in it",
                "the employer shall be deemed not to publish",
                "Treats the employer as not publishing what a servant sells "
                "unless authorized with knowledge. A deeming edge is never "
                "marked encoded.",
            )
        ],
        defLinks=NEWSPAPER,
    ),
    # ---------------- ss. 305 to 315: defences ----------------
    defence(
        "CC-305-a",
        "305(a)",
        "305",
        "No person is deemed to publish a defamatory libel only because they "
        "publish defamatory matter in a proceeding held before or under the "
        "authority of a court exercising judicial authority. Gap: judicial "
        "authority (no statutory definition).",
        [
            "the person publishes defamatory matter in a proceeding held "
            "before or under the authority of a court exercising judicial "
            "authority",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes defamatory matter (a) in a proceeding held "
        "before or under the authority of a court exercising judicial "
        "authority; or",
    ),
    defence(
        "CC-305-b",
        "305(b)",
        "305",
        "No person is deemed to publish a defamatory libel only because they "
        "publish defamatory matter in an inquiry made under the authority of "
        "an Act or by order of Her Majesty, or under the authority of a "
        "public department or a department of the government of a province.",
        [
            "the person publishes defamatory matter in an inquiry made under "
            "the authority of an Act or by order of Her Majesty, or under the "
            "authority of a public department or a department of the "
            "government of a province",
        ],
        "(b) in an inquiry made under the authority of an Act or by order of "
        "Her Majesty, or under the authority of a public department or a "
        "department of the government of a province.",
    ),
    defence(
        "CC-306-a",
        "306(a)",
        "306",
        "No person is deemed to publish a defamatory libel only because they "
        "publish to the Senate or House of Commons or to the legislature of "
        "a province defamatory matter contained in a petition to that body.",
        [
            "the person publishes to the Senate or House of Commons or to the "
            "legislature of a province defamatory matter contained in a "
            "petition to that body",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he (a) publishes to the Senate or House of Commons or to "
        "the legislature of a province defamatory matter contained in a "
        "petition to the Senate or House of Commons or to the legislature of "
        "a province, as the case may be;",
    ),
    defence(
        "CC-306-b",
        "306(b)",
        "306",
        "No person is deemed to publish a defamatory libel only because they "
        "publish, by order or under the authority of the Senate or House of "
        "Commons or of the legislature of a province, a paper containing "
        "defamatory matter.",
        [
            "the person publishes a paper containing defamatory matter by "
            "order or under the authority of the Senate or House of Commons "
            "or of the legislature of a province",
        ],
        "(b) publishes by order or under the authority of the Senate or "
        "House of Commons or of the legislature of a province a paper "
        "containing defamatory matter; or",
    ),
    defence(
        "CC-306-c",
        "306(c)",
        "306",
        "No person is deemed to publish a defamatory libel only because they "
        "publish, in good faith and without ill-will to the person defamed, "
        "an extract from or abstract of a petition or paper mentioned in "
        "s. 306(a) or (b). Gaps: good faith and ill-will (case law).",
        [
            "the person publishes an extract from or abstract of a petition "
            "or paper mentioned in paragraph 306(a) or (b)",
            "the person publishes it in good faith and without ill-will to "
            "the person defamed",
        ],
        "(c) publishes, in good faith and without ill-will to the person "
        "defamed, an extract from or abstract of a petition or paper "
        "mentioned in paragraph (a) or (b).",
    ),
    defence(
        "CC-307-1",
        "307(1)",
        "307",
        "No person is deemed to publish a defamatory libel only because they "
        "publish in good faith, for the information of the public, a fair "
        "report of the proceedings of the Senate or House of Commons or the "
        "legislature of a province, or a committee of any of them, or of the "
        "public "
        "proceedings before a court exercising judicial authority, or "
        "publish in good faith any fair comment on any such proceedings. "
        "Subject to the s. 307(2) carve-out for marriage and divorce "
        "petitions. Gaps: good faith, fair report and fair comment (case "
        "law).",
        [
            "the person publishes in good faith, for the information of the "
            "public, a fair report of the proceedings of the Senate or House "
            "of Commons or the legislature of a province, or a committee of "
            "any of them, or of the public proceedings before a court "
            "exercising "
            "judicial authority; or publishes in good faith any fair comment "
            "on any such proceedings",
            "s. 307(2) does not exclude the publication",
        ],
        "(1) No person shall be deemed to publish a defamatory libel by "
        "reason only that he publishes in good faith, for the information of "
        "the public, a fair report of the proceedings of the Senate or House "
        "of Commons or the legislature of a province, or a committee thereof, "
        "or of the public proceedings before a court exercising judicial "
        "authority, or publishes, in good faith, any fair comment on any "
        "such proceedings.",
    ),
    R(
        "CC-307-2",
        "307(2)",
        "307",
        "applicationGate",
        "the Act",
        "Section 307 does not apply to a person who publishes a report of "
        "evidence taken or offered in any proceeding before the Senate or "
        "House of Commons or any committee of either, on a petition or bill "
        "relating to any matter of marriage or divorce, if the report is "
        "published without authority from or leave of the House in which the "
        "proceeding is held or is contrary to any rule, order or practice of "
        "that House." + DEBT,
        [
            "the person publishes a report of evidence taken or offered in a "
            "proceeding before the Senate or House of Commons or any "
            "committee of either, on a petition or bill relating to any "
            "matter of marriage or divorce",
            "the report is published without authority from or leave of the "
            "House in which the proceeding is held, or is contrary to any "
            "rule, order or practice of that House",
        ],
        "(2) This section does not apply to a person who publishes a report "
        "of evidence taken or offered in any proceeding before the Senate or "
        "House of Commons or any committee thereof, on a petition or bill "
        "relating to any matter of marriage or divorce, if the report is "
        "published without authority from or leave of the House in which "
        "the proceeding is held or is contrary to any rule, order or "
        "practice of that House.",
        overrides=[
            E(
                "exception",
                "307(1)",
                "This section does not apply to",
                "Removes the s. 307(1) fair report defence for unauthorized "
                "reports of evidence on marriage or divorce petitions or "
                "bills.",
            )
        ],
    ),
    defence(
        "CC-308",
        "308",
        "308",
        "No person is deemed to publish a defamatory libel only because they "
        "publish in good faith, in a newspaper, a fair report of the "
        "proceedings of any public meeting, if (a) the meeting is lawfully "
        "convened for a lawful purpose and is open to the public, (b) the "
        "report is fair and accurate, (c) the publication of the matter "
        "complained of is for the public benefit, and (d) they do not refuse "
        "to publish in a conspicuous place in the newspaper a reasonable "
        "explanation or contradiction by the person defamed. Gaps: public "
        "meeting, good faith and public benefit (case law).",
        [
            "the person publishes in good faith, in a newspaper, a fair "
            "report of the proceedings of a public meeting",
            "the meeting is lawfully convened for a lawful purpose and is "
            "open to the public",
            "the report is fair and accurate",
            "the publication of the matter complained of is for the public "
            "benefit",
            "the person does not refuse to publish in a conspicuous place in "
            "the newspaper a reasonable explanation or contradiction by the "
            "person defamed in respect of the defamatory matter",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes in good faith, in a newspaper, a fair report "
        "of the proceedings of any public meeting if (a) the meeting is "
        "lawfully convened for a lawful purpose and is open to the public; "
        "(b) the report is fair and accurate; (c) the publication of the "
        "matter complained of is for the public benefit; and (d) he does not "
        "refuse to publish in a conspicuous place in the newspaper a "
        "reasonable explanation or contradiction by the person defamed in "
        "respect of the defamatory matter.",
        defLinks=NEWSPAPER,
    ),
    defence(
        "CC-309",
        "309",
        "309",
        "No person is deemed to publish a defamatory libel only because they "
        "publish defamatory matter that, on reasonable grounds, they believe "
        "is true, and that is relevant to any subject of public interest the "
        "public discussion of which is for the public benefit. Gaps: "
        "reasonable grounds, public interest and public benefit (case law).",
        [
            "the person publishes defamatory matter that, on reasonable "
            "grounds, they believe is true",
            "the matter is relevant to a subject of public interest the "
            "public discussion of which is for the public benefit",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes defamatory matter that, on reasonable "
        "grounds, he believes is true, and that is relevant to any subject "
        "of public interest, the public discussion of which is for the "
        "public benefit.",
    ),
    defence(
        "CC-310-a",
        "310(a)",
        "310",
        "No person is deemed to publish a defamatory libel only because they "
        "publish fair comments on the public conduct of a person who takes "
        "part in public affairs. Gap: fair comment (case law).",
        [
            "the person publishes fair comments on the public conduct of a "
            "person who takes part in public affairs",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes fair comments (a) on the public conduct of a "
        "person who takes part in public affairs; or",
    ),
    defence(
        "CC-310-b",
        "310(b)",
        "310",
        "No person is deemed to publish a defamatory libel only because they "
        "publish fair comments on a published book or other literary "
        "production, or on any composition or work of art or performance "
        "publicly exhibited, or on any other communication made to the "
        "public on any subject, if the comments are confined to criticism of "
        "it. Gap: fair comment (case law).",
        [
            "the person publishes fair comments on a published book or other "
            "literary production, on any composition or work of art or "
            "performance publicly exhibited, or on any other communication "
            "made to the public on any subject",
            "the comments are confined to criticism of it",
        ],
        "(b) on a published book or other literary production, or on any "
        "composition or work of art or performance publicly exhibited, or on "
        "any other communication made to the public on any subject, if the "
        "comments are confined to criticism thereof.",
    ),
    defence(
        "CC-311",
        "311",
        "311",
        "No person is deemed to publish a defamatory libel where they prove "
        "that the publication of the defamatory matter, in the manner in "
        "which it was published, was for the public benefit at the time it "
        "was published, and that the matter itself was true. The accused "
        "bears the burden (\"where he proves\"). Gap: public benefit (case "
        "law).",
        [
            "the person proves that the publication of the defamatory matter "
            "in the manner in which it was published was for the public "
            "benefit at the time when it was published",
            "the person proves that the matter itself was true",
        ],
        "No person shall be deemed to publish a defamatory libel where he "
        "proves that the publication of the defamatory matter in the manner "
        "in which it was published was for the public benefit at the time "
        "when it was published and that the matter itself was true.",
        note="Takes the described publication out of what counts as "
        "publishing a defamatory libel, and so out of the offences in "
        "ss. 300 to 302. The same defence answers publication deemed by "
        "s. 303(1). Section 311 has no \"by reason only\" words, so this "
        "rule carries no \"only ground\" condition.",
    ),
    defence(
        "CC-312",
        "312",
        "312",
        "No person is deemed to publish a defamatory libel only because they "
        "publish defamatory matter (a) on the invitation or challenge of the "
        "person in respect of whom it is published, or (b) that it is "
        "necessary to publish in order to refute defamatory matter published "
        "in respect of them by another person, if they believe that the "
        "defamatory matter is true, it is relevant to the invitation, "
        "challenge or necessary refutation, and it does not in any respect "
        "exceed what is reasonably sufficient in the circumstances. Gap: "
        "reasonably sufficient in the circumstances (case law).",
        [
            "the person publishes defamatory matter on the invitation or "
            "challenge of the person in respect of whom it is published, or "
            "publishes defamatory matter that it is necessary to publish in "
            "order to refute defamatory matter published in respect of them "
            "by another person",
            "the person believes that the defamatory matter is true",
            "the defamatory matter is relevant to the invitation, challenge "
            "or necessary refutation",
            "the defamatory matter does not in any respect exceed what is "
            "reasonably sufficient in the circumstances",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes defamatory matter (a) on the invitation or "
        "challenge of the person in respect of whom it is published, or (b) "
        "that it is necessary to publish in order to refute defamatory "
        "matter published in respect of him by another person, if he "
        "believes that the defamatory matter is true and it is relevant to "
        "the invitation, challenge or necessary refutation, as the case may "
        "be, and does not in any respect exceed what is reasonably "
        "sufficient in the circumstances.",
    ),
    defence(
        "CC-313",
        "313",
        "313",
        "No person is deemed to publish a defamatory libel only because they "
        "publish, in answer to inquiries made to them, defamatory matter "
        "relating to a subject-matter in which the person by whom or on "
        "whose behalf the inquiries are made has an interest in knowing the "
        "truth, or is believed on reasonable grounds by the publisher to "
        "have such an interest, if (a) the matter is published in good "
        "faith to give information in answer to the inquiries, (b) the "
        "publisher believes it is true, (c) it is relevant to the "
        "inquiries, and (d) it does not in any respect exceed what is "
        "reasonably sufficient in the circumstances. Gaps: good faith and "
        "reasonable grounds (case law).",
        [
            "the person publishes, in answer to inquiries made to them, "
            "defamatory matter relating to a subject-matter in which the "
            "person by whom or on whose behalf the inquiries are made has an "
            "interest in knowing the truth, or who the publisher believes on "
            "reasonable grounds has such an interest",
            "the matter is published in good faith for the purpose of giving "
            "information in answer to the inquiries",
            "the person who publishes the defamatory matter believes that it "
            "is true",
            "the defamatory matter is relevant to the inquiries",
            "the defamatory matter does not in any respect exceed what is "
            "reasonably sufficient in the circumstances",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes, in answer to inquiries made to him, "
        "defamatory matter relating to a subject-matter in respect of which "
        "the person by whom or on whose behalf the inquiries are made has an "
        "interest in knowing the truth or who, on reasonable grounds, the "
        "person who publishes the defamatory matter believes has such an "
        "interest, if (a) the matter is published, in good faith, for the "
        "purpose of giving information in answer to the inquiries; (b) the "
        "person who publishes the defamatory matter believes that it is "
        "true; (c) the defamatory matter is relevant to the inquiries; and "
        "(d) the defamatory matter does not in any respect exceed what is "
        "reasonably sufficient in the circumstances.",
    ),
    defence(
        "CC-314",
        "314",
        "314",
        "No person is deemed to publish a defamatory libel only because they "
        "publish to another person defamatory matter to give that person "
        "information about a subject-matter in which that person has, or is "
        "believed on reasonable grounds by the giver to have, an interest in "
        "knowing the truth, if (a) the giver's conduct is reasonable in the "
        "circumstances, (b) the matter is relevant to the subject-matter, "
        "and (c) the matter is true or, if not true, is made without "
        "ill-will toward the person defamed and in the belief, on reasonable "
        "grounds, that it is true. Gaps: reasonable grounds and ill-will "
        "(case law).",
        [
            "the person publishes to another person defamatory matter for "
            "the purpose of giving information to that person about a "
            "subject-matter in which that person has, or is believed on "
            "reasonable grounds by the giver to have, an interest in knowing "
            "the truth",
            "the conduct of the person who gives the information is "
            "reasonable in the circumstances",
            "the defamatory matter is relevant to the subject-matter",
            "the defamatory matter is true or, if it is not true, is made "
            "without ill-will toward the person who is defamed and in the "
            "belief, on reasonable grounds, that it is true",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes to another person defamatory matter for the "
        "purpose of giving information to that person with respect to a "
        "subject-matter in which the person to whom the information is given "
        "has, or is believed on reasonable grounds by the person who gives "
        "it to have, an interest in knowing the truth with respect to that "
        "subject-matter if (a) the conduct of the person who gives the "
        "information is reasonable in the circumstances; (b) the defamatory "
        "matter is relevant to the subject-matter; and (c) the defamatory "
        "matter is true, or if it is not true, is made without ill-will "
        "toward the person who is defamed and is made in the belief, on "
        "reasonable grounds, that it is true.",
    ),
    defence(
        "CC-315",
        "315",
        "315",
        "No person is deemed to publish a defamatory libel only because they "
        "publish defamatory matter in good faith to seek remedy or redress "
        "for a private or public wrong or grievance from a person who has, "
        "or who on reasonable grounds they believe has, the right or "
        "obligation to remedy or redress it, if (a) they believe the matter "
        "is true, (b) it is relevant to the remedy or redress sought, and "
        "(c) it does not in any respect exceed what is reasonably sufficient "
        "in the circumstances. Gaps: good faith and reasonable grounds (case "
        "law).",
        [
            "the person publishes defamatory matter in good faith for the "
            "purpose of seeking remedy or redress for a private or public "
            "wrong or grievance from a person who has, or who on reasonable "
            "grounds the person believes has, the right or is under an "
            "obligation to remedy or redress the wrong or grievance",
            "the person believes that the defamatory matter is true",
            "the defamatory matter is relevant to the remedy or redress that "
            "is sought",
            "the defamatory matter does not in any respect exceed what is "
            "reasonably sufficient in the circumstances",
        ],
        "No person shall be deemed to publish a defamatory libel by reason "
        "only that he publishes defamatory matter in good faith for the "
        "purpose of seeking remedy or redress for a private or public wrong "
        "or grievance from a person who has, or who on reasonable grounds he "
        "believes has, the right or is under an obligation to remedy or "
        "redress the wrong or grievance, if (a) he believes that the "
        "defamatory matter is true; (b) the defamatory matter is relevant to "
        "the remedy or redress that is sought; and (c) the defamatory matter "
        "does not in any respect exceed what is reasonably sufficient in the "
        "circumstances.",
    ),
    # ---------------- ss. 316 and 317: proof and verdicts ----------------
    R(
        "CC-316-1",
        "316(1)",
        "316",
        "permission",
        "an accused who is alleged to have published a defamatory libel",
        "An accused who is alleged to have published a defamatory libel may, "
        "at any stage of the proceedings, adduce evidence to prove that the "
        "matter alleged to be defamatory was contained in a paper published "
        "by order or under the authority of the Senate or House of Commons "
        "or the legislature of a province." + DEBT,
        ["the accused is alleged to have published a defamatory libel"],
        "(1) An accused who is alleged to have published a defamatory libel "
        "may, at any stage of the proceedings, adduce evidence to prove that "
        "the matter that is alleged to be defamatory was contained in a "
        "paper published by order or under the authority of the Senate or "
        "House of Commons or the legislature of a province.",
        defLinks=["CC-316-3"],
    ),
    R(
        "CC-316-2",
        "316(2)",
        "316",
        "duty",
        "the court, judge, justice or provincial court judge in proceedings "
        "referred to in s. 316(1)",
        "Where, at any stage in proceedings referred to in s. 316(1), the "
        "court, judge, justice or provincial court judge is satisfied that "
        "the matter alleged to be defamatory was contained in a paper "
        "published by order or under the authority of the Senate or House "
        "of Commons or the legislature of a province, they shall direct a "
        "verdict of not guilty to be entered and shall discharge the "
        "accused. Justice and provincial court judge (s. 2) are relied on by "
        "reference." + DEBT,
        [
            "the proceedings are proceedings referred to in s. 316(1)",
            "the court, judge, justice or provincial court judge is "
            "satisfied that the matter alleged to be defamatory was "
            "contained in a paper published by order or under the authority "
            "of the Senate or House of Commons or the legislature of a "
            "province",
        ],
        "(2) Where at any stage in proceedings referred to in subsection (1) "
        "the court, judge, justice or provincial court judge is satisfied "
        "that the matter alleged to be defamatory was contained in a paper "
        "published by order or under the authority of the Senate or House of "
        "Commons or the legislature of a province, he shall direct a verdict "
        "of not guilty to be entered and shall discharge the accused.",
        defLinks=["CC-316-3"],
    ),
    R(
        "CC-316-3",
        "316(3)",
        "316",
        "definition",
        "the Act",
        "For s. 316, a certificate under the hand of the Speaker or clerk of "
        "the Senate or House of Commons or the legislature of a province, to "
        "the effect that the matter alleged to be defamatory was contained "
        "in a paper published by order or under the authority of that body, "
        "is conclusive evidence of that fact. Carried as a definition: an "
        "evidentiary rule for s. 316.",
        [],
        "(3) For the purposes of this section, a certificate under the hand "
        "of the Speaker or clerk of the Senate or House of Commons or the "
        "legislature of a province to the effect that the matter that is "
        "alleged to be defamatory was contained in a paper published by "
        "order or under the authority of the Senate, House of Commons or the "
        "legislature of a province, as the case may be, is conclusive "
        "evidence thereof.",
    ),
    R(
        "CC-317-JURY",
        "317",
        "317",
        "permission",
        "the jury sworn to try the issue on an indictment for publishing a "
        "defamatory libel",
        "Where, on the trial of an indictment for publishing a defamatory "
        "libel, a plea of not guilty is pleaded, the jury sworn to try the "
        "issue may give a general verdict of guilty or not guilty on the "
        "whole matter put in issue on the indictment, and may, on the issue, "
        "find a special verdict. The limit on the judge's direction is "
        "CC-317-JUDGE." + DEBT,
        [
            "the trial is of an indictment for publishing a defamatory libel",
            "a plea of not guilty is pleaded",
        ],
        "Where, on the trial of an indictment for publishing a defamatory "
        "libel, a plea of not guilty is pleaded, the jury that is sworn to "
        "try the issue may give a general verdict of guilty or not guilty on "
        "the whole matter put in issue on the indictment, and shall not be "
        "required or directed by the judge to find the defendant guilty "
        "merely on proof of publication by the defendant of the alleged "
        "defamatory libel, and of the sense ascribed thereto in the "
        "indictment, but the judge may, in his discretion, give a direction "
        "or opinion to the jury on the matter in issue as in other criminal "
        "proceedings, and the jury may, on the issue, find a special "
        "verdict.",
        defLinks=LIBEL,
    ),
    R(
        "CC-317-JUDGE",
        "317",
        "317",
        "prohibition",
        "the judge at the trial of an indictment for publishing a defamatory "
        "libel",
        "On such a trial, the jury shall not be required or directed by the "
        "judge to find the defendant guilty merely on proof of publication "
        "by the defendant of the alleged defamatory libel and of the sense "
        "ascribed to it in the indictment; but the judge may, in their "
        "discretion, give a direction or opinion to the jury on the matter "
        "in issue as in other criminal proceedings." + DEBT,
        [
            "the trial is of an indictment for publishing a defamatory libel",
            "a plea of not guilty is pleaded",
        ],
        "and shall not be required or directed by the judge to find the "
        "defendant guilty merely on proof of publication by the defendant of "
        "the alleged defamatory libel, and of the sense ascribed thereto in "
        "the indictment, but the judge may, in his discretion, give a "
        "direction or opinion to the jury on the matter in issue as in other "
        "criminal proceedings,",
        defLinks=LIBEL,
    ),
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-303-1", "the proprietor of a newspaper, deemed to publish "
     "defamatory matter inserted and published in it", "deeming"),
    ("CC-303-2", "303(1)", "deeming"),
    ("CC-304-2", "the employer of a servant who sells a book or other "
     "thing other than a newspaper, deemed not to publish defamatory matter "
     "in it", "deeming"),
    ("CC-307-2", "307(1)", "exception"),
    ("CC-311", "299", "exception"),
    ("CC-315", "299", "exception"),
]


# Pre-drafting golden cases fixed from the provision text before the draft
# was run (13 Dec 2026). See notes golden.md and claim #964.
GOLDEN = [
    (
        "golden_297_newspaper_interval",
        '(rule_CC_297.kind == .definition && '
        'rule_CC_297.amounts.map (·.2) = [⟨31, 1⟩]) = true',
    ),
    (
        "golden_offences_link_libel_and_publishing",
        '([rule_CC_300, rule_CC_301, rule_CC_302_1, rule_CC_302_2].all '
        '(fun r => r.kind == .prohibition && '
        'r.defLinks == ["CC-298-1", "CC-299"]) && '
        'rule_CC_302_3.kind == .penalty) = true',
    ),
    (
        "golden_proprietor_deeming_not_encoded",
        '(rule_CC_303_1.overrides.all (·.kind == .deeming) && '
        'edgeExists rules "CC-303-2" "303(1)" .deeming && '
        'rule_CC_304_2.overrides.all (·.kind == .deeming) && '
        '[rule_CC_303_1, rule_CC_303_2, rule_CC_304_2].all (fun r => '
        'r.overrides.length == 1 && r.overrides.all (fun o => !o.targetEncoded)) && '
        'rule_CC_303_1.defLinks == ["CC-297"]) = true',
    ),
    (
        "golden_publication_defences_carve_out_of_publishing",
        '([rule_CC_303_3, rule_CC_304_1, rule_CC_305_a, rule_CC_305_b, '
        'rule_CC_306_a, rule_CC_306_b, rule_CC_306_c, rule_CC_307_1, '
        'rule_CC_308, rule_CC_309, rule_CC_310_a, rule_CC_310_b, '
        'rule_CC_311, rule_CC_312, rule_CC_313, rule_CC_314, '
        'rule_CC_315].all (fun r => r.kind == .exemption && '
        'r.overrides.length == 1 && '
        'r.overrides.all (fun o => o.target == "299" && '
        'o.kind == .exception && o.targetEncoded))) = true',
    ),
    (
        "golden_307_divorce_reports_gate",
        '(rule_CC_307_2.kind == .applicationGate && '
        'rule_CC_307_2.overrides.length == 1 && '
        'edgeExists rules "CC-307-2" "307(1)" .exception && '
        'rule_CC_307_2.overrides.all (·.targetEncoded)) = true',
    ),
    (
        "golden_316_legislature_paper_verdict",
        '(rule_CC_316_1.kind == .permission && rule_CC_316_2.kind == .duty && '
        'rule_CC_316_3.kind == .definition && '
        'rule_CC_316_1.defLinks == ["CC-316-3"] && '
        'rule_CC_316_2.defLinks == ["CC-316-3"]) = true',
    ),
]


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 5: "five", 31: "thirty-one"}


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


CC_DL_CONDS = {
    'CC-297': '(.and (.and (.atom .isPaperMagazineOrPeriodical) (.publicationIntervalDaysAtMost 31)) (.or (.and (.and (.atom .containsPublicNewsIntelligenceEventsOrRemarks) (.atom .printedForSale)) (.atom .publishedPeriodicallyOrInParts)) (.and (.atom .printedToBeDispersedAndMadePublic) (.atom .containsAdvertisementsExclusivelyOrPrincipally))))',
    'CC-298-1': '(.and (.and (.atom .matterPublished) (.not (.atom .hasLawfulJustificationOrExcuse))) (.or (.atom .likelyToInjureReputationByHatredContemptOrRidicule) (.atom .designedToInsultSubject)))',
    'CC-299': '(.or (.or (.atom .exhibitsLibelInPublic) (.atom .causesLibelToBeReadOrSeen)) (.and (.atom .showsOrDeliversOrCausesShownOrDelivered) (.atom .intendsReadOrSeenByOtherThanDefamed)))',
    'CC-300': '(.and (.atom .publishesDefamatoryLibel) (.atom .knowsLibelIsFalse))',
    'CC-301': '(.atom .publishesDefamatoryLibel)',
    'CC-302-1': '(.and (.or (.or (.or (.atom .publishesDefamatoryLibel) (.atom .threatensToPublishDefamatoryLibel)) (.atom .offersToAbstainFromPublishingDefamatoryLibel)) (.atom .offersToPreventPublicationOfDefamatoryLibel)) (.or (.atom .intendsToExtortMoney) (.atom .intendsToInduceAppointmentOrOfficeOfProfitOrTrust)))',
    'CC-302-2': '(.and (.and (.or (.atom .personRefusedMoneyExtortion) (.atom .personRefusedAppointmentOrOffice)) (.atom .actsAsResultOfRefusal)) (.or (.atom .publishesDefamatoryLibel) (.atom .threatensToPublishDefamatoryLibel)))',
    'CC-302-3': '(.or (.and (.or (.or (.or (.atom .publishesDefamatoryLibel) (.atom .threatensToPublishDefamatoryLibel)) (.atom .offersToAbstainFromPublishingDefamatoryLibel)) (.atom .offersToPreventPublicationOfDefamatoryLibel)) (.or (.atom .intendsToExtortMoney) (.atom .intendsToInduceAppointmentOrOfficeOfProfitOrTrust))) (.and (.and (.or (.atom .personRefusedMoneyExtortion) (.atom .personRefusedAppointmentOrOffice)) (.atom .actsAsResultOfRefusal)) (.or (.atom .publishesDefamatoryLibel) (.atom .threatensToPublishDefamatoryLibel))))',
    'CC-303-1': '(.and (.and (.atom .isNewspaperProprietor) (.atom .defamatoryMatterInsertedAndPublishedInNewspaper)) (.not (.and (.atom .proprietorProvesInsertedWithoutKnowledge) (.atom .proprietorProvesInsertedWithoutNegligence))))',
    'CC-303-2': '(.and (.and (.atom .proprietorGivesGeneralAuthorityToManageNewspaper) (.atom .authorizedManagerInsertsDefamatoryMatter)) (.not (.or (.atom .provedProprietorIntendedAuthorityToIncludeDefamatoryMatter) (.atom .provedProprietorContinuedAuthorityAfterKnowingInsertion))))',
    'CC-303-3': '(.and (.and (.atom .sellsNumberOrPartOfNewspaperContainingLibel) (.not (.or (.atom .knowsNumberOrPartContainsDefamatoryMatter) (.atom .knowsDefamatoryMatterHabituallyContainedInNewspaper)))) (.atom .noOtherGroundForLibel))',
    'CC-304-1': '(.and (.and (.atom .sellsNonNewspaperItemContainingDefamatoryMatter) (.not (.atom .knowsAtTimeOfSaleItemContainsDefamatoryMatter))) (.atom .noOtherGroundForLibel))',
    'CC-304-2': '(.and (.atom .servantInCourseOfEmploymentSellsNonNewspaperItem) (.not (.or (.atom .provedEmployerAuthorizedSaleKnowingDefamatoryMatterContained) (.and (.atom .itemIsPeriodical) (.atom .provedEmployerAuthorizedSaleKnowingHabituallyContained)))))',
    'CC-305-a': '(.and (.atom .publishesInJudicialCourtProceeding) (.atom .noOtherGroundForLibel))',
    'CC-305-b': '(.and (.and (.atom .publishesInInquiry) (.or (.or (.atom .inquiryUnderAuthorityOfAct) (.atom .inquiryByOrderOfHerMajesty)) (.atom .inquiryUnderPublicOrProvincialDepartment))) (.atom .noOtherGroundForLibel))',
    'CC-306-a': '(.and (.atom .publishesPetitionMatterToLegislature) (.atom .noOtherGroundForLibel))',
    'CC-306-b': '(.and (.atom .publishesPaperByOrderOrAuthorityOfLegislature) (.atom .noOtherGroundForLibel))',
    'CC-306-c': '(.and (.and (.and (.atom .publishesExtractOrAbstractOfS306Paper) (.atom .publishesInGoodFaith)) (.not (.atom .hasIllWillToPersonDefamed))) (.atom .noOtherGroundForLibel))',
    'CC-307-1': '(.and (.and (.and (.atom .publishesInGoodFaith) (.or (.and (.atom .forInformationOfPublic) (.atom .fairReportOfParliamentaryOrPublicCourtProceedings)) (.atom .fairCommentOnParliamentaryOrPublicCourtProceedings))) (.not (.and (.atom .publishesReportOfParliamentaryMarriageOrDivorceEvidence) (.or (.not (.atom .hasAuthorityOrLeaveOfHouse)) (.atom .contraryToRuleOrderOrPracticeOfHouse))))) (.atom .noOtherGroundForLibel))',
    'CC-307-2': '(.and (.atom .publishesReportOfParliamentaryMarriageOrDivorceEvidence) (.or (.not (.atom .hasAuthorityOrLeaveOfHouse)) (.atom .contraryToRuleOrderOrPracticeOfHouse)))',
    'CC-308': '(.and (.and (.and (.and (.and (.and (.and (.atom .publishesInGoodFaith) (.atom .publishedInNewspaper)) (.atom .fairAndAccurateReportOfPublicMeeting)) (.atom .meetingLawfullyConvenedForLawfulPurpose)) (.atom .meetingOpenToPublic)) (.atom .publicationForPublicBenefit)) (.not (.atom .refusedConspicuousReasonableExplanationOrContradiction))) (.atom .noOtherGroundForLibel))',
    'CC-309': '(.and (.and (.and (.and (.atom .publishesDefamatoryMatter) (.atom .believesMatterIsTrue)) (.atom .beliefOfTruthOnReasonableGrounds)) (.atom .relevantToPublicInterestDiscussionForPublicBenefit)) (.atom .noOtherGroundForLibel))',
    'CC-310-a': '(.and (.atom .publishesFairCommentsOnPublicConductOfPublicAffairsPerson) (.atom .noOtherGroundForLibel))',
    'CC-310-b': '(.and (.and (.atom .publishesFairCommentsOnPublishedWorkExhibitionOrPublicCommunication) (.atom .commentsConfinedToCriticismOfIt)) (.atom .noOtherGroundForLibel))',
    'CC-311': '(.and (.atom .provesPublicationMannerForPublicBenefitAtTime) (.atom .provesMatterItselfWasTrue))',
    'CC-312': '(.and (.and (.and (.and (.or (.atom .publishesOnInvitationOrChallengeOfSubject) (.atom .publishesAsNecessaryToRefuteSubjectsDefamation)) (.atom .believesMatterIsTrue)) (.atom .relevantToInvitationChallengeOrRefutation)) (.not (.atom .exceedsWhatIsReasonablySufficientInCircumstances))) (.atom .noOtherGroundForLibel))',
    'CC-313': '(.and (.and (.and (.and (.and (.and (.and (.atom .publishesInAnswerToInquiries) (.or (.atom .inquirerHasInterestInKnowingTruth) (.atom .publisherBelievesOnReasonableGroundsInquirerHasInterest))) (.atom .publishesInGoodFaith)) (.atom .forPurposeOfGivingInfoInAnswerToInquiries)) (.atom .believesMatterIsTrue)) (.atom .relevantToInquiries)) (.not (.atom .exceedsWhatIsReasonablySufficientInCircumstances))) (.atom .noOtherGroundForLibel))',
    'CC-314': '(.and (.and (.and (.and (.and (.atom .publishesToAnotherForPurposeOfGivingInfo) (.or (.atom .recipientHasInterestInKnowingTruth) (.atom .publisherBelievesOnReasonableGroundsRecipientHasInterest))) (.atom .giversConductReasonableInCircumstances)) (.atom .relevantToSubjectMatter)) (.or (.atom .matterIsTrue) (.and (.and (.not (.atom .hasIllWillToPersonDefamed)) (.atom .believesMatterIsTrue)) (.atom .beliefOfTruthOnReasonableGrounds)))) (.atom .noOtherGroundForLibel))',
    'CC-315': '(.and (.and (.and (.and (.and (.and (.atom .publishesInGoodFaith) (.atom .forPurposeOfSeekingRedressForWrongOrGrievance)) (.or (.atom .recipientHasRightOrObligationToRedress) (.atom .publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation))) (.atom .believesMatterIsTrue)) (.atom .relevantToRedressSought)) (.not (.atom .exceedsWhatIsReasonablySufficientInCircumstances))) (.atom .noOtherGroundForLibel))',
    'CC-316-1': '(.atom .accusedAllegedToHavePublishedDefamatoryLibel)',
    'CC-316-2': '(.and (.atom .accusedAllegedToHavePublishedDefamatoryLibel) (.atom .courtSatisfiedMatterInLegislaturePaper))',
    'CC-317-JURY': '(.and (.atom .trialOfIndictmentForPublishingDefamatoryLibel) (.atom .pleaOfNotGuiltyPleaded))',
    'CC-317-JUDGE': '(.and (.atom .trialOfIndictmentForPublishingDefamatoryLibel) (.atom .pleaOfNotGuiltyPleaded))',
}

CC_DL_WITNESSES = {
    'CC-297': [[['containsAdvertisementsExclusivelyOrPrincipally', 'isPaperMagazineOrPeriodical', 'printedToBeDispersedAndMadePublic'], 31, True], [['containsPublicNewsIntelligenceEventsOrRemarks', 'isPaperMagazineOrPeriodical', 'printedForSale', 'publishedPeriodicallyOrInParts'], 31, True], [['containsAdvertisementsExclusivelyOrPrincipally', 'printedToBeDispersedAndMadePublic'], 31, False], [['isPaperMagazineOrPeriodical', 'printedForSale', 'publishedPeriodicallyOrInParts'], 31, False], [['containsAdvertisementsExclusivelyOrPrincipally', 'isPaperMagazineOrPeriodical', 'printedToBeDispersedAndMadePublic'], 32, False], [['containsAdvertisementsExclusivelyOrPrincipally', 'containsPublicNewsIntelligenceEventsOrRemarks', 'isPaperMagazineOrPeriodical', 'publishedPeriodicallyOrInParts'], 31, False], [['containsPublicNewsIntelligenceEventsOrRemarks', 'isPaperMagazineOrPeriodical', 'printedForSale', 'printedToBeDispersedAndMadePublic'], 31, False]],
    'CC-298-1': [[['designedToInsultSubject', 'matterPublished'], 0, True], [['likelyToInjureReputationByHatredContemptOrRidicule', 'matterPublished'], 0, True], [['designedToInsultSubject'], 0, False], [['matterPublished'], 0, False], [['designedToInsultSubject', 'hasLawfulJustificationOrExcuse', 'matterPublished'], 0, False]],
    'CC-299': [[['causesLibelToBeReadOrSeen'], 0, True], [['exhibitsLibelInPublic'], 0, True], [['intendsReadOrSeenByOtherThanDefamed', 'showsOrDeliversOrCausesShownOrDelivered'], 0, True], [['intendsReadOrSeenByOtherThanDefamed'], 0, False], [['showsOrDeliversOrCausesShownOrDelivered'], 0, False]],
    'CC-300': [[['knowsLibelIsFalse', 'publishesDefamatoryLibel'], 0, True], [['knowsLibelIsFalse'], 0, False], [['publishesDefamatoryLibel'], 0, False]],
    'CC-301': [[['publishesDefamatoryLibel'], 0, True], [[], 0, False]],
    'CC-302-1': [[['intendsToExtortMoney', 'offersToPreventPublicationOfDefamatoryLibel'], 0, True], [['intendsToExtortMoney', 'publishesDefamatoryLibel'], 0, True], [['intendsToExtortMoney', 'threatensToPublishDefamatoryLibel'], 0, True], [['intendsToInduceAppointmentOrOfficeOfProfitOrTrust', 'offersToAbstainFromPublishingDefamatoryLibel'], 0, True], [['intendsToExtortMoney'], 0, False], [['offersToAbstainFromPublishingDefamatoryLibel'], 0, False]],
    'CC-302-2': [[['actsAsResultOfRefusal', 'personRefusedAppointmentOrOffice', 'publishesDefamatoryLibel'], 0, True], [['actsAsResultOfRefusal', 'personRefusedMoneyExtortion', 'threatensToPublishDefamatoryLibel'], 0, True], [['actsAsResultOfRefusal', 'personRefusedAppointmentOrOffice'], 0, False], [['actsAsResultOfRefusal', 'publishesDefamatoryLibel'], 0, False], [['personRefusedAppointmentOrOffice', 'publishesDefamatoryLibel'], 0, False]],
    'CC-302-3': [[['intendsToExtortMoney', 'offersToPreventPublicationOfDefamatoryLibel'], 0, True], [['intendsToExtortMoney', 'publishesDefamatoryLibel'], 0, True], [['intendsToExtortMoney', 'threatensToPublishDefamatoryLibel'], 0, True], [['intendsToInduceAppointmentOrOfficeOfProfitOrTrust', 'offersToAbstainFromPublishingDefamatoryLibel'], 0, True], [['actsAsResultOfRefusal', 'personRefusedAppointmentOrOffice', 'publishesDefamatoryLibel'], 0, True], [['actsAsResultOfRefusal', 'personRefusedMoneyExtortion', 'threatensToPublishDefamatoryLibel'], 0, True], [['actsAsResultOfRefusal', 'publishesDefamatoryLibel'], 0, False], [['personRefusedAppointmentOrOffice', 'publishesDefamatoryLibel'], 0, False], [['actsAsResultOfRefusal', 'intendsToExtortMoney', 'personRefusedAppointmentOrOffice'], 0, False]],
    'CC-303-1': [[['defamatoryMatterInsertedAndPublishedInNewspaper', 'isNewspaperProprietor', 'proprietorProvesInsertedWithoutKnowledge'], 0, True], [['defamatoryMatterInsertedAndPublishedInNewspaper', 'isNewspaperProprietor', 'proprietorProvesInsertedWithoutNegligence'], 0, True], [['defamatoryMatterInsertedAndPublishedInNewspaper'], 0, False], [['isNewspaperProprietor'], 0, False], [['defamatoryMatterInsertedAndPublishedInNewspaper', 'isNewspaperProprietor', 'proprietorProvesInsertedWithoutKnowledge', 'proprietorProvesInsertedWithoutNegligence'], 0, False]],
    'CC-303-2': [[['authorizedManagerInsertsDefamatoryMatter', 'proprietorGivesGeneralAuthorityToManageNewspaper'], 0, True], [['authorizedManagerInsertsDefamatoryMatter'], 0, False], [['proprietorGivesGeneralAuthorityToManageNewspaper'], 0, False], [['authorizedManagerInsertsDefamatoryMatter', 'proprietorGivesGeneralAuthorityToManageNewspaper', 'provedProprietorContinuedAuthorityAfterKnowingInsertion'], 0, False], [['authorizedManagerInsertsDefamatoryMatter', 'proprietorGivesGeneralAuthorityToManageNewspaper', 'provedProprietorIntendedAuthorityToIncludeDefamatoryMatter'], 0, False]],
    'CC-303-3': [[['noOtherGroundForLibel', 'sellsNumberOrPartOfNewspaperContainingLibel'], 0, True], [['noOtherGroundForLibel'], 0, False], [['sellsNumberOrPartOfNewspaperContainingLibel'], 0, False], [['knowsDefamatoryMatterHabituallyContainedInNewspaper', 'noOtherGroundForLibel', 'sellsNumberOrPartOfNewspaperContainingLibel'], 0, False], [['knowsNumberOrPartContainsDefamatoryMatter', 'noOtherGroundForLibel', 'sellsNumberOrPartOfNewspaperContainingLibel'], 0, False]],
    'CC-304-1': [[['noOtherGroundForLibel', 'sellsNonNewspaperItemContainingDefamatoryMatter'], 0, True], [['noOtherGroundForLibel'], 0, False], [['sellsNonNewspaperItemContainingDefamatoryMatter'], 0, False], [['knowsAtTimeOfSaleItemContainsDefamatoryMatter', 'noOtherGroundForLibel', 'sellsNonNewspaperItemContainingDefamatoryMatter'], 0, False]],
    'CC-304-2': [[['itemIsPeriodical', 'servantInCourseOfEmploymentSellsNonNewspaperItem'], 0, True], [['provedEmployerAuthorizedSaleKnowingHabituallyContained', 'servantInCourseOfEmploymentSellsNonNewspaperItem'], 0, True], [[], 0, False], [['provedEmployerAuthorizedSaleKnowingDefamatoryMatterContained', 'servantInCourseOfEmploymentSellsNonNewspaperItem'], 0, False], [['itemIsPeriodical', 'provedEmployerAuthorizedSaleKnowingHabituallyContained', 'servantInCourseOfEmploymentSellsNonNewspaperItem'], 0, False]],
    'CC-305-a': [[['noOtherGroundForLibel', 'publishesInJudicialCourtProceeding'], 0, True], [['noOtherGroundForLibel'], 0, False], [['publishesInJudicialCourtProceeding'], 0, False]],
    'CC-305-b': [[['inquiryByOrderOfHerMajesty', 'noOtherGroundForLibel', 'publishesInInquiry'], 0, True], [['inquiryUnderAuthorityOfAct', 'noOtherGroundForLibel', 'publishesInInquiry'], 0, True], [['inquiryUnderPublicOrProvincialDepartment', 'noOtherGroundForLibel', 'publishesInInquiry'], 0, True], [['inquiryByOrderOfHerMajesty', 'noOtherGroundForLibel'], 0, False], [['inquiryByOrderOfHerMajesty', 'publishesInInquiry'], 0, False], [['noOtherGroundForLibel', 'publishesInInquiry'], 0, False]],
    'CC-306-a': [[['noOtherGroundForLibel', 'publishesPetitionMatterToLegislature'], 0, True], [['noOtherGroundForLibel'], 0, False], [['publishesPetitionMatterToLegislature'], 0, False]],
    'CC-306-b': [[['noOtherGroundForLibel', 'publishesPaperByOrderOrAuthorityOfLegislature'], 0, True], [['noOtherGroundForLibel'], 0, False], [['publishesPaperByOrderOrAuthorityOfLegislature'], 0, False]],
    'CC-306-c': [[['noOtherGroundForLibel', 'publishesExtractOrAbstractOfS306Paper', 'publishesInGoodFaith'], 0, True], [['noOtherGroundForLibel', 'publishesExtractOrAbstractOfS306Paper'], 0, False], [['noOtherGroundForLibel', 'publishesInGoodFaith'], 0, False], [['publishesExtractOrAbstractOfS306Paper', 'publishesInGoodFaith'], 0, False], [['hasIllWillToPersonDefamed', 'noOtherGroundForLibel', 'publishesExtractOrAbstractOfS306Paper', 'publishesInGoodFaith'], 0, False]],
    'CC-307-1': [[['fairCommentOnParliamentaryOrPublicCourtProceedings', 'noOtherGroundForLibel', 'publishesInGoodFaith'], 0, True], [['fairReportOfParliamentaryOrPublicCourtProceedings', 'forInformationOfPublic', 'hasAuthorityOrLeaveOfHouse', 'noOtherGroundForLibel', 'publishesInGoodFaith', 'publishesReportOfParliamentaryMarriageOrDivorceEvidence'], 0, True], [['fairCommentOnParliamentaryOrPublicCourtProceedings', 'noOtherGroundForLibel'], 0, False], [['fairCommentOnParliamentaryOrPublicCourtProceedings', 'publishesInGoodFaith'], 0, False], [['fairReportOfParliamentaryOrPublicCourtProceedings', 'noOtherGroundForLibel', 'publishesInGoodFaith'], 0, False], [['forInformationOfPublic', 'noOtherGroundForLibel', 'publishesInGoodFaith'], 0, False], [['fairCommentOnParliamentaryOrPublicCourtProceedings', 'noOtherGroundForLibel', 'publishesInGoodFaith', 'publishesReportOfParliamentaryMarriageOrDivorceEvidence'], 0, False], [['contraryToRuleOrderOrPracticeOfHouse', 'fairCommentOnParliamentaryOrPublicCourtProceedings', 'hasAuthorityOrLeaveOfHouse', 'noOtherGroundForLibel', 'publishesInGoodFaith', 'publishesReportOfParliamentaryMarriageOrDivorceEvidence'], 0, False]],
    'CC-307-2': [[['publishesReportOfParliamentaryMarriageOrDivorceEvidence'], 0, True], [['contraryToRuleOrderOrPracticeOfHouse', 'hasAuthorityOrLeaveOfHouse', 'publishesReportOfParliamentaryMarriageOrDivorceEvidence'], 0, True], [[], 0, False], [['hasAuthorityOrLeaveOfHouse', 'publishesReportOfParliamentaryMarriageOrDivorceEvidence'], 0, False]],
    'CC-308': [[['fairAndAccurateReportOfPublicMeeting', 'meetingLawfullyConvenedForLawfulPurpose', 'meetingOpenToPublic', 'noOtherGroundForLibel', 'publicationForPublicBenefit', 'publishedInNewspaper', 'publishesInGoodFaith'], 0, True], [['fairAndAccurateReportOfPublicMeeting', 'meetingLawfullyConvenedForLawfulPurpose', 'meetingOpenToPublic', 'noOtherGroundForLibel', 'publicationForPublicBenefit', 'publishedInNewspaper'], 0, False], [['fairAndAccurateReportOfPublicMeeting', 'meetingLawfullyConvenedForLawfulPurpose', 'meetingOpenToPublic', 'noOtherGroundForLibel', 'publicationForPublicBenefit', 'publishesInGoodFaith'], 0, False], [['fairAndAccurateReportOfPublicMeeting', 'meetingLawfullyConvenedForLawfulPurpose', 'meetingOpenToPublic', 'noOtherGroundForLibel', 'publishedInNewspaper', 'publishesInGoodFaith'], 0, False], [['fairAndAccurateReportOfPublicMeeting', 'meetingLawfullyConvenedForLawfulPurpose', 'meetingOpenToPublic', 'publicationForPublicBenefit', 'publishedInNewspaper', 'publishesInGoodFaith'], 0, False], [['fairAndAccurateReportOfPublicMeeting', 'meetingLawfullyConvenedForLawfulPurpose', 'noOtherGroundForLibel', 'publicationForPublicBenefit', 'publishedInNewspaper', 'publishesInGoodFaith'], 0, False], [['fairAndAccurateReportOfPublicMeeting', 'meetingOpenToPublic', 'noOtherGroundForLibel', 'publicationForPublicBenefit', 'publishedInNewspaper', 'publishesInGoodFaith'], 0, False], [['meetingLawfullyConvenedForLawfulPurpose', 'meetingOpenToPublic', 'noOtherGroundForLibel', 'publicationForPublicBenefit', 'publishedInNewspaper', 'publishesInGoodFaith'], 0, False], [['fairAndAccurateReportOfPublicMeeting', 'meetingLawfullyConvenedForLawfulPurpose', 'meetingOpenToPublic', 'noOtherGroundForLibel', 'publicationForPublicBenefit', 'publishedInNewspaper', 'publishesInGoodFaith', 'refusedConspicuousReasonableExplanationOrContradiction'], 0, False]],
    'CC-309': [[['beliefOfTruthOnReasonableGrounds', 'believesMatterIsTrue', 'noOtherGroundForLibel', 'publishesDefamatoryMatter', 'relevantToPublicInterestDiscussionForPublicBenefit'], 0, True], [['beliefOfTruthOnReasonableGrounds', 'believesMatterIsTrue', 'noOtherGroundForLibel', 'publishesDefamatoryMatter'], 0, False], [['beliefOfTruthOnReasonableGrounds', 'believesMatterIsTrue', 'noOtherGroundForLibel', 'relevantToPublicInterestDiscussionForPublicBenefit'], 0, False], [['beliefOfTruthOnReasonableGrounds', 'believesMatterIsTrue', 'publishesDefamatoryMatter', 'relevantToPublicInterestDiscussionForPublicBenefit'], 0, False], [['beliefOfTruthOnReasonableGrounds', 'noOtherGroundForLibel', 'publishesDefamatoryMatter', 'relevantToPublicInterestDiscussionForPublicBenefit'], 0, False], [['believesMatterIsTrue', 'noOtherGroundForLibel', 'publishesDefamatoryMatter', 'relevantToPublicInterestDiscussionForPublicBenefit'], 0, False]],
    'CC-310-a': [[['noOtherGroundForLibel', 'publishesFairCommentsOnPublicConductOfPublicAffairsPerson'], 0, True], [['noOtherGroundForLibel'], 0, False], [['publishesFairCommentsOnPublicConductOfPublicAffairsPerson'], 0, False]],
    'CC-310-b': [[['commentsConfinedToCriticismOfIt', 'noOtherGroundForLibel', 'publishesFairCommentsOnPublishedWorkExhibitionOrPublicCommunication'], 0, True], [['commentsConfinedToCriticismOfIt', 'noOtherGroundForLibel'], 0, False], [['commentsConfinedToCriticismOfIt', 'publishesFairCommentsOnPublishedWorkExhibitionOrPublicCommunication'], 0, False], [['noOtherGroundForLibel', 'publishesFairCommentsOnPublishedWorkExhibitionOrPublicCommunication'], 0, False]],
    'CC-311': [[['provesMatterItselfWasTrue', 'provesPublicationMannerForPublicBenefitAtTime'], 0, True], [['provesMatterItselfWasTrue'], 0, False], [['provesPublicationMannerForPublicBenefitAtTime'], 0, False]],
    'CC-312': [[['believesMatterIsTrue', 'noOtherGroundForLibel', 'publishesAsNecessaryToRefuteSubjectsDefamation', 'relevantToInvitationChallengeOrRefutation'], 0, True], [['believesMatterIsTrue', 'noOtherGroundForLibel', 'publishesOnInvitationOrChallengeOfSubject', 'relevantToInvitationChallengeOrRefutation'], 0, True], [['believesMatterIsTrue', 'noOtherGroundForLibel', 'publishesAsNecessaryToRefuteSubjectsDefamation'], 0, False], [['believesMatterIsTrue', 'noOtherGroundForLibel', 'relevantToInvitationChallengeOrRefutation'], 0, False], [['believesMatterIsTrue', 'publishesAsNecessaryToRefuteSubjectsDefamation', 'relevantToInvitationChallengeOrRefutation'], 0, False], [['noOtherGroundForLibel', 'publishesAsNecessaryToRefuteSubjectsDefamation', 'relevantToInvitationChallengeOrRefutation'], 0, False], [['believesMatterIsTrue', 'exceedsWhatIsReasonablySufficientInCircumstances', 'noOtherGroundForLibel', 'publishesAsNecessaryToRefuteSubjectsDefamation', 'relevantToInvitationChallengeOrRefutation'], 0, False]],
    'CC-313': [[['believesMatterIsTrue', 'forPurposeOfGivingInfoInAnswerToInquiries', 'inquirerHasInterestInKnowingTruth', 'noOtherGroundForLibel', 'publishesInAnswerToInquiries', 'publishesInGoodFaith', 'relevantToInquiries'], 0, True], [['believesMatterIsTrue', 'forPurposeOfGivingInfoInAnswerToInquiries', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsInquirerHasInterest', 'publishesInAnswerToInquiries', 'publishesInGoodFaith', 'relevantToInquiries'], 0, True], [['believesMatterIsTrue', 'forPurposeOfGivingInfoInAnswerToInquiries', 'inquirerHasInterestInKnowingTruth', 'noOtherGroundForLibel', 'publishesInAnswerToInquiries', 'publishesInGoodFaith'], 0, False], [['believesMatterIsTrue', 'forPurposeOfGivingInfoInAnswerToInquiries', 'inquirerHasInterestInKnowingTruth', 'noOtherGroundForLibel', 'publishesInAnswerToInquiries', 'relevantToInquiries'], 0, False], [['believesMatterIsTrue', 'forPurposeOfGivingInfoInAnswerToInquiries', 'inquirerHasInterestInKnowingTruth', 'noOtherGroundForLibel', 'publishesInGoodFaith', 'relevantToInquiries'], 0, False], [['believesMatterIsTrue', 'forPurposeOfGivingInfoInAnswerToInquiries', 'inquirerHasInterestInKnowingTruth', 'publishesInAnswerToInquiries', 'publishesInGoodFaith', 'relevantToInquiries'], 0, False], [['believesMatterIsTrue', 'forPurposeOfGivingInfoInAnswerToInquiries', 'noOtherGroundForLibel', 'publishesInAnswerToInquiries', 'publishesInGoodFaith', 'relevantToInquiries'], 0, False], [['believesMatterIsTrue', 'inquirerHasInterestInKnowingTruth', 'noOtherGroundForLibel', 'publishesInAnswerToInquiries', 'publishesInGoodFaith', 'relevantToInquiries'], 0, False], [['forPurposeOfGivingInfoInAnswerToInquiries', 'inquirerHasInterestInKnowingTruth', 'noOtherGroundForLibel', 'publishesInAnswerToInquiries', 'publishesInGoodFaith', 'relevantToInquiries'], 0, False], [['believesMatterIsTrue', 'exceedsWhatIsReasonablySufficientInCircumstances', 'forPurposeOfGivingInfoInAnswerToInquiries', 'inquirerHasInterestInKnowingTruth', 'noOtherGroundForLibel', 'publishesInAnswerToInquiries', 'publishesInGoodFaith', 'relevantToInquiries'], 0, False]],
    'CC-314': [[['giversConductReasonableInCircumstances', 'matterIsTrue', 'noOtherGroundForLibel', 'publishesToAnotherForPurposeOfGivingInfo', 'recipientHasInterestInKnowingTruth', 'relevantToSubjectMatter'], 0, True], [['beliefOfTruthOnReasonableGrounds', 'believesMatterIsTrue', 'giversConductReasonableInCircumstances', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'publishesToAnotherForPurposeOfGivingInfo', 'relevantToSubjectMatter'], 0, True], [['giversConductReasonableInCircumstances', 'matterIsTrue', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'publishesToAnotherForPurposeOfGivingInfo'], 0, False], [['giversConductReasonableInCircumstances', 'matterIsTrue', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'relevantToSubjectMatter'], 0, False], [['giversConductReasonableInCircumstances', 'matterIsTrue', 'noOtherGroundForLibel', 'publishesToAnotherForPurposeOfGivingInfo', 'relevantToSubjectMatter'], 0, False], [['giversConductReasonableInCircumstances', 'matterIsTrue', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'publishesToAnotherForPurposeOfGivingInfo', 'relevantToSubjectMatter'], 0, False], [['matterIsTrue', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'publishesToAnotherForPurposeOfGivingInfo', 'relevantToSubjectMatter'], 0, False], [['beliefOfTruthOnReasonableGrounds', 'giversConductReasonableInCircumstances', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'publishesToAnotherForPurposeOfGivingInfo', 'relevantToSubjectMatter'], 0, False], [['believesMatterIsTrue', 'giversConductReasonableInCircumstances', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'publishesToAnotherForPurposeOfGivingInfo', 'relevantToSubjectMatter'], 0, False], [['beliefOfTruthOnReasonableGrounds', 'believesMatterIsTrue', 'giversConductReasonableInCircumstances', 'hasIllWillToPersonDefamed', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasInterest', 'publishesToAnotherForPurposeOfGivingInfo', 'relevantToSubjectMatter'], 0, False]],
    'CC-315': [[['believesMatterIsTrue', 'forPurposeOfSeekingRedressForWrongOrGrievance', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation', 'publishesInGoodFaith', 'relevantToRedressSought'], 0, True], [['believesMatterIsTrue', 'forPurposeOfSeekingRedressForWrongOrGrievance', 'noOtherGroundForLibel', 'publishesInGoodFaith', 'recipientHasRightOrObligationToRedress', 'relevantToRedressSought'], 0, True], [['believesMatterIsTrue', 'forPurposeOfSeekingRedressForWrongOrGrievance', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation', 'publishesInGoodFaith'], 0, False], [['believesMatterIsTrue', 'forPurposeOfSeekingRedressForWrongOrGrievance', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation', 'relevantToRedressSought'], 0, False], [['believesMatterIsTrue', 'forPurposeOfSeekingRedressForWrongOrGrievance', 'noOtherGroundForLibel', 'publishesInGoodFaith', 'relevantToRedressSought'], 0, False], [['believesMatterIsTrue', 'forPurposeOfSeekingRedressForWrongOrGrievance', 'publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation', 'publishesInGoodFaith', 'relevantToRedressSought'], 0, False], [['believesMatterIsTrue', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation', 'publishesInGoodFaith', 'relevantToRedressSought'], 0, False], [['forPurposeOfSeekingRedressForWrongOrGrievance', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation', 'publishesInGoodFaith', 'relevantToRedressSought'], 0, False], [['believesMatterIsTrue', 'exceedsWhatIsReasonablySufficientInCircumstances', 'forPurposeOfSeekingRedressForWrongOrGrievance', 'noOtherGroundForLibel', 'publisherBelievesOnReasonableGroundsRecipientHasRightOrObligation', 'publishesInGoodFaith', 'relevantToRedressSought'], 0, False]],
    'CC-316-1': [[['accusedAllegedToHavePublishedDefamatoryLibel'], 0, True], [[], 0, False]],
    'CC-316-2': [[['accusedAllegedToHavePublishedDefamatoryLibel', 'courtSatisfiedMatterInLegislaturePaper'], 0, True], [['accusedAllegedToHavePublishedDefamatoryLibel'], 0, False], [['courtSatisfiedMatterInLegislaturePaper'], 0, False]],
    'CC-317-JURY': [[['pleaOfNotGuiltyPleaded', 'trialOfIndictmentForPublishingDefamatoryLibel'], 0, True], [['pleaOfNotGuiltyPleaded'], 0, False], [['trialOfIndictmentForPublishingDefamatoryLibel'], 0, False]],
    'CC-317-JUDGE': [[['pleaOfNotGuiltyPleaded', 'trialOfIndictmentForPublishingDefamatoryLibel'], 0, True], [['pleaOfNotGuiltyPleaded'], 0, False], [['trialOfIndictmentForPublishingDefamatoryLibel'], 0, False]],
}

def render_case(facts, days):
    if not facts:
        fact_fn = "fun _ => false"
    else:
        arms = " | ".join(f".{f} => true" for f in facts)
        fact_fn = f"fun | {arms} | _ => false"
    if days != 0:
        return f"{{ facts := {fact_fn}, publicationIntervalDays := {days} }}"
    return f"{{ facts := {fact_fn} }}"

def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-defamatory-libel.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-defamatory-libel "
        "(ss. 297 to 317)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.DefamatoryLibel")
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
        lines.append(f"    defLinks := [{links}],")
        cond_expr = CC_DL_CONDS.get(r["id"])
        if cond_expr is not None:
            lines.append(f"    ccDlCond := some {cond_expr} }}")
        else:
            lines.append("    ccDlCond := none }")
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
    lines.append("-- Stage 4 Lift: witness theorems (100% single-node AST mutation kill)")
    for r in rules:
        rid = r["id"]
        rname = "rule_" + rid.replace("-", "_").replace(".", "_")
        ws = CC_DL_WITNESSES.get(rid, [])
        pos_i = 0
        neg_i = 0
        for facts, days, expected in ws:
            if expected:
                pos_i += 1
                tname = f"lift_{rid.replace('-', '_').replace('.', '_')}_pos_{pos_i}"
                val = "true"
            else:
                neg_i += 1
                tname = f"lift_{rid.replace('-', '_').replace('.', '_')}_neg_{neg_i}"
                val = "false"
            case_expr = render_case(facts, days)
            lines.append(
                f"theorem {tname} : evalRuleCcDlCond {rname} {case_expr} = {val} := by decide"
            )
    lines.append("")
    lines.append("-- Stage 4 Lift: structural and boundary theorems")
    lines.extend([
        "theorem all_conditional_rules_lifted :",
        "    rules.all (fun r => r.conditions.isEmpty != r.ccDlCond.isSome) = true := by decide",
        "",
        "theorem s297_interval_31_32_boundary_branch1 :",
        "    let baseFacts : CcDlFact → Bool := fun",
        "      | .isPaperMagazineOrPeriodical => true",
        "      | .containsPublicNewsIntelligenceEventsOrRemarks => true",
        "      | .printedForSale => true",
        "      | .publishedPeriodicallyOrInParts => true",
        "      | _ => false",
        "    evalRuleCcDlCond rule_CC_297 { facts := baseFacts, publicationIntervalDays := 31 } = true ∧",
        "    evalRuleCcDlCond rule_CC_297 { facts := baseFacts, publicationIntervalDays := 32 } = false := by decide",
        "",
        "theorem s297_interval_31_32_boundary_branch2 :",
        "    let baseFacts : CcDlFact → Bool := fun",
        "      | .isPaperMagazineOrPeriodical => true",
        "      | .printedToBeDispersedAndMadePublic => true",
        "      | .containsAdvertisementsExclusivelyOrPrincipally => true",
        "      | _ => false",
        "    evalRuleCcDlCond rule_CC_297 { facts := baseFacts, publicationIntervalDays := 31 } = true ∧",
        "    evalRuleCcDlCond rule_CC_297 { facts := baseFacts, publicationIntervalDays := 32 } = false := by decide",
        "",
        "theorem s300_implies_s301 :",
        "    ∀ c : CcDlCase, evalRuleCcDlCond rule_CC_300 c = true → evalRuleCcDlCond rule_CC_301 c = true := by",
        "  intro c",
        "  dsimp only [evalRuleCcDlCond, rule_CC_300, rule_CC_301, evalCcDlCond]",
        "  cases c.facts .publishesDefamatoryLibel <;> cases c.facts .knowsLibelIsFalse <;> decide",
        "",
        "theorem s302_3_iff_s302_1_or_s302_2 :",
        "    ∀ c : CcDlCase, evalRuleCcDlCond rule_CC_302_3 c =",
        "      (evalRuleCcDlCond rule_CC_302_1 c || evalRuleCcDlCond rule_CC_302_2 c) := by",
        "  intro c",
        "  rfl",
        "",
        "theorem s303_1_de_morgan_shield :",
        "    let mk (k n : Bool) : CcDlCase := { facts := fun",
        "      | .isNewspaperProprietor => true",
        "      | .defamatoryMatterInsertedAndPublishedInNewspaper => true",
        "      | .proprietorProvesInsertedWithoutKnowledge => k",
        "      | .proprietorProvesInsertedWithoutNegligence => n",
        "      | _ => false }",
        "    evalRuleCcDlCond rule_CC_303_1 (mk true false) = true ∧",
        "    evalRuleCcDlCond rule_CC_303_1 (mk false true) = true ∧",
        "    evalRuleCcDlCond rule_CC_303_1 (mk true true) = false := by decide",
        "",
        "theorem s304_2_periodical_gate :",
        "    let mk (p : Bool) : CcDlCase := { facts := fun",
        "      | .servantInCourseOfEmploymentSellsNonNewspaperItem => true",
        "      | .itemIsPeriodical => p",
        "      | .provedEmployerAuthorizedSaleKnowingHabituallyContained => true",
        "      | _ => false }",
        "    evalRuleCcDlCond rule_CC_304_2 (mk false) = true ∧",
        "    evalRuleCcDlCond rule_CC_304_2 (mk true) = false := by decide",
        "",
        "theorem s307_1_and_s307_2_disjoint :",
        "    ∀ c : CcDlCase, ¬(evalRuleCcDlCond rule_CC_307_1 c = true ∧ evalRuleCcDlCond rule_CC_307_2 c = true) := by",
        "  intro c",
        "  dsimp only [evalRuleCcDlCond, rule_CC_307_1, rule_CC_307_2, evalCcDlCond]",
        "  cases c.facts .publishesInGoodFaith <;>",
        "    cases c.facts .forInformationOfPublic <;>",
        "    cases c.facts .fairReportOfParliamentaryOrPublicCourtProceedings <;>",
        "    cases c.facts .fairCommentOnParliamentaryOrPublicCourtProceedings <;>",
        "    cases c.facts .publishesReportOfParliamentaryMarriageOrDivorceEvidence <;>",
        "    cases c.facts .hasAuthorityOrLeaveOfHouse <;>",
        "    cases c.facts .contraryToRuleOrderOrPracticeOfHouse <;>",
        "    cases c.facts .noOtherGroundForLibel <;> decide",
        "",
        "theorem s314_truth_overrides_ill_will :",
        "    let mk (isTrue illWill : Bool) : CcDlCase := { facts := fun",
        "      | .publishesToAnotherForPurposeOfGivingInfo => true",
        "      | .recipientHasInterestInKnowingTruth => true",
        "      | .giversConductReasonableInCircumstances => true",
        "      | .relevantToSubjectMatter => true",
        "      | .matterIsTrue => isTrue",
        "      | .hasIllWillToPersonDefamed => illWill",
        "      | .believesMatterIsTrue => true",
        "      | .beliefOfTruthOnReasonableGrounds => true",
        "      | .noOtherGroundForLibel => true",
        "      | _ => false }",
        "    evalRuleCcDlCond rule_CC_314 (mk true true) = true ∧",
        "    evalRuleCcDlCond rule_CC_314 (mk false true) = false ∧",
        "    evalRuleCcDlCond rule_CC_314 (mk false false) = true := by decide",
        "",
        "theorem s316_2_implies_s316_1 :",
        "    ∀ c : CcDlCase, evalRuleCcDlCond rule_CC_316_2 c = true → evalRuleCcDlCond rule_CC_316_1 c = true := by",
        "  intro c",
        "  dsimp only [evalRuleCcDlCond, rule_CC_316_2, rule_CC_316_1, evalCcDlCond]",
        "  cases c.facts .accusedAllegedToHavePublishedDefamatoryLibel <;>",
        "    cases c.facts .courtSatisfiedMatterInLegislaturePaper <;> decide",
        "",
        "theorem s317_jury_iff_judge :",
        "    ∀ c : CcDlCase, evalRuleCcDlCond rule_CC_317_JURY c = evalRuleCcDlCond rule_CC_317_JUDGE c := by",
        "  intro c",
        "  rfl",
        "",
    ])
    lines.append("end CaLaw.Rules.DefamatoryLibel")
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
            # Every recorded amount is a whole number. Its label ends with the
            # unit as the statute prints it, after the last comma (for
            # example "..., years"), and the number followed by that unit
            # must appear verbatim in the rule's quote, in figures or, where
            # the statute spells it out ("five years"), in words.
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
        f"{CHAPTER} cc-defamatory-libel: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered DefamatoryLibel.lean"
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
