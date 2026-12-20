#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual EN/FR second reading)
"""Rules block cc-records-production: Criminal Code (C-46), Part VIII,
ss. 278.1 to 278.28 (definitions of record and therapeutic record in s. 278.1;
third-party records production regime in ss. 278.11 to 278.19; prosecutor-
possessed records production regime in ss. 278.2 to 278.28).

Split from cc-sexual-evidence-records per Steward's decision on claim issue
#1014 (Part 2 of 3: ss. 278.1 to 278.28; Part 1 cc-sexual-activity-evidence
merged in PR #1100; Part 3 cc-records-admissibility follows).
Parent statement hash: stmt-3190601e. Sub-block hash: stmt-435b6c42.
Claim issue: #1014.

No provision in ss. 278.1 to 278.28 computes a numeric amount from inputs;
no rule carries a typed formula and no worked fact patterns are owed.
Statutory day deadlines (60 days advance service in ss. 278.12(5) and
278.21(5)) are recorded in `amounts`. Prose conditions in `conditions` are
recorded as marked debt under Design Plan v2.

Marked gaps (definition closure):
  - Encoded in-block (3): record (s. 278.1), therapeutic record (s. 278.1),
    third party (s. 278.11(2)).
  - Named external gaps: complainant (s. 2), prosecutor (s. 2), judge /
    provincial court judge / justice (s. 2), counsel (s. 2), Part XXII
    subpoena Form 16.1, summary conviction penalty (s. 787(1)), appeal rights
    (ss. 675, 676), referenced predicate sexual offences (ss. 151-173, 213,
    271-273, 279.01-279.03, 286.1-286.3), and accused-possessed records
    admissibility (ss. 278.29-278.38, in sibling block cc-records-admissibility).

Run: python3 tools/rules_cc-records-production.py
Then: lake build CaLaw.Rules.RecordsProduction
"""

import html
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "results", "structure-cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "RecordsProduction.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-records-production-rules.json")

CHAPTER = "C-46"
BLOCK = "cc-records-production"
NAMESPACE = "CaLaw.Rules.RecordsProduction"

KINDS = {
    "duty", "power", "permission", "prohibition",
    "definition", "exemption", "penalty", "applicationGate", "saving",
}
OKINDS = {"notwithstanding", "subjectTo", "exception", "deeming", "forGreaterCertainty"}


def norm_text(s):
    return re.sub(
        r"\s+", " ",
        html.unescape(s)
        .replace("\u2019", "'").replace("\u2018", "'")
        .replace("\u201c", '"').replace("\u201d", '"')
        .replace("\u00a0", " "),
    ).strip()


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return norm_text(s)


def section_texts(xml_path):
    text = open(xml_path, encoding="utf-8", errors="replace").read()
    body = text.split("<Body", 1)[1].split("</Body>", 1)[0]
    out = {}
    for m in re.finditer(r"<Section\b[^>]*>(.*?)</Section>", body, re.S):
        inner = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", inner)
        if not lm:
            continue
        label = lm.group(1).strip()
        if label not in out:
            out[label] = strip_tags(inner)
    return out


def load_section_labels(xml_path):
    if os.path.exists(CACHE):
        cache = json.load(open(CACHE, encoding="utf-8"))
        for a in cache.get("en-acts", []):
            if a.get("chapter") == CHAPTER:
                return [s["label"] for s in a["sections"] if s.get("ctx") == "body"]
    return list(section_texts(xml_path).keys())


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def lean_name(rid):
    return "r_" + re.sub(r"[^A-Za-z0-9_]", "_", rid)


def R(rid, prov, sec, kind, actor, stmt, quote, conds=None, overrides=None, amounts=None, def_links=None):
    return {
        "id": rid,
        "provision": prov,
        "section": sec,
        "kind": kind,
        "actor": actor,
        "statement": stmt,
        "conditions": conds or [],
        "overrides": overrides or [],
        "quote": quote,
        "formula": None,
        "amounts": amounts or [],
        "defLinks": def_links or [],
    }


def O(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


REC_LINKS = ["CC-278.1-REC", "CC-278.1-TREC"]

DATA = [
    # --- s. 278.1: Definitions ---
    R(
        "CC-278.1-REC", "278.1", "278.1", "definition", "the Act",
        "Defines 'record' for ss. 278.11 to 278.36 as any form of record containing personal information for which there is a reasonable expectation of privacy (including medical, education, employment, child welfare, adoption, social services records, personal journals and diaries, and records protected by federal or provincial legislation), excluding records made by persons responsible for the investigation or prosecution of the offence.",
        "record means any form of record that contains personal information for which there is a reasonable expectation of privacy and includes medical, education, employment, child welfare, adoption and social services records, personal journals and diaries, and any record containing personal information the production or disclosure of which is protected by any other Act of Parliament or a provincial legislature, but does not include records made by persons responsible for the investigation or prosecution of the offence.",
    ),
    R(
        "CC-278.1-TREC", "278.1", "278.1", "definition", "the Act",
        "Defines 'therapeutic record' for ss. 278.11 to 278.36 as any form of record, regardless of its contents, produced in the course of psychiatric treatment or any therapy or counselling provided by a health care professional entitled under provincial or foreign law to provide it.",
        "therapeutic record means any form of record, regardless of its contents, that was produced in the course of psychiatric treatment or any therapy or counselling provided by a health care professional who is entitled under the laws of a province or of a foreign state to provide the treatment, therapy or counselling.",
    ),

    # --- s. 278.11: Third-party records production bar & definition ---
    R(
        "CC-278.11-1", "278.11(1)", "278.11", "prohibition", "a third party",
        "Except in accordance with ss. 278.12 to 278.19, no record or therapeutic record relating to a complainant or witness in the possession or control of a third party shall be produced to an accused in proceedings for listed sexual offences (or historical equivalents).",
        "Except in accordance with sections 278.12 to 278.19, no record or therapeutic record relating to a complainant or a witness that is in the possession or control of a third party shall be produced to an accused in any proceedings in respect of any of the following offences",
        conds=[
            "The proceedings are in respect of a listed sexual offence under paragraph 278.11(1)(a) or a historical equivalent under paragraph 278.11(1)(b), or two or more offences at least one of which is such an offence",
            "The record or therapeutic record relates to a complainant or a witness and is in the possession or control of a third party",
        ],
        overrides=[
            O("exception", "278.12 to 278.19", "Except in accordance with sections 278.12 to 278.19", "Range target spans ss. 278.12 to 278.19 (encoded in this block); marked targetEncoded=false because overridesResolve checks single-provision targets."),
        ],
        def_links=["CC-278.1-REC", "CC-278.1-TREC", "CC-278.11-2"],
    ),
    R(
        "CC-278.11-2", "278.11(2)", "278.11", "definition", "the Act",
        "Defines 'third party' in s. 278.11(1) as a person other than the prosecutor or the accused.",
        "In subsection (1), third party means a person other than the prosecutor or the accused.",
    ),

    # --- s. 278.12: Application for third-party production ---
    R(
        "CC-278.12-1", "278.12(1)", "278.12", "duty", "an accused",
        "An accused seeking production of a third-party record or therapeutic record under s. 278.11 must apply to the trial judge.",
        "An accused who seeks production of a record or therapeutic record referred to in section 278.11 must make an application for its production to the judge before whom the accused is to be, or is being, tried.",
        conds=["The accused seeks production of a record or therapeutic record referred to in section 278.11"],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.12-2", "278.12(2)", "278.12", "prohibition", "an accused",
        "For greater certainty, an application under s. 278.12(1) must not be made to a judge, provincial court judge, or justice presiding at any other proceedings, including a preliminary inquiry.",
        "For greater certainty, the application referred to in subsection (1) must not be made to a judge, provincial court judge or justice presiding at any other proceedings, including a preliminary inquiry.",
        overrides=[
            O("forGreaterCertainty", "278.12(1)", "For greater certainty, the application referred to in subsection (1) must not be made", "Clarifies that only the trial judge under s. 278.12(1) has jurisdiction."),
        ],
    ),
    R(
        "CC-278.12-3", "278.12(3)", "278.12", "duty", "an accused",
        "The application must be in writing and set out: (a) particulars identifying the record or therapeutic record and the holder's name; (b) for a record, grounds establishing likely relevance to a trial issue or witness competence; and (c) for a therapeutic record, grounds establishing it contains evidence that could raise a reasonable doubt as to guilt.",
        "The application must be made in writing and must set out (a) particulars identifying the record or the therapeutic record that the accused seeks to have produced and the name of the person who has possession or control of it;",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.12-4", "278.12(4)", "278.12", "applicationGate", "the Act",
        "Any one or more of the 11 listed assertions in paragraphs (a) to (k) (existence of record, therapy received, relation to incident, prior inconsistent statement, credibility, reliability based merely on therapy, other sexual abuse allegations, sexual activity, recent complaint, sexual reputation, or temporal proximity) are not sufficient on their own to meet the likely-relevance or reasonable-doubt thresholds.",
        "Any one or more of the following assertions by the accused are not sufficient on their own to establish that the record is likely relevant to an issue at trial or to the competence of a witness to testify or that the therapeutic record contains evidence that could raise a reasonable doubt as to the accused's guilt:",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.12-5", "278.12(5)", "278.12", "duty", "the accused",
        "The accused shall serve the application on the prosecutor, record holder, complainant or witness, and any other known person to whom the record relates at least 60 days before the s. 278.13(1) hearing (or shorter interval allowed by the judge in the interests of justice), and simultaneously serve a Part XXII Form 16.1 subpoena on the record holder.",
        "The accused shall serve the application on the prosecutor, on the person who has possession or control of the record or therapeutic record, on the complainant or witness, as the case may be, and on any other person to whom, to the knowledge of the accused, the record or therapeutic record relates, at least 60 days before the hearing referred to in subsection 278.13(1) or within any shorter interval that the judge may allow in the interests of justice.",
        amounts=[("advance service period, days", 60, 1)],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.12-6", "278.12(6)", "278.12", "power", "the judge",
        "The judge may at any time order that the application be served on any person to whom the judge considers the record or therapeutic record may relate.",
        "The judge may at any time order that the application be served on any person to whom the judge considers the record or therapeutic record may relate.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.12-7", "278.12(7)", "278.12", "applicationGate", "the Act",
        "The service requirement under s. 278.12(5) is not fulfilled if the accused personally serves the application or a subpoena on the complainant.",
        "The service requirement on the accused in subsection (5) is not fulfilled if the accused personally serves the application or a subpoena on the complainant.",
        conds=["The accused personally serves the application or a subpoena on the complainant"],
    ),

    # --- s. 278.13: In camera hearing (third-party) ---
    R(
        "CC-278.13-1", "278.13(1)", "278.13", "duty", "the judge",
        "The judge shall hold an in camera hearing to determine whether to order the record holder to produce the record or therapeutic record to the court for judicial review.",
        "The judge shall hold a hearing in camera to determine whether to order the person who has possession or control of the record or therapeutic record to produce it to the court for review by the judge.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.13-2", "278.13(2)", "278.13", "permission", "record holder, complainant, witness, or related person",
        "The record holder, complainant or witness, and any other person to whom the record relates may appear and make submissions at the hearing, and are not compellable as witnesses at the hearing.",
        "The person who has possession or control of the record or therapeutic record, the complainant or witness, as the case may be, and any other person to whom the record or therapeutic record relates may appear and make submissions at the hearing, but they are not compellable as witnesses at the hearing.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.13-3", "278.13(3)", "278.13", "duty", "the judge",
        "The judge shall, as soon as feasible, inform any person referred to in s. 278.13(2) who participates in the hearing of their right to be represented by counsel.",
        "The judge shall, as soon as feasible, inform any person referred to in subsection (2) who participates in the hearing of their right to be represented by counsel.",
        conds=["The person referred to in subsection 278.13(2) participates in the hearing"],
    ),
    R(
        "CC-278.13-4", "278.13(4)", "278.13", "prohibition", "the judge",
        "An order for costs must not be made against a person referred to in s. 278.13(2) in respect of their participation in the hearing.",
        "An order for costs must not be made against a person referred to in subsection (2) in respect of their participation in the hearing.",
    ),

    # --- s. 278.14: Order for production to judge (third-party) ---
    R(
        "CC-278.14-1", "278.14(1)", "278.14", "power", "the judge",
        "After the s. 278.13 hearing, the judge may order the holder to produce all or part of the record or therapeutic record to the court for review if satisfied that (a) the application complied with ss. 278.12(2) to (6), (b) likely relevance (for a record) or evidence that could raise a reasonable doubt (for a therapeutic record) is established, and (c) production is necessary in the interests of justice.",
        "The judge may order the person who has possession or control of the record or therapeutic record to produce it, or any part of it, to the court for review by the judge if, after the hearing referred to in section 278.13, the judge is satisfied that",
        conds=[
            "The hearing under section 278.13 has been held",
            "The application was made in accordance with subsections 278.12(2) to (6)",
            "The accused established likely relevance (for a record) or evidence that could raise a reasonable doubt as to guilt (for a therapeutic record)",
            "Production of all or part of the record or therapeutic record is necessary in the interests of justice",
        ],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.14-2", "278.14(2)", "278.14", "duty", "the judge",
        "In deciding whether to order production for review, the judge shall weigh salutary and deleterious effects on the accused's right to full answer and defence and on the privacy, personal security, and equality rights of the complainant, witness, or related persons, taking into account the 8 factors in paragraphs (a) to (h).",
        "In determining whether to order the production of the record or therapeutic record, or part of it, for review, the judge shall consider the salutary and deleterious effects of the determination on the accused's right to make a full answer and defence and on the right to privacy, personal security and equality of the complainant or witness, as the case may be, and of any other person to whom the record or therapeutic record relates.",
        def_links=REC_LINKS,
    ),

    # --- s. 278.15: Review by judge (third-party) ---
    R(
        "CC-278.15-1", "278.15(1)", "278.15", "duty", "the judge",
        "If production for review is ordered, the judge shall review the record or therapeutic record (or part) in the absence of the parties to determine whether it should be produced to the accused.",
        "If the judge has ordered the production of the record or therapeutic record, or part of it, for review, the judge shall review it, or the part of it, in the absence of the parties in order to determine whether the record or therapeutic record, or the part, should be produced to the accused.",
        conds=["The judge has ordered production of the record or therapeutic record, or part of it, for review"],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.15-2", "278.15(2)", "278.15", "power", "the judge",
        "The judge may hold an in camera hearing if the judge considers that it will assist in making the determination under s. 278.15(1).",
        "The judge may hold a hearing in camera if the judge considers that it will assist in making the determination.",
        conds=["The judge considers that an in camera hearing will assist in making the determination"],
    ),
    R(
        "CC-278.15-3", "278.15(3)", "278.15", "applicationGate", "the Act",
        "Subsections 278.13(2) to (4) (standing, non-compellability, right to counsel notice, and bar on costs) apply to a hearing under s. 278.15(2).",
        "Subsections 278.13(2) to (4) apply in the case of a hearing under subsection (2).",
    ),

    # --- s. 278.16: Order for production to accused (third-party) ---
    R(
        "CC-278.16-1", "278.16(1)", "278.16", "power", "the judge",
        "If satisfied that a record (or part) is likely relevant to a trial issue or witness competence and its production is necessary in the interests of justice, the judge may order it produced to the accused, subject to any conditions imposed under s. 278.16(4).",
        "If the judge is satisfied that the record, or part of it, is likely relevant to an issue at trial or to the competence of a witness to testify and that its production is necessary in the interests of justice, the judge may order that the record, or the part, that is likely relevant be produced to the accused, subject to any conditions that may be imposed under subsection (4).",
        conds=[
            "The record, or part of it, is likely relevant to an issue at trial or to the competence of a witness to testify",
            "Its production is necessary in the interests of justice",
        ],
        overrides=[
            O("subjectTo", "278.16(4)", "subject to any conditions that may be imposed under subsection (4)"),
        ],
        def_links=["CC-278.1-REC"],
    ),
    R(
        "CC-278.16-2", "278.16(2)", "278.16", "power", "the judge",
        "If satisfied that a therapeutic record (or part) contains evidence likely to raise a reasonable doubt as to the accused's guilt and not available from any other source, the judge may order it produced to the accused, subject to any conditions imposed under s. 278.16(4).",
        "If the judge is satisfied that the therapeutic record, or part of it, contains evidence that is likely to raise a reasonable doubt as to the accused's guilt and that is not available from any other source, the judge may order that the therapeutic record, or the part, be produced to the accused, subject to any conditions that may be imposed under subsection (4).",
        conds=[
            "The therapeutic record, or part of it, contains evidence that is likely to raise a reasonable doubt as to the accused's guilt",
            "The evidence is not available from any other source",
        ],
        overrides=[
            O("subjectTo", "278.16(4)", "subject to any conditions that may be imposed under subsection (4)"),
        ],
        def_links=["CC-278.1-TREC"],
    ),
    R(
        "CC-278.16-3", "278.16(3)", "278.16", "duty", "the judge",
        "In deciding whether to order production to the accused, the judge shall weigh salutary and deleterious effects on full answer and defence and on privacy, personal security, and equality rights, and take into account the factors in ss. 278.14(2)(a) to (h).",
        "In determining whether to order the production of the record or therapeutic record, or part of it, to the accused, the judge shall consider the salutary and deleterious effects of the determination on the accused's right to make a full answer and defence and on the right to privacy, personal security and equality of the complainant or witness, as the case may be, and of any other person to whom the record or therapeutic record relates and, in particular, shall take the factors set out in paragraphs 278.14(2)(a) to (h) into account.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.16-4", "278.16(4)", "278.16", "power", "the judge",
        "When ordering production to the accused, the judge may impose conditions (including editing, copy instead of original, non-disclosure, viewing only at court offices, copy restrictions, and severing identifying details under paragraphs (a) to (f)) to protect the interests of justice and privacy, personal security, and equality interests.",
        "If the judge orders the production of the record or therapeutic record, or part of it, to the accused, the judge may impose conditions on the production to protect the interests of justice and, to the greatest extent possible, the privacy, personal security and equality interests of the complainant or witness, as the case may be, and of any other person to whom the record or therapeutic record relates",
        conds=["The judge orders production of the record or therapeutic record, or part of it, to the accused"],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.16-5", "278.16(5)", "278.16", "duty", "the judge",
        "When ordering production to the accused, the judge shall direct that a copy be provided to the prosecutor unless the judge determines it is not in the interests of justice to do so.",
        "If the judge orders the production of the record or therapeutic record, or part of it, to the accused, the judge shall direct that a copy of the record or therapeutic record, or the part, be provided to the prosecutor, unless the judge determines that it is not in the interests of justice to do so.",
        conds=[
            "The judge orders production of the record or therapeutic record, or part of it, to the accused",
            "The judge does not determine that providing a copy to the prosecutor is not in the interests of justice",
        ],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.16-6", "278.16(6)", "278.16", "prohibition", "any person",
        "A record or therapeutic record (or part) produced to the accused under an order under s. 278.16(1) must not be used in any other proceedings.",
        "The record or therapeutic record, or the part of it, that is produced to the accused under an order under subsection (1) must not be used in any other proceedings.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.16-7", "278.16(7)", "278.16", "duty", "the court",
        "If the judge refuses production to the accused, the record or therapeutic record (or part) must, unless a court orders otherwise, be kept in a sealed package by the court until the later of the end of the appeal period and completion of any appeal, and then returned to the person lawfully entitled to possession or control.",
        "If the judge refuses to order the production of the record or therapeutic record, or part of it, to the accused, the record or therapeutic record, or the part, must, unless a court orders otherwise, be kept in a sealed package by the court until the later of the end of the time for any appeal and the completion of any appeal in the proceedings against the accused, at which time the record or therapeutic record, or the part, must be returned to the person lawfully entitled to possession or control of it.",
        conds=[
            "The judge refuses to order production of the record or therapeutic record, or part of it, to the accused",
            "No court orders otherwise",
        ],
        def_links=REC_LINKS,
    ),

    # --- s. 278.17: Reasons for decision (third-party) ---
    R(
        "CC-278.17-1", "278.17(1)", "278.17", "duty", "the judge",
        "The judge shall provide reasons for ordering or refusing to order production of a record or therapeutic record (or part) under s. 278.14(1) or s. 278.16(1) or (2).",
        "The judge shall provide reasons for ordering or refusing to order the production of the record or therapeutic record, or part of it, under subsection 278.14(1) or 278.16(1) or (2).",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.17-2", "278.17(2)", "278.17", "duty", "the court",
        "Reasons provided under s. 278.17(1) must be entered in the record of the proceedings or, if the proceedings are not recorded, provided in writing.",
        "The reasons provided under subsection (1) must be entered in the record of the proceedings or, if the proceedings are not recorded, must be provided in writing.",
    ),

    # --- s. 278.18: Publication ban & offence (third-party) ---
    R(
        "CC-278.18-1", "278.18(1)", "278.18", "prohibition", "every person",
        "No person shall publish in any document, or broadcast or transmit in any way: (a) contents of a s. 278.12(1) application; (b) evidence, information, or submissions at a s. 278.13(1) or 278.15(2) hearing; or (c) the judge's determination under s. 278.14(1) or 278.16(1)/(2) and s. 278.17 reasons, unless the judge orders publication after considering interests of justice and privacy.",
        "No person shall publish in any document, or broadcast or transmit in any way, any of the following: (a) the contents of an application made under subsection 278.12(1);",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.18-1.1", "278.18(1.1)", "278.18", "exemption", "the Act",
        "The publication ban in s. 278.18(1) does not apply to disclosures: (a) in the course of the administration of justice not aimed at making the information known in the community; (b) by a complainant or witness about themselves without intentionally or recklessly identifying another protected person; or (c) by a complainant or witness not aimed at making the information known to the public (including to legal/health professionals or persons in a relationship of trust).",
        "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is",
        overrides=[
            O("exception", "278.18(1)", "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is"),
        ],
    ),
    R(
        "CC-278.18-2", "278.18(2)", "278.18", "penalty", "every person who contravenes subsection 278.18(1)",
        "Every person who contravenes the publication ban in s. 278.18(1) is guilty of an offence punishable on summary conviction.",
        "Every person who contravenes subsection (1) is guilty of an offence punishable on summary conviction.",
        conds=["The person contravenes subsection 278.18(1)"],
    ),

    # --- s. 278.19: Appeal (third-party) ---
    R(
        "CC-278.19", "278.19", "278.19", "definition", "the Act",
        "For the purposes of appeals under ss. 675 and 676, a determination to make or refuse a production order under s. 278.14(1) or s. 278.16(1) or (2) is deemed to be a question of law.",
        "For the purposes of sections 675 and 676, a determination to make or refuse to make an order under subsection 278.14(1) or 278.16(1) or (2) is deemed to be a question of law.",
        overrides=[
            O("deeming", "675 and 676", "is deemed to be a question of law", "Deems production determinations to be questions of law for appellate jurisdiction under ss. 675 and 676."),
        ],
    ),

    # --- s. 278.2: Prosecutor-possessed records bar, permitted production & notice ---
    R(
        "CC-278.2-1", "278.2(1)", "278.2", "prohibition", "the prosecutor",
        "Except in accordance with ss. 278.21 to 278.28, no record or therapeutic record relating to a complainant or witness in the possession or control of the prosecutor shall be produced to an accused in proceedings for listed sexual offences (or historical equivalents).",
        "Except in accordance with sections 278.21 to 278.28, no record or therapeutic record relating to a complainant or a witness that is in the possession or control of the prosecutor shall be produced to an accused in any proceedings in respect of any of the following offences",
        conds=[
            "The proceedings are in respect of a listed sexual offence under paragraph 278.2(1)(a) or a historical equivalent under paragraph 278.2(1)(b), or two or more offences at least one of which is such an offence",
            "The record or therapeutic record relates to a complainant or a witness and is in the possession or control of the prosecutor",
        ],
        overrides=[
            O("exception", "278.21 to 278.28", "Except in accordance with sections 278.21 to 278.28", "Range target spans ss. 278.21 to 278.28 (encoded in this block); marked targetEncoded=false because overridesResolve checks single-provision targets."),
        ],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.2-2", "278.2(2)", "278.2", "permission", "the prosecutor",
        "The prosecutor may produce to the accused: (a) a record (or part) the prosecutor intends to adduce or that directly relates to the subject-matter activity of the charge; (b) a record or therapeutic record (or part) if the complainant or witness agrees to disclosure; and (c) any communication between the accused and the complainant.",
        "The prosecutor may produce to the accused (a) a record or part of a record, if the prosecutor intends to adduce the record or part in court or if the record or part directly relates to the activity that forms the subject matter of the charge against the accused;",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.2-3", "278.2(3)", "278.2", "duty", "the prosecutor",
        "Subject to s. 278.2(2), if a record or therapeutic record to which s. 278.2 applies is in the prosecutor's possession or control, the prosecutor shall notify the accused of that fact without disclosing its contents.",
        "Subject to subsection (2), if a record or therapeutic record in respect of which this section applies is in the possession or control of the prosecutor, the prosecutor shall notify the accused that it is in the prosecutor's possession or control but, in doing so, the prosecutor shall not disclose its contents.",
        conds=["A record or therapeutic record to which section 278.2 applies is in the possession or control of the prosecutor"],
        overrides=[
            O("subjectTo", "278.2(2)", "Subject to subsection (2)"),
        ],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.2-4", "278.2(4)", "278.2", "saving", "the Act",
        "Production by the prosecutor under s. 278.2(2) does not affect the application of the admissibility regime in ss. 278.29 to 278.38 (encoded in sibling block cc-records-admissibility).",
        "Production under subsection (2) does not affect the application of sections 278.29 to 278.38.",
        overrides=[
            O("forGreaterCertainty", "278.29 to 278.38", "does not affect the application of sections 278.29 to 278.38", "Preserves the accused-possessed records admissibility regime (ss. 278.29 to 278.38, sibling block cc-records-admissibility)."),
        ],
    ),

    # --- s. 278.21: Application for prosecutor-possessed production ---
    R(
        "CC-278.21-1", "278.21(1)", "278.21", "duty", "an accused",
        "An accused seeking production of a prosecutor-possessed record or therapeutic record under s. 278.2(1) must apply to the trial judge.",
        "An accused who seeks production of a record or therapeutic record referred to in subsection 278.2(1) must make an application for its production to the judge before whom the accused is to be, or is being, tried.",
        conds=["The accused seeks production of a record or therapeutic record referred to in subsection 278.2(1)"],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.21-2", "278.21(2)", "278.21", "prohibition", "an accused",
        "For greater certainty, an application under s. 278.21(1) must not be made to a judge, provincial court judge, or justice presiding at any other proceedings, including a preliminary inquiry.",
        "For greater certainty, the application referred to in subsection (1) must not be made to a judge, provincial court judge or justice presiding at any other proceedings, including a preliminary inquiry.",
        overrides=[
            O("forGreaterCertainty", "278.21(1)", "For greater certainty, the application referred to in subsection (1) must not be made", "Clarifies that only the trial judge under s. 278.21(1) has jurisdiction."),
        ],
    ),
    R(
        "CC-278.21-3", "278.21(3)", "278.21", "duty", "an accused",
        "The application must be in writing and set out: (a) particulars identifying the record or therapeutic record; (b) for a record, grounds establishing likely relevance to a trial issue or witness competence; and (c) for a therapeutic record, grounds establishing it contains evidence that could raise a reasonable doubt as to guilt.",
        "The application must be made in writing and must set out (a) particulars identifying the record or the therapeutic record that the accused seeks to have produced;",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.21-4", "278.21(4)", "278.21", "applicationGate", "the Act",
        "Any one or more of the 11 listed assertions in paragraphs (a) to (k) are not sufficient on their own to establish that the record is likely relevant or that the therapeutic record contains evidence that could raise a reasonable doubt as to guilt.",
        "Any one or more of the following assertions by the accused are not sufficient on their own to establish that the record is likely relevant to an issue at trial or to the competence of a witness to testify or that the therapeutic record contains evidence that could raise a reasonable doubt as to the accused's guilt:",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.21-5", "278.21(5)", "278.21", "duty", "the accused",
        "The accused shall serve the application on the prosecutor, complainant or witness, and any other known person to whom the record relates at least 60 days before the s. 278.22(1) hearing or within any shorter interval the judge allows in the interests of justice.",
        "The accused shall serve the application on the prosecutor, on the complainant or witness, as the case may be, and on any other person to whom, to the knowledge of the accused, the record or therapeutic record relates, at least 60 days before the hearing referred to in subsection 278.22(1) or within any shorter interval that the judge may allow in the interests of justice.",
        amounts=[("advance service period, days", 60, 1)],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.21-6", "278.21(6)", "278.21", "power", "the judge",
        "The judge may at any time order that the application be served on any person to whom the judge considers the record or therapeutic record may relate.",
        "The judge may at any time order that the application be served on any person to whom the judge considers the record or therapeutic record may relate.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.21-7", "278.21(7)", "278.21", "applicationGate", "the Act",
        "The service requirement under s. 278.21(5) is not fulfilled if the accused personally serves the application on the complainant.",
        "The service requirement on the accused in subsection (5) is not fulfilled if the accused personally serves the application the complainant.",
        conds=["The accused personally serves the application on the complainant"],
    ),

    # --- s. 278.22: In camera hearing (prosecutor-possessed) ---
    R(
        "CC-278.22-1", "278.22(1)", "278.22", "duty", "the judge",
        "The judge shall hold an in camera hearing to determine whether to order the prosecutor to produce the record or therapeutic record to the court for review by the judge.",
        "The judge shall hold a hearing in camera to determine whether to order the prosecutor to produce the record or therapeutic record to the court for review by the judge.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.22-2", "278.22(2)", "278.22", "permission", "complainant, witness, or related person",
        "The complainant or witness and any other person to whom the record relates may appear and make submissions at the hearing, and are not compellable as witnesses at the hearing.",
        "The complainant or witness, as the case may be, and any other person to whom the record or therapeutic record relates may appear and make submissions at the hearing, but they are not compellable as witnesses at the hearing.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.22-3", "278.22(3)", "278.22", "duty", "the judge",
        "The judge shall, as soon as feasible, inform any person referred to in s. 278.22(2) who participates in the hearing of their right to be represented by counsel.",
        "The judge shall, as soon as feasible, inform any person referred to in subsection (2) who participates in the hearing of their right to be represented by counsel.",
        conds=["The person referred to in subsection 278.22(2) participates in the hearing"],
    ),
    R(
        "CC-278.22-4", "278.22(4)", "278.22", "prohibition", "the judge",
        "An order for costs must not be made against a person referred to in s. 278.22(2) in respect of their participation in the hearing.",
        "An order for costs must not be made against a person referred to in subsection (2) in respect of their participation in the hearing.",
    ),

    # --- s. 278.23: Order for production to judge (prosecutor-possessed) ---
    R(
        "CC-278.23-1", "278.23(1)", "278.23", "power", "the judge",
        "After the s. 278.22 hearing, the judge may order the prosecutor to produce all or part of the record or therapeutic record to the court for review if satisfied that (a) the application complied with ss. 278.21(2) to (6), (b) likely relevance (for a record) or evidence that could raise a reasonable doubt (for a therapeutic record) is established, and (c) production is necessary in the interests of justice.",
        "The judge may order the prosecutor to produce the record or therapeutic record, or any part of it, to the court for review by the judge if, after the hearing referred to in section 278.22, the judge is satisfied that",
        conds=[
            "The hearing under section 278.22 has been held",
            "The application was made in accordance with subsections 278.21(2) to (6)",
            "The accused established likely relevance (for a record) or evidence that could raise a reasonable doubt as to guilt (for a therapeutic record)",
            "Production of all or part of the record or therapeutic record is necessary in the interests of justice",
        ],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.23-2", "278.23(2)", "278.23", "duty", "the judge",
        "In deciding whether to order production for review, the judge shall weigh salutary and deleterious effects on full answer and defence and on privacy, personal security, and equality rights, taking into account the 8 factors in paragraphs (a) to (h).",
        "In determining whether to order the production of the record or therapeutic record, or part of it, for review, the judge shall consider the salutary and deleterious effects of the determination on the accused's right to make a full answer and defence and on the right to privacy, personal security and equality of the complainant or witness, as the case may be, and of any other person to whom the record or therapeutic record relates.",
        def_links=REC_LINKS,
    ),

    # --- s. 278.24: Review by judge (prosecutor-possessed) ---
    R(
        "CC-278.24-1", "278.24(1)", "278.24", "duty", "the judge",
        "If production for review is ordered, the judge shall review the record or therapeutic record (or part) in the absence of the parties to determine whether it should be produced to the accused.",
        "If the judge has ordered the production of the record or therapeutic record, or part of it, for review, the judge shall review it, or the part of it, in the absence of the parties in order to determine whether it, or the part, should be produced to the accused.",
        conds=["The judge has ordered production of the record or therapeutic record, or part of it, for review"],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.24-2", "278.24(2)", "278.24", "power", "the judge",
        "The judge may hold an in camera hearing if the judge considers that it will assist in making the determination under s. 278.24(1).",
        "The judge may hold a hearing in camera if the judge considers that it will assist in making the determination.",
        conds=["The judge considers that an in camera hearing will assist in making the determination"],
    ),
    R(
        "CC-278.24-3", "278.24(3)", "278.24", "applicationGate", "the Act",
        "Subsections 278.22(2) to (4) (standing, non-compellability, right to counsel notice, and bar on costs) apply to a hearing under s. 278.24(2).",
        "Subsections 278.22(2) to (4) apply in the case of a hearing under subsection (2).",
    ),

    # --- s. 278.25: Order for production to accused (prosecutor-possessed) ---
    R(
        "CC-278.25-1", "278.25(1)", "278.25", "power", "the judge",
        "If satisfied that a record (or part) is likely relevant to a trial issue or witness competence and its production is necessary in the interests of justice, the judge may order it produced to the accused, subject to any conditions imposed under s. 278.25(4).",
        "If the judge is satisfied that the record, or part of it, is likely relevant to an issue at trial or to the competence of a witness to testify and its production is necessary in the interests of justice, the judge may order that the record, or the part, that is likely relevant be produced to the accused, subject to any conditions that may be imposed under subsection (4).",
        conds=[
            "The record, or part of it, is likely relevant to an issue at trial or to the competence of a witness to testify",
            "Its production is necessary in the interests of justice",
        ],
        overrides=[
            O("subjectTo", "278.25(4)", "subject to any conditions that may be imposed under subsection (4)"),
        ],
        def_links=["CC-278.1-REC"],
    ),
    R(
        "CC-278.25-2", "278.25(2)", "278.25", "power", "the judge",
        "If satisfied that a therapeutic record (or part) contains evidence likely to raise a reasonable doubt as to the accused's guilt and not available from any other source, the judge may order it produced to the accused, subject to any conditions imposed under s. 278.25(4).",
        "If the judge is satisfied that the therapeutic record, or part of it, contains evidence that is likely to raise a reasonable doubt as to the accused's guilt and that is not available from any other source, the judge may order that the therapeutic record, or the part, be produced to the accused, subject to any conditions that may be imposed under subsection (4).",
        conds=[
            "The therapeutic record, or part of it, contains evidence that is likely to raise a reasonable doubt as to the accused's guilt",
            "The evidence is not available from any other source",
        ],
        overrides=[
            O("subjectTo", "278.25(4)", "subject to any conditions that may be imposed under subsection (4)"),
        ],
        def_links=["CC-278.1-TREC"],
    ),
    R(
        "CC-278.25-3", "278.25(3)", "278.25", "duty", "the judge",
        "In deciding whether to order production to the accused, the judge shall weigh salutary and deleterious effects on full answer and defence and on privacy, personal security, and equality rights, and take into account the factors in ss. 278.23(2)(a) to (h).",
        "In determining whether to order the production of the record or therapeutic record, or part of it, to the accused, the judge shall consider the salutary and deleterious effects of the determination on the accused's right to make a full answer and defence and on the right to privacy, personal security and equality of the complainant or witness, as the case may be, and of any other person to whom the record or therapeutic record relates and, in particular, shall take the factors set out in paragraphs 278.23(2)(a) to (h) into account.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.25-4", "278.25(4)", "278.25", "power", "the judge",
        "When ordering production to the accused, the judge may impose conditions (including editing, copy instead of original, non-disclosure, viewing only at court offices, copy restrictions, and severing identifying details under paragraphs (a) to (f)) to protect the interests of justice and privacy, personal security, and equality interests.",
        "If the judge orders the production of the record or therapeutic record, or part of it, to the accused, the judge may impose conditions on the production to protect the interests of justice and, to the greatest extent possible, the privacy, personal security and equality interests of the complainant or witness, as the case may be, and of any other person to whom the record or therapeutic record relates",
        conds=["The judge orders production of the record or therapeutic record, or part of it, to the accused"],
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.25-5", "278.25(5)", "278.25", "prohibition", "any person",
        "A record or therapeutic record (or part) produced to the accused under an order under s. 278.25(1) must not be used in any other proceedings.",
        "The record or therapeutic record, or the part of it, that is produced to the accused under an order under subsection (1) must not be used in any other proceedings.",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.25-6", "278.25(6)", "278.25", "duty", "the court",
        "If the judge refuses production to the accused, the record or therapeutic record (or part) must, unless a court orders otherwise, be kept in a sealed package by the court until the later of the end of the appeal period and completion of any appeal, and then returned to the prosecutor or the person lawfully entitled to possession or control.",
        "If the judge refuses to order the production of the record or therapeutic record, or part of it, to the accused, the record or therapeutic record, or the part, must, unless a court orders otherwise, be kept in a sealed package by the court until the later of the end of the time for any appeal and the completion of any appeal in the proceedings against the accused, at which time the record or therapeutic record, or the part, must be returned to the prosecutor or the person lawfully entitled to possession or control of it.",
        conds=[
            "The judge refuses to order production of the record or therapeutic record, or part of it, to the accused",
            "No court orders otherwise",
        ],
        def_links=REC_LINKS,
    ),

    # --- s. 278.26: Reasons for decision (prosecutor-possessed) ---
    R(
        "CC-278.26-1", "278.26(1)", "278.26", "duty", "the judge",
        "The judge shall provide reasons for ordering or refusing to order production of a record or therapeutic record (or part) under s. 278.23(1) or s. 278.25(1) or (2).",
        "The judge shall provide reasons for ordering or refusing to order the production of the record or therapeutic record, or part of it, under subsection 278.23(1) or 278.25(1) or (2).",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.26-2", "278.26(2)", "278.26", "duty", "the court",
        "Reasons provided under s. 278.26(1) must be entered in the record of the proceedings or, if the proceedings are not recorded, provided in writing.",
        "The reasons provided under subsection (1) must be entered in the record of the proceedings or, if the proceedings are not recorded, they must be provided in writing.",
    ),

    # --- s. 278.27: Publication ban & offence (prosecutor-possessed) ---
    R(
        "CC-278.27-1", "278.27(1)", "278.27", "prohibition", "every person",
        "No person shall publish in any document, or broadcast or transmit in any way: (a) contents of a s. 278.21(1) application; (b) evidence, information, or submissions at a s. 278.22(1) or 278.24(2) hearing; or (c) the judge's determination under s. 278.23(1) or 278.25(1)/(2) and s. 278.26 reasons, unless the judge orders publication after considering interests of justice and privacy.",
        "No person shall publish in any document, or broadcast or transmit in any way, any of the following: (a) the contents of an application made under subsection 278.21(1);",
        def_links=REC_LINKS,
    ),
    R(
        "CC-278.27-1.1", "278.27(1.1)", "278.27", "exemption", "the Act",
        "The publication ban in s. 278.27(1) does not apply to disclosures: (a) in the course of the administration of justice not aimed at making the information known in the community; (b) by a complainant or witness about themselves without intentionally or recklessly identifying another protected person; or (c) by a complainant or witness not aimed at making the information known to the public (including to legal/health professionals or persons in a relationship of trust).",
        "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is",
        overrides=[
            O("exception", "278.27(1)", "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is"),
        ],
    ),
    R(
        "CC-278.27-2", "278.27(2)", "278.27", "penalty", "every person who contravenes subsection 278.27(1)",
        "Every person who contravenes the publication ban in s. 278.27(1) is guilty of an offence punishable on summary conviction.",
        "Every person who contravenes subsection (1) is guilty of an offence punishable on summary conviction.",
        conds=["The person contravenes subsection 278.27(1)"],
    ),

    # --- s. 278.28: Appeal (prosecutor-possessed) ---
    R(
        "CC-278.28", "278.28", "278.28", "definition", "the Act",
        "For the purposes of appeals under ss. 675 and 676, a determination to make or refuse a production order under s. 278.23(1) or s. 278.25(1) or (2) is deemed to be a question of law.",
        "For the purposes of sections 675 and 676, a determination to make or refuse to make an order under subsection 278.23(1) or 278.25(1) or (2) is deemed to be a question of law.",
        overrides=[
            O("deeming", "675 and 676", "is deemed to be a question of law", "Deems production determinations to be questions of law for appellate jurisdiction under ss. 675 and 676."),
        ],
    ),
]

COMBOS = [
    ("CC-278.12-2", "278.12(1)", "forGreaterCertainty"),
    ("CC-278.16-1", "278.16(4)", "subjectTo"),
    ("CC-278.16-2", "278.16(4)", "subjectTo"),
    ("CC-278.18-1.1", "278.18(1)", "exception"),
    ("CC-278.2-3", "278.2(2)", "subjectTo"),
    ("CC-278.21-2", "278.21(1)", "forGreaterCertainty"),
    ("CC-278.25-1", "278.25(4)", "subjectTo"),
    ("CC-278.25-2", "278.25(4)", "subjectTo"),
    ("CC-278.27-1.1", "278.27(1)", "exception"),
]


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Criminal Code (C-46): rules block cc-records-production,",
        "-- Part VIII, ss. 278.1 to 278.28: definitions, third-party records production,",
        "-- and prosecutor-possessed records production.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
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
        name = lean_name(r["id"])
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
                    f"note := {lean_str(o['note'])} }},")
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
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
        "theorem golden_rule_count : rules.length = 65 := by decide",
        "",
    ]
    for i, (rid, target, kind) in enumerate(combos):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide")
    lines += ["", f"end {NAMESPACE}", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    xml_path = os.path.join(XML_DIR, "eng", "acts", f"{CHAPTER}.xml")
    labels = load_section_labels(xml_path)
    texts = section_texts(xml_path)
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"]
                or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or norm_text(r["quote"]) not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if norm_text(o["words"]) not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming"
                                  and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(
                o["target"] == target and o["kind"] == kind
                for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    os.makedirs(os.path.dirname(JSON_OUT), exist_ok=True)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    total_links = sum(len(r["defLinks"]) for r in rules)
    n_conds = sum(len(r["conditions"]) for r in rules)
    kinds = Counter(r["kind"] for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules "
        f"({len(definition_ids)} definitions; kinds: "
        f"{dict(sorted(kinds.items()))}), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_conds} prose conditions, {len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
