#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual EN/FR second reading)
"""Rules block cc-records-admissibility: Criminal Code (C-46), Part VIII,
ss. 278.29 to 278.98 (accused-possessed records admissibility bar and
factors in s. 278.29, application and hearing in ss. 278.3-278.31,
publication bans, jury instructions, and appeals in ss. 278.32-278.34,
joint admissibility application without hearing and companion rules in
ss. 278.35-278.38, and mandatory judge-alone reasons in s. 278.98;
ss. 278.4 to 278.97 repealed by 2026, c. 19, s. 34).

Split from cc-sexual-evidence-records per Steward's decision on claim issue
#1014 (Part 3 of 3: ss. 278.29 to 278.98; Part 1 cc-sexual-activity-evidence
merged in PR #1100; Part 2 cc-records-production in PR #1182).
Parent statement hash: stmt-3190601e. Sub-block hash: stmt-45969c4e.
Claim issue: #1014 (Closes #1014).

Repealed sections omitted: ss. 278.4, 278.5, 278.6, 278.7, 278.8, 278.9,
278.91, 278.92, 278.93, 278.94, 278.95, 278.96, and 278.97 (all repealed,
2026, c. 19, s. 34).

No provision in ss. 278.29 to 278.98 computes a numeric amount from inputs;
no rule carries a typed formula and no worked fact patterns are owed.
Statutory day deadlines (60 days advance notice/filing in ss. 278.3(5) and
278.35(3); 30 days determination deadline in s. 278.35(4)) are recorded in
`amounts`. Prose conditions in `conditions` are recorded as marked debt
under Design Plan v2.

Marked gaps (definition closure):
  - Definitions `record` and `therapeutic record` (s. 278.1) are encoded in
    sibling block cc-records-production and reused here by reference.
  - Named external gaps: complainant (s. 2), prosecutor (s. 2), judge /
    provincial court judge / justice (s. 2), counsel (s. 2), s. 276 sexual
    activity admissibility (encoded in sibling cc-sexual-activity-evidence),
    summary conviction penalty (s. 787(1)), appeal rights (ss. 675, 676),
    and referenced predicate sexual offences.

Run: python3 tools/rules_cc-records-admissibility.py
Then: lake build CaLaw.Rules.RecordsAdmissibility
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "RecordsAdmissibility.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-records-admissibility-rules.json")

CHAPTER = "C-46"
BLOCK = "cc-records-admissibility"
NAMESPACE = "CaLaw.Rules.RecordsAdmissibility"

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


DATA = [
    # --- s. 278.29: Admissibility of records possessed by accused ---
    R(
        "CC-278.29-1", "278.29(1)", "278.29", "prohibition", "the court",
        "Except in accordance with s. 278.29, no record or therapeutic record relating to a complainant in the accused's possession or control that the accused intends to adduce shall be admitted in evidence in proceedings for a listed sexual offence, any other offence under the Criminal Code or another Act of Parliament of a sexual nature or committed for a sexual purpose, a historical equivalent, or two or more offences at least one of which is such an offence.",
        "Except in accordance with this section, no record or therapeutic record relating to a complainant that is in the possession or control of the accused — and which the accused intends to adduce — shall be admitted in evidence in any proceedings in respect of any of the following offences",
        conds=[
            "The proceedings are in respect of a listed sexual offence or any other offence under the Criminal Code or another Act of Parliament of a sexual nature or committed for a sexual purpose (paragraph 278.29(1)(a)), a historical equivalent (paragraph 278.29(1)(b)), or two or more offences at least one of which is such an offence",
            "The record or therapeutic record relates to a complainant, is in the possession or control of the accused, and the accused intends to adduce it",
        ],
        overrides=[
            O("exception", "278.29(2)", "Except in accordance with this section", "Yields to an admissibility determination under s. 278.29(2) following ss. 278.3, 278.31 or 278.35."),
        ],
    ),
    R(
        "CC-278.29-2", "278.29(2)", "278.29", "applicationGate", "the judge, provincial court judge or justice",
        "The record or therapeutic record is inadmissible in whole or in part unless the judge, provincial court judge, or justice determines under ss. 278.3, 278.31, or 278.35 that: (a) if subject to s. 276, it meets s. 276(2) considering s. 278.29(3) factors; (b) a record is relevant to a trial issue with significant probative value not substantially outweighed by danger of prejudice to the proper administration of justice; and (c) a therapeutic record is likely to raise a reasonable doubt as to guilt with no other evidence capable of raising a reasonable doubt.",
        "The record or therapeutic record is inadmissible in whole or in part unless the judge, provincial court judge or justice determines, in accordance with the procedures set out in sections 278.3, 278.31 or 278.35,",
        conds=[
            "The judge, provincial court judge or justice determines admissibility in accordance with the procedures in section 278.3, 278.31 or 278.35",
            "If subject to section 276, the evidence meets subsection 276(2) taking into account the factors in subsection 278.29(3)",
            "For a record (or part), it is relevant to an issue at trial and has significant probative value not substantially outweighed by the danger of prejudice to the proper administration of justice",
            "For a therapeutic record (or part), it is evidence likely to raise a reasonable doubt as to the accused's guilt and no other evidence is capable of raising a reasonable doubt",
        ],
        overrides=[
            O("subjectTo", "276", "if the admissibility of the record or therapeutic record, or part of it, is subject to section 276", "Cross-statute-block interaction with s. 276 (encoded in sibling block cc-sexual-activity-evidence), applying s. 276(2) conditions with s. 278.29(3) factors."),
        ],
    ),
    R(
        "CC-278.29-3", "278.29(3)", "278.29", "duty", "the judge, provincial court judge or justice",
        "In determining admissibility under s. 278.29(2), the judge, provincial court judge, or justice shall take into account the 9 listed factors in paragraphs (a) to (i) (interests of justice and full answer and defence, reporting of sexual assault, obtaining treatment, reasonable prospect of assisting just determination, removing discriminatory belief/bias, risk of prejudice/sympathy/hostility in jury, complainant dignity/privacy, personal security and full protection of law, and any other relevant factor).",
        "In determining whether the record or therapeutic record, or part of it, is admissible under subsection (2), the judge, provincial court judge or justice shall take into account the following factors:",
    ),

    # --- s. 278.3: Application for admissibility hearing ---
    R(
        "CC-278.3-1", "278.3(1)", "278.3", "permission", "the accused",
        "Application may be made by or on behalf of the accused to the judge, provincial court judge, or justice for a hearing under s. 278.31 to determine whether a record or therapeutic record (or part) is admissible under s. 278.29(2).",
        "Application may be made to the judge, provincial court judge or justice by or on behalf of the accused for a hearing under section 278.31 to determine whether the record or therapeutic record, or part of it, is admissible under subsection 278.29(2).",
    ),
    R(
        "CC-278.3-2", "278.3(2)", "278.3", "duty", "the accused",
        "The application must be in writing and accompanied by an affidavit setting out: (a) detailed particulars of the record or therapeutic record (or part); (b) for a record, its relevance to a trial issue; and (c) for a therapeutic record, how it is likely to raise a reasonable doubt as to guilt.",
        "The application must be made in writing and must be accompanied by an affidavit setting out (a) detailed particulars of the record or the therapeutic record, or the part of it, that the accused seeks to adduce;",
    ),
    R(
        "CC-278.3-3", "278.3(3)", "278.3", "duty", "the accused",
        "A copy of the application and affidavit must be given to the prosecutor and filed with the clerk of the court.",
        "A copy of the application and the affidavit must be given to the prosecutor and filed with the clerk of the court.",
    ),
    R(
        "CC-278.3-4", "278.3(4)", "278.3", "duty", "the judge, provincial court judge or justice",
        "The judge, provincial court judge, or justice shall consider the application with the jury and the public excluded.",
        "The judge, provincial court judge or justice shall consider the application with the jury and the public excluded.",
    ),
    R(
        "CC-278.3-5", "278.3(5)", "278.3", "duty", "the judge, provincial court judge or justice",
        "If satisfied that the application complied with s. 278.3(2), a copy was given to the prosecutor and filed with the clerk at least 60 days previously (or shorter interval allowed in the interests of justice), and the record or therapeutic record is capable of being admissible, the judge shall grant the application and hold a s. 278.31 hearing.",
        "If the judge, provincial court judge or justice is satisfied that the application was made in accordance with subsection (2), that a copy of the application was given to the prosecutor and filed with the clerk of the court at least 60 days previously or within any shorter interval that the judge, provincial court judge or justice may allow in the interests of justice, and that the record or therapeutic record, or the part of it, sought to be adduced is capable of being admissible, the judge, provincial court judge or justice shall grant the application and hold a hearing under section 278.31 to determine whether the evidence is admissible under subsection 278.29(2).",
        conds=[
            "The application was made in accordance with subsection 278.3(2)",
            "A copy of the application was given to the prosecutor and filed with the clerk of the court at least 60 days previously or within any shorter interval allowed in the interests of justice",
            "The record or therapeutic record, or part of it, sought to be adduced is capable of being admissible",
        ],
        amounts=[("advance notice and filing period, days", 60, 1)],
    ),
    R(
        "CC-278.3-6", "278.3(6)", "278.3", "duty", "the accused",
        "If the judge grants the application and agrees to hold the hearing, the accused shall cause a copy of the application to be given to the complainant by a person other than the accused.",
        "If the judge, provincial court judge or justice grants the application and agrees to hold the hearing, the accused shall cause a copy of the application to be given to the complainant by a person other than the accused.",
        conds=["The judge, provincial court judge or justice grants the application and agrees to hold the hearing"],
    ),

    # --- s. 278.31: Admissibility hearing ---
    R(
        "CC-278.31-1", "278.31(1)", "278.31", "duty", "the court",
        "The jury and the public shall be excluded from a hearing to determine whether the record or therapeutic record (or part) is admissible under s. 278.29(2).",
        "The jury and the public shall be excluded from a hearing to determine whether the record or therapeutic record, or part of it, is admissible under subsection 278.29(2).",
    ),
    R(
        "CC-278.31-2", "278.31(2)", "278.31", "permission", "the complainant",
        "The complainant is not a compellable witness at the hearing, but may appear and make submissions.",
        "The complainant is not a compellable witness at the hearing but may appear and make submissions.",
    ),
    R(
        "CC-278.31-3", "278.31(3)", "278.31", "duty", "the judge, provincial court judge or justice",
        "The judge, provincial court judge, or justice shall, as soon as feasible, inform a complainant who participates in the hearing of their right to be represented by counsel.",
        "The judge, provincial court judge or justice shall, as soon as feasible, inform the complainant who participates in the hearing of their right to be represented by counsel.",
        conds=["The complainant participates in the hearing"],
    ),
    R(
        "CC-278.31-4", "278.31(4)", "278.31", "duty", "the judge, provincial court judge or justice",
        "At the conclusion of the hearing, the judge shall determine admissibility under s. 278.29(2) and provide reasons stating: (a) which part is admitted if not all; (b) which s. 278.29(3) factors affected the determination; (c) for an admitted record, how it is expected to be relevant to a trial issue; and (d) for an admitted therapeutic record, how it is likely to raise a reasonable doubt and why no other evidence is capable of doing so.",
        "At the conclusion of the hearing, the judge, provincial court judge or justice shall determine whether the record or therapeutic record, or part of it, is admissible under subsection 278.29(2) and shall provide reasons for that determination,",
    ),
    R(
        "CC-278.31-5", "278.31(5)", "278.31", "duty", "the court",
        "The reasons provided under s. 278.31(4) must be entered in the record of the proceedings or, if the proceedings are not recorded, provided in writing.",
        "The reasons provided under subsection (4) must be entered in the record of the proceedings or, if the proceedings are not recorded, shall be provided in writing.",
    ),

    # --- s. 278.32: Publication ban & offence (hearing track) ---
    R(
        "CC-278.32-1", "278.32(1)", "278.32", "prohibition", "every person",
        "No person shall publish, broadcast, or transmit: (a) contents of a s. 278.3(1) application; (b) evidence, information, or representations at its consideration or at a s. 278.31 hearing; (c) the s. 278.3(5) decision unless the judge orders publication considering privacy and interests of justice; or (d) the s. 278.31(4) determination and reasons unless the evidence is held admissible or the judge orders publication considering privacy and interests of justice.",
        "A person shall not publish in any document, or broadcast or transmit in any way, any of the following: (a) the contents of an application made under subsection 278.3(1);",
    ),
    R(
        "CC-278.32-1.1", "278.32(1.1)", "278.32", "exemption", "the Act",
        "The publication ban in s. 278.32(1) does not apply to disclosures: (a) in the course of the administration of justice not aimed at making the information known in the community; (b) by a complainant or witness about themselves without intentionally or recklessly identifying another protected person; or (c) by a complainant or witness not aimed at making the information known to the public (including to legal/health professionals or persons in a relationship of trust).",
        "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (d) is",
        overrides=[
            O("exception", "278.32(1)", "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (d) is"),
        ],
    ),
    R(
        "CC-278.32-2", "278.32(2)", "278.32", "penalty", "every person who contravenes subsection 278.32(1)",
        "Every person who contravenes the publication ban in s. 278.32(1) is guilty of an offence punishable on summary conviction.",
        "Every person who contravenes subsection (1) is guilty of an offence punishable on summary conviction.",
        conds=["The person contravenes subsection 278.32(1)"],
    ),

    # --- s. 278.33: Jury instruction (hearing track) ---
    R(
        "CC-278.33", "278.33", "278.33", "duty", "the judge",
        "If evidence is admitted at trial based on a determination under s. 278.31(4), the judge shall instruct the jury as to the uses it may and may not make of that evidence.",
        "If evidence is admitted at trial on the basis of a determination made under subsection 278.31(4), the judge shall instruct the jury as to the uses that the jury may and may not make of that evidence.",
        conds=["Evidence is admitted at trial on the basis of a determination made under subsection 278.31(4)"],
    ),

    # --- s. 278.34: Appeal (hearing track) ---
    R(
        "CC-278.34", "278.34", "278.34", "definition", "the Act",
        "For the purposes of appeals under ss. 675 and 676, a determination made under s. 278.31(4) is deemed to be a question of law.",
        "For the purposes of sections 675 and 676, a determination made under subsection 278.31(4) is deemed to be a question of law.",
        overrides=[
            O("deeming", "675 and 676", "is deemed to be a question of law", "Deems s. 278.31(4) admissibility determinations to be questions of law for appellate jurisdiction under ss. 675 and 676."),
        ],
    ),

    # --- s. 278.35: Joint admissibility application without hearing ---
    R(
        "CC-278.35-1", "278.35(1)", "278.35", "permission", "the prosecutor, the accused, and the complainant or witness",
        "The prosecutor and accused, together with the complainant or witness to whom a record (or part) relates, may jointly apply to the trial judge for an admissibility determination under s. 278.29(2) without holding a s. 278.31 hearing.",
        "The prosecutor and the accused, together with the complainant or any witness to which a record, or part of it, relates, may jointly apply to the judge before whom the accused is to be, or is being, tried for a determination as to whether the record, or any part of it, is admissible under subsection 278.29(2) without holding a hearing under section 278.31.",
    ),
    R(
        "CC-278.35-2", "278.35(2)", "278.35", "duty", "the applicants",
        "The joint application must be in writing, signed by the applicants, and set out detailed particulars of the record (or part) plus: (a) relevance to a trial issue; (b) if subject to s. 276, compliance with s. 276(2) considering s. 278.29(3) factors; (c) significant probative value not substantially outweighed by danger of prejudice to the proper administration of justice; and (d) any information to assist the judge on s. 278.29(3) factors.",
        "The application must be made in writing and signed by the applicants and must set out the detailed particulars of the record or part and",
    ),
    R(
        "CC-278.35-3", "278.35(3)", "278.35", "duty", "the applicants",
        "A copy of the joint application must be filed with the clerk of the court at least 60 days before the trial.",
        "A copy of the application must be filed with the clerk of the court at least 60 days before the trial.",
        amounts=[("advance filing period before trial, days", 60, 1)],
    ),
    R(
        "CC-278.35-4", "278.35(4)", "278.35", "duty", "the judge, provincial court judge or justice",
        "The judge shall consider the joint application in the absence of the applicants and without a hearing, make a determination under s. 278.29(2) no later than 30 days after the application is made, and provide reasons stating (a) the admitted part if partial, (b) the s. 276(3) or s. 278.29(3) factors affecting the decision, and (c) how admitted evidence is expected to be relevant to a trial issue.",
        "The judge, provincial court judge or justice shall, in the absence of the applicants, and without holding a hearing, consider the application and make a determination no later than 30 days after the day on which the application is made as to whether the evidence, or part of it, is admissible under subsection 278.29(2) and shall provide reasons for that determination,",
        amounts=[("determination deadline after application, days", 30, 1)],
    ),
    R(
        "CC-278.35-5", "278.35(5)", "278.35", "duty", "the judge, provincial court judge or justice",
        "If satisfied that the record (or part) is admissible under s. 278.29(2), the judge shall grant the joint application; if not satisfied, the judge shall hold a hearing under s. 278.31 to determine admissibility.",
        "If the judge, provincial court judge or justice is satisfied that the record, or part of it, is admissible under subsection 278.29(2), the judge, provincial court judge or justice shall grant the application. If the judge, provincial court judge or justice is not so satisfied, they shall hold a hearing under section 278.31 to determine whether the evidence is admissible under subsection 278.29(2).",
    ),
    R(
        "CC-278.35-6", "278.35(6)", "278.35", "duty", "the judge, provincial court judge or justice",
        "If the record (or part) is determined to be admissible, the judge shall direct the applicants as to the uses they may and may not make of it.",
        "If the record, or part of it, is determined to be admissible, the judge, provincial court judge or justice shall direct the applicants as to the uses that they may and may not make of that record or part.",
        conds=["The record, or part of it, is determined to be admissible"],
    ),
    R(
        "CC-278.35-7", "278.35(7)", "278.35", "applicationGate", "the Act",
        "For greater certainty, the joint-application procedure in s. 278.35 does not apply to a therapeutic record.",
        "For greater certainty, this section does not apply to a therapeutic record.",
        overrides=[
            O("forGreaterCertainty", "278.35(1)", "For greater certainty, this section does not apply to a therapeutic record.", "Excludes therapeutic records from the joint-application procedure under s. 278.35."),
        ],
    ),
    R(
        "CC-278.35-8", "278.35(8)", "278.35", "permission", "the complainant or any witness",
        "For greater certainty, the complainant or any witness has the right to be represented by counsel in connection with a s. 278.35 joint application.",
        "For greater certainty, the complainant or any witness has the right to be represented by counsel.",
        overrides=[
            O("forGreaterCertainty", "278.35(1)", "For greater certainty, the complainant or any witness has the right to be represented by counsel.", "Confirms right to counsel for complainant or witness participating in a s. 278.35 joint application."),
        ],
    ),

    # --- s. 278.36: Publication ban & offence (joint-application track) ---
    R(
        "CC-278.36-1", "278.36(1)", "278.36", "prohibition", "every person",
        "No person shall publish, broadcast, or transmit: (a) contents of a s. 278.35(1) joint application; (b) evidence, information, or representations at its consideration; or (c) the determination and reasons under s. 278.35 unless the record is held admissible or the judge orders publication considering privacy and interests of justice.",
        "A person shall not publish in any document, or broadcast or transmit in any way, any of the following: (a) the contents of an application made under subsection 278.35(1);",
    ),
    R(
        "CC-278.36-1.1", "278.36(1.1)", "278.36", "exemption", "the Act",
        "The publication ban in s. 278.36(1) does not apply to disclosures: (a) in the course of the administration of justice not aimed at making the information known in the community; (b) by a complainant or witness about themselves without intentionally or recklessly identifying another protected person; or (c) by a complainant or witness not aimed at making the information known to the public (including to legal/health professionals or persons in a relationship of trust).",
        "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is",
        overrides=[
            O("exception", "278.36(1)", "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is"),
        ],
    ),
    R(
        "CC-278.36-2", "278.36(2)", "278.36", "penalty", "every person who contravenes subsection 278.36(1)",
        "Every person who contravenes the publication ban in s. 278.36(1) is guilty of an offence punishable on summary conviction.",
        "Every person who contravenes subsection (1) is guilty of an offence punishable on summary conviction.",
        conds=["The person contravenes subsection 278.36(1)"],
    ),

    # --- s. 278.37: Jury instruction (joint-application track) ---
    R(
        "CC-278.37", "278.37", "278.37", "duty", "the judge",
        "If evidence is admitted at trial based on a determination under s. 278.35(4), the judge shall instruct the jury as to the uses it may and may not make of that evidence.",
        "If evidence is admitted at trial on the basis of a determination made under subsection 278.35(4), the judge shall instruct the jury as to the uses that the jury may and may not make of that evidence.",
        conds=["Evidence is admitted at trial on the basis of a determination made under subsection 278.35(4)"],
    ),

    # --- s. 278.38: Appeal (joint-application track) ---
    R(
        "CC-278.38", "278.38", "278.38", "definition", "the Act",
        "For the purposes of appeals under ss. 675 and 676, a determination made under s. 278.35(4) or (5) is deemed to be a question of law.",
        "For the purposes of sections 675 and 676, a determination made under subsection 278.35(4) or (5) is deemed to be a question of law.",
        overrides=[
            O("deeming", "675 and 676", "is deemed to be a question of law", "Deems s. 278.35(4)/(5) admissibility determinations to be questions of law for appellate jurisdiction under ss. 675 and 676."),
        ],
    ),

    # --- ss. 278.4 to 278.97: Repealed [2026, c. 19, s. 34] ---

    # --- s. 278.98: Mandatory reasons in judge-alone sexual offence trials ---
    R(
        "CC-278.98-1", "278.98(1)", "278.98", "duty", "the judge",
        "In proceedings for listed sexual offences (ss. 151-153.1, 155, 160(2)-(3), 170-173, 271-273), the judge shall provide reasons for a decision that a person is (a) acquitted, (b) found guilty, (c) discharged after being found guilty, (d) found not criminally responsible on account of mental disorder, or (e) found unfit to stand trial.",
        "In proceedings in respect of an offence under section 151, 152, 153, 153.1 or 155, subsection 160(2) or (3) or section 170, 171, 172, 173, 271, 272 or 273, the judge shall provide reasons for a decision that a person is",
        conds=["The proceedings are in respect of a listed sexual offence in subsection 278.98(1)"],
    ),
    R(
        "CC-278.98-2", "278.98(2)", "278.98", "applicationGate", "the Act",
        "Subsection 278.98(1) also applies to historical Criminal Code offences if the alleged conduct would constitute a listed s. 278.98(1) offence had it occurred on or after s. 278.98 came into force.",
        "Subsection (1) also applies in proceedings for any offence under this Act, as it read from time to time before the day on which this section comes into force, if the conduct alleged would be an offence referred to in subsection (1) if it occurred on or after that day.",
        conds=["The conduct alleged would be an offence referred to in subsection 278.98(1) if it occurred on or after the day section 278.98 came into force"],
    ),
    R(
        "CC-278.98-3", "278.98(3)", "278.98", "duty", "the court",
        "The reasons provided under s. 278.98 shall be entered in the record of the proceedings or, if the proceedings are not recorded, provided in writing.",
        "The reasons shall be entered in the record of the proceedings or, if the proceedings are not recorded, shall be provided in writing.",
    ),
    R(
        "CC-278.98-4", "278.98(4)", "278.98", "applicationGate", "the Act",
        "Section 278.98 applies only in proceedings before a judge without a jury.",
        "This section applies only in proceedings before a judge without a jury.",
    ),
]

COMBOS = [
    ("CC-278.29-1", "278.29(2)", "exception"),
    ("CC-278.32-1.1", "278.32(1)", "exception"),
    ("CC-278.35-7", "278.35(1)", "forGreaterCertainty"),
    ("CC-278.35-8", "278.35(1)", "forGreaterCertainty"),
    ("CC-278.36-1.1", "278.36(1)", "exception"),
]


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Criminal Code (C-46): rules block cc-records-admissibility,",
        "-- Part VIII, ss. 278.29 to 278.98: accused-possessed records admissibility,",
        "-- hearings, joint applications, publication bans, appeals, and judge-alone reasons.",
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
        "theorem golden_rule_count : rules.length = 36 := by decide",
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
