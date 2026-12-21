#!/usr/bin/env python3
"""Generate CaLaw/Rules/CcTrialElectionReElection.lean and results/cc-trial-election-re-election-rules.json.

Criminal Code (R.S.C., 1985, c. C-46), Part XIX, ss. 560, 561, 561.1, 562 and 562.1.
Pinned Justice Canada Criminal Code XML: point-in-time 2026-07-18, current to 2026-07-21.
Claim #1772 (Steward-approved child split recorded on #1342).
Statement hash: stmt-42468a94.
Drafting family: OpenAI Codex GPT-6 Luna
Independent blind reader: OpenAI Codex GPT-6 Luna (fallback; gpt-6.2-sol unavailable)
"""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

from accounting import find_labelled, norm

ROOT = Path(__file__).resolve().parent.parent
LEAN_OUT = ROOT / "CaLaw" / "Rules" / "CcTrialElectionReElection.lean"
JSON_OUT = ROOT / "results" / "cc-trial-election-re-election-rules.json"

SECTION_LABELS = ["560", "561", "561.1", "562", "562.1"]

PIN = "855cdfc65207a6906c414e09a77d7f93267c5356"
LIMS = "{http://justice.gc.ca/lims}"
SOURCE_DIGESTS = (
    ("eng/acts/C-46.xml", "acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518"),
    ("fra/lois/C-46.xml", "b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"),
)

PROVIDERS = {
    "CcAppealsSupremeCourt": (
        "cc-appeals-supreme-court",
        ("CC-2-PERSON", "CC-2-PROSECUTOR", "CC-2-PROVINCIAL-COURT-JUDGE"),
    ),
    "CcJuryPriorConvictionsJurisdiction": (
        "cc-jury-prior-convictions-jurisdiction",
        ("CC-2-JUSTICE",),
    ),
    "CcJuryQualificationsEmpanelling": (
        "cc-jury-qualifications-empanelling",
        ("CC-2-CLERK", "CC-2-IND"),
    ),
    "CcSummaryAppealProcedure": (
        "cc-summary-appeal-procedure",
        ("CC-2-RELEASE-ORDER",),
    ),
    "CcTrialJurisdiction": (
        "cc-trial-jurisdiction",
        ("CC-552-JUDGE",),
    ),
}

S561_PROVISIONS = (
    "561(1)(a)(i)",
    "561(1)(a)(ii)",
    "561(1)(a)(iii)",
    "561(1)(b)(i)",
    "561(1)(b)(ii)",
    "561(2)",
    "561(3)",
    "561(3)(a)",
    "561(3)(b)",
    "561(4)",
    "561(5)",
    "561(5)(a)",
    "561(5)(b)",
    "561(6)",
    "561(7)",
)

S562_PROVISIONS = ("562(1)", "562(2)")

RULES = [
    # --- Section 560 ---
    {
        "id": "CC-560-1",
        "provision": "560(1)",
        "section": "560",
        "kind": "duty",
        "actor": "a judge having jurisdiction",
        "statement": (
            "If an accused elects under section 536 or 536.1 to be tried by a judge without a jury, "
            "a judge having jurisdiction (French: un juge) must fix a time and place for the trial "
            "on receiving either written notice from the custodian stating that the accused is in "
            "custody and setting out the nature of the charge, or notification from the clerk of the "
            "court that the accused is not in custody and of the nature of the charge."
        ),
        "conditions": [
            "The accused elects under section 536 or 536.1 to be tried by a judge without a jury.",
            "Either the judge receives written notice from the sheriff or other person having custody stating that the accused is in custody and setting out the nature of the charge (560(1)(a)), or the judge is notified by the clerk of the court that the accused is not in custody and of the nature of the charge (560(1)(b)).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused elects, under section 536 or 536.1, to be tried by a judge without a jury, a judge having jurisdiction shall",
        "defLinks": ["CC-552-JUDGE", "CC-2-PERSON", "CC-2-CLERK"],
        "formula": None,
    },
    {
        "id": "CC-560-2",
        "provision": "560(2)",
        "section": "560",
        "kind": "duty",
        "actor": "the sheriff or other person having custody of the accused",
        "statement": (
            "The sheriff or other person having custody of the accused must give the written notice "
            "described in paragraph 560(1)(a) within 24 hours after the accused is ordered to stand "
            "trial if the accused is in custody pursuant to that order or is in custody for any other "
            "reason at the time of the order."
        ),
        "conditions": [
            "The accused is ordered to stand trial after electing trial by a judge without a jury.",
            "The accused is in custody pursuant to that order or, at the time of the order, is in custody for any other reason.",
            "Time limit: within twenty-four hours after the order to stand trial.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "The sheriff or other person having custody of the accused shall give the notice mentioned in paragraph (1)(a) within twenty-four hours after the accused is ordered to stand trial, if the accused is in custody pursuant to that order or if, at the time of the order, he is in custody for any other reason.",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-560-3-a",
        "provision": "560(3)(a)",
        "section": "560",
        "kind": "duty",
        "actor": "the sheriff or other person having custody of the accused",
        "statement": (
            "Where a time and place is fixed under subsection 560(1) for the trial of an accused who "
            "is in custody, the sheriff or other person having custody of the accused must notify the "
            "accused forthwith of the time and place so fixed."
        ),
        "conditions": [
            "A time and place is fixed pursuant to subsection 560(1) for the trial of the accused.",
            "The accused is in custody.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "shall be notified forthwith by the sheriff or other person having custody of the accused of the time and place so fixed; and",
        "defLinks": ["CC-2-PERSON"],
        "formula": None,
    },
    {
        "id": "CC-560-3-b",
        "provision": "560(3)(b)",
        "section": "560",
        "kind": "duty",
        "actor": "the accused (subject of a passive production requirement; source does not name the person who must produce the accused)",
        "statement": (
            "Where a time and place is fixed under subsection 560(1) for the trial of an accused who "
            "is in custody, the accused is to be produced at the time and place so fixed. The source "
            "uses the passive and does not identify who must produce the accused."
        ),
        "conditions": [
            "A time and place is fixed pursuant to subsection 560(1) for the trial of the accused.",
            "The accused is in custody.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "shall be produced at the time and place so fixed.",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-560-4",
        "provision": "560(4)",
        "section": "560",
        "kind": "duty",
        "actor": "the accused",
        "statement": (
            "Where an accused is not in custody, the accused must ascertain from the clerk of the "
            "court the time and place fixed for the trial under subsection 560(1) and attend for "
            "trial at the time and place so fixed."
        ),
        "conditions": [
            "A time and place is fixed pursuant to subsection 560(1) for the trial of the accused.",
            "The accused is not in custody.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "Where an accused is not in custody, the duty of ascertaining from the clerk of the court the time and place fixed for the trial, pursuant to subsection (1), is on the accused, and he shall attend for his trial at the time and place so fixed.",
        "defLinks": ["CC-2-CLERK"],
        "formula": None,
    },
    # --- Section 561 ---
    {
        "id": "CC-561-1-a-i",
        "provision": "561(1)(a)(i)",
        "section": "561",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "An accused who elects or is deemed to have elected a mode of trial other than trial by "
            "a provincial court judge, and is charged with an offence for which a preliminary inquiry "
            "was requested under subsection 536(4), may re-elect at any time before or after the "
            "completion of the preliminary inquiry, with the written consent of the prosecutor, to be "
            "tried by a provincial court judge."
        ),
        "conditions": [
            "The accused elected or is deemed to have elected a mode of trial other than trial by a provincial court judge.",
            "The accused is charged with an offence for which a preliminary inquiry has been requested under subsection 536(4).",
            "The prosecutor gives written consent to the re-election.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "at any time before or after the completion of the preliminary inquiry, with the written consent of the prosecutor, to be tried by a provincial court judge,",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-561-1-a-ii",
        "provision": "561(1)(a)(ii)",
        "section": "561",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "An accused who elects or is deemed to have elected a mode of trial other than trial by "
            "a provincial court judge, and is charged with an offence for which a preliminary inquiry "
            "was requested under subsection 536(4), may re-elect as of right, at any time before the "
            "completion of the preliminary inquiry or before the 60th day following its completion, "
            "another mode of trial other than trial by a provincial court judge."
        ),
        "conditions": [
            "The accused elected or is deemed to have elected a mode of trial other than trial by a provincial court judge.",
            "The accused is charged with an offence for which a preliminary inquiry has been requested under subsection 536(4).",
            "The re-election occurs before the completion of the preliminary inquiry or before the 60th day following its completion.",
            "The newly elected mode of trial is a mode other than trial by a provincial court judge.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "at any time before the completion of the preliminary inquiry or before the 60th day following the completion of the preliminary inquiry, as of right, another mode of trial other than trial by a provincial court judge, and",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-561-1-a-iii",
        "provision": "561(1)(a)(iii)",
        "section": "561",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "An accused who elects or is deemed to have elected a mode of trial other than trial by "
            "a provincial court judge, and is charged with an offence for which a preliminary inquiry "
            "was requested under subsection 536(4), may re-elect any mode of trial on or after the "
            "60th day following the completion of the preliminary inquiry with the written consent "
            "of the prosecutor."
        ),
        "conditions": [
            "The accused elected or is deemed to have elected a mode of trial other than trial by a provincial court judge.",
            "The accused is charged with an offence for which a preliminary inquiry has been requested under subsection 536(4).",
            "The re-election occurs on or after the 60th day following the completion of the preliminary inquiry.",
            "The prosecutor gives written consent to the re-election.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "on or after the 60th day following the completion of the preliminary inquiry, any mode of trial with the written consent of the prosecutor; or",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-561-1-b-i",
        "provision": "561(1)(b)(i)",
        "section": "561",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "An accused who elects or is deemed to have elected a mode of trial other than trial by "
            "a provincial court judge, and is charged with an offence for which the accused is not "
            "entitled to request a preliminary inquiry or did not request one under subsection 536(4), "
            "may re-elect as of right, not later than 60 days before the day first appointed for the "
            "trial (French: la date fixée pour son procès), another mode of trial other than trial by "
            "a provincial court judge."
        ),
        "conditions": [
            "The accused elected or is deemed to have elected a mode of trial other than trial by a provincial court judge.",
            "The accused is charged with an offence for which they are not entitled to request a preliminary inquiry or did not request one under subsection 536(4).",
            "The re-election occurs not later than 60 days before the day first appointed for the trial (French: la date fixée pour son procès).",
            "The newly elected mode of trial is a mode other than trial by a provincial court judge.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "as of right, not later than 60 days before the day first appointed for the trial, another mode of trial other than trial by a provincial court judge, or",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-561-1-b-ii",
        "provision": "561(1)(b)(ii)",
        "section": "561",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "An accused who elects or is deemed to have elected a mode of trial other than trial by "
            "a provincial court judge, and is charged with an offence for which the accused is not "
            "entitled to request a preliminary inquiry or did not request one under subsection 536(4), "
            "may re-elect any mode of trial with the written consent of the prosecutor."
        ),
        "conditions": [
            "The accused elected or is deemed to have elected a mode of trial other than trial by a provincial court judge.",
            "The accused is charged with an offence for which they are not entitled to request a preliminary inquiry or did not request one under subsection 536(4).",
            "The prosecutor gives written consent to the re-election.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "any mode of trial with the written consent of the prosecutor.",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-561-2-right",
        "provision": "561(2)",
        "section": "561",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "An accused who elects to be tried by a provincial court judge may, not later than 60 "
            "days before the day first appointed for the trial (French: la date fixée pour son "
            "procès), re-elect as of right another mode of trial."
        ),
        "conditions": [
            "The accused elected to be tried by a provincial court judge.",
            "The re-election occurs not later than 60 days before the day first appointed for the trial (French: la date fixée pour son procès).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "An accused who elects to be tried by a provincial court judge may, not later than 60 days before the day first appointed for the trial, re-elect as of right another mode of trial, and may do so after that time with the written consent of the prosecutor.",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-561-2-consent",
        "provision": "561(2)",
        "section": "561",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "After the 60-day cutoff before the day first appointed for the trial (French: après ce "
            "délai, ne peut le faire qu'avec), an accused who elected to be tried by a provincial "
            "court judge may re-elect another mode of trial with the written consent of the prosecutor."
        ),
        "conditions": [
            "The accused elected to be tried by a provincial court judge.",
            "The re-election occurs later than 60 days before the day first appointed for the trial (French: la date fixée pour son procès).",
            "The prosecutor gives written consent to the re-election.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "and may do so after that time with the written consent of the prosecutor.",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-561-3",
        "provision": "561(3)",
        "section": "561",
        "kind": "duty",
        "actor": "the accused",
        "statement": (
            "If an accused intends to re-elect under paragraph 561(1)(a) before the completion of "
            "the preliminary inquiry, the accused must give written notice of that intention, "
            "together with the prosecutor's written consent if required, to the justice presiding at "
            "the preliminary inquiry."
        ),
        "conditions": [
            "The accused intends to re-elect under paragraph 561(1)(a) before the completion of the preliminary inquiry.",
            "Where written consent of the prosecutor is required for the intended re-election, that consent accompanies the notice.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused intends to re-elect under paragraph (1)(a) before the completion of the preliminary inquiry, they shall give notice in writing of their intention to re-elect, together with the written consent of the prosecutor, if that consent is required, to the justice presiding at the preliminary inquiry who shall on receipt of the notice,",
        "defLinks": ["CC-2-PROSECUTOR", "CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-561-3-a",
        "provision": "561(3)(a)",
        "section": "561",
        "kind": "duty",
        "actor": "the justice presiding at the preliminary inquiry",
        "statement": (
            "On receiving notice under subsection 561(3) for a re-election under subparagraph "
            "561(1)(a)(ii), the presiding justice must put the accused to their re-election in the "
            "manner set out in subsection 561(7). The French text separately permits this action; "
            "the bilingual modality divergence is reserved."
        ),
        "conditions": [
            "The accused intends to re-elect under paragraph 561(1)(a) before completion of the preliminary inquiry.",
            "The justice presiding at the preliminary inquiry receives written notice under subsection 561(3) (with prosecutor consent if required).",
            "The notice is in writing and includes the prosecutor's written consent where required.",
            "The intended re-election is under subparagraph 561(1)(a)(ii).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "in the case of a re-election under subparagraph (1)(a)(ii), put the accused to their re-election in the manner set out in subsection (7); or",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-561-3-b",
        "provision": "561(3)(b)",
        "section": "561",
        "kind": "duty",
        "actor": "the justice presiding at the preliminary inquiry (French: le juge de paix; not a provincial court judge)",
        "statement": (
            "On receiving notice under subsection 561(3) where the accused intends to re-elect under "
            "subparagraph 561(1)(a)(i) and the presiding justice is not a provincial court judge, the "
            "justice must notify a "
            "provincial court judge or clerk of the court of the intention to re-elect and send any "
            "information, appearance notice, undertaking or release order given by or issued to the "
            "accused and any evidence taken before a coroner in the justice's possession. The French "
            "text separately permits these actions, names the actor as le juge de paix, and reserves "
            "the bilingual divergence."
        ),
        "conditions": [
            "The accused intends to re-elect under paragraph 561(1)(a) before completion of the preliminary inquiry.",
            "The justice presiding at the preliminary inquiry receives written notice under subsection 561(3) (with prosecutor consent if required).",
            "The notice is in writing and includes the prosecutor's written consent where required.",
            "The accused intends to re-elect under subparagraph 561(1)(a)(i).",
            "The presiding justice is not a provincial court judge.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "if the accused intends to re-elect under subparagraph (1)(a)(i) and the justice is not a provincial court judge, notify a provincial court judge or clerk of the court of the accused’s intention to re-elect and send to the provincial court judge or clerk any information, appearance notice, undertaking or release order given by or issued to the accused and any evidence taken before a coroner that is in the possession of the justice.",
        "defLinks": [
            "CC-2-JUSTICE",
            "CC-2-PROVINCIAL-COURT-JUDGE",
            "CC-2-CLERK",
            "CC-2-RELEASE-ORDER",
        ],
        "formula": None,
    },
    {
        "id": "CC-561-4",
        "provision": "561(4)",
        "section": "561",
        "kind": "duty",
        "actor": "the accused",
        "statement": (
            "If an accused intends to re-elect under paragraph 561(1)(b) or subsection 561(2), the "
            "accused must give written notice of that intention, together with the prosecutor's "
            "written consent if required, to the provincial court judge before whom the accused "
            "appeared and pleaded (French: comparu ou plaidé) or to a clerk of the court."
        ),
        "conditions": [
            "The accused intends to re-elect under paragraph 561(1)(b) or subsection 561(2).",
            "Where written consent of the prosecutor is required for the intended re-election, that consent accompanies the notice.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused intends to re-elect under paragraph (1)(b) or subsection (2), they shall give notice in writing that they intend to re-elect together with the written consent of the prosecutor, if that consent is required, to the provincial court judge before whom the accused appeared and pleaded or to a clerk of the court.",
        "defLinks": ["CC-2-PROSECUTOR", "CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-CLERK"],
        "formula": None,
    },
    {
        "id": "CC-561-5",
        "provision": "561(5)",
        "section": "561",
        "kind": "duty",
        "actor": "the accused",
        "statement": (
            "If an accused intends to re-elect under paragraph 561(1)(a) after the completion of "
            "the preliminary inquiry, the accused must give written notice, together with the "
            "prosecutor's written consent if required, to a judge or clerk of the court of the "
            "accused's original election."
        ),
        "conditions": [
            "The accused intends to re-elect under paragraph 561(1)(a) after the completion of the preliminary inquiry.",
            "Where written consent of the prosecutor is required for the intended re-election, that consent accompanies the notice.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused intends to re-elect under paragraph (1)(a) after the completion of the preliminary inquiry, they shall give notice in writing, together with the written consent of the prosecutor, if that consent is required, to a judge or clerk of the court of the accused’s original election.",
        "defLinks": ["CC-2-PROSECUTOR", "CC-552-JUDGE", "CC-2-CLERK"],
        "formula": None,
    },
    {
        "id": "CC-561-5-a",
        "provision": "561(5)(a)",
        "section": "561",
        "kind": "duty",
        "actor": "the judge or clerk of the court of the accused's original election",
        "statement": (
            "On receiving notice under subsection 561(5), the judge or clerk of the court of the "
            "accused's original election must notify the judge, provincial court judge, or clerk of "
            "the court by which the accused wishes to be tried of the accused's intention to re-elect."
        ),
        "conditions": [
            "A judge or clerk of the court of the accused's original election receives written notice under subsection 561(5).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "notify the judge or provincial court judge or clerk of the court by which the accused wishes to be tried of the accused’s intention to re-elect; and",
        "defLinks": ["CC-552-JUDGE", "CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-CLERK"],
        "formula": None,
    },
    {
        "id": "CC-561-5-b",
        "provision": "561(5)(b)",
        "section": "561",
        "kind": "duty",
        "actor": "the judge or clerk of the court of the accused's original election",
        "statement": (
            "On receiving notice under subsection 561(5), the judge or clerk must send to the judge, "
            "provincial court judge, or clerk of the target court any information, evidence, exhibits, "
            "written statement of the accused taken under section 541, appearance notice, undertaking, "
            "release order, and coroner evidence in the first-mentioned judge or clerk's possession."
        ),
        "conditions": [
            "A judge or clerk of the court of the accused's original election receives written notice under subsection 561(5).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "send to that judge or provincial court judge or clerk any information, evidence, exhibits and statement of the accused taken down in writing in accordance with section 541, any appearance notice, undertaking or release order given by or issued to the accused and any evidence taken before a coroner that is in the possession of the first-mentioned judge or clerk.",
        "defLinks": [
            "CC-552-JUDGE",
            "CC-2-PROVINCIAL-COURT-JUDGE",
            "CC-2-CLERK",
            "CC-2-RELEASE-ORDER",
        ],
        "formula": None,
    },
    {
        "id": "CC-561-6",
        "provision": "561(6)",
        "section": "561",
        "kind": "duty",
        "actor": "the provincial court judge or judge (a notified clerk is not assigned the appointment duty)",
        "statement": (
            "Where a provincial court judge, judge, or clerk of the court is notified under paragraph "
            "561(3)(b) or subsection 561(4) or (5) that the accused wishes to re-elect, the "
            "provincial court judge or judge must forthwith appoint a time and place for the accused "
            "to re-elect and cause notice of it to be given to the accused and the prosecutor."
        ),
        "conditions": [
            "A provincial court judge, judge, or clerk of the court is notified under paragraph 561(3)(b) or subsection 561(4) or (5) that the accused wishes to re-elect.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "Where a provincial court judge or judge or clerk of the court is notified under paragraph (3)(b) or subsection (4) or (5) that the accused wishes to re-elect, the provincial court judge or judge shall forthwith appoint a time and place for the accused to re-elect and shall cause notice thereof to be given to the accused and the prosecutor.",
        "defLinks": [
            "CC-2-PROVINCIAL-COURT-JUDGE",
            "CC-552-JUDGE",
            "CC-2-CLERK",
            "CC-2-PROSECUTOR",
        ],
        "formula": None,
    },
    {
        "id": "CC-561-7-attend",
        "provision": "561(7)",
        "section": "561",
        "kind": "duty",
        "actor": "the accused (subject of a passive production requirement if in custody; source does not name the person who must produce the accused)",
        "statement": (
            "The accused must attend, or if in custody is to be produced (the passive source does not "
            "name who must produce the accused), at "
            "the time and place appointed under subsection 561(6)."
        ),
        "conditions": [
            "A time and place for re-election has been appointed under subsection 561(6).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "The accused shall attend or, if in custody, shall be produced at the time and place appointed under subsection (6) and shall be put to a re-election after",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-561-7-put",
        "provision": "561(7)",
        "section": "561",
        "kind": "duty",
        "actor": "not specified in this subsection (passive duty)",
        "statement": (
            "The accused must be put to a re-election (passive in statute) in the prescribed words "
            "or words to like effect after reading to the accused either (a) the charge on which the "
            "accused was ordered to stand trial or the indictment preferred under section 566, 574 "
            "or 577 or filed for preferral under section 577, or (b) the information in the case of "
            "a re-election under paragraph (1)(a) before completion of the preliminary inquiry or "
            "under paragraph (1)(b) or subsection (2)."
        ),
        "conditions": [
            "The accused attends or is produced at the time and place appointed under subsection 561(6) (or is put to re-election under paragraph 561(3)(a)).",
            "Either the charge or qualifying indictment under paragraph 561(7)(a) has been read to the accused, or the information under paragraph 561(7)(b) has been read to the accused.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "The accused shall be put to their re-election in the following words or in words to the like effect:",
        "defLinks": ["CC-2-IND"],
        "formula": None,
    },
    # --- Section 561.1 (Nunavut) ---
    {
        "id": "CC-561.1-1",
        "provision": "561.1(1)",
        "section": "561.1",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "In Nunavut, an accused who has elected or is deemed to have elected a mode of trial "
            "may re-elect any other mode of trial at any time with the written consent of the "
            "prosecutor."
        ),
        "conditions": [
            "The accused has elected or is deemed to have elected a mode of trial.",
            "The prosecutor gives written consent to the re-election.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "An accused who has elected or is deemed to have elected a mode of trial may re-elect any other mode of trial at any time with the written consent of the prosecutor.",
        "defLinks": ["CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-561.1-2",
        "provision": "561.1(2)",
        "section": "561.1",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "In Nunavut, an accused who has elected or is deemed to have elected a mode of trial but "
            "has not requested a preliminary inquiry under subsection 536.1(3) or is not entitled to "
            "do so may, as of right, re-elect any other mode of trial (French: l'autre mode de "
            "procès) at any time up to 60 days before the day first appointed for the trial "
            "(French: la date fixée pour son procès)."
        ),
        "conditions": [
            "The accused has elected or is deemed to have elected a mode of trial.",
            "The accused has not requested a preliminary inquiry under subsection 536.1(3) or is not entitled to make such a request under that subsection.",
            "The re-election occurs at any time up to 60 days before the day first appointed for the trial (French: la date fixée pour son procès).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "An accused who has elected or is deemed to have elected a mode of trial but has not requested a preliminary inquiry under subsection 536.1(3) or is not entitled to make such a request under that subsection may, as of right, re-elect to be tried by any other mode of trial at any time up to 60 days before the day first appointed for the trial.",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-561.1-3",
        "provision": "561.1(3)",
        "section": "561.1",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "In Nunavut, an accused who has elected or is deemed to have elected a mode of trial and "
            "has requested a preliminary inquiry under subsection 536.1(3) may, as of right, re-elect "
            "to be tried by the other mode of trial at any time before the completion of the "
            "preliminary inquiry or before the 60th day after its completion."
        ),
        "conditions": [
            "The accused has elected or is deemed to have elected a mode of trial.",
            "The accused has requested a preliminary inquiry under subsection 536.1(3).",
            "The re-election occurs before the completion of the preliminary inquiry or before the 60th day after its completion.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "An accused who has elected or is deemed to have elected a mode of trial and has requested a preliminary inquiry under subsection 536.1(3) may, as of right, re-elect to be tried by the other mode of trial at any time before the completion of the preliminary inquiry or before the 60th day after its completion.",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-561.1-4-notice",
        "provision": "561.1(4)",
        "section": "561.1",
        "kind": "duty",
        "actor": "the accused",
        "statement": (
            "In Nunavut, if an accused wishes to re-elect under subsection 561.1(1) or (3) before "
            "the completion of the preliminary inquiry, the accused must give written notice of that "
            "wish, together with the prosecutor's written consent if required, to the justice of the "
            "peace or judge presiding at the preliminary inquiry."
        ),
        "conditions": [
            "The accused wishes to re-elect under subsection 561.1(1) or (3) before the completion of the preliminary inquiry.",
            "Where written consent of the prosecutor is required, that consent accompanies the notice.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused wishes to re-elect under subsection (1) or (3), before the completion of the preliminary inquiry, the accused shall give notice in writing of the wish to re-elect, together with the written consent of the prosecutor, if that consent is required, to the justice of the peace or judge presiding at the preliminary inquiry",
        "defLinks": ["CC-2-PROSECUTOR", "CC-2-JUSTICE", "CC-552-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-561.1-4-put",
        "provision": "561.1(4)",
        "section": "561.1",
        "kind": "duty",
        "actor": "the justice of the peace or judge presiding at the preliminary inquiry",
        "statement": (
            "On receiving notice under subsection 561.1(4), the justice of the peace or judge "
            "presiding at the preliminary inquiry must put the accused to a re-election in the "
            "manner set out in subsection 561.1(9) (subject to the distinct routing in subsection "
            "561.1(5) before a justice of the peace when re-electing judge without a jury without "
            "requesting a preliminary inquiry)."
        ),
        "conditions": [
            "The justice of the peace or judge presiding at the preliminary inquiry receives written notice under subsection 561.1(4).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "to the justice of the peace or judge presiding at the preliminary inquiry who shall on receipt of the notice put the accused to a re-election in the manner set out in subsection (9).",
        "defLinks": ["CC-2-JUSTICE", "CC-552-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-561.1-5",
        "provision": "561.1(5)",
        "section": "561.1",
        "kind": "duty",
        "actor": "the presiding justice of the peace",
        "statement": (
            "In Nunavut, if at a preliminary inquiry an accused intends to re-elect under subsection "
            "561.1(1) or (3) to be tried by a judge without a jury and does not intend to request a "
            "preliminary inquiry under subsection 536.1(3), the presiding justice of the peace must "
            "notify a judge or clerk of the Nunavut Court of Justice of the intention to re-elect "
            "and send any information, appearance notice, undertaking or release order given by or "
            "issued to the accused and any coroner evidence in the justice's possession."
        ),
        "conditions": [
            "At a preliminary inquiry in Nunavut, the accused intends to re-elect under subsection 561.1(1) or (3) to be tried by a judge without a jury.",
            "The accused does not intend to request a preliminary inquiry under subsection 536.1(3).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If at a preliminary inquiry an accused intends to re-elect under subsection (1) or (3) to be tried by a judge without a jury but does not intend to request a preliminary inquiry under subsection 536.1(3), the presiding justice of the peace shall notify a judge or a clerk of the Nunavut Court of Justice of the accused’s intention to re-elect and send to the judge or clerk any information, appearance notice, undertaking or release order given by or issued to the accused and any evidence taken before a coroner that is in the possession of the justice of the peace.",
        "defLinks": ["CC-2-JUSTICE", "CC-552-JUDGE", "CC-2-CLERK", "CC-2-RELEASE-ORDER"],
        "formula": None,
    },
    {
        "id": "CC-561.1-6",
        "provision": "561.1(6)",
        "section": "561.1",
        "kind": "duty",
        "actor": "the accused",
        "statement": (
            "In Nunavut, if an accused who did not request a preliminary inquiry under subsection "
            "536.1(3), who had one, or who was not entitled to request one intends to re-elect "
            "under section 561.1, the accused must give written notice, together with the "
            "prosecutor's written consent if required, to the judge before whom the accused appeared "
            "and pleaded (French: comparu ou plaidé) or to a clerk of the Nunavut Court of Justice."
        ),
        "conditions": [
            "The accused intends to re-elect under section 561.1.",
            "The accused has not requested a preliminary inquiry under subsection 536.1(3), has had one, or was not entitled to make such a request under that subsection.",
            "Where written consent of the prosecutor is required, that consent accompanies the notice.",
            "Bilingual divergence: the English text specifies written consent; the French text says consent is to accompany the notice if applicable but does not specify that it be written.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused who has not requested a preliminary inquiry under subsection 536.1(3), who has had one or who was not entitled to make such a request under that subsection intends to re-elect under this section, the accused shall give notice in writing of the intention to re-elect together with the written consent of the prosecutor, if that consent is required, to the judge before whom the accused appeared and pleaded or to a clerk of the Nunavut Court of Justice.",
        "defLinks": ["CC-2-PROSECUTOR", "CC-552-JUDGE", "CC-2-CLERK"],
        "formula": None,
    },
    {
        "id": "CC-561.1-8",
        "provision": "561.1(8)",
        "section": "561.1",
        "kind": "duty",
        "actor": "a judge",
        "statement": (
            "In Nunavut, on receipt of a notice given under subsections 561.1(4) to (7) (note: "
            "subsection (7) is repealed; French omits the subsection cross-reference) that the "
            "accused wishes to re-elect, a judge must immediately appoint a time and place for the "
            "accused to re-elect and cause notice of it to be given to the accused and the prosecutor."
        ),
        "conditions": [
            "A notice that the accused wishes to re-elect is received under subsections 561.1(4) to (7) (subsection (7) repealed).",
            "Bilingual divergence: the English text cites subsections (4) to (7), including repealed subsection (7); the French text says only that the judge acts once the notice is received and gives no subsection cross-reference.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "On receipt of a notice given under any of subsections (4) to (7) that the accused wishes to re-elect, a judge shall immediately appoint a time and place for the accused to re-elect and shall cause notice of the time and place to be given to the accused and the prosecutor.",
        "defLinks": ["CC-552-JUDGE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-561.1-9-attend",
        "provision": "561.1(9)",
        "section": "561.1",
        "kind": "duty",
        "actor": "the accused (subject of a passive production requirement if in custody; source does not name the person who must produce the accused)",
        "statement": (
            "In Nunavut, the accused must attend, or if in custody is to be produced (the passive "
            "source does not name who must produce the accused), at the time and place appointed "
            "under subsection 561.1(8)."
        ),
        "conditions": [
            "A time and place for re-election has been appointed under subsection 561.1(8).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "The accused shall attend or, if in custody, shall be produced at the time and place appointed under subsection (8) and shall be put to a re-election after",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-561.1-9-put",
        "provision": "561.1(9)",
        "section": "561.1",
        "kind": "duty",
        "actor": "not specified in this subsection (passive duty)",
        "statement": (
            "In Nunavut, the accused must be put to a re-election (passive in statute) in the "
            "prescribed words or words to like effect after reading to the accused either (a) the "
            "charge on which the accused was ordered to stand trial or the indictment preferred under "
            "section 566, 574 or 577 or filed for preferral under section 577, or (b) the "
            "information in the case of a re-election under subsection (1) or (3) before completion "
            "of the preliminary inquiry or under subsection (2)."
        ),
        "conditions": [
            "The accused attends or is produced at the time and place appointed under subsection 561.1(8) (or is put to re-election under subsection 561.1(4)).",
            "Either the charge or qualifying indictment under paragraph 561.1(9)(a) has been read to the accused, or the information under paragraph 561.1(9)(b) has been read to the accused.",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "The accused shall be put to their re-election in the following words or in words to the like effect:",
        "defLinks": ["CC-2-IND"],
        "formula": None,
    },
    {
        "id": "CC-561.1-10",
        "provision": "561.1(10)",
        "section": "561.1",
        "kind": "applicationGate",
        "actor": "the Act",
        "statement": "Section 561.1 applies instead of section 561 in respect of criminal proceedings in Nunavut.",
        "conditions": [
            "The criminal proceedings are in Nunavut.",
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": target,
                "targetEncoded": True,
                "words": "This section, and not section 561, applies in respect of criminal proceedings in Nunavut.",
                "note": (
                    "Displaces section 561 in favour of section 561.1 for criminal proceedings in Nunavut."
                    if idx == 0
                    else ""
                ),
            }
            for idx, target in enumerate(S561_PROVISIONS)
        ],
        "quote": "This section, and not section 561, applies in respect of criminal proceedings in Nunavut.",
        "defLinks": [],
        "formula": None,
    },
    # --- Section 562 ---
    {
        "id": "CC-562-1",
        "provision": "562(1)",
        "section": "562",
        "kind": "duty",
        "actor": "the provincial court judge or judge, as the case may be",
        "statement": (
            "If the accused re-elects under subparagraph 561(1)(a)(i) before the completion of the "
            "preliminary inquiry, under paragraph 561(1)(a) after its completion, or under paragraph "
            "561(1)(b), the provincial court judge or judge, as the case may be, must proceed with "
            "the trial or appoint a time and place for the trial."
        ),
        "conditions": [
            "The accused re-elects under subparagraph 561(1)(a)(i) before completion of the preliminary inquiry, under paragraph 561(1)(a) after completion of the preliminary inquiry, or under paragraph 561(1)(b).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If the accused re-elects under subparagraph 561(1)(a)(i) before the completion of the preliminary inquiry, under paragraph 561(1)(a) after the completion of the preliminary inquiry or under paragraph 561(1)(b), the provincial court judge or judge, as the case may be, shall proceed with the trial or appoint a time and place for the trial.",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE", "CC-552-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-562-2",
        "provision": "562(2)",
        "section": "562",
        "kind": "duty",
        "actor": "the justice",
        "statement": (
            "If the accused re-elects under subparagraph 561(1)(a)(ii) before the completion of the "
            "preliminary inquiry, or under subsection 561(2), and requests a preliminary inquiry "
            "under subsection 536(4), the justice must proceed with (French: commence ou continue) "
            "the preliminary inquiry."
        ),
        "conditions": [
            "The accused re-elects under subparagraph 561(1)(a)(ii) before the completion of the preliminary inquiry, or under subsection 561(2).",
            "The accused requests a preliminary inquiry under subsection 536(4).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If the accused re-elects under subparagraph 561(1)(a)(ii) before the completion of the preliminary inquiry, or under subsection 561(2), and requests a preliminary inquiry under subsection 536(4), the justice shall proceed with the preliminary inquiry.",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    # --- Section 562.1 (Nunavut) ---
    {
        "id": "CC-562.1-1",
        "provision": "562.1(1)",
        "section": "562.1",
        "kind": "duty",
        "actor": "the judge",
        "statement": (
            "In Nunavut, if the accused re-elects under subsection 561.1(1) to be tried by a judge "
            "without a jury and does not request a preliminary inquiry under subsection 536.1(3), or "
            "re-elects any other mode of trial under subsection 561.1(2) while not entitled to make "
            "a request under subsection 536.1(3), the judge must proceed with the trial or appoint a "
            "time and place for the trial."
        ),
        "conditions": [
            "Either the accused re-elects under subsection 561.1(1) to be tried by a judge without a jury and does not request a preliminary inquiry under subsection 536.1(3), or the accused re-elects any other mode of trial under subsection 561.1(2) and is not entitled to request a preliminary inquiry under subsection 536.1(3).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If the accused re-elects under subsection 561.1(1) to be tried by a judge without a jury and does not request a preliminary inquiry under subsection 536.1(3), or if the accused re-elects any other mode of trial under subsection 561.1(2) but is not entitled to make a request for a preliminary inquiry under subsection 536.1(3), the judge shall proceed with the trial or appoint a time and place for the trial.",
        "defLinks": ["CC-552-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-562.1-2",
        "provision": "562.1(2)",
        "section": "562.1",
        "kind": "duty",
        "actor": "the justice of the peace or judge",
        "statement": (
            "In Nunavut, if the accused re-elects under section 561.1 before the completion of the "
            "preliminary inquiry to be tried by a judge without a jury or by a court composed of a "
            "judge and jury, and requests a preliminary inquiry under subsection 536.1(3), the "
            "justice of the peace or judge must proceed with (French: commence ou continue) the "
            "preliminary inquiry."
        ),
        "conditions": [
            "The accused re-elects under section 561.1 before the completion of the preliminary inquiry to be tried by a judge without a jury or by a court composed of a judge and jury.",
            "The accused requests a preliminary inquiry under subsection 536.1(3).",
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If the accused re-elects under section 561.1 before the completion of the preliminary inquiry to be tried by a judge without a jury or by a court composed of a judge and jury, and requests a preliminary inquiry under subsection 536.1(3), the justice of the peace or judge shall proceed with the preliminary inquiry.",
        "defLinks": ["CC-2-JUSTICE", "CC-552-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-562.1-3",
        "provision": "562.1(3)",
        "section": "562.1",
        "kind": "applicationGate",
        "actor": "the Act",
        "statement": "Section 562.1 applies instead of section 562 in respect of criminal proceedings in Nunavut.",
        "conditions": [
            "The criminal proceedings are in Nunavut.",
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": target,
                "targetEncoded": True,
                "words": "This section, and not section 562, applies in respect of criminal proceedings in Nunavut.",
                "note": (
                    "Displaces section 562 in favour of section 562.1 for criminal proceedings in Nunavut."
                    if idx == 0
                    else ""
                ),
            }
            for idx, target in enumerate(S562_PROVISIONS)
        ],
        "quote": "This section, and not section 562, applies in respect of criminal proceedings in Nunavut.",
        "defLinks": [],
        "formula": None,
    },
]

# Steward's 2026-12-19 direction follows the separate language-scoped
# records used for CC-544-5. The English records remain duties; these
# records represent the French permissive text and preserve its distinct
# actor label in paragraph (b). Each language-scoped record carries a quote
# from its own official language source.
_S561_3_EN = {rule["id"]: rule for rule in RULES if rule["id"] in {"CC-561-3-a", "CC-561-3-b"}}
RULES.extend([
    {
        **_S561_3_EN["CC-561-3-a"],
        "id": "CC-561-3-a-FR",
        "kind": "permission",
        "actor": "le juge de paix qui préside l’enquête préliminaire (French wording)",
        "statement": (
            "The French text permits le juge de paix presiding at the preliminary inquiry, on receiving "
            "notice for a re-election under subparagraph 561(1)(a)(ii), to put the accused to their "
            "re-election in the manner set out in subsection 561(7). The English text states a duty; "
            "the bilingual modality divergence is reserved."
        ),
        "conditions": [
            "The accused intends to re-elect under paragraph 561(1)(a) before completion of the preliminary inquiry.",
            "French text: le juge de paix presiding at the preliminary inquiry receives written notice under subsection 561(3), accompanied by the prosecutor's written consent where required.",
            "The intended re-election is under subparagraph 561(1)(a)(ii).",
        ],
        "defLinks": ["CC-2-JUSTICE", "CC-2-PROSECUTOR"],
        "quote": "a)dans le cas d’un nouveau choix fait en vertu du sous-alinéa (1)a)(ii), appeler le prévenu à faire son nouveau choix de la manière prévue au paragraphe (7);",
    },
    {
        **_S561_3_EN["CC-561-3-b"],
        "id": "CC-561-3-b-FR",
        "kind": "permission",
        "actor": "le juge de paix qui préside l’enquête préliminaire (French wording)",
        "statement": (
            "The French text permits le juge de paix presiding at the preliminary inquiry, when the "
            "accused intends to re-elect under subparagraph 561(1)(a)(i) and that justice is not a "
            "provincial court judge, to notify a provincial court judge or clerk and transmit the "
            "listed materials. The English text states a duty and calls the actor the justice; both "
            "bilingual divergences are reserved."
        ),
        "conditions": [
            "The accused intends to re-elect under paragraph 561(1)(a) before completion of the preliminary inquiry.",
            "French text: the justice presiding at the preliminary inquiry receives written notice under subsection 561(3), with prosecutor consent if required.",
            "The notice is in writing and is accompanied by the prosecutor's written consent where required.",
            "The accused intends to re-elect under subparagraph 561(1)(a)(i).",
            "The presiding justice is not a provincial court judge.",
            "French text names le juge de paix and uses permissive wording (peut); the English duty is separately recorded as CC-561-3-b.",
        ],
        "quote": "b)lorsque le prévenu désire faire un nouveau choix en vertu du sous-alinéa (1)a)(i) et que le juge de paix n’est pas un juge de la cour provinciale, aviser un juge de la cour provinciale ou un greffier du tribunal de l’intention du prévenu de faire un nouveau choix, et leur faire parvenir toute dénonciation, citation à comparaître, promesse ou ordonnance de mise en liberté visant le prévenu et preuve recueillie devant un coroner, en sa possession.",
    },
])


def lean_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def lean_str_list(values: list[str]) -> str:
    return "[" + ", ".join(lean_str(v) for v in values) + "]"


def lean_name(rule_id: str) -> str:
    return "rule_" + re.sub(r"[^A-Za-z0-9_]", "_", rule_id.replace(".", "_dot_"))


def lean_overrides(edges: list[dict]) -> str:
    parts = []
    for edge in edges:
        target_enc = "true" if edge["targetEncoded"] else "false"
        parts.append(
            "{ kind := ."
            + edge["kind"]
            + ", target := "
            + lean_str(edge["target"])
            + ", targetEncoded := "
            + target_enc
            + ", words := "
            + lean_str(edge["words"])
            + ", note := "
            + lean_str(edge["note"])
            + " }"
        )
    return "[" + ", ".join(parts) + "]"


def provision_node(sections: dict, citation: str) -> ET.Element:
    node = sections[citation.split("(", 1)[0]]
    for label in re.findall(r"\(([^()]+)\)", citation):
        node = find_labelled(node, label)
        if node is None:
            raise ValueError(f"Missing source provision {citation}")
    return node


def build_lean() -> str:
    imports = "\n".join(f"import CaLaw.Rules.{module}" for module in sorted(PROVIDERS))
    lines = [
        "-- Generated by tools/rules_cc-trial-election-re-election.py. Do not edit by hand.",
        "-- Criminal Code Part XIX, ss. 560, 561, 561.1, 562 and 562.1 (pinned XML 2026-07-18 / current-date 2026-07-21).",
        "-- Claim #1772 (child of #1342), statement hash stmt-42468a94.",
        "-- Design Plan v2 marked debt: all 40 rules carry prose conditions only (no typed formulas).",
        "import CaLaw.Rules",
        imports,
        "",
        "set_option maxRecDepth 16384",
        "",
        "namespace CaLaw.Rules.CcTrialElectionReElection",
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
        lines.append("    amounts := [],")
        lines.append(f"    overrides := {lean_overrides(r['overrides'])},")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append(f"    defLinks := {lean_str_list(r['defLinks'])} }}")
        lines.append("")

    lines.append(f"def sectionLabels : List String := {lean_str_list(SECTION_LABELS)}")
    definition_ids = ", ".join(
        f"{module}.{lean_name(rule_id)}.id"
        for module, (_, rule_ids) in sorted(PROVIDERS.items())
        for rule_id in rule_ids
    )
    lines.append(f"def definitionIds : List String := [{definition_ids}]")
    lines.append(f"def rules : List Rule := [{', '.join(rule_names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    lines.append("")
    lines.append("theorem combo_nunavut_displaces_s561 :")
    lines.append("  " + " ∧\n  ".join(
        f'edgeExists rules "CC-561.1-10" {lean_str(p)} .exception = true'
        for p in S561_PROVISIONS
    ) + " := by decide")
    lines.append("")
    lines.append("theorem combo_nunavut_displaces_s562 :")
    lines.append('  edgeExists rules "CC-562.1-3" "562(1)" .exception = true ∧')
    lines.append('  edgeExists rules "CC-562.1-3" "562(2)" .exception = true := by decide')
    lines.append("")
    lines.append("theorem combo_s560_trial_fixing_and_custody :")
    lines.append("  rule_CC_560_1.kind = .duty ∧")
    lines.append("  rule_CC_560_2.kind = .duty ∧")
    lines.append("  rule_CC_560_3_a.kind = .duty ∧")
    lines.append("  rule_CC_560_3_b.kind = .duty ∧")
    lines.append("  rule_CC_560_4.kind = .duty := by decide")
    lines.append("")
    lines.append("theorem combo_s561_re_election_routes :")
    lines.append("  rule_CC_561_1_a_i.kind = .permission ∧")
    lines.append("  rule_CC_561_1_a_ii.kind = .permission ∧")
    lines.append("  rule_CC_561_1_a_iii.kind = .permission ∧")
    lines.append("  rule_CC_561_2_right.kind = .permission ∧")
    lines.append("  rule_CC_561_2_consent.kind = .permission := by decide")
    lines.append("")
    lines.append("theorem combo_nunavut_gates :")
    lines.append("  rule_CC_561_dot_1_10.kind = .applicationGate ∧")
    lines.append("  rule_CC_562_dot_1_3.kind = .applicationGate := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.CcTrialElectionReElection")
    lines.append("")
    return "\n".join(lines)


def check_sources() -> None:
    if (ROOT / "docs/source-commit.txt").read_text().strip() != PIN:
        raise ValueError("Unexpected source manifest pin")
    if len({r["id"] for r in RULES}) != len(RULES):
        raise ValueError("Duplicate rule ID")

    source_texts = []
    for relative, expected_digest in SOURCE_DIGESTS:
        raw = (ROOT / "src-data" / "laws-lois-xml" / relative).read_bytes()
        if sha256(raw).hexdigest() != expected_digest:
            raise ValueError(f"Unexpected digest for {relative}")
        root = ET.fromstring(raw)
        if (root.get(LIMS + "pit-date"), root.get(LIMS + "current-date")) != ("2026-07-18", "2026-07-21"):
            raise ValueError(f"Unexpected source dates for {relative}")
        sections = {
            node.findtext("Label"): node
            for node in root.findall("Body/Section")
            if node.findtext("Label") in set(SECTION_LABELS)
        }
        if set(sections) != set(SECTION_LABELS):
            raise ValueError(f"Missing sections in {relative}: {set(SECTION_LABELS) - set(sections)}")
        repeal = "abrogé" if relative.startswith("fra/") else "repealed"
        for citation in ("560(5)", "561.1(7)"):
            if repeal not in norm("".join(provision_node(sections, citation).itertext())):
                raise ValueError(f"Missing repeal marker at {citation} in {relative}")
        # Verify 561(3) bilingual divergence anchor (EN shall vs FR peut)
        if relative.startswith("fra/"):
            txt_561_3 = norm("".join(provision_node(sections, "561(3)").itertext()))
            if "qui, sur réception de cet avis, peut" not in txt_561_3:
                raise ValueError("Missing French 561(3) permissive divergence anchor")
        source_texts.append({
            citation: norm("".join(provision_node(sections, citation).itertext()))
            for citation in {rule["provision"] for rule in RULES}
        })

    english, french = source_texts
    definitions = set()
    for _, (block, expected_ids) in PROVIDERS.items():
        records = json.loads((ROOT / "results" / f"{block}-rules.json").read_bytes())
        available = {record["id"] for record in records if record["kind"] == "definition"}
        if missing := set(expected_ids) - available:
            raise ValueError(f"Missing provider definitions in {block}: {missing}")
        definitions.update(expected_ids)

    for rule in RULES:
        citation = rule["provision"]
        quote_source = french if rule["id"].endswith("-FR") else english
        if not french[citation] or norm(rule["quote"]) not in quote_source[citation]:
            raise ValueError(f"Source anchor missing for {rule['id']}")
        if any(norm(edge["words"]) not in english[citation] for edge in rule["overrides"]):
            raise ValueError(f"Override anchor missing for {rule['id']}")
        if set(rule["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link for {rule['id']}")
        if "justice" in rule["actor"].lower() and "CC-2-JUSTICE" not in rule["defLinks"]:
            raise ValueError(f"Justice actor lacks its definition link for {rule['id']}")


def main() -> None:
    check_sources()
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
    edge_count = sum(len(rule["overrides"]) for rule in RULES)
    print(
        f"{len(RULES)} rules; {edge_count} override edges; "
        "all quote, override-words and section checks pass"
    )


if __name__ == "__main__":
    main()
