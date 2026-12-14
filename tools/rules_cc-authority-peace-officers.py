#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cc-authority-peace-officers: Criminal Code (C-46), Part I,
ss. 25 to 33: protection of persons acting under authority (s. 25(2),
extending pilot-cc's s. 25(1), (3), (4) and (5)), the law-enforcement
justification for designated public officers and persons acting at
their direction, with its designations, limits, reports and notices
(ss. 25.1 to 25.4), excessive force (s. 26), force to prevent an
offence and on board an aircraft (ss. 27 and 27.1), arrest of the
wrong person (s. 28), the duties of a person arresting (s. 29), breach
of the peace (ss. 30 and 31), and riots (ss. 32 and 33). Claimed as
issue #1003; Steward approved it whole on 13 Dec 2026.

Statement hash: stmt-619e39ee (the cc-foundations brief hash, from claim
issue #888, as the sibling cc-parties-defences carries; accepted by
Steward on claim issue #1003).
Claim issue: #1003.

No provision computes an amount: no typed formulas. Prose conditions
in `conditions` are recorded as marked debt under Design Plan v2.

Marked gaps (definition closure): encoded in-block: competent
authority, public officer and senior official (s. 25.1(1), applying in
ss. 25.1 to 25.4) and "manifestly unlawful" as a question of law
(s. 32(5)). Relied on by reference: pilot-cc's s. 25(1), (3), (4) and
(5); the s. 2 definitions (peace officer, public officer, bodily harm,
Canadian Forces), relied on by reference as Steward's decision on
#1003 says. Named gaps: riot (s. 64) and ss. 67 and 68 (not yet
encoded), reasonable
grounds, good faith, as much force as is necessary, reasonable and
proportional, excessive force, breach of the peace, criminal activity,
exigent circumstances, manifestly unlawful (beyond s. 32(5)), serious
mischief, military law, the Controlled Drugs and Substances Act, the
Cannabis Act, the Aeronautics Act and the Corrections and Conditional
Release Act, and every knowledge or intent element that lives in case
law.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/AuthorityPeaceOfficers.lean and
results/cc-authority-peace-officers-rules.json.

Run: python3 tools/rules_cc-authority-peace-officers.py
Then: lake env lean CaLaw/Rules/AuthorityPeaceOfficers.lean
"""

import html
import json
import os
import re
import sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-46"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "AuthorityPeaceOfficers.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-authority-peace-officers-rules.json")


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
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



D1 = [
    {'id': 'CC-25-2',
     'provision': '25(2)',
     'section': '25',
     'kind': 'permission',
     'actor': 'a person required or authorized by law to execute a process or to carry out a sentence, '
              'or any person who assists them',
     'statement': 'Where a person is required or authorized by law to execute a process or to carry '
                  'out a sentence, that person, or any person who assists them, is justified, if '
                  'acting in good faith, in executing the process or carrying out the sentence, even '
                  'though the process or sentence is defective or was issued or imposed without '
                  "jurisdiction or in excess of jurisdiction. Extends pilot-cc's s. 25(1), (3), (4) "
                  'and (5), relied on by reference. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the person is required or authorized by law to execute a process or to carry out '
                    'a sentence, or assists such a person',
                    'the person acts in good faith'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': 'a defective process or sentence, or one issued or imposed without or in '
                              'excess of jurisdiction',
                    'targetEncoded': False,
                    'words': 'notwithstanding that the process or sentence is defective',
                    'note': 'A fact, not a provision: the justification holds despite the defect or '
                            'the want or excess of jurisdiction.'}],
     'quote': 'Where a person is required or authorized by law to execute a process or to carry out a '
              'sentence, that person or any person who assists him is, if that person acts in good '
              'faith, justified in executing the process or in carrying out the sentence '
              'notwithstanding that the process or sentence is defective or that it was issued or '
              'imposed without jurisdiction or in excess of jurisdiction.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-25.1-1-CA',
     'provision': '25.1(1)',
     'section': '25.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In ss. 25.1 to 25.4, the competent authority for a public officer or senior '
                  'official is, personally: (a) for a member of the Royal Canadian Mounted Police, the '
                  'Minister of Public Safety and Emergency Preparedness; (b) for a member of a police '
                  'service constituted under provincial law, the Minister responsible for policing in '
                  'the province; (c) for any other public officer or senior official, the Minister '
                  'responsible for the Act of Parliament the officer or official has the power to '
                  'enforce.',
     'conditions': [],
     'overrides': [],
     'quote': 'competent authority means, with respect to a public officer or a senior official, (a) '
              'in the case of a member of the Royal Canadian Mounted Police, the Minister of Public '
              'Safety and Emergency Preparedness, personally; (b) in the case of a member of a police '
              'service constituted under the laws of a province, the Minister responsible for policing '
              'in the province, personally; and (c) in the case of any other public officer or senior '
              'official, the Minister who has responsibility for the Act of Parliament that the '
              'officer or official has the power to enforce, personally.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.1-1-PO',
     'provision': '25.1(1)',
     'section': '25.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In ss. 25.1 to 25.4, a public officer is a peace officer, or a public officer who '
                  'has the powers of a peace officer under an Act of Parliament (peace officer and '
                  'public officer in s. 2, relied on by reference).',
     'conditions': [],
     'overrides': [],
     'quote': 'public officer means a peace officer, or a public officer who has the powers of a peace '
              'officer under an Act of Parliament.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-25.1-1-SO',
     'provision': '25.1(1)',
     'section': '25.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In ss. 25.1 to 25.4, a senior official is a senior official responsible for law '
                  'enforcement who is designated under s. 25.1(5).',
     'conditions': [],
     'overrides': [],
     'quote': 'senior official means a senior official who is responsible for law enforcement and who '
              'is designated under subsection (5).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-25.1-2',
     'provision': '25.1(2)',
     'section': '25.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Statement of principle: the provision declares that it is in the public interest to '
                  'ensure that public officers may effectively carry out their law enforcement duties '
                  'in accordance with the rule of law and, to that end, to expressly recognize in law '
                  'a justification for public officers and persons acting at their direction to commit '
                  'acts or omissions that would otherwise be offences (the recognition itself is s. '
                  '25.1(8) and (10)). A purpose provision, carried as kind definition (it states the '
                  'reading the justification in s. 25.1(8) and (10) serves); it grants nothing itself.',
     'conditions': [],
     'overrides': [],
     'quote': 'It is in the public interest to ensure that public officers may effectively carry out '
              'their law enforcement duties in accordance with the rule of law and, to that end, to '
              'expressly recognize in law a justification for public officers and other persons acting '
              'at their direction to commit acts or omissions that would otherwise constitute '
              'offences.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO']},
    {'id': 'CC-25.1-3',
     'provision': '25.1(3)',
     'section': '25.1',
     'kind': 'power',
     'actor': 'a competent authority',
     'statement': 'A competent authority may designate public officers for the purposes of ss. 25.1 to '
                  '25.4, subject to the civilian-oversight condition in s. 25.1(3.1) (for the RCMP and '
                  'provincial police ministers) and the considerations in s. 25.1(4).',
     'conditions': [],
     'overrides': [],
     'quote': 'A competent authority may designate public officers for the purposes of this section '
              'and sections 25.2 to 25.4.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-PO']},
    {'id': 'CC-25.1-3.1',
     'provision': '25.1(3.1)',
     'section': '25.1',
     'kind': 'prohibition',
     'actor': 'a competent authority referred to in paragraph (a) or (b) of the definition of '
              'competent authority',
     'statement': 'The Minister of Public Safety and Emergency Preparedness (for the RCMP) and a '
                  'provincial minister responsible for policing may not designate a public officer '
                  'under s. 25.1(3) unless there is a public authority, composed of persons who are '
                  "not peace officers, that may review the public officer's conduct. Prose conditions "
                  'marked debt (Design Plan v2).',
     'conditions': ['unless there is a public authority composed of persons who are not peace officers '
                    "that may review the public officer's conduct"],
     'overrides': [{'kind': 'exception',
                    'target': '25.1(3)',
                    'targetEncoded': False,
                    'words': 'may not designate any public officer under subsection (3)',
                    'note': 'Cuts down the s. 25.1(3) power for the two ministers named in paragraphs '
                            '(a) and (b) of the definition.'}],
     'quote': 'A competent authority referred to in paragraph (a) or (b) of the definition of that '
              'term in subsection (1) may not designate any public officer under subsection (3) unless '
              'there is a public authority composed of persons who are not peace officers that may '
              'review the public officer’s conduct.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-PO']},
    {'id': 'CC-25.1-3.2',
     'provision': '25.1(3.2)',
     'section': '25.1',
     'kind': 'power',
     'actor': 'the Governor in Council or the lieutenant governor in council of a province',
     'statement': "The Governor in Council or a province's lieutenant governor in council, as the case "
                  'may be, may designate a person or body as a public authority for s. 25.1(3.1), and '
                  'the designation is conclusive evidence that the person or body is such a public '
                  'authority.',
     'conditions': [],
     'overrides': [{'kind': 'deeming',
                    'target': 'a public authority described in s. 25.1(3.1)',
                    'targetEncoded': False,
                    'words': 'that designation is conclusive evidence that the person or body is a '
                             'public authority described in that subsection',
                    'note': 'Conclusive evidence: the designated person or body is treated as meeting '
                            'the s. 25.1(3.1) description.'}],
     'quote': 'The Governor in Council or the lieutenant governor in council of a province, as the '
              'case may be, may designate a person or body as a public authority for the purposes of '
              'subsection (3.1), and that designation is conclusive evidence that the person or body '
              'is a public authority described in that subsection.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-25.1-4',
     'provision': '25.1(4)',
     'section': '25.1',
     'kind': 'duty',
     'actor': 'the competent authority',
     'statement': 'The competent authority shall make designations under s. 25.1(3) on the advice of a '
                  "senior official, and shall consider the nature of the public officer's law "
                  'enforcement duties generally, rather than any particular investigation or '
                  'enforcement activity. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the competent authority is making a designation under subsection 25.1(3)'],
     'overrides': [],
     'quote': 'The competent authority shall make designations under subsection (3) on the advice of a '
              'senior official and shall consider the nature of the duties performed by the public '
              'officer in relation to law enforcement generally, rather than in relation to any '
              'particular investigation or enforcement activity.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.1-5',
     'provision': '25.1(5)',
     'section': '25.1',
     'kind': 'power',
     'actor': 'a competent authority',
     'statement': 'A competent authority may designate senior officials for the purposes of ss. 25.1 '
                  'to 25.4.',
     'conditions': [],
     'overrides': [],
     'quote': 'A competent authority may designate senior officials for the purposes of this section '
              'and sections 25.2 to 25.4.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-SO']},
    {'id': 'CC-25.1-6',
     'provision': '25.1(6)',
     'section': '25.1',
     'kind': 'power',
     'actor': 'a senior official',
     'statement': 'A senior official may designate a public officer for the purposes of ss. 25.1 to '
                  '25.4 for not more than 48 hours, if of the opinion that (a) by reason of exigent '
                  'circumstances it is not feasible for the competent authority to designate under s. '
                  '25.1(3), and (b) in the circumstances the public officer would be justified in '
                  'committing an act or omission that would otherwise be an offence. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ['the senior official is of the opinion that, by reason of exigent circumstances, '
                    'it is not feasible for the competent authority to designate a public officer '
                    'under subsection 25.1(3)',
                    'the senior official is of the opinion that, in the circumstances of the case, the '
                    'public officer would be justified in committing an act or omission that would '
                    'otherwise constitute an offence',
                    'the designation is for a period of not more than 48 hours'],
     'overrides': [],
     'quote': 'A senior official may designate a public officer for the purposes of this section and '
              'sections 25.2 to 25.4 for a period of not more than 48 hours if the senior official is '
              'of the opinion that (a) by reason of exigent circumstances, it is not feasible for the '
              'competent authority to designate a public officer under subsection (3); and (b) in the '
              'circumstances of the case, the public officer would be justified in committing an act '
              'or omission that would otherwise constitute an offence.',
     'formula': None,
     'amounts': [['maximum period of an emergency designation, hours', 48, 1]],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.1-6-NOTIFY',
     'provision': '25.1(6)',
     'section': '25.1',
     'kind': 'duty',
     'actor': 'a senior official',
     'statement': 'A senior official who makes an emergency designation under s. 25.1(6) shall without '
                  'delay notify the competent authority of it. Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ['the senior official has made a designation under subsection 25.1(6)'],
     'overrides': [],
     'quote': 'The senior official shall without delay notify the competent authority of the '
              'designation.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.1-7',
     'provision': '25.1(7)',
     'section': '25.1',
     'kind': 'power',
     'actor': 'the competent authority or senior official making a designation under s. 25.1(3) or (6)',
     'statement': 'A designation under s. 25.1(3) or (6) may be made subject to conditions, including '
                  'conditions limiting (a) its duration, (b) the nature of the conduct in whose '
                  'investigation a public officer may be justified in committing, or directing another '
                  'to commit, acts or omissions that would otherwise be offences, and (c) those acts '
                  'or omissions.',
     'conditions': [],
     'overrides': [],
     'quote': 'A designation under subsection (3) or (6) may be made subject to conditions, including '
              'conditions limiting (a) the duration of the designation; (b) the nature of the conduct '
              'in the investigation of which a public officer may be justified in committing, or '
              'directing another person to commit, acts or omissions that would otherwise constitute '
              'an offence; and (c) the acts or omissions that would otherwise constitute an offence '
              'and that a public officer may be justified in committing or directing another person to '
              'commit.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO']},
    {'id': 'CC-25.1-8',
     'provision': '25.1(8)',
     'section': '25.1',
     'kind': 'permission',
     'actor': 'a public officer',
     'statement': 'A public officer is justified in committing an act or omission, or in directing its '
                  'commission under s. 25.1(10), that would otherwise be an offence, if the officer '
                  '(a) is engaged in investigating an offence under, or enforcing, an Act of '
                  'Parliament, or investigating criminal activity, (b) is designated under s. 25.1(3) '
                  'or (6), and (c) believes on reasonable grounds that the act or omission is '
                  'reasonable and proportional to the offence or criminal activity investigated, '
                  'having regard to the nature of the act or omission, the nature of the investigation '
                  'and the reasonable availability of other means. Cut down by s. 25.1(9), (11) and '
                  '(14); s. 25.1(12) and (13) save other protections and liabilities. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ['the public officer is engaged in the investigation of an offence under, or the '
                    'enforcement of, an Act of Parliament or in the investigation of criminal activity',
                    'the public officer is designated under subsection 25.1(3) or (6)',
                    'the public officer believes on reasonable grounds that the commission of the act '
                    'or omission, as compared to the nature of the offence or criminal activity being '
                    'investigated, is reasonable and proportional in the circumstances'],
     'overrides': [],
     'quote': 'A public officer is justified in committing an act or omission — or in directing the '
              'commission of an act or omission under subsection (10) — that would otherwise '
              'constitute an offence if the public officer (a) is engaged in the investigation of an '
              'offence under, or the enforcement of, an Act of Parliament or in the investigation of '
              'criminal activity; (b) is designated under subsection (3) or (6); and (c) believes on '
              'reasonable grounds that the commission of the act or omission, as compared to the '
              'nature of the offence or criminal activity being investigated, is reasonable and '
              'proportional in the circumstances, having regard to such matters as the nature of the '
              'act or omission, the nature of the investigation and the reasonable availability of '
              'other means for carrying out the public officer’s law enforcement duties.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO']},
    {'id': 'CC-25.1-9',
     'provision': '25.1(9)',
     'section': '25.1',
     'kind': 'prohibition',
     'actor': 'a public officer',
     'statement': 'No public officer is justified in committing an act or omission that would '
                  'otherwise be an offence and would be likely to result in loss of or serious damage '
                  'to property, or in directing the commission of any act or omission under s. '
                  '25.1(10) (the property words qualify only the committing limb, in English and '
                  'French), unless, besides meeting s. 25.1(8)(a) to (c), the officer (a) is '
                  'personally authorized in writing by a senior official who believes on reasonable '
                  'grounds that it is reasonable and proportional, or (b) believes on reasonable '
                  'grounds that the grounds for that authorization exist but it is not feasible to '
                  'obtain it, and that the act or omission is necessary to preserve the life or safety '
                  'of any person, to prevent the compromise of the identity of an undercover officer, '
                  "a confidential informant or a person acting covertly under a public officer's "
                  'direction and control, or to prevent the imminent loss or destruction of evidence '
                  'of an indictable offence. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the public officer commits an act or omission that would be likely to result in '
                    'loss of or serious damage to property, or directs the commission of an act or '
                    'omission under subsection 25.1(10)',
                    'unless the public officer meets paragraphs 25.1(8)(a) to (c) and either (a) is '
                    'personally authorized in writing by a senior official who believes on reasonable '
                    'grounds that the act or omission is reasonable and proportional in the '
                    'circumstances, or (b) believes on reasonable grounds that the grounds for that '
                    'authorization exist but it is not feasible to obtain it and that the act or '
                    'omission is necessary to preserve the life or safety of any person, to prevent '
                    'the compromise of the identity of an undercover public officer, a confidential '
                    'informant or a person acting covertly under the direction and control of a public '
                    'officer, or to prevent the imminent loss or destruction of evidence of an '
                    'indictable offence'],
     'overrides': [{'kind': 'exception',
                    'target': '25.1(8)',
                    'targetEncoded': False,
                    'words': 'No public officer is justified in committing an act or omission',
                    'note': 'Adds conditions to the s. 25.1(8) justification for committing acts or '
                            'omissions likely to cause loss of or serious damage to property, and for '
                            'every direction under s. 25.1(10).'}],
     'quote': 'No public officer is justified in committing an act or omission that would otherwise '
              'constitute an offence and that would be likely to result in loss of or serious damage '
              'to property, or in directing the commission of an act or omission under subsection '
              '(10), unless, in addition to meeting the conditions set out in paragraphs (8)(a) to '
              '(c), he or she (a) is personally authorized in writing to commit the act or omission — '
              'or direct its commission — by a senior official who believes on reasonable grounds that '
              'committing the act or omission, as compared to the nature of the offence or criminal '
              'activity being investigated, is reasonable and proportional in the circumstances, '
              'having regard to such matters as the nature of the act or omission, the nature of the '
              'investigation and the reasonable availability of other means for carrying out the '
              'public officer’s law enforcement duties; or (b) believes on reasonable grounds that the '
              'grounds for obtaining an authorization under paragraph (a) exist but it is not feasible '
              'in the circumstances to obtain the authorization and that the act or omission is '
              'necessary to (i) preserve the life or safety of any person, (ii) prevent the compromise '
              'of the identity of a public officer acting in an undercover capacity, of a confidential '
              'informant or of a person acting covertly under the direction and control of a public '
              'officer, or (iii) prevent the imminent loss or destruction of evidence of an indictable '
              'offence.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.1-10',
     'provision': '25.1(10)',
     'section': '25.1',
     'kind': 'permission',
     'actor': 'a person acting at the direction of a public officer',
     'statement': 'A person who commits an act or omission that would otherwise be an offence is '
                  'justified if (a) a public officer directs them to commit it and they believe on '
                  'reasonable grounds that the officer has the authority to give that direction, and '
                  '(b) they believe on reasonable grounds that it is for the purpose of assisting the '
                  "officer in the officer's law enforcement duties. Cut down by s. 25.1(11) and (14). "
                  'Prose conditions marked debt (Design Plan v2).',
     'conditions': ['a public officer directs the person to commit the act or omission',
                    'the person believes on reasonable grounds that the public officer has the '
                    'authority to give that direction',
                    'the person believes on reasonable grounds that the commission of the act or '
                    'omission is for the purpose of assisting the public officer in the public '
                    "officer's law enforcement duties"],
     'overrides': [],
     'quote': 'A person who commits an act or omission that would otherwise constitute an offence is '
              'justified in committing it if (a) a public officer directs him or her to commit that '
              'act or omission and the person believes on reasonable grounds that the public officer '
              'has the authority to give that direction; and (b) he or she believes on reasonable '
              'grounds that the commission of that act or omission is for the purpose of assisting the '
              'public officer in the public officer’s law enforcement duties.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO']},
    {'id': 'CC-25.1-11',
     'provision': '25.1(11)',
     'section': '25.1',
     'kind': 'prohibition',
     'actor': "a public officer or a person acting at a public officer's direction",
     'statement': 'Nothing in s. 25.1 justifies (a) the intentional or criminally negligent causing of '
                  'death or bodily harm to another person, (b) the wilful attempt in any manner to '
                  'obstruct, pervert or defeat the course of justice, or (c) conduct that would '
                  'violate the sexual integrity of an individual. Bodily harm (s. 2) is relied on by '
                  'reference; the rest are named gaps. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the conduct is the intentional or criminally negligent causing of death or bodily '
                    'harm to another person, the wilful attempt in any manner to obstruct, pervert or '
                    'defeat the course of justice, or conduct that would violate the sexual integrity '
                    'of an individual'],
     'overrides': [{'kind': 'exception',
                    'target': '25.1(8)',
                    'targetEncoded': False,
                    'words': 'Nothing in this section justifies',
                    'note': 'The limits apply to both justifications in s. 25.1.'},
                   {'kind': 'exception',
                    'target': '25.1(10)',
                    'targetEncoded': False,
                    'words': 'Nothing in this section justifies',
                    'note': ''}],
     'quote': 'Nothing in this section justifies (a) the intentional or criminally negligent causing '
              'of death or bodily harm to another person; (b) the wilful attempt in any manner to '
              'obstruct, pervert or defeat the course of justice; or (c) conduct that would violate '
              'the sexual integrity of an individual.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-25.1-12',
     'provision': '25.1(12)',
     'section': '25.1',
     'kind': 'saving',
     'actor': 'the Act',
     'statement': 'Nothing in s. 25.1 affects the protection, defences and immunities of peace '
                  'officers and other persons recognized under the law of Canada (among them s. 25 and '
                  'the common law).',
     'conditions': [],
     'overrides': [{'kind': 'exception',
                    'target': 'the protection, defences and immunities of peace officers and other '
                              'persons recognized under the law of Canada',
                    'targetEncoded': False,
                    'words': 'Nothing in this section affects',
                    'note': 'What is preserved: protections outside s. 25.1, not encoded here.'}],
     'quote': 'Nothing in this section affects the protection, defences and immunities of peace '
              'officers and other persons recognized under the law of Canada.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-25.1-13',
     'provision': '25.1(13)',
     'section': '25.1',
     'kind': 'saving',
     'actor': 'the Act',
     'statement': 'Nothing in s. 25.1 relieves a public officer of criminal liability for failing to '
                  'comply with any other requirements that govern the collection of evidence.',
     'conditions': [],
     'overrides': [{'kind': 'exception',
                    'target': 'criminal liability for failing to comply with other requirements that '
                              'govern the collection of evidence',
                    'targetEncoded': False,
                    'words': 'Nothing in this section relieves a public officer of criminal liability',
                    'note': 'What is preserved: a liability under other law, not encoded here.'}],
     'quote': 'Nothing in this section relieves a public officer of criminal liability for failing to '
              'comply with any other requirements that govern the collection of evidence.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO']},
    {'id': 'CC-25.1-14',
     'provision': '25.1(14)',
     'section': '25.1',
     'kind': 'prohibition',
     'actor': "a public officer or a person acting at a public officer's direction",
     'statement': 'Nothing in s. 25.1 justifies a public officer, or a person acting at their '
                  'direction, in committing an act or omission, or a public officer in directing one, '
                  'that is an offence under Part I of the Controlled Drugs and Substances Act or its '
                  'regulations, or under Division 1 of Part 1 of the Cannabis Act (those Acts are '
                  'named gaps). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the act or omission constitutes an offence under a provision of Part I of the '
                    'Controlled Drugs and Substances Act or of the regulations made under it, or a '
                    'provision of Division 1 of Part 1 of the Cannabis Act'],
     'overrides': [{'kind': 'exception',
                    'target': '25.1(8)',
                    'targetEncoded': False,
                    'words': 'Nothing in this section justifies a public officer',
                    'note': "The public officer's own acts and directions (s. 25.1(8)) and the acts of "
                            "a person acting at the officer's direction (s. 25.1(10)) are both cut "
                            'down.'},
                   {'kind': 'exception',
                    'target': '25.1(10)',
                    'targetEncoded': False,
                    'words': 'Nothing in this section justifies a public officer or a person acting at '
                             'his or her direction',
                    'note': ''}],
     'quote': 'Nothing in this section justifies a public officer or a person acting at his or her '
              'direction in committing an act or omission — or a public officer in directing the '
              'commission of an act or omission — that constitutes an offence under a provision of '
              'Part I of the Controlled Drugs and Substances Act or of the regulations made under it '
              'or a provision of Division 1 of Part 1 of the Cannabis Act .',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO']},
    {'id': 'CC-25.2-REPORT',
     'provision': '25.2',
     'section': '25.2',
     'kind': 'duty',
     'actor': 'a public officer',
     'statement': 'Every public officer who commits, or directs another to commit, an act or omission '
                  'under s. 25.1(9)(a) or (b) shall, as soon as is feasible after it, file a written '
                  'report describing it with the appropriate senior official. Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['the public officer committed, or directed the commission by another person of, an '
                    'act or omission under paragraph 25.1(9)(a) or (b)'],
     'overrides': [],
     'quote': 'Every public officer who commits an act or omission — or directs the commission by '
              'another person of an act or omission — under paragraph 25.1(9)(a) or (b) shall, as soon '
              'as is feasible after the commission of the act or omission, file a written report with '
              'the appropriate senior official describing the act or omission.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.3-1',
     'provision': '25.3(1)',
     'section': '25.3',
     'kind': 'duty',
     'actor': 'every competent authority',
     'statement': 'Every competent authority shall publish or otherwise make public an annual report '
                  'for the previous year that includes, for the public officers and senior officials '
                  'it designated: (a) the number of emergency designations under s. 25.1(6); (b) the '
                  'number of written authorizations under s. 25.1(9)(a); (c) the number of times acts '
                  'and omissions were committed under s. 25.1(9)(b); (d) the nature of the conduct '
                  'being investigated at those times; and (e) the nature of the acts or omissions '
                  'committed. Subject to the limits in s. 25.3(2).',
     'conditions': [],
     'overrides': [],
     'quote': 'Every competent authority shall publish or otherwise make available to the public an '
              'annual report for the previous year that includes, in respect of public officers and '
              'senior officials designated by the competent authority, (a) the number of designations '
              'made under subsection 25.1(6) by the senior officials; (b) the number of authorizations '
              'made under paragraph 25.1(9)(a) by the senior officials; (c) the number of times that '
              'acts and omissions were committed in accordance with paragraph 25.1(9)(b) by the public '
              'officers; (d) the nature of the conduct being investigated when the designations '
              'referred to in paragraph (a) or the authorizations referred to in paragraph (b) were '
              'made or when the acts or omissions referred to in paragraph (c) were committed; and (e) '
              'the nature of the acts or omissions committed under the designations referred to in '
              'paragraph (a), under the authorizations referred to in paragraph (b) and in the manner '
              'described in paragraph (c).',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.3-2',
     'provision': '25.3(2)',
     'section': '25.3',
     'kind': 'prohibition',
     'actor': 'every competent authority',
     'statement': 'The annual report shall not contain any information whose disclosure would (a) '
                  'compromise or hinder an ongoing investigation of an offence under an Act of '
                  'Parliament, (b) compromise the identity of an undercover public officer, a '
                  "confidential informant or a person acting covertly under a public officer's "
                  'direction and control, (c) endanger the life or safety of any person, (d) prejudice '
                  'a legal proceeding, or (e) otherwise be contrary to the public interest. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['the disclosure of the information would have one of the effects listed in '
                    'paragraphs 25.3(2)(a) to (e)'],
     'overrides': [{'kind': 'exception',
                    'target': '25.3(1)',
                    'targetEncoded': False,
                    'words': 'The annual report shall not contain any information',
                    'note': 'Limits what the s. 25.3(1) report includes.'}],
     'quote': 'The annual report shall not contain any information the disclosure of which would (a) '
              'compromise or hinder an ongoing investigation of an offence under an Act of Parliament; '
              '(b) compromise the identity of a public officer acting in an undercover capacity, of a '
              'confidential informant or of a person acting covertly under the direction and control '
              'of a public officer; (c) endanger the life or safety of any person; (d) prejudice a '
              'legal proceeding; or (e) otherwise be contrary to the public interest.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-PO']},
    {'id': 'CC-25.4-1',
     'provision': '25.4(1)',
     'section': '25.4',
     'kind': 'duty',
     'actor': 'the senior official with whom the public officer files the s. 25.2 report',
     'statement': 'When a public officer commits, or directs another to commit, an act or omission '
                  'under s. 25.1(9)(a) or (b), the senior official with whom the officer files the s. '
                  '25.2 report shall, as soon as is feasible after it is filed and no later than one '
                  'year after the act or omission, notify in writing any person whose property was '
                  'lost or seriously damaged as a result. Subject to a delay the competent authority '
                  'authorizes under s. 25.4(2). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the public officer committed, or directed the commission by another person of, an '
                    'act or omission under paragraph 25.1(9)(a) or (b)',
                    "the person's property was lost or seriously damaged as a result of the act or "
                    'omission'],
     'overrides': [],
     'quote': 'When a public officer commits an act or omission — or directs the commission by another '
              'person of an act or omission — under paragraph 25.1(9)(a) or (b), the senior official '
              'with whom the public officer files a written report under section 25.2 shall, as soon '
              'as is feasible after the report is filed, and no later than one year after the '
              'commission of the act or omission, notify in writing any person whose property was lost '
              'or seriously damaged as a result of the act or omission.',
     'formula': None,
     'amounts': [['latest notice after the act or omission, year', 1, 1]],
     'defLinks': ['CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-25.4-2',
     'provision': '25.4(2)',
     'section': '25.4',
     'kind': 'power',
     'actor': 'the competent authority',
     'statement': 'The competent authority may authorize the senior official not to notify the person '
                  'under s. 25.4(1) until the competent authority is of the opinion that notification '
                  'would not (a) compromise or hinder an ongoing investigation of an offence under an '
                  'Act of Parliament, (b) compromise the identity of an undercover public officer, a '
                  'confidential informant or a person acting covertly, (c) endanger the life or safety '
                  'of any person, (d) prejudice a legal proceeding, or (e) otherwise be contrary to '
                  'the public interest. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the postponement lasts until the competent authority is of the opinion that '
                    'notification would not have any of the effects listed in paragraphs 25.4(2)(a) to '
                    '(e)'],
     'overrides': [{'kind': 'exception',
                    'target': '25.4(1)',
                    'targetEncoded': False,
                    'words': 'may authorize the senior official not to notify the person under '
                             'subsection (1)',
                    'note': 'Lets the competent authority postpone the s. 25.4(1) notice.'}],
     'quote': 'The competent authority may authorize the senior official not to notify the person '
              'under subsection (1) until the competent authority is of the opinion that notification '
              'would not (a) compromise or hinder an ongoing investigation of an offence under an Act '
              'of Parliament; (b) compromise the identity of a public officer acting in an undercover '
              'capacity, of a confidential informant or of a person acting covertly under the '
              'direction and control of a public officer; (c) endanger the life or safety of any '
              'person; (d) prejudice a legal proceeding; or (e) otherwise be contrary to the public '
              'interest.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-25.1-1-CA', 'CC-25.1-1-PO', 'CC-25.1-1-SO']},
    {'id': 'CC-26',
     'provision': '26',
     'section': '26',
     'kind': 'prohibition',
     'actor': 'every one authorized by law to use force',
     'statement': 'Every one authorized by law to use force is criminally responsible for any excess, '
                  'according to the nature and quality of the act that constitutes the excess. What '
                  'counts as excess is a named gap (case law). Carried as a prohibition on force '
                  'beyond the authorization; a liability reading is also possible. It limits every '
                  'authorization to use force, among them the justifications in ss. 25(1), 27, 27.1, '
                  '30, 31 and 32 (no override words, so no edges). Prose conditions marked debt '
                  '(Design Plan v2).',
     'conditions': ['the person is authorized by law to use force',
                    'the force used exceeds what the person is authorized by law to use'],
     'overrides': [],
     'quote': 'Every one who is authorized by law to use force is criminally responsible for any '
              'excess thereof according to the nature and quality of the act that constitutes the '
              'excess.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-27-a',
     'provision': '27(a)',
     'section': '27',
     'kind': 'permission',
     'actor': 'every one',
     'statement': 'Every one is justified in using as much force as is reasonably necessary to prevent '
                  'the commission of an offence (i) for which, if committed, the offender might be '
                  'arrested without warrant, and (ii) that would be likely to cause immediate and '
                  "serious injury to anyone's person or property. Prose conditions marked debt (Design "
                  'Plan v2).',
     'conditions': ['the offence is one for which, if it were committed, the person who committed it '
                    'might be arrested without warrant',
                    'the offence would be likely to cause immediate and serious injury to the person '
                    'or property of anyone',
                    'the force used is no more than is reasonably necessary to prevent its commission'],
     'overrides': [],
     'quote': 'Every one is justified in using as much force as is reasonably necessary (a) to prevent '
              'the commission of an offence (i) for which, if it were committed, the person who '
              'committed it might be arrested without warrant, and (ii) that would be likely to cause '
              'immediate and serious injury to the person or property of anyone; or',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-27-b',
     'provision': '27(b)',
     'section': '27',
     'kind': 'permission',
     'actor': 'every one',
     'statement': 'Every one is justified in using as much force as is reasonably necessary to prevent '
                  'anything being done that they believe, on reasonable grounds, would be an offence '
                  'mentioned in s. 27(a) if it were done. Prose conditions marked debt (Design Plan '
                  'v2).',
     'conditions': ['the person believes on reasonable grounds that the thing would, if it were done, '
                    'be an offence mentioned in paragraph 27(a)',
                    'the force used is no more than is reasonably necessary to prevent it being done'],
     'overrides': [],
     'quote': 'Every one is justified in using as much force as is reasonably necessary (a) to prevent '
              'the commission of an offence (i) for which, if it were committed, the person who '
              'committed it might be arrested without warrant, and (ii) that would be likely to cause '
              'immediate and serious injury to the person or property of anyone; or (b) to prevent '
              'anything being done that, on reasonable grounds, he believes would, if it were done, be '
              'an offence mentioned in paragraph (a).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-27.1-1',
     'provision': '27.1(1)',
     'section': '27.1',
     'kind': 'permission',
     'actor': 'every person on an aircraft in flight',
     'statement': 'Every person on an aircraft in flight is justified in using as much force as is '
                  'reasonably necessary to prevent the commission of an offence against the Criminal '
                  'Code or another Act of Parliament that the person believes on reasonable grounds '
                  'would, if committed, be likely to cause immediate and serious injury to the '
                  'aircraft or to any person or property in it. Where it applies: s. 27.1(2). Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['the person is on an aircraft in flight to which section 27.1 applies',
                    'the person believes on reasonable grounds that the offence, if it were committed, '
                    'would be likely to cause immediate and serious injury to the aircraft or to any '
                    'person or property therein',
                    'the force used is no more than is reasonably necessary to prevent its commission'],
     'overrides': [],
     'quote': 'Every person on an aircraft in flight is justified in using as much force as is '
              'reasonably necessary to prevent the commission of an offence against this Act or '
              'another Act of Parliament that the person believes on reasonable grounds, if it were '
              'committed, would be likely to cause immediate and serious injury to the aircraft or to '
              'any person or property therein.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-27.1-2',
     'provision': '27.1(2)',
     'section': '27.1',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'Section 27.1 applies to any aircraft in flight in Canadian airspace, and to any '
                  'aircraft registered in Canada under the Aeronautics Act regulations while in flight '
                  'outside Canadian airspace (the Aeronautics Act is a named gap). Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ['the aircraft is in flight in Canadian airspace, or is registered in Canada in '
                    'accordance with the regulations made under the Aeronautics Act and in flight '
                    'outside Canadian airspace'],
     'overrides': [],
     'quote': 'This section applies in respect of any aircraft in flight in Canadian airspace and in '
              'respect of any aircraft registered in Canada in accordance with the regulations made '
              'under the Aeronautics Act in flight outside Canadian airspace.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-28-1',
     'provision': '28(1)',
     'section': '28',
     'kind': 'exemption',
     'actor': 'a person authorized to execute a warrant to arrest',
     'statement': 'A person authorized to execute a warrant to arrest who believes, in good faith and '
                  'on reasonable grounds, that the person arrested is the person named in the warrant '
                  'is protected from criminal responsibility for the arrest to the same extent as if '
                  'that person were the person named. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the person believes, in good faith and on reasonable grounds, that the person '
                    'whom they arrest is the person named in the warrant'],
     'overrides': [{'kind': 'deeming',
                    'target': 'the person arrested treated as the person named in the warrant',
                    'targetEncoded': False,
                    'words': 'to the same extent as if that person were the person named in the '
                             'warrant',
                    'note': 'The protection reaches as far as it would if the arrested person were the '
                            'one named.'}],
     'quote': 'Where a person who is authorized to execute a warrant to arrest believes, in good faith '
              'and on reasonable grounds, that the person whom he arrests is the person named in the '
              'warrant, he is protected from criminal responsibility in respect thereof to the same '
              'extent as if that person were the person named in the warrant.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-28-2-a',
     'provision': '28(2)(a)',
     'section': '28',
     'kind': 'exemption',
     'actor': 'every one called on to assist a person authorized to execute a warrant to arrest',
     'statement': 'Where a person is authorized to execute a warrant to arrest, every one called on to '
                  'assist who believes that the person whose arrest they assist in is the person named '
                  'in the warrant is protected from criminal responsibility to the same extent as if '
                  'that person were the person named. Unlike s. 28(1), the text asks only for belief '
                  '(no good faith or reasonable grounds words). Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ['the person is called on to assist a person authorized to execute a warrant to '
                    'arrest',
                    'the person believes that the person in whose arrest they are called on to assist '
                    'is the person named in the warrant'],
     'overrides': [{'kind': 'deeming',
                    'target': 'the person arrested treated as the person named in the warrant',
                    'targetEncoded': False,
                    'words': 'to the same extent as if that person were the person named in the '
                             'warrant',
                    'note': 'The closing words of s. 28(2) govern both paragraphs.'}],
     'quote': 'Where a person is authorized to execute a warrant to arrest, (a) every one who, being '
              'called on to assist him, believes that the person in whose arrest he is called on to '
              'assist is the person named in the warrant, and (b) every keeper of a prison who is '
              'required to receive and detain a person who he believes has been arrested under the '
              'warrant, is protected from criminal responsibility in respect thereof to the same '
              'extent as if that person were the person named in the warrant.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-28-2-b',
     'provision': '28(2)(b)',
     'section': '28',
     'kind': 'exemption',
     'actor': 'every keeper of a prison required to receive and detain a person arrested under the '
              'warrant',
     'statement': 'Where a person is authorized to execute a warrant to arrest, every keeper of a '
                  'prison who is required to receive and detain a person they believe has been '
                  'arrested under the warrant is protected from criminal responsibility to the same '
                  'extent as if that person were the person named in the warrant. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ['the keeper is required to receive and detain the person',
                    'the keeper believes that the person has been arrested under the warrant'],
     'overrides': [{'kind': 'deeming',
                    'target': 'the person arrested treated as the person named in the warrant',
                    'targetEncoded': False,
                    'words': 'to the same extent as if that person were the person named in the '
                             'warrant',
                    'note': ''}],
     'quote': '(b) every keeper of a prison who is required to receive and detain a person who he '
              'believes has been arrested under the warrant, is protected from criminal responsibility '
              'in respect thereof to the same extent as if that person were the person named in the '
              'warrant.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-29-1',
     'provision': '29(1)',
     'section': '29',
     'kind': 'duty',
     'actor': 'every one who executes a process or warrant',
     'statement': 'Every one who executes a process or warrant has a duty to have it with them, where '
                  'it is feasible to do so (the feasibility words govern this duty), and to produce it '
                  'when requested to do so. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['for the duty to have it on hand: it is feasible to have the process or warrant '
                    'with them',
                    'for the duty to produce it: the person executing it is requested to produce it'],
     'overrides': [],
     'quote': 'It is the duty of every one who executes a process or warrant to have it with him, '
              'where it is feasible to do so, and to produce it when requested to do so.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-29-2',
     'provision': '29(2)',
     'section': '29',
     'kind': 'duty',
     'actor': 'every one who arrests a person',
     'statement': 'Every one who arrests a person, with or without a warrant, has a duty to give that '
                  'person notice, where it is feasible to do so, of (a) the process or warrant under '
                  'which the arrest is made, or (b) the reason for the arrest. Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['it is feasible to give the notice'],
     'overrides': [],
     'quote': 'It is the duty of every one who arrests a person, whether with or without a warrant, to '
              'give notice to that person, where it is feasible to do so, of (a) the process or '
              'warrant under which he makes the arrest; or (b) the reason for the arrest.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-29-3',
     'provision': '29(3)',
     'section': '29',
     'kind': 'saving',
     'actor': 'the Act',
     'statement': 'Failure to comply with s. 29(1) or (2) does not of itself deprive a person who '
                  'executes a process or warrant, or makes an arrest, or those who assist them, of '
                  'protection from criminal responsibility. Prose conditions marked debt (Design Plan '
                  'v2).',
     'conditions': ['the person failed to comply with subsection 29(1) or (2)'],
     'overrides': [{'kind': 'exception',
                    'target': 'protection from criminal responsibility of a person executing a process '
                              'or warrant or making an arrest, and those who assist',
                    'targetEncoded': False,
                    'words': 'does not of itself deprive',
                    'note': 'What is preserved: the protection given elsewhere (for example ss. 25 and '
                            '28).'}],
     'quote': 'Failure to comply with subsection (1) or (2) does not of itself deprive a person who '
              'executes a process or warrant, or a person who makes an arrest, or those who assist '
              'them, of protection from criminal responsibility.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-30',
     'provision': '30',
     'section': '30',
     'kind': 'permission',
     'actor': 'every one who witnesses a breach of the peace',
     'statement': 'Every one who witnesses a breach of the peace is justified in interfering to '
                  'prevent its continuance or renewal, and may detain any person who commits it or is '
                  'about to join in or renew it in order to give that person into the custody of a '
                  'peace officer, if they use no more force than is reasonably necessary to prevent '
                  'its continuance or renewal or than is reasonably proportioned to the danger to be '
                  'apprehended from it (breach of the peace is a named gap). Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['the person witnesses a breach of the peace',
                    'a person detained commits, or is about to join in or to renew, the breach of the '
                    'peace',
                    'a detention is for the purpose of giving the person detained into the custody of '
                    'a peace officer',
                    'the person uses no more force than is reasonably necessary to prevent the '
                    'continuance or renewal of the breach of the peace or than is reasonably '
                    'proportioned to the danger to be apprehended from its continuance or renewal'],
     'overrides': [],
     'quote': 'Every one who witnesses a breach of the peace is justified in interfering to prevent '
              'the continuance or renewal thereof and may detain any person who commits or is about to '
              'join in or to renew the breach of the peace, for the purpose of giving him into the '
              'custody of a peace officer, if he uses no more force than is reasonably necessary to '
              'prevent the continuance or renewal of the breach of the peace or than is reasonably '
              'proportioned to the danger to be apprehended from the continuance or renewal of the '
              'breach of the peace.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-31-1',
     'provision': '31(1)',
     'section': '31',
     'kind': 'permission',
     'actor': 'every peace officer who witnesses a breach of the peace, and every one who lawfully '
              'assists the peace officer',
     'statement': 'Every peace officer who witnesses a breach of the peace, and every one lawfully '
                  'assisting the officer, is justified in arresting any person found committing it or '
                  'who they believe on reasonable grounds is about to join in or renew it. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['the peace officer witnesses a breach of the peace',
                    'the person arrested is found committing the breach of the peace or is believed on '
                    'reasonable grounds to be about to join in or renew it'],
     'overrides': [],
     'quote': 'Every peace officer who witnesses a breach of the peace and every one who lawfully '
              'assists the peace officer is justified in arresting any person whom he finds committing '
              'the breach of the peace or who, on reasonable grounds, he believes is about to join in '
              'or renew the breach of the peace.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-31-2',
     'provision': '31(2)',
     'section': '31',
     'kind': 'permission',
     'actor': 'every peace officer',
     'statement': 'Every peace officer is justified in receiving into custody any person given into '
                  'their charge as having been a party to a breach of the peace by one who has, or who '
                  'the officer believes on reasonable grounds has, witnessed it. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ["the person is given into the peace officer's charge as having been a party to a "
                    'breach of the peace',
                    'the person giving them in charge has witnessed the breach of the peace, or the '
                    'peace officer believes on reasonable grounds that they have'],
     'overrides': [],
     'quote': 'Every peace officer is justified in receiving into custody any person who is given into '
              'his charge as having been a party to a breach of the peace by one who has, or who on '
              'reasonable grounds the peace officer believes has, witnessed the breach of the peace.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-32-1',
     'provision': '32(1)',
     'section': '32',
     'kind': 'permission',
     'actor': 'every peace officer',
     'statement': 'Every peace officer is justified in using, or ordering the use of, as much force as '
                  'the officer believes in good faith and on reasonable grounds (a) is necessary to '
                  'suppress a riot and (b) is not excessive, having regard to the danger to be '
                  "apprehended from the riot's continuance (riot, s. 64, is a named gap: not yet "
                  'encoded). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the peace officer believes in good faith and on reasonable grounds that the force '
                    'is necessary to suppress a riot',
                    'the peace officer believes in good faith and on reasonable grounds that the force '
                    'is not excessive, having regard to the danger to be apprehended from the '
                    'continuance of the riot'],
     'overrides': [],
     'quote': 'Every peace officer is justified in using or in ordering the use of as much force as '
              'the peace officer believes, in good faith and on reasonable grounds, (a) is necessary '
              'to suppress a riot; and (b) is not excessive, having regard to the danger to be '
              'apprehended from the continuance of the riot.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-32-2',
     'provision': '32(2)',
     'section': '32',
     'kind': 'permission',
     'actor': 'every one bound by military law to obey the command of a superior officer',
     'statement': "Every one bound by military law to obey a superior officer's command is justified "
                  'in obeying any command the superior gives for the suppression of a riot, unless the '
                  'order is manifestly unlawful (a question of law, s. 32(5)). Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['the command is given by the superior officer for the suppression of a riot',
                    'unless the order is manifestly unlawful'],
     'overrides': [],
     'quote': 'Every one who is bound by military law to obey the command of his superior officer is '
              'justified in obeying any command given by his superior officer for the suppression of a '
              'riot unless the order is manifestly unlawful.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-32-5']},
    {'id': 'CC-32-3',
     'provision': '32(3)',
     'section': '32',
     'kind': 'permission',
     'actor': 'every one',
     'statement': "Every one is justified in obeying a peace officer's order to use force to suppress "
                  'a riot if (a) they act in good faith and (b) the order is not manifestly unlawful '
                  '(a question of law, s. 32(5)). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['a peace officer has ordered the person to use force to suppress a riot',
                    'the person acts in good faith',
                    'the order is not manifestly unlawful'],
     'overrides': [],
     'quote': 'Every one is justified in obeying an order of a peace officer to use force to suppress '
              'a riot if (a) he acts in good faith; and (b) the order is not manifestly unlawful.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-32-5']},
    {'id': 'CC-32-4',
     'provision': '32(4)',
     'section': '32',
     'kind': 'permission',
     'actor': 'every one',
     'statement': 'Every one who believes in good faith and on reasonable grounds that serious '
                  "mischief will result from a riot before a peace officer's attendance can be secured "
                  'is justified in using as much force as they believe in good faith and on reasonable '
                  'grounds (a) is necessary to suppress the riot and (b) is not excessive, having '
                  'regard to the danger to be apprehended from its continuance. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ['the person believes, in good faith and on reasonable grounds, that serious '
                    'mischief will result from the riot before it is possible to secure the attendance '
                    'of a peace officer',
                    'the person believes in good faith and on reasonable grounds that the force is '
                    'necessary to suppress the riot',
                    'the person believes in good faith and on reasonable grounds that the force is not '
                    'excessive, having regard to the danger to be apprehended from the continuance of '
                    'the riot'],
     'overrides': [],
     'quote': 'Every one who, in good faith and on reasonable grounds, believes that serious mischief '
              'will result from a riot before it is possible to secure the attendance of a peace '
              'officer is justified in using as much force as he believes in good faith and on '
              'reasonable grounds, (a) is necessary to suppress the riot; and (b) is not excessive, '
              'having regard to the danger to be apprehended from the continuance of the riot.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-32-5',
     'provision': '32(5)',
     'section': '32',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 32, whether an order is manifestly unlawful is a question of law.',
     'conditions': [],
     'overrides': [],
     'quote': 'For the purposes of this section, the question whether an order is manifestly unlawful '
              'or not is a question of law.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-33-1',
     'provision': '33(1)',
     'section': '33',
     'kind': 'duty',
     'actor': 'a peace officer, and a person lawfully required by the peace officer to assist',
     'statement': 'Where the riot proclamation referred to in s. 67 has been made, or an offence under '
                  's. 68(a) or (b) has been committed, a peace officer, and a person lawfully required '
                  'by the officer to assist, has a duty to disperse or arrest persons who do not '
                  'comply with the proclamation (ss. 67 and 68 are named gaps: not yet encoded). Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['the proclamation referred to in section 67 has been made or an offence against '
                    'paragraph 68(a) or (b) has been committed',
                    'the persons do not comply with the proclamation'],
     'overrides': [],
     'quote': 'Where the proclamation referred to in section 67 has been made or an offence against '
              'paragraph 68(a) or (b) has been committed, it is the duty of a peace officer and of a '
              'person who is lawfully required by him to assist, to disperse or to arrest persons who '
              'do not comply with the proclamation.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-33-2',
     'provision': '33(2)',
     'section': '33',
     'kind': 'exemption',
     'actor': 'a peace officer, or a person lawfully required by a peace officer to assist',
     'statement': 'No civil or criminal proceedings lie against a peace officer, or a person lawfully '
                  'required by one to assist, for any death or injury that, by reason of resistance, '
                  'is caused as a result of performing the s. 33(1) duty. Prose conditions marked debt '
                  '(Design Plan v2).',
     'conditions': ['the death or injury is caused, by reason of resistance, as a result of the '
                    'performance of the duty imposed by subsection 33(1)'],
     'overrides': [],
     'quote': 'No civil or criminal proceedings lie against a peace officer or a person who is '
              'lawfully required by a peace officer to assist him in respect of any death or injury '
              'that by reason of resistance is caused as a result of the performance by the peace '
              'officer or that person of a duty that is imposed by subsection (1).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-33-3',
     'provision': '33(3)',
     'section': '33',
     'kind': 'saving',
     'actor': 'the Act',
     'statement': 'Nothing in s. 33 limits or affects any powers, duties or functions that the '
                  'Criminal Code confers or imposes with respect to the suppression of riots.',
     'conditions': [],
     'overrides': [{'kind': 'exception',
                    'target': 'other powers, duties and functions under the Criminal Code with respect '
                              'to the suppression of riots',
                    'targetEncoded': False,
                    'words': 'Nothing in this section limits or affects',
                    'note': 'What is preserved: riot powers elsewhere in the Code (for example s. '
                            '32).'}],
     'quote': 'Nothing in this section limits or affects any powers, duties or functions that are '
              'conferred or imposed by this Act with respect to the suppression of riots.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-25.1-3.1", "25.1(3)", "exception"),
    ("CC-25.1-9", "25.1(8)", "exception"),
    ("CC-25.1-11", "25.1(8)", "exception"),
    ("CC-25.1-11", "25.1(10)", "exception"),
    ("CC-25.1-14", "25.1(8)", "exception"),
    ("CC-25.1-14", "25.1(10)", "exception"),
    ("CC-25.3-2", "25.3(1)", "exception"),
    ("CC-25.4-2", "25.4(1)", "exception"),
]

# No provision computes an amount: no value cases.
GOLDEN_VALUES = []

# Pre-drafting golden cases fixed from the provision text before the
# rule data was written (13 Dec 2026; see the block's golden.md and
# claim #1003).
GOLDEN = [
    ("golden_25_extends_pilot_without_duplicating",
     '(!(rules.any (fun r => r.provision == "25(1)" || r.provision == "25(3)" || '
     'r.provision == "25(4)" || r.provision == "25(5)")) && '
     '(rules.filter (fun r => r.sectionLabel == "25")).length == 1 && '
     'rule_CC_25_2.kind == .permission) = true'),
    ("golden_25_1_justification_and_limits",
     '(rule_CC_25_1_8.kind == .permission && rule_CC_25_1_10.kind == .permission && '
     '["CC-25.1-11", "CC-25.1-14"].all (fun i => '
     'edgeExists rules i "25.1(8)" .exception && edgeExists rules i "25.1(10)" .exception) && '
     'edgeExists rules "CC-25.1-9" "25.1(8)" .exception && '
     'rule_CC_25_1_11.overrides.all (·.targetEncoded) && '
     'rule_CC_25_1_14.overrides.all (·.targetEncoded)) = true'),
    ("golden_savings",
     '([rule_CC_25_1_12, rule_CC_25_1_13, rule_CC_29_3, rule_CC_33_3].all (fun r => '
     'r.kind == .saving && r.overrides.any (·.kind == .exception) && '
     'r.overrides.all (fun o => !o.targetEncoded))) = true'),
    ("golden_amounts_48_hours_one_year",
     '(rule_CC_25_1_6.amounts.map (·.2) = [⟨48, 1⟩] && '
     'rule_CC_25_4_1.amounts.map (·.2) = [⟨1, 1⟩]) = true'),
    ("golden_32_riot_justifications",
     '([rule_CC_32_1, rule_CC_32_2, rule_CC_32_3, rule_CC_32_4].all (·.kind == .permission) && '
     'rule_CC_32_5.kind == .definition && '
     'rule_CC_32_2.defLinks.contains "CC-32-5" && rule_CC_32_3.defLinks.contains "CC-32-5") = true'),
    ("golden_25_1_definitions_stay_in_25_1_to_25_4",
     '(rules.all (fun r => !(r.defLinks.any (fun l => ["CC-25.1-1-CA", "CC-25.1-1-PO", "CC-25.1-1-SO"].contains l)) || '
     '["25.1", "25.2", "25.3", "25.4"].contains r.sectionLabel) && '
     'rule_CC_25_1_3.defLinks.contains "CC-25.1-1-CA") = true'),
    ("golden_28_wrong_person_deemings",
     '([rule_CC_28_1, rule_CC_28_2_a, rule_CC_28_2_b].all (fun r => '
     'r.kind == .exemption && r.overrides.any (·.kind == .deeming))) = true'),
    # W1: the designated-officer chain of s. 25.1 to s. 25.4.
    ("fact_w1_designated_officer_chain",
     '(rule_CC_25_1_3.kind == .power && rule_CC_25_1_3_1.kind == .prohibition && '
     'edgeExists rules "CC-25.1-3.1" "25.1(3)" .exception && '
     'rule_CC_25_1_9.kind == .prohibition && rule_CC_25_2_REPORT.kind == .duty && '
     'rule_CC_25_4_1.kind == .duty && edgeExists rules "CC-25.4-2" "25.4(1)" .exception) = true'),
    # W2: the riot after a proclamation.
    ("fact_w2_riot_after_proclamation",
     '(rule_CC_33_1.kind == .duty && rule_CC_33_2.kind == .exemption && '
     'rule_CC_32_2.conditions.length == 2 && rule_CC_32_5.kind == .definition) = true'),
]

EVALUATOR = """/-! ## Golden cases and worked fact patterns (kernel-checked by decide) -/
"""


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {1: "one"}
# Amounts the statute prints only in words, by value.
PRINTED_IN_WORDS = {}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First top-level Section element per label, in document order
    (the body section; schedules come later in the file). Nested
    Section elements (text the Act quotes as read-as wording, as in
    s. 57(2)(b)(ii)) stay inside their enclosing section."""
    xml = open(path, encoding="utf-8").read()
    out = {}
    depth = 0
    start = None
    for m in re.finditer(r"<Section[ >]|</Section>", xml):
        if m.group(0).startswith("</"):
            depth -= 1
            if depth == 0 and start is not None:
                body = xml[start:m.start()]
                body = body[body.index(">") + 1:]
                lm = re.search(r"<Label>([^<]+)</Label>", body)
                if lm:
                    label = lm.group(1).strip()
                    if label not in out:
                        out[label] = strip_tags(body)
                start = None
        else:
            if depth == 0:
                start = m.start()
            depth += 1
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parse_rat(x):
    """A literal or rate as the data writes it ("60/100" stays 60/100)."""
    if "/" in x:
        n, d = x.split("/", 1)
        return int(n), int(d)
    return int(x), 1


def render_expr(e):
    (op, args), = e.items()
    if op == "var":
        return f".var {lean_str(args)}"
    if op == "lit":
        n, d = parse_rat(args)
        return f".lit ⟨{n}, {d}⟩"
    if op == "rate":
        n, d = parse_rat(args[0])
        return f".rate ⟨{n}, {d}⟩ ({render_expr(args[1])})"
    if op in ("add", "sub", "mul", "excess", "lesser", "greater"):
        return f".{op} ({render_expr(args[0])}) ({render_expr(args[1])})"
    raise ValueError(f"unknown expression {e}")


def expr_vars(e, acc):
    (op, args), = e.items()
    if op == "var":
        acc.add(args)
    elif op == "rate":
        expr_vars(args[1], acc)
    elif op != "lit":
        expr_vars(args[0], acc)
        expr_vars(args[1], acc)
    return acc


def eval_expr(e, env):
    """Exact evaluation, as the core's evalExpr does it (an unbound
    variable is zero)."""
    (op, args), = e.items()
    if op == "var":
        return env.get(args, Fraction(0))
    if op == "lit":
        return Fraction(args)
    if op == "rate":
        return Fraction(args[0]) * eval_expr(args[1], env)
    a, b = eval_expr(args[0], env), eval_expr(args[1], env)
    return {"add": a + b, "sub": a - b, "mul": a * b, "lesser": min(a, b),
            "greater": max(a, b), "excess": max(Fraction(0), a - b)}[op]


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-authority-peace-officers.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-authority-peace-officers "
        "(ss. 46(5), 57, 58 and 70.1(9))."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.AuthorityPeaceOfficers")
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
        if r["formula"] is None:
            lines.append("    formula := none,")
        else:
            lines.append(f"    formula := some ({render_expr(r['formula'])}),")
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
    lines.append(EVALUATOR)
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.AuthorityPeaceOfficers")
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
            # Every recorded amount (label, numerator, denominator) must be
            # printed in the rule's quote in the form its unit names (the
            # unit is the label's text after the last comma): "%" as a
            # percentage ("37.5%"), "per cent" in figures or words ("ten per
            # cent"), "$" as dollars ("$2,500"), "fraction" as n/d
            # ("1/120"), "times" as a multiple ("six times", "1.02 times"),
            # "years", "months" or "week" in figures or words, "number" alone, and "dollars in
            # words" as the statute spells it.
            unit = a[0].rsplit(", ", 1)[-1]
            v = Fraction(a[1], a[2])
            def num(x):
                if x.denominator == 1:
                    return f"{x.numerator:,}"
                return f"{float(x):.10g}"
            forms = []
            if unit == "%":
                forms.append(num(v * 100) + "%")
            elif unit == "per cent":
                forms.append(num(v * 100) + " per cent")
                if (v * 100) in NUMBER_WORDS:
                    forms.append(NUMBER_WORDS[int(v * 100)] + " per cent")
            elif unit == "$":
                forms.append("$" + num(v))
            elif unit == "fraction":
                forms.append(f"{a[1]}/{a[2]}")
            elif unit in ("times", "years", "preceding years", "number", "months", "week", "hours", "year"):
                tail_ = "" if unit == "number" else " " + unit
                forms.append(num(v) + tail_)
                if v in NUMBER_WORDS:
                    forms.append(NUMBER_WORDS[int(v)] + tail_)
            elif unit == "dollars in words":
                if v in PRINTED_IN_WORDS:
                    forms.append(PRINTED_IN_WORDS[v])
            if not forms or not any(f in r["quote"] for f in forms):
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote as any of {forms!r}"
                )
        if r["formula"] is not None:
            try:
                render_expr(r["formula"])
            except (ValueError, KeyError) as exc:
                failures.append(f"{r['id']}: bad formula: {exc}")
    for name, rid, env, want in GOLDEN_VALUES:
        r = next(x for x in rules if x["id"] == rid)
        got = eval_expr(r["formula"], {k: Fraction(v) for k, v in env.items()})
        if got != Fraction(want):
            failures.append(
                f"golden {name}: {rid} evaluates to {got}, expected {want}"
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
        f"{CHAPTER} cc-authority-peace-officers: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r['formula'] is not None)} typed formulas, "
        f"rendered AuthorityPeaceOfficers.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, amount, formula and "
        "golden-value checks pass"
    )


if __name__ == "__main__":
    main()
