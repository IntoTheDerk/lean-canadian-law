#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual EN/FR second reading)
"""Rules block cc-sexual-activity-evidence: Criminal Code (C-46), Part VIII,
ss. 276 to 278 (sexual activity admissibility and twin-myths bar, accused's
application and hearing, prosecutor's application and hearing, joint
application without hearing, publication bans and disclosure exceptions,
jury instructions, appeals as questions of law, sexual reputation bar,
and spouse charging).

Split from cc-sexual-evidence-records per Steward's decision on claim issue
#1014 (Part 1 of 3: ss. 276 to 278; remainder sub-blocks cc-records-production
and cc-records-admissibility registered unclaimed).
Parent statement hash: stmt-3190601e. Claim issue: #1014.

Repealed sections omitted: ss. 276.2 to 276.5 (repealed, 2018, c. 29, s. 22).

No provision in ss. 276 to 278 computes a numeric amount from inputs; no rule
carries a typed formula and no worked fact patterns are owed. Statutory day
deadlines (60 days advance notice/filing in ss. 276.01(4), 276.06(4), 276.1(3);
30 days determination deadline in s. 276.1(4)) are recorded in `amounts`.
Prose conditions in `conditions` are recorded as marked debt under Design Plan v2.

Marked gaps (definition closure):
  - Encoded in-block (2): sexual activity (s. 276(4)), evidence of sexual
    activity including sexual inactivity (s. 276(5)).
  - Named external gaps: complainant (s. 2), prosecutor (s. 2), judge /
    provincial court judge / justice (s. 2), counsel (s. 2), summary conviction
    penalty (s. 787(1)), appeal rights (ss. 675, 676), referenced predicate
    offence sections (ss. 151, 152, 153, 153.1, 155, 160(2)-(3), 170-173,
    271-273), third-party/prosecutor record procedures (ss. 278.3, 278.35, in
    sibling block cc-records-production), and case-law standards (probative
    value vs. prejudice to the proper administration of justice, relevance,
    interests of justice, reasonable prospect).

Run: python3 tools/rules_cc-sexual-activity-evidence.py
Then: lake env lean CaLaw/Rules/SexualActivityEvidence.lean
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "results", "structure-cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "SexualActivityEvidence.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-sexual-activity-evidence-rules.json")

CHAPTER = "C-46"
BLOCK = "cc-sexual-activity-evidence"

KINDS = {
    "duty", "power", "permission", "prohibition",
    "definition", "exemption", "penalty", "applicationGate",
}
OKINDS = {"notwithstanding", "subjectTo", "exception", "deeming", "forGreaterCertainty"}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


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


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def R(id, provision, section, kind, actor, statement, conditions, quote,
      overrides=None, amounts=None, def_links=None):
    return {
        "id": id,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": conditions,
        "overrides": overrides or [],
        "quote": quote,
        "formula": None,
        "amounts": amounts or [],
        "defLinks": def_links or [],
    }


def E(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


DATA = [
    # ---- s. 276: Admissibility of complainant's sexual activity ----
    R(
        "CC-276-1",
        "276(1)",
        "276",
        "prohibition",
        "a party seeking to adduce evidence",
        "In proceedings for a listed sexual offence (ss. 151, 152, 153, 153.1, "
        "155, 160(2), 160(3), 170, 171, 172, 173, 271, 272 or 273) or any other "
        "offence under the Criminal Code or another Act of Parliament of a sexual "
        "nature or committed for a sexual purpose, evidence that the complainant "
        "has engaged in sexual activity (with the accused or anyone else) is not "
        "admissible to support an inference that, by reason of the sexual nature "
        "of that activity, the complainant (a) is more likely to have consented "
        "to the sexual activity forming the subject-matter of the charge, or "
        "(b) is less worthy of belief. Prose conditions marked debt (Design Plan v2).",
        [
            "proceedings are in respect of an offence under s. 151, 152, 153, 153.1 or 155, s. 160(2) or (3), or s. 170, 171, 172, 173, 271, 272 or 273, or any other offence under the Criminal Code or another Act of Parliament that is of a sexual nature or committed for a sexual purpose",
            "the evidence is that the complainant has engaged in sexual activity, whether with the accused or with any other person",
            "the evidence is adduced to support an inference that, by reason of the sexual nature of that activity, the complainant is more likely to have consented to the charged sexual activity or is less worthy of belief",
        ],
        "evidence that the complainant has engaged in sexual activity, whether with the accused or with any other person, is not admissible to support an inference that, by reason of the sexual nature of that activity, the complainant (a) is more likely to have consented to the sexual activity that forms the subject-matter of the charge; or (b) is less worthy of belief.",
        def_links=["CC-276-4", "CC-276-5"],
    ),
    R(
        "CC-276-2",
        "276(2)",
        "276",
        "prohibition",
        "a party seeking to adduce evidence",
        "In proceedings for a s. 276(1) offence, evidence that the complainant "
        "has engaged in sexual activity other than the charged activity (with the "
        "accused or anyone else) shall not be adduced unless the judge, provincial "
        "court judge or justice determines, under the procedures in ss. 276.01, "
        "276.02, 276.06, 276.1, 278.3 and 278.35 as applicable, that the evidence "
        "is not adduced to support a s. 276(1) inference, is relevant to an issue "
        "is relevant to an issue at trial, is of specific instances of sexual "
        "activity, and (a) if sought by or on behalf of the accused, has "
        "significant probative value not substantially outweighed by the danger "
        "of prejudice to the proper administration of justice, or (b) if sought "
        "by or on behalf of the prosecutor, has probative value not outweighed "
        "by that danger. External cross-references: ss. 278.3 and 278.35 "
        "(sibling block cc-records-production). Case-law gap: probative value "
        "and prejudice balancing. Prose conditions marked debt (Design Plan v2).",
        [
            "proceedings are in respect of an offence referred to in s. 276(1)",
            "the evidence is that the complainant has engaged in sexual activity other than the sexual activity that forms the subject matter of the charge",
            "the judge, provincial court judge or justice has not determined under s. 276.01, 276.02, 276.06, 276.1, 278.3 or 278.35 that the evidence is not adduced for a s. 276(1) inference, is relevant to an issue at trial, is of specific instances of sexual activity, and meets para. (a) (accused: significant probative value not substantially outweighed by prejudice) or para. (b) (prosecutor: probative value not outweighed by prejudice)",
        ],
        "evidence that the complainant has engaged in sexual activity, other than the sexual activity that forms the subject matter of the charge, whether with the accused or with any other person, shall not be adduced unless the judge, provincial court judge or justice determines, in accordance with the procedures set out in sections 276.01, 276.02, 276.06, 276.1, 278.3 and 278.35, as the case may be",
        def_links=["CC-276-4", "CC-276-5"],
    ),
    R(
        "CC-276-3",
        "276(3)",
        "276",
        "duty",
        "the judge, provincial court judge or justice",
        "In determining admissibility under s. 276(2), the judge, provincial court "
        "judge or justice shall take into account (a) the interests of justice "
        "(including the accused's right to make full answer and defence), "
        "(b) society's interest in encouraging reporting of sexual assault "
        "offences, (c) whether there is a reasonable prospect the evidence will "
        "assist in arriving at a just determination, (d) the need to remove "
        "discriminatory belief or bias from fact-finding, (e) the risk of unduly "
        "arousing prejudice, sympathy or hostility in the jury, (f) potential "
        "prejudice to the complainant's personal dignity and privacy, (g) the "
        "right of the complainant and every individual to personal security and "
        "full protection and benefit of the law, and (h) any other relevant factor. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the judge, provincial court judge or justice is determining whether evidence is admissible under s. 276(2)",
        ],
        "In determining whether evidence is admissible under subsection (2), the judge, provincial court judge or justice shall take into account (a) the interests of justice, including the right of the accused to make a full answer and defence;",
    ),
    R(
        "CC-276-4",
        "276(4)",
        "276",
        "definition",
        "the Act",
        "For s. 276, 'sexual activity' includes any communication made for a "
        "sexual purpose or whose content is of a sexual nature.",
        [],
        "For the purpose of this section, sexual activity includes any communication made for a sexual purpose or whose content is of a sexual nature.",
    ),
    R(
        "CC-276-5",
        "276(5)",
        "276",
        "definition",
        "the Act",
        "For the purposes of s. 276, and for greater certainty, 'evidence of "
        "sexual activity' includes evidence of sexual inactivity.",
        [],
        "For the purposes of this section, and for greater certainty, evidence of sexual activity includes evidence of sexual inactivity.",
        overrides=[
            E("forGreaterCertainty", "276(1)", "and for greater certainty",
              "Clarifies that evidence of sexual activity in s. 276(1) and (2) includes sexual inactivity."),
            E("forGreaterCertainty", "276(2)", "and for greater certainty", ""),
        ],
    ),
    # ---- s. 276.01: Accused's application for hearing ----
    R(
        "CC-276.01-1",
        "276.01(1)",
        "276.01",
        "permission",
        "the accused or a person on behalf of the accused",
        "Application may be made to the judge, provincial court judge or justice "
        "by or on behalf of the accused for a hearing under s. 276.02 to determine "
        "whether evidence is admissible under s. 276(2).",
        [],
        "Application may be made to the judge, provincial court judge or justice by or on behalf of the accused for a hearing under section 276.02 to determine whether evidence is admissible under subsection 276(2).",
    ),
    R(
        "CC-276.01-2",
        "276.01(2)",
        "276.01",
        "duty",
        "the accused or a person on behalf of the accused",
        "An application under s. 276.01(1) must be made in writing, accompanied "
        "by an affidavit setting out detailed particulars of the evidence sought "
        "to be adduced and its relevance to an issue at trial, and a copy of both "
        "must be given to the prosecutor and filed with the clerk of the court. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "an application is made under s. 276.01(1)",
        ],
        "The application must be made in writing and be accompanied by an affidavit setting out detailed particulars of the evidence that the accused seeks to adduce and the relevance of that evidence to an issue at trial, and a copy of the application and the affidavit must be given to the prosecutor and filed with the clerk of the court.",
    ),
    R(
        "CC-276.01-3",
        "276.01(3)",
        "276.01",
        "duty",
        "the judge, provincial court judge or justice",
        "The judge, provincial court judge or justice shall consider a s. 276.01 "
        "application with the jury and the public excluded. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "an application is made under s. 276.01(1)",
        ],
        "The judge, provincial court judge or justice shall consider the application with the jury and the public excluded.",
    ),
    R(
        "CC-276.01-4",
        "276.01(4)",
        "276.01",
        "duty",
        "the judge, provincial court judge or justice",
        "If satisfied that the application complied with s. 276.01(2), was given "
        "to the prosecutor and filed with the clerk at least 60 days previously "
        "(or within a shorter interval allowed in the interests of justice), and "
        "that the evidence is capable of being admissible under s. 276(2), the "
        "judge, provincial court judge or justice shall grant the application and "
        "hold a hearing under s. 276.02. Prose conditions marked debt (Design Plan v2).",
        [
            "the judge, provincial court judge or justice is satisfied that the application was made in accordance with s. 276.01(2)",
            "a copy of the application was given to the prosecutor and filed with the clerk of the court at least 60 days previously or within any shorter interval allowed in the interests of justice",
            "the evidence sought to be adduced is capable of being admissible under s. 276(2)",
        ],
        "If the judge, provincial court judge or justice is satisfied that the application was made in accordance with subsection (2), that a copy of the application was given to the prosecutor and filed with the clerk of the court at least 60 days previously or within any shorter interval that the judge, provincial court judge or justice may allow in the interests of justice, and that the evidence sought to be adduced is capable of being admissible under subsection 276(2), the judge, provincial court judge or justice shall grant the application and hold a hearing under section 276.02",
        amounts=[("minimum advance notice before hearing, days", 60, 1)],
    ),
    R(
        "CC-276.01-5",
        "276.01(5)",
        "276.01",
        "duty",
        "the accused",
        "If the judge, provincial court judge or justice grants the s. 276.01 "
        "application and agrees to hold the hearing, the accused shall cause a "
        "copy of the application to be given to the complainant by a person other "
        "than the accused. Prose conditions marked debt (Design Plan v2).",
        [
            "the judge, provincial court judge or justice grants the s. 276.01 application and agrees to hold the hearing",
        ],
        "If the judge, provincial court judge or justice grants the application and agrees to hold the hearing, the accused shall cause a copy of the application to be given to the complainant by a person other than the accused.",
    ),
    # ---- s. 276.02: Hearing on accused's application ----
    R(
        "CC-276.02-1",
        "276.02(1)",
        "276.02",
        "duty",
        "the judge, provincial court judge or justice",
        "The jury and the public shall be excluded from a s. 276.02 hearing to "
        "determine whether evidence is admissible under s. 276(2). Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "a hearing is held under s. 276.02 to determine admissibility under s. 276(2)",
        ],
        "The jury and the public shall be excluded from a hearing to determine whether evidence is admissible under subsection 276(2).",
    ),
    R(
        "CC-276.02-2",
        "276.02(2)",
        "276.02",
        "exemption",
        "the complainant",
        "The complainant is not a compellable witness at a s. 276.02 hearing, "
        "but may appear and make submissions. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a hearing is held under s. 276.02",
        ],
        "The complainant is not a compellable witness at the hearing but may appear and make submissions.",
    ),
    R(
        "CC-276.02-3",
        "276.02(3)",
        "276.02",
        "duty",
        "the judge, provincial court judge or justice",
        "The judge, provincial court judge or justice shall, as soon as feasible, "
        "inform a complainant who participates in a s. 276.02 hearing of their "
        "right to be represented by counsel. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the complainant participates in a s. 276.02 hearing",
        ],
        "The judge, provincial court judge or justice shall, as soon as feasible, inform the complainant who participates in the hearing of their right to be represented by counsel.",
    ),
    R(
        "CC-276.02-4",
        "276.02(4)",
        "276.02",
        "duty",
        "the judge, provincial court judge or justice",
        "At the conclusion of a s. 276.02 hearing, the judge, provincial court "
        "judge or justice shall determine whether the evidence or any part of it "
        "is admissible under s. 276(2) and provide reasons stating (a) the part "
        "to be admitted if not all is admitted, (b) the s. 276(3) factors that "
        "affected the determination, and (c) the expected manner of relevance to "
        "an issue at trial if any part is admitted. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a hearing under s. 276.02 has concluded",
        ],
        "At the conclusion of the hearing, the judge, provincial court judge or justice shall determine whether the evidence, or any part of it, is admissible under subsection 276(2) and shall provide reasons for that determination",
    ),
    R(
        "CC-276.02-5",
        "276.02(5)",
        "276.02",
        "duty",
        "the judge, provincial court judge or justice",
        "The reasons provided under s. 276.02(4) must be entered in the record "
        "of the proceedings or, if the proceedings are not recorded, provided "
        "in writing. Prose conditions marked debt (Design Plan v2).",
        [
            "reasons are provided under s. 276.02(4)",
        ],
        "The reasons provided under subsection (4) must be entered in the record of the proceedings or, if the proceedings are not recorded, must be provided in writing.",
    ),
    # ---- s. 276.03: Publication ban (accused's application) ----
    R(
        "CC-276.03-1",
        "276.03(1)",
        "276.03",
        "prohibition",
        "any person",
        "A person shall not publish in any document, or broadcast or transmit in "
        "any way, (a) the contents of a s. 276.01(1) application, (b) any "
        "evidence, information or representations at consideration of that "
        "application or at a s. 276.02 hearing, (c) a s. 276.01(4) decision "
        "(unless ordered publishable after considering the complainant's privacy "
        "and the interests of justice), or (d) a s. 276.02(4) determination and "
        "reasons (unless evidence is determined admissible or publication is "
        "ordered after considering privacy and the interests of justice). Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the material is (a) contents of a s. 276.01(1) application, (b) evidence, information or representations at s. 276.01(1) consideration or a s. 276.02 hearing, (c) a s. 276.01(4) decision not ordered publishable, or (d) a s. 276.02(4) determination and reasons where evidence is not determined admissible and publication is not ordered",
            "no exception under s. 276.03(1.1) applies",
        ],
        "A person shall not publish in any document, or broadcast or transmit in any way, any of the following: (a) the contents of an application made under subsection 276.01(1);",
    ),
    R(
        "CC-276.03-1.1",
        "276.03(1.1)",
        "276.03",
        "exemption",
        "a person making a permitted disclosure",
        "The s. 276.03(1) publication ban does not apply if the disclosure of "
        "paras. (1)(a)-(d) information is (a) in the course of the administration "
        "of justice not for the purpose of making it known in the community, "
        "(b) by the complainant or a witness about themselves and their own "
        "particulars in any forum without intentionally or recklessly revealing "
        "another protected person's identity or identifying particulars, or "
        "(c) by the complainant or a witness not to make it known to the public "
        "(including to a legal or health care professional or person in a "
        "relationship of trust). Bilingual note (para. (b)): EN 'about that "
        "complainant or witness and their particulars ... did not intentionally "
        "or recklessly reveal' vs FR 'concernent cette personne ou ses détails "
        "... n'a pas été faite pour révéler, intentionnellement ou avec "
        "insouciance'; shared meaning bars intentional or reckless revelation "
        "of another protected person's identity. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the disclosure is (a) in the course of the administration of justice not to make the information known in the community, (b) by the complainant or a witness about themselves without intentionally or recklessly revealing another protected person's identity, or (c) by the complainant or a witness not to make the information known to the public (including to a legal or health care professional or person in a relationship of trust)",
        ],
        "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (d) is (a) made in the course of the administration of justice when the purpose of the disclosure is not one of making the information known in the community;",
        overrides=[
            E("exception", "276.03(1)", "Subsection (1) does not apply if",
              "Exempts administration-of-justice, self-disclosure, and confidential disclosures from the s. 276.03(1) publication ban."),
        ],
    ),
    R(
        "CC-276.03-2",
        "276.03(2)",
        "276.03",
        "prohibition",
        "every person",
        "Every person who contravenes s. 276.03(1) is guilty of an offence "
        "punishable on summary conviction. External gap: general summary "
        "conviction penalty (s. 787(1)). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the person contravenes s. 276.03(1)",
        ],
        "Every person who contravenes subsection (1) is guilty of an offence punishable on summary conviction.",
    ),
    # ---- ss. 276.04-276.05: Jury instruction & appeal (accused's application) ----
    R(
        "CC-276.04",
        "276.04",
        "276.04",
        "duty",
        "the judge",
        "If evidence is admitted at trial on the basis of a s. 276.02(4) "
        "determination, the judge shall instruct the jury as to the uses that "
        "the jury may and may not make of that evidence. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "evidence is admitted at trial on the basis of a determination made under s. 276.02(4)",
        ],
        "If evidence is admitted at trial on the basis of a determination made under subsection 276.02(4), the judge shall instruct the jury as to the uses that the jury may and may not make of that evidence.",
    ),
    R(
        "CC-276.05",
        "276.05",
        "276.05",
        "definition",
        "the Act",
        "For the purposes of ss. 675 and 676 (appeals), a determination made "
        "under s. 276.02(4) is deemed to be a question of law. External gap: "
        "ss. 675 and 676.",
        [],
        "For the purposes of sections 675 and 676, a determination made under subsection 276.02(4) is deemed to be a question of law.",
        overrides=[
            E("deeming", "a question of law for sections 675 and 676",
              "is deemed to be a question of law",
              "Deems a s. 276.02(4) admissibility determination to be a question of law for appeal purposes."),
        ],
    ),
    # ---- s. 276.06: Prosecutor's application and hearing ----
    R(
        "CC-276.06-1",
        "276.06(1)",
        "276.06",
        "permission",
        "the prosecutor",
        "Application may be made to the judge, provincial court judge or justice "
        "by the prosecutor to determine whether evidence is admissible under "
        "s. 276(2).",
        [],
        "Application may be made to the judge, provincial court judge or justice by the prosecutor to determine whether evidence is admissible under subsection 276(2).",
    ),
    R(
        "CC-276.06-2",
        "276.06(2)",
        "276.06",
        "duty",
        "the prosecutor",
        "A prosecutor's application under s. 276.06(1) must be made in writing "
        "and set out detailed particulars of the evidence sought to be adduced "
        "and its relevance to an issue at trial. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the prosecutor makes an application under s. 276.06(1)",
        ],
        "The application must be made in writing and must set out detailed particulars of the evidence that the prosecutor seeks to adduce and the relevance of that evidence to an issue at trial.",
    ),
    R(
        "CC-276.06-3",
        "276.06(3)",
        "276.06",
        "exemption",
        "the prosecutor",
        "A prosecutor's application under s. 276.06 need not be supported by any "
        "affidavit or oral testimony of the complainant or any other person with "
        "knowledge of the complainant's sexual history, any preliminary inquiry "
        "transcript, or any sworn police statement. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the prosecutor makes an application under s. 276.06(1)",
        ],
        "The application need not be supported by any affidavit or oral testimony of the complainant or of any other person with knowledge of the complainant’s sexual history, any transcript from any preliminary inquiry or any sworn police statement.",
    ),
    R(
        "CC-276.06-4",
        "276.06(4)",
        "276.06",
        "duty",
        "the prosecutor",
        "A copy of the prosecutor's s. 276.06 application must be given to the "
        "accused and filed with the clerk of the court at least 60 days before "
        "the hearing, or within any shorter interval allowed by the judge, "
        "provincial court judge or justice in the interests of justice. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the prosecutor makes an application under s. 276.06(1)",
        ],
        "A copy of the application must be given to the accused and filed with the clerk of the court at least 60 days before the hearing or within any shorter interval that the judge, provincial court judge or justice may allow in the interests of justice.",
        amounts=[("minimum advance notice before hearing, days", 60, 1)],
    ),
    R(
        "CC-276.06-5",
        "276.06(5)",
        "276.06",
        "duty",
        "the judge, provincial court judge or justice",
        "The jury and the public shall be excluded from a s. 276.06 hearing. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "a hearing is held under s. 276.06",
        ],
        "The jury and the public shall be excluded from the hearing.",
    ),
    R(
        "CC-276.06-6",
        "276.06(6)",
        "276.06",
        "exemption",
        "the complainant",
        "The complainant is not a compellable witness at a s. 276.06 hearing. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "a hearing is held under s. 276.06",
        ],
        "The complainant is not a compellable witness at the hearing.",
    ),
    R(
        "CC-276.06-7",
        "276.06(7)",
        "276.06",
        "duty",
        "the judge, provincial court judge or justice",
        "At the conclusion of a s. 276.06 hearing, the judge, provincial court "
        "judge or justice shall determine whether the evidence or any part of it "
        "is admissible under s. 276(2) and provide reasons stating (a) the part "
        "to be admitted if not all is admitted, (b) the s. 276(3) factors that "
        "affected the determination, and (c) the expected manner of relevance to "
        "an issue at trial if any part is admitted. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a hearing under s. 276.06 has concluded",
        ],
        "At the conclusion of the hearing, the judge, provincial court judge or justice shall determine whether the evidence, or any part of it, is admissible under subsection 276(2) and shall provide reasons for that determination",
    ),
    R(
        "CC-276.06-8",
        "276.06(8)",
        "276.06",
        "duty",
        "the judge, provincial court judge or justice",
        "The reasons provided under s. 276.06(7) must be entered in the record "
        "of the proceedings or, if the proceedings are not recorded, provided in "
        "writing. Prose conditions marked debt (Design Plan v2).",
        [
            "reasons are provided under s. 276.06(7)",
        ],
        "The reasons provided under subsection (7) must be entered in the record of the proceedings or, if the proceedings are not recorded, must be provided in writing.",
    ),
    # ---- s. 276.07: Publication ban (prosecutor's application) ----
    R(
        "CC-276.07-1",
        "276.07(1)",
        "276.07",
        "prohibition",
        "any person",
        "A person shall not publish in any document, or broadcast or transmit in "
        "any way, (a) the contents of a s. 276.06(1) application, (b) any "
        "evidence, information or representations at consideration of that "
        "application or at a s. 276.06 hearing, or (c) a s. 276.06(7) "
        "determination and reasons (unless evidence is determined admissible or "
        "publication is ordered after considering the complainant's privacy and "
        "the interests of justice). Prose conditions marked debt (Design Plan v2).",
        [
            "the material is (a) contents of a s. 276.06(1) application, (b) evidence, information or representations at s. 276.06(1) consideration or a s. 276.06 hearing, or (c) a s. 276.06(7) determination and reasons where evidence is not determined admissible and publication is not ordered",
            "no exception under s. 276.07(1.1) applies",
        ],
        "A person shall not publish in any document, or broadcast or transmit in any way, any of the following: (a) the contents of an application made under subsection 276.06(1);",
    ),
    R(
        "CC-276.07-1.1",
        "276.07(1.1)",
        "276.07",
        "exemption",
        "a person making a permitted disclosure",
        "The s. 276.07(1) publication ban does not apply if the disclosure of "
        "paras. (1)(a)-(c) information is (a) in the course of the administration "
        "of justice not for the purpose of making it known in the community, "
        "(b) by the complainant or a witness about themselves and their own "
        "particulars in any forum without intentionally or recklessly revealing "
        "another protected person's identity or identifying particulars, or "
        "(c) by the complainant or a witness not to make it known to the public "
        "(including to a legal or health care professional or person in a "
        "relationship of trust). Bilingual note (para. (b)): EN 'about that "
        "complainant or witness and their particulars ... did not intentionally "
        "or recklessly reveal' vs FR 'concernent cette personne ou ses détails "
        "... n'a pas été faite pour révéler, intentionnellement ou avec "
        "insouciance'; shared meaning bars intentional or reckless revelation "
        "of another protected person's identity. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the disclosure is (a) in the course of the administration of justice not to make the information known in the community, (b) by the complainant or a witness about themselves without intentionally or recklessly revealing another protected person's identity, or (c) by the complainant or a witness not to make the information known to the public (including to a legal or health care professional or person in a relationship of trust)",
        ],
        "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is (a) made in the course of the administration of justice when the purpose of the disclosure is not one of making the information known in the community;",
        overrides=[
            E("exception", "276.07(1)", "Subsection (1) does not apply if",
              "Exempts administration-of-justice, self-disclosure, and confidential disclosures from the s. 276.07(1) publication ban."),
        ],
    ),
    R(
        "CC-276.07-2",
        "276.07(2)",
        "276.07",
        "prohibition",
        "every person",
        "Every person who contravenes s. 276.07(1) is guilty of an offence "
        "punishable on summary conviction. External gap: general summary "
        "conviction penalty (s. 787(1)). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the person contravenes s. 276.07(1)",
        ],
        "Every person who contravenes subsection (1) is guilty of an offence punishable on summary conviction.",
    ),
    # ---- ss. 276.08-276.09: Jury instruction & appeal (prosecutor's application) ----
    R(
        "CC-276.08",
        "276.08",
        "276.08",
        "duty",
        "the judge",
        "If evidence is admitted at trial on the basis of a s. 276.06(7) "
        "determination, the judge shall instruct the jury as to the uses that "
        "the jury may and may not make of that evidence. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "evidence is admitted at trial on the basis of a determination made under s. 276.06(7)",
        ],
        "If evidence is admitted at trial on the basis of a determination made under subsection 276.06(7), the judge shall instruct the jury as to the uses that the jury may and may not make of that evidence.",
    ),
    R(
        "CC-276.09",
        "276.09",
        "276.09",
        "definition",
        "the Act",
        "For the purposes of ss. 675 and 676 (appeals), a determination made "
        "under s. 276.06(7) is deemed to be a question of law. External gap: "
        "ss. 675 and 676.",
        [],
        "For the purposes of sections 675 and 676, a determination made under subsection 276.06(7) is deemed to be a question of law.",
        overrides=[
            E("deeming", "a question of law for sections 675 and 676",
              "is deemed to be a question of law",
              "Deems a s. 276.06(7) admissibility determination to be a question of law for appeal purposes."),
        ],
    ),
    # ---- s. 276.1: Joint application without hearing ----
    R(
        "CC-276.1-1",
        "276.1(1)",
        "276.1",
        "permission",
        "the prosecutor, the accused and the complainant",
        "The prosecutor, the accused and the complainant may jointly apply to "
        "the judge, provincial court judge or justice for a determination as to "
        "whether s. 276(1) evidence is admissible under s. 276(2) without holding "
        "a hearing under s. 276.02.",
        [],
        "The prosecutor, the accused and the complainant may jointly apply to the judge, provincial court judge or justice for a determination as to whether any evidence referred to in subsection 276(1) is admissible under subsection 276(2) without holding a hearing under section 276.02.",
    ),
    R(
        "CC-276.1-2",
        "276.1(2)",
        "276.1",
        "duty",
        "the applicants",
        "A joint application under s. 276.1(1) must be made in writing, signed "
        "by the applicants, and set out detailed particulars of the evidence, "
        "(a) its relevance to an issue at trial, (b) how the s. 276(2) conditions "
        "are satisfied, and (c) any information the applicants consider necessary "
        "to assist the judge with the s. 276(3) factors. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "a joint application is made under s. 276.1(1)",
        ],
        "The application must be made in writing and signed by the applicants and must set out the detailed particulars of the evidence and (a) the relevance of that evidence to an issue at trial;",
    ),
    R(
        "CC-276.1-3",
        "276.1(3)",
        "276.1",
        "duty",
        "the applicants",
        "A copy of a joint application under s. 276.1 must be filed with the "
        "clerk of the court at least 60 days before the trial. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "a joint application is made under s. 276.1(1)",
        ],
        "A copy of the application must be filed with the clerk of the court at least 60 days before the trial.",
        amounts=[("minimum advance filing before trial, days", 60, 1)],
    ),
    R(
        "CC-276.1-4",
        "276.1(4)",
        "276.1",
        "duty",
        "the judge, provincial court judge or justice",
        "The judge, provincial court judge or justice shall consider a s. 276.1 "
        "joint application in the absence of the applicants and without holding "
        "a hearing, make a determination no later than 30 days after the "
        "application is made as to whether the evidence or any part of it is "
        "admissible under s. 276(2), and provide reasons stating (a) the part to "
        "be admitted if not all is admitted, (b) the s. 276(3) factors that "
        "affected the determination, and (c) the expected manner of relevance to "
        "an issue at trial if any part is admitted. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a joint application is made under s. 276.1(1)",
        ],
        "The judge, provincial court judge or justice shall, in the absence of the applicants, and without holding a hearing, consider the application and make a determination no later than 30 days after the day on which the application is made as to whether the evidence, or any part of it, is admissible under subsection 276(2) and shall provide reasons for that determination",
        amounts=[("maximum time to determine joint application, days", 30, 1)],
    ),
    R(
        "CC-276.1-5",
        "276.1(5)",
        "276.1",
        "duty",
        "the judge, provincial court judge or justice",
        "If satisfied that the sexual activity evidence is admissible under "
        "s. 276(2), taking into account the s. 276(3) factors, the judge, "
        "provincial court judge or justice shall grant the joint application; "
        "if not so satisfied, they shall hold a hearing under s. 276.02 to "
        "determine admissibility under s. 276(2). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a joint application is considered under s. 276.1(4)",
        ],
        "If the judge, provincial court judge or justice is satisfied that the evidence of sexual activity is admissible under subsection 276(2), taking into account the factors set out in subsection 276(3), they shall grant the application. If they are not so satisfied, they shall hold a hearing under section 276.02 to determine whether the evidence is admissible under subsection 276(2).",
        def_links=["CC-276-4", "CC-276-5"],
    ),
    R(
        "CC-276.1-6",
        "276.1(6)",
        "276.1",
        "duty",
        "the judge, provincial court judge or justice",
        "If evidence of sexual activity is determined to be admissible under "
        "s. 276.1, the judge, provincial court judge or justice shall direct the "
        "applicants as to the uses that they may and may not make of that "
        "evidence. Bilingual note: English triggers on 'determined to be "
        "admissible', whereas French triggers on 'qui accorde la demande' "
        "(grants the application); shared meaning aligns on granted joint "
        "applications. Prose conditions marked debt (Design Plan v2).",
        [
            "evidence of sexual activity is determined to be admissible under s. 276.1",
        ],
        "If evidence of sexual activity is determined to be admissible, the judge, provincial court judge or justice shall direct the applicants as to the uses that they may and may not make of that evidence.",
        def_links=["CC-276-4", "CC-276-5"],
    ),
    R(
        "CC-276.1-7",
        "276.1(7)",
        "276.1",
        "definition",
        "the Act",
        "For greater certainty, the complainant has the right to be represented "
        "by counsel in respect of a s. 276.1 joint application.",
        [],
        "For greater certainty, the complainant has the right to be represented by counsel.",
        overrides=[
            E("forGreaterCertainty", "276.1(1)", "For greater certainty",
              "Confirms the complainant's right to counsel in joint applications under s. 276.1."),
        ],
    ),
    # ---- s. 276.11: Publication ban (joint application) ----
    R(
        "CC-276.11-1",
        "276.11(1)",
        "276.11",
        "prohibition",
        "any person",
        "A person shall not publish in any document, or broadcast or transmit in "
        "any way, (a) the contents of a s. 276.1(1) joint application, (b) any "
        "evidence, information or representations at consideration of that "
        "application, or (c) the determination and reasons under s. 276.1 (unless "
        "evidence is determined admissible or publication is ordered after "
        "considering the complainant's privacy and the interests of justice). "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the material is (a) contents of a s. 276.1(1) application, (b) evidence, information or representations at its consideration, or (c) a s. 276.1 determination and reasons where evidence is not determined admissible and publication is not ordered",
            "no exception under s. 276.11(1.1) applies",
        ],
        "A person shall not publish in any document, or broadcast or transmit in any way, any of the following: (a) the contents of an application made under subsection 276.1(1);",
    ),
    R(
        "CC-276.11-1.1",
        "276.11(1.1)",
        "276.11",
        "exemption",
        "a person making a permitted disclosure",
        "The s. 276.11(1) publication ban does not apply if the disclosure of "
        "paras. (1)(a)-(c) information is (a) in the course of the administration "
        "of justice not for the purpose of making it known in the community, "
        "(b) by the complainant or a witness about themselves and their own "
        "particulars in any forum without intentionally or recklessly revealing "
        "another protected person's identity or identifying particulars, or "
        "(c) by the complainant or a witness not to make it known to the public "
        "(including to a legal or health care professional or person in a "
        "relationship of trust). Bilingual note (para. (b)): EN 'about that "
        "complainant or witness and their particulars ... did not intentionally "
        "or recklessly reveal' vs FR 'concernent cette personne ou ses détails "
        "... n'a pas été faite pour révéler, intentionnellement ou avec "
        "insouciance'; shared meaning bars intentional or reckless revelation "
        "of another protected person's identity. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the disclosure is (a) in the course of the administration of justice not to make the information known in the community, (b) by the complainant or a witness about themselves without intentionally or recklessly revealing another protected person's identity, or (c) by the complainant or a witness not to make the information known to the public (including to a legal or health care professional or person in a relationship of trust)",
        ],
        "Subsection (1) does not apply if the disclosure of any information referred to in paragraphs (1)(a) to (c) is (a) made in the course of the administration of justice when the purpose of the disclosure is not one of making the information known in the community;",
        overrides=[
            E("exception", "276.11(1)", "Subsection (1) does not apply if",
              "Exempts administration-of-justice, self-disclosure, and confidential disclosures from the s. 276.11(1) publication ban."),
        ],
    ),
    R(
        "CC-276.11-2",
        "276.11(2)",
        "276.11",
        "prohibition",
        "every person",
        "Every person who contravenes s. 276.11(1) is guilty of an offence "
        "punishable on summary conviction. External gap: general summary "
        "conviction penalty (s. 787(1)). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the person contravenes s. 276.11(1)",
        ],
        "Every person who contravenes subsection (1) is guilty of an offence punishable on summary conviction.",
    ),
    # ---- ss. 276.12-276.13: Jury instruction & appeal (joint application) ----
    R(
        "CC-276.12",
        "276.12",
        "276.12",
        "duty",
        "the judge",
        "If evidence is admitted at trial on the basis of a s. 276.1(4) "
        "determination, the judge shall instruct the jury as to the uses that "
        "the jury may and may not make of that evidence. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "evidence is admitted at trial on the basis of a determination made under s. 276.1(4)",
        ],
        "If evidence is admitted at trial on the basis of a determination made under subsection 276.1(4), the judge shall instruct the jury as to the uses that the jury may and may not make of that evidence.",
    ),
    R(
        "CC-276.13",
        "276.13",
        "276.13",
        "definition",
        "the Act",
        "For the purposes of ss. 675 and 676 (appeals), a determination made "
        "under s. 276.1(4) or (5) is deemed to be a question of law. External "
        "gap: ss. 675 and 676.",
        [],
        "For the purposes of sections 675 and 676, a determination made under subsection 276.1(4) or (5) is deemed to be a question of law.",
        overrides=[
            E("deeming", "a question of law for sections 675 and 676",
              "is deemed to be a question of law",
              "Deems a s. 276.1(4) or (5) admissibility determination to be a question of law for appeal purposes."),
        ],
    ),
    # ---- s. 277: Sexual reputation evidence ----
    R(
        "CC-277",
        "277",
        "277",
        "prohibition",
        "a party seeking to adduce evidence",
        "In proceedings for a listed sexual offence (ss. 151, 152, 153, 153.1, "
        "155, 160(2), 160(3), 170, 171, 172, 173, 271, 272 or 273), evidence of "
        "sexual reputation, whether general or specific, is not admissible for "
        "the purpose of challenging or supporting the credibility of the "
        "complainant. Bilingual note: English explicitly specifies 'whether "
        "general or specific', whereas French reads 'une preuve de réputation "
        "sexuelle' without that qualifier; shared meaning covers all sexual "
        "reputation evidence. Prose conditions marked debt (Design Plan v2).",
        [
            "proceedings are in respect of an offence under s. 151, 152, 153, 153.1 or 155, s. 160(2) or (3), or s. 170, 171, 172, 173, 271, 272 or 273",
            "the evidence is evidence of sexual reputation, whether general or specific",
            "the evidence is adduced for the purpose of challenging or supporting the credibility of the complainant",
        ],
        "evidence of sexual reputation, whether general or specific, is not admissible for the purpose of challenging or supporting the credibility of the complainant.",
    ),
    # ---- s. 278: Spouse may be charged ----
    R(
        "CC-278",
        "278",
        "278",
        "permission",
        "the Crown or a prosecutor",
        "A husband or wife may be charged with an offence under s. 271, 272 or "
        "273 in respect of his or her spouse, whether or not the spouses were "
        "living together at the time the activity forming the subject-matter of "
        "the charge occurred. Bilingual note: English uses 'husband or wife ... "
        "spouse', whereas French uses gender-neutral 'Un conjoint ... l'autre "
        "conjoint'; shared meaning covers any legally married spouse.",
        [],
        "A husband or wife may be charged with an offence under section 271, 272 or 273 in respect of his or her spouse, whether or not the spouses were living together at the time the activity that forms the subject-matter of the charge occurred.",
    ),
]

COMBOS = [
    ("CC-276-5", "276(1)", "forGreaterCertainty"),
    ("CC-276-5", "276(2)", "forGreaterCertainty"),
    ("CC-276.03-1.1", "276.03(1)", "exception"),
    ("CC-276.05", "a question of law for sections 675 and 676", "deeming"),
    ("CC-276.07-1.1", "276.07(1)", "exception"),
    ("CC-276.09", "a question of law for sections 675 and 676", "deeming"),
    ("CC-276.1-7", "276.1(1)", "forGreaterCertainty"),
    ("CC-276.11-1.1", "276.11(1)", "exception"),
    ("CC-276.13", "a question of law for sections 675 and 676", "deeming"),
]

GOLDEN = [
    ("rule_count_47", "rules.length = 47"),
    ("rule_276_1_is_prohibition", 'rule_CC_276_1.kind = .prohibition'),
    ("rule_276_3_is_duty", 'rule_CC_276_3.kind = .duty'),
    ("rule_276_01_4_notice_60", 'rule_CC_276_01_4.amounts.length = 1'),
    ("rule_276_03_1_1_is_exemption", 'rule_CC_276_03_1_1.kind = .exemption'),
    ("rule_276_1_4_deadline_30", 'rule_CC_276_1_4.amounts.length = 1'),
    ("rule_277_is_prohibition", 'rule_CC_277.kind = .prohibition'),
    ("rule_278_is_permission", 'rule_CC_278.kind = .permission'),
]


def render(rules, labels, definition_ids, path):
    lines = [
        "-- Generated by tools/rules_cc-sexual-activity-evidence.py from its encoded rule data. Do not edit by hand.",
        "-- Criminal Code (C-46): rules block cc-sexual-activity-evidence (Part VIII, ss. 276 to 278).",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 8192",
        "set_option maxHeartbeats 0",
        "",
        "namespace CaLaw.Rules.SexualActivityEvidence",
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
    lines += ["", "end CaLaw.Rules.SexualActivityEvidence", ""]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    return len(lines)


def main():
    if os.path.exists(CACHE):
        cache = json.load(open(CACHE, encoding="utf-8"))
        acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
        inst = acts[CHAPTER]
        labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
        xml_path = os.path.join(XML_DIR, inst["file"])
        texts = section_texts(xml_path)
    else:
        xml_path = os.path.join(XML_DIR, "eng", "acts", f"{CHAPTER}.xml")
        texts = section_texts(xml_path)
        labels = list(texts.keys())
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
    with open(JSON_OUT, "w", encoding="utf-8", newline="\n") as f:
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
