#!/usr/bin/env python3
# Drafting family: Anthropic Claude (Claude Code, Opus 5.5)
# Reading family: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cc-theft-devices-misappropriation: Criminal Code (C-46),
Part IX, ss. 333.11, 333.2 and 335 to 342.2: consecutive sentences for
aggravated motor vehicle theft (s. 333.11), electronic devices for motor
vehicle theft (s. 333.2), taking a motor vehicle or vessel without
consent (s. 335), criminal breach of trust (s. 336), cattle (s. 338),
drift timber (s. 339), destroying documents of title (s. 340),
fraudulent concealment (s. 341), credit cards and credit card data
(ss. 342 and 342.01), unauthorized use of a computer (s. 342.1) and
devices for computer offences or mischief (s. 342.2). Section 337 is
repealed (2018, c. 29, s. 33) and has no rule; s. 333.1 stays in
cc-theft-robbery. Claimed as issue #1249; Steward approved it whole on
16 Dec 2026 under the scope approved on #1139.

Statement hash: stmt-aa6b1e30 (the child hash Steward gave on claim
issue #1249).
Claim issue: #1249.

Source: Justice Canada laws-lois-xml commit
855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/C-46.xml and
fra/lois/C-46.xml (lims:pit-date 2026-07-18, current-date 2026-07-21).
Section 333.11 is in force from 15 Jul 2026 (2026, c. 11, s. 9) and
s. 333.2 from 20 Jul 2024 (2024, c. 17, s. 370).

No provision computes an amount: no typed formulas. Maximum terms are
recorded in amounts and checked against the quotes. Prose conditions in
`conditions` are recorded as marked debt under Design Plan v2.

Definition closure: encoded in-block are coastal waters of Canada,
lumber and lumbering equipment (s. 339(6)), personal authentication
information and traffic (s. 342(4)), the eight live s. 342.1(2) terms
(computer data, computer password, computer program, computer service,
computer system, electro-magnetic, acoustic, mechanical or other device,
function, intercept, traffic; data is repealed) and device (s. 342.2(4)).
Relied on by reference: credit card (s. 321, cc-theft-robbery), theft
(s. 322), ss. 333.1, 334 and 348 (cc-theft-robbery), vessel (s. 320.11),
mischief (s. 430), and the s. 2 terms motor vehicle, cattle, peace
officer, document of title to goods or lands, valuable security,
testamentary instrument and trustee. Named gaps: motor vehicle theft offence and
electronic device suitable for committing theft of a motor vehicle
(s. 333.2, undefined in the Act), same event or series of events,
lawful excuse, colour of right, fraudulently, fraudulent purpose,
defraud, judicial or official document, registered timber mark
and every knowledge or intent element that lives in case law.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/TheftDevicesMisappropriation.lean and
results/cc-theft-devices-misappropriation-rules.json.

Run: python3 tools/rules_cc-theft-devices-misappropriation.py
Then: lake env lean CaLaw/Rules/TheftDevicesMisappropriation.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "TheftDevicesMisappropriation.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-theft-devices-misappropriation-rules.json")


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
    {'id': 'CC-333.11-1',
     'provision': '333.11(1)',
     'section': '333.11',
     'kind': 'duty',
     'actor': 'the court imposing the sentence',
     'statement': 'A sentence imposed for an offence under s. 333.1(3) (motor vehicle theft with '
                  'violence) or s. 333.1(4) (motor vehicle theft for a criminal organization) must be '
                  'served consecutively to any other sentence imposed on the person for a s. 348 '
                  'offence (breaking and entering) arising out of the same event or series of events.',
     'conditions': ['a sentence is imposed on the person for an offence under s. 333.1(3) or (4)',
                    'another sentence is imposed on the person for an offence under s. 348',
                    'both offences arise out of the same event or series of events'],
     'overrides': [],
     'quote': 'A sentence imposed on a person for an offence under subsection 333.1(3) or (4) shall be '
              'served consecutively to any other sentence imposed on the person for an offence under '
              'section 348 arising out of the same event or series of events.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-333.11-2',
     'provision': '333.11(2)',
     'section': '333.11',
     'kind': 'duty',
     'actor': 'the court imposing the sentence',
     'statement': 'A sentence imposed for a second or subsequent offence under s. 333.1(3) or (4) must '
                  'be served consecutively to any other sentence imposed on the person for any offence '
                  'arising out of the same event or series of events.',
     'conditions': ['the sentence is for a second or subsequent offence under s. 333.1(3) or (4)',
                    'another sentence is imposed on the person for an offence arising out of the same '
                    'event or series of events'],
     'overrides': [],
     'quote': 'A sentence imposed on a person for a second or subsequent offence under subsection '
              '333.1(3) or (4) shall be served consecutively to any other sentence imposed on the '
              'person for an offence arising out of the same event or series of events.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-333.2-1',
     'provision': '333.2(1)',
     'section': '333.2',
     'kind': 'prohibition',
     'actor': 'everyone',
     'statement': 'Everyone commits an offence who possesses an electronic device suitable for '
                  'committing theft of a motor vehicle, for the purpose of committing a motor vehicle '
                  'theft offence.',
     'conditions': ['the person possesses an electronic device suitable for committing theft of a '
                    'motor vehicle',
                    'the person possesses it for the purpose of committing a motor vehicle theft '
                    'offence'],
     'overrides': [],
     'quote': 'Everyone commits an offence who possesses an electronic device suitable for committing '
              'theft of a motor vehicle for the purpose of committing a motor vehicle theft offence.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-333.2-2',
     'provision': '333.2(2)',
     'section': '333.2',
     'kind': 'prohibition',
     'actor': 'everyone',
     'statement': 'Everyone commits an offence who, without lawful excuse, makes, repairs, sells, '
                  'offers for sale, imports into Canada, exports from Canada, distributes or makes '
                  'available an electronic device suitable for committing theft of a motor vehicle, '
                  'knowing that the device has been used or is intended to be used to commit a motor '
                  'vehicle theft offence.',
     'conditions': ['the person makes, repairs, sells, offers for sale, imports into Canada, exports '
                    'from Canada, distributes or makes available an electronic device suitable for '
                    'committing theft of a motor vehicle',
                    'the person knows that the device has been used or is intended to be used to '
                    'commit a motor vehicle theft offence',
                    'the person has no lawful excuse'],
     'overrides': [],
     'quote': 'Everyone commits an offence who, without lawful excuse, makes, repairs, sells, offers '
              'for sale, imports into Canada, exports from Canada, distributes or makes available an '
              'electronic device suitable for committing theft of a motor vehicle, knowing that the '
              'device has been used or is intended to be used to commit a motor vehicle theft offence.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-333.2-3',
     'provision': '333.2(3)',
     'section': '333.2',
     'kind': 'penalty',
     'actor': 'everyone who commits an offence under s. 333.2(1) or (2)',
     'statement': 'An offence under s. 333.2(1) or (2) is a hybrid offence: on indictment, '
                  'imprisonment for a term not exceeding 10 years (para. (a)); or on summary '
                  'conviction (para. (b)).',
     'conditions': ['the person commits an offence under s. 333.2(1) or (2)'],
     'overrides': [],
     'quote': 'Everyone who commits an offence under subsection (1) or (2) (a) is guilty of an '
              'indictable offence and liable to imprisonment for a term not exceeding 10 years; or (b) '
              'is guilty of an offence punishable on summary conviction.',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 10, 1)],
     'defLinks': []},
    {'id': 'CC-333.2-4',
     'provision': '333.2(4)',
     'section': '333.2',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'On a conviction under s. 333.2(1) or (2), in addition to any punishment imposed, '
                  'the electronic device in relation to which the offence was committed may be ordered '
                  'forfeited to His Majesty and disposed of as the Attorney General directs; subject '
                  'to the limit in s. 333.2(5).',
     'conditions': ['the person is convicted of an offence under s. 333.2(1) or (2)',
                    'the device is the electronic device in relation to which the offence was '
                    'committed'],
     'overrides': [],
     'quote': 'If a person is convicted of an offence under subsection (1) or (2), in addition to any '
              'punishment that is imposed, the electronic device in relation to which the offence was '
              'committed may be ordered forfeited to His Majesty and may be disposed of as the '
              'Attorney General directs.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-333.2-5',
     'provision': '333.2(5)',
     'section': '333.2',
     'kind': 'prohibition',
     'actor': 'the court',
     'statement': 'No order of forfeiture may be made under s. 333.2(4) in respect of any thing that '
                  'is the property of a person who was not a party to the offence under s. 333.2(1) or '
                  '(2).',
     'conditions': ['the thing is the property of a person who was not a party to the offence under s. '
                    '333.2(1) or (2)'],
     'overrides': [{'kind': 'exception',
                    'target': '333.2(4)',
                    'targetEncoded': False,
                    'words': 'No order of forfeiture may be made under subsection (4)',
                    'note': 'Carves property of a non-party out of the s. 333.2(4) forfeiture power.'}],
     'quote': 'No order of forfeiture may be made under subsection (4) in respect of any thing that is '
              'the property of a person who was not a party to the offence under subsection (1) or '
              '(2).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-335-1-TAKE',
     'provision': '335(1)',
     'section': '335',
     'kind': 'prohibition',
     'actor': 'every one',
     'statement': 'Every one who, without the consent of the owner, takes a motor vehicle or vessel '
                  'with intent to drive, use, navigate or operate it or cause it to be driven, used, '
                  'navigated or operated is guilty of an offence punishable on summary conviction, '
                  'subject to s. 335(1.1).',
     'conditions': ['the person takes a motor vehicle or vessel without the consent of the owner',
                    'the person intends to drive, use, navigate or operate it, or cause it to be '
                    'driven, used, navigated or operated'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '335(1.1)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (1.1)',
                    'note': 'The opening words govern the whole of s. 335(1), this taking limb '
                            'included.'}],
     'quote': 'every one who, without the consent of the owner, takes a motor vehicle or vessel with '
              'intent to drive, use, navigate or operate it or cause it to be driven, used, navigated '
              'or operated,',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-335-2']},
    {'id': 'CC-335-1-OCC',
     'provision': '335(1)',
     'section': '335',
     'kind': 'prohibition',
     'actor': 'an occupant of a motor vehicle or vessel',
     'statement': 'Subject to s. 335(1.1), every one who is an occupant of a motor vehicle or vessel '
                  'knowing that it was taken without the consent of the owner is guilty of an offence '
                  'punishable on summary conviction.',
     'conditions': ['the person is an occupant of a motor vehicle or vessel',
                    'the person knows that it was taken without the consent of the owner'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '335(1.1)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (1.1)',
                    'note': 'The occupant limb yields to the s. 335(1.1) exception for an occupant who '
                            'left or tried to leave.'}],
     'quote': 'or is an occupant of a motor vehicle or vessel knowing that it was taken without the '
              'consent of the owner, is guilty of an offence punishable on summary conviction.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-335-2']},
    {'id': 'CC-335-1.1',
     'provision': '335(1.1)',
     'section': '335',
     'kind': 'exemption',
     'actor': 'an occupant of a motor vehicle or vessel',
     'statement': 'Section 335(1) does not apply to an occupant of a motor vehicle or vessel who, on '
                  'becoming aware that it was taken without the consent of the owner, attempted to '
                  'leave it, to the extent that it was feasible to do so, or actually left it.',
     'conditions': ['the person is an occupant of a motor vehicle or vessel taken without the consent '
                    'of the owner',
                    'on becoming aware of that, the person attempted to leave it, to the extent that '
                    'it was feasible to do so, or actually left it'],
     'overrides': [{'kind': 'exception',
                    'target': '335(1)',
                    'targetEncoded': False,
                    'words': 'Subsection (1) does not apply to an occupant',
                    'note': 'Takes the occupant who left or tried to leave out of the s. 335(1) '
                            'occupant limb.'}],
     'quote': 'Subsection (1) does not apply to an occupant of a motor vehicle or vessel who, on '
              'becoming aware that it was taken without the consent of the owner, attempted to leave '
              'the motor vehicle or vessel, to the extent that it was feasible to do so, or actually '
              'left the motor vehicle or vessel.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-335-2',
     'provision': '335(2)',
     'section': '335',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For the purposes of s. 335(1), vessel has the same meaning as in s. 320.11.',
     'conditions': [],
     'overrides': [],
     'quote': 'For the purposes of subsection (1), vessel has the same meaning as in section 320.11.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-336',
     'provision': '336',
     'section': '336',
     'kind': 'prohibition',
     'actor': 'a trustee',
     'statement': 'Every one who, being a trustee of anything for the use or benefit, wholly or '
                  'partly, of another person, or for a public or charitable purpose, converts that '
                  'thing or any part of it, with intent to defraud and in contravention of the trust, '
                  'to a use not authorized by the trust is guilty of an indictable offence and liable '
                  'to imprisonment for a term not exceeding fourteen years.',
     'conditions': ['the person is a trustee of the thing for the use or benefit, in whole or in part, '
                    'of another person, or for a public or charitable purpose',
                    'the person converts the thing or any part of it to a use that is not authorized '
                    'by the trust',
                    'the person does so with intent to defraud and in contravention of the trust'],
     'overrides': [],
     'quote': 'Every one who, being a trustee of anything for the use or benefit, whether in whole or '
              'in part, of another person, or for a public or charitable purpose, converts, with '
              'intent to defraud and in contravention of his trust, that thing or any part of it to a '
              'use that is not authorized by the trust is guilty of an indictable offence and liable '
              'to imprisonment for a term not exceeding fourteen years.',
     'formula': None,
     'amounts': [('maximum imprisonment, years', 14, 1)],
     'defLinks': []},
    {'id': 'CC-338-1-a',
     'provision': '338(1)(a)',
     'section': '338',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without the consent of the owner, fraudulently takes, holds, '
                  'keeps in their possession, conceals, receives, appropriates, purchases or sells '
                  'cattle that are found astray commits a hybrid offence: on indictment, imprisonment '
                  'for a term of not more than five years, or on summary conviction.',
     'conditions': ['the person acts without the consent of the owner',
                    'the person fraudulently takes, holds, keeps in their possession, conceals, '
                    'receives, appropriates, purchases or sells cattle',
                    'the cattle are found astray'],
     'overrides': [],
     'quote': 'Every person is guilty of an indictable offence and liable to imprisonment for a term '
              'of not more than five years or is guilty of an offence punishable on summary conviction '
              'who, without the consent of the owner, (a) fraudulently takes, holds, keeps in his '
              'possession, conceals, receives, appropriates, purchases or sells cattle that are found '
              'astray,',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 5, 1)],
     'defLinks': []},
    {'id': 'CC-338-1-b',
     'provision': '338(1)(b)',
     'section': '338',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without the consent of the owner, fraudulently, in whole or in '
                  'part, obliterates, alters or defaces a brand or mark on cattle, or makes a false or '
                  'counterfeit brand or mark on cattle, commits a hybrid offence (indictment: not more '
                  'than five years, as the s. 338(1) chapeau says).',
     'conditions': ['the person acts without the consent of the owner',
                    'the person fraudulently, in whole or in part, obliterates, alters or defaces a '
                    'brand or mark on cattle, or makes a false or counterfeit brand or mark on cattle'],
     'overrides': [],
     'quote': '(b) fraudulently, in whole or in part, (i) obliterates, alters or defaces a brand or '
              'mark on cattle, or (ii) makes a false or counterfeit brand or mark on cattle.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-338-2',
     'provision': '338(2)',
     'section': '338',
     'kind': 'penalty',
     'actor': 'every person who commits theft of cattle',
     'statement': 'Theft of cattle is a hybrid offence: on indictment, imprisonment for a term of not '
                  'more than 10 years (para. (a)); or on summary conviction (para. (b)).',
     'conditions': ['the person commits theft of cattle'],
     'overrides': [],
     'quote': 'Every person who commits theft of cattle is guilty of (a) an indictable offence and '
              'liable to imprisonment for a term of not more than 10 years; or (b) an offence '
              'punishable on summary conviction.',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 10, 1)],
     'defLinks': []},
    {'id': 'CC-338-3',
     'provision': '338(3)',
     'section': '338',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Evidentiary presumption: in any proceedings under the Criminal Code, evidence that '
                  'cattle are marked with a brand or mark recorded or registered under any Act is, '
                  'absent evidence to the contrary, proof that the cattle are owned by the registered '
                  'owner of that brand or mark.',
     'conditions': ['the proceedings are under the Criminal Code',
                    'the cattle are marked with a brand or mark that is recorded or registered in '
                    'accordance with any Act',
                    'there is no evidence to the contrary'],
     'overrides': [],
     'quote': 'In any proceedings under this Act, evidence that cattle are marked with a brand or mark '
              'that is recorded or registered in accordance with any Act is, in the absence of any '
              'evidence to the contrary, proof that the cattle are owned by the registered owner of '
              'that brand or mark.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-338-4',
     'provision': '338(4)',
     'section': '338',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Reverse onus: where an accused is charged under s. 338(1) or (2) and is not the '
                  'registered owner of the brand or mark on the cattle, the accused bears the burden '
                  'of proving that the cattle came lawfully into the possession of the accused, the '
                  "accused's employee, or another person on the accused's behalf, unless it appears "
                  'that the possession by the employee or other person was without the knowledge and '
                  'authority, sanction or approval of the accused.',
     'conditions': ['the accused is charged with an offence under s. 338(1) or (2)',
                    'the accused is not the registered owner of the brand or mark with which the '
                    'cattle are marked',
                    'it does not appear that possession by an employee of the accused or another '
                    "person on the accused's behalf was without the knowledge and authority, sanction "
                    'or approval of the accused'],
     'overrides': [],
     'quote': 'Where an accused is charged with an offence under subsection (1) or (2), the burden of '
              'proving that the cattle came lawfully into the possession of the accused or his '
              'employee or into the possession of another person on behalf of the accused is on the '
              'accused, if the accused is not the registered owner of the brand or mark with which the '
              'cattle are marked, unless it appears that possession of the cattle by an employee of '
              'the accused or by another person on behalf of the accused was without the knowledge and '
              'authority, sanction or approval of the accused.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-339-1-a',
     'provision': '339(1)(a)',
     'section': '339',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without the consent of the owner, fraudulently takes, holds, '
                  'keeps in their possession, conceals, receives, appropriates, purchases or sells any '
                  'lumber or lumbering equipment found adrift, cast ashore, or lying on or embedded in '
                  'the bed or bottom, or on the bank or beach, of a river, stream or lake in Canada, '
                  'or in the harbours or coastal waters of Canada, commits a hybrid offence: on '
                  'indictment, imprisonment for a term of not more than five years, or on summary '
                  'conviction.',
     'conditions': ['the person acts without the consent of the owner',
                    'the person fraudulently takes, holds, keeps in their possession, conceals, '
                    'receives, appropriates, purchases or sells lumber or lumbering equipment',
                    'the lumber or equipment is found adrift, cast ashore or lying on or embedded in '
                    'the bed or bottom, or on the bank or beach, of a river, stream or lake in Canada, '
                    'or in the harbours or any of the coastal waters of Canada'],
     'overrides': [],
     'quote': 'Every person is guilty of an indictable offence and liable to imprisonment for a term '
              'of not more than five years or is guilty of an offence punishable on summary conviction '
              'who, without the consent of the owner, (a) fraudulently takes, holds, keeps in their '
              'possession, conceals, receives, appropriates, purchases or sells any lumber or '
              'lumbering equipment that is found adrift, cast ashore or lying on or embedded in the '
              'bed or bottom, or on the bank or beach, of a river, stream or lake in Canada, or in the '
              'harbours or any of the coastal waters of Canada;',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 5, 1)],
     'defLinks': ['CC-339-6-CW', 'CC-339-6-LUM', 'CC-339-6-LE']},
    {'id': 'CC-339-1-b',
     'provision': '339(1)(b)',
     'section': '339',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without the consent of the owner, removes, alters, obliterates or '
                  'defaces a mark or number on such lumber or lumbering equipment (that of para. (a)) '
                  'commits a hybrid offence (indictment: not more than five years, as the s. 339(1) '
                  'chapeau says).',
     'conditions': ['the person acts without the consent of the owner',
                    'the person removes, alters, obliterates or defaces a mark or number on lumber or '
                    'lumbering equipment of the kind described in para. (a)'],
     'overrides': [],
     'quote': '(b) removes, alters, obliterates or defaces a mark or number on such lumber or '
              'lumbering equipment; or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-339-6-LUM', 'CC-339-6-LE']},
    {'id': 'CC-339-1-c',
     'provision': '339(1)(c)',
     'section': '339',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without the consent of the owner, refuses to deliver such lumber '
                  'or lumbering equipment up to the owner, to the person in charge of it on the '
                  "owner's behalf, or to a person authorized by the owner to receive it, commits a "
                  'hybrid offence (indictment: not more than five years, as the s. 339(1) chapeau '
                  'says).',
     'conditions': ['the person acts without the consent of the owner',
                    'the person refuses to deliver lumber or lumbering equipment of the kind described '
                    "in para. (a) up to the owner, the person in charge of it on the owner's behalf, "
                    'or a person authorized by the owner to receive it'],
     'overrides': [],
     'quote': '(c) refuses to deliver such lumber or lumbering equipment up to the owner or to the '
              'person in charge of it on behalf of the owner or to a person authorized by the owner to '
              'receive it.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-339-6-LUM', 'CC-339-6-LE']},
    {'id': 'CC-339-2',
     'provision': '339(2)',
     'section': '339',
     'kind': 'prohibition',
     'actor': 'a dealer in second-hand goods',
     'statement': 'Every dealer in second-hand goods of any kind who trades or traffics in, or has in '
                  'their possession for sale or traffic, any lumbering equipment marked with the mark, '
                  "brand, registered timber mark, name or initials of a person, without that person's "
                  'written consent, is guilty of an offence punishable on summary conviction.',
     'conditions': ['the person is a dealer in second-hand goods of any kind',
                    'the person trades or traffics in, or has in their possession for sale or traffic, '
                    'lumbering equipment marked with the mark, brand, registered timber mark, name or '
                    'initials of a person',
                    "the person does not have that person's written consent"],
     'overrides': [],
     'quote': 'Every one who, being a dealer in second-hand goods of any kind, trades or traffics in '
              'or has in his possession for sale or traffic any lumbering equipment that is marked '
              'with the mark, brand, registered timber mark, name or initials of a person, without the '
              'written consent of that person, is guilty of an offence punishable on summary '
              'conviction.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-339-6-LE']},
    {'id': 'CC-339-3',
     'provision': '339(3)',
     'section': '339',
     'kind': 'power',
     'actor': 'a peace officer',
     'statement': 'A peace officer who suspects, on reasonable grounds, that lumber owned by a person '
                  "and bearing that person's registered timber mark is kept or detained in or on any "
                  "place without that person's knowledge or consent may enter into or on that place to "
                  'ascertain whether it is detained there without that knowledge or consent.',
     'conditions': ['the peace officer suspects, on reasonable grounds, that lumber owned by a person '
                    "and bearing that person's registered timber mark is kept or detained in or on a "
                    "place without that person's knowledge or consent",
                    'the entry is to ascertain whether or not the lumber is detained there without '
                    "that person's knowledge or consent"],
     'overrides': [],
     'quote': 'A peace officer who suspects, on reasonable grounds, that any lumber owned by any '
              'person and bearing the registered timber mark of that person is kept or detained in or '
              'on any place without the knowledge or consent of that person, may enter into or on that '
              'place to ascertain whether or not it is detained there without the knowledge or consent '
              'of that person.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-339-6-LUM']},
    {'id': 'CC-339-4',
     'provision': '339(4)',
     'section': '339',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Evidentiary presumption: where lumber or lumbering equipment is marked with a '
                  'timber mark or boom chain brand registered under any Act, the mark or brand is, in '
                  'proceedings under s. 339(1) and absent evidence to the contrary, proof that it is '
                  'the property of the registered owner of the mark or brand.',
     'conditions': ['the lumber or lumbering equipment is marked with a timber mark or boom chain '
                    'brand registered under any Act',
                    'the proceedings are under s. 339(1)',
                    'there is no evidence to the contrary'],
     'overrides': [],
     'quote': 'Where any lumber or lumbering equipment is marked with a timber mark or a boom chain '
              'brand registered under any Act, the mark or brand is, in proceedings under subsection '
              '(1), and, in the absence of any evidence to the contrary, proof that it is the property '
              'of the registered owner of the mark or brand.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-339-6-LUM', 'CC-339-6-LE']},
    {'id': 'CC-339-5',
     'provision': '339(5)',
     'section': '339',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Reverse onus: in proceedings under s. 339(1), where an accused or the accused's "
                  'servants or agents possess lumber or lumbering equipment marked with the mark, '
                  'brand, registered timber mark, name or initials of another person, the accused '
                  "bears the burden of proving that it came lawfully into the accused's possession or "
                  'that of the servants or agents.',
     'conditions': ['the proceedings are under s. 339(1)',
                    "the accused or the accused's servants or agents are in possession of lumber or "
                    'lumbering equipment marked with the mark, brand, registered timber mark, name or '
                    'initials of another person'],
     'overrides': [],
     'quote': 'Where an accused or his servants or agents are in possession of lumber or lumbering '
              'equipment marked with the mark, brand, registered timber mark, name or initials of '
              'another person, the burden of proving that it came lawfully into his possession or into '
              'possession of his servants or agents is, in proceedings under subsection (1), on the '
              'accused.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-339-6-LUM', 'CC-339-6-LE']},
    {'id': 'CC-339-6-CW',
     'provision': '339(6)',
     'section': '339',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 339, coastal waters of Canada includes all of Queen Charlotte Sound, all the '
                  'Strait of Georgia and the Canadian waters of the Strait of Juan de Fuca (an '
                  'inclusive, not exhaustive, definition).',
     'conditions': [],
     'overrides': [],
     'quote': 'coastal waters of Canada includes all of Queen Charlotte Sound, all the Strait of '
              'Georgia and the Canadian waters of the Strait of Juan de Fuca;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-339-6-LUM',
     'provision': '339(6)',
     'section': '339',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 339, lumber means timber, mast, spar, shingle bolt, sawlog or lumber of any '
                  'description.',
     'conditions': [],
     'overrides': [],
     'quote': 'lumber means timber, mast, spar, shingle bolt, sawlog or lumber of any description;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-339-6-LE',
     'provision': '339(6)',
     'section': '339',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 339, lumbering equipment includes a boom chain, chain, line and shackle (an '
                  'inclusive definition).',
     'conditions': [],
     'overrides': [],
     'quote': 'lumbering equipment includes a boom chain, chain, line and shackle.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-340',
     'provision': '340',
     'section': '340',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, for a fraudulent purpose, destroys, cancels, conceals or '
                  'obliterates (a) a document of title to goods or lands, (b) a valuable security or '
                  'testamentary instrument, or (c) a judicial or official document commits a hybrid '
                  'offence: on indictment, imprisonment for a term of not more than 10 years, or on '
                  'summary conviction.',
     'conditions': ['the person destroys, cancels, conceals or obliterates a document of title to '
                    'goods or lands, a valuable security or testamentary instrument, or a judicial or '
                    'official document',
                    'the person does so for a fraudulent purpose'],
     'overrides': [],
     'quote': 'Every person is guilty of an indictable offence and liable to imprisonment for a term '
              'of not more than 10 years or is guilty of an offence punishable on summary conviction '
              'who, for a fraudulent purpose, destroys, cancels, conceals or obliterates (a) a '
              'document of title to goods or lands, (b) a valuable security or testamentary '
              'instrument, or (c) a judicial or official document.',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 10, 1)],
     'defLinks': []},
    {'id': 'CC-341',
     'provision': '341',
     'section': '341',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, for a fraudulent purpose, takes, obtains, removes or conceals '
                  'anything is guilty of a hybrid offence: on indictment, imprisonment for a term of '
                  'not more than two years (para. (a)), or on summary conviction (para. (b)).',
     'conditions': ['the person takes, obtains, removes or conceals anything',
                    'the person does so for a fraudulent purpose'],
     'overrides': [],
     'quote': 'Every person who, for a fraudulent purpose, takes, obtains, removes or conceals '
              'anything is guilty of (a) an indictable offence and liable to imprisonment for a term '
              'of not more than two years; or (b) an offence punishable on summary conviction.',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 2, 1)],
     'defLinks': []},
    {'id': 'CC-342-1-a',
     'provision': '342(1)(a)',
     'section': '342',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who steals a credit card commits a hybrid offence under s. 342(1): on '
                  'indictment, imprisonment for a term not exceeding ten years (para. (e)), or on '
                  'summary conviction (para. (f)).',
     'conditions': ['the person steals a credit card'],
     'overrides': [],
     'quote': 'Every person who (a) steals a credit card,',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342-1-b',
     'provision': '342(1)(b)',
     'section': '342',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who forges or falsifies a credit card commits a hybrid offence under '
                  's. 342(1) (paras. (e) and (f)).',
     'conditions': ['the person forges or falsifies a credit card'],
     'overrides': [],
     'quote': '(b) forges or falsifies a credit card,',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342-1-c',
     'provision': '342(1)(c)',
     'section': '342',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who possesses, uses or traffics in a credit card or a forged or '
                  'falsified credit card, knowing that it was obtained, made or altered by the '
                  'commission in Canada of an offence, or by an act or omission anywhere that would '
                  'have been an offence had it occurred in Canada, commits a hybrid offence under s. '
                  '342(1) (paras. (e) and (f)).',
     'conditions': ['the person possesses, uses or traffics in a credit card or a forged or falsified '
                    'credit card',
                    'the person knows that it was obtained, made or altered by the commission in '
                    'Canada of an offence, or by an act or omission anywhere that, if it had occurred '
                    'in Canada, would have constituted an offence'],
     'overrides': [],
     'quote': '(c) possesses, uses or traffics in a credit card or a forged or falsified credit card, '
              'knowing that it was obtained, made or altered (i) by the commission in Canada of an '
              'offence, or (ii) by an act or omission anywhere that, if it had occurred in Canada, '
              'would have constituted an offence, or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342-4-TRAFFIC']},
    {'id': 'CC-342-1-d',
     'provision': '342(1)(d)',
     'section': '342',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who uses a credit card knowing that it has been revoked or cancelled '
                  'commits a hybrid offence under s. 342(1) (paras. (e) and (f)).',
     'conditions': ['the person uses a credit card',
                    'the person knows that it has been revoked or cancelled'],
     'overrides': [],
     'quote': '(d) uses a credit card knowing that it has been revoked or cancelled,',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342-1-PEN',
     'provision': '342(1)',
     'section': '342',
     'kind': 'penalty',
     'actor': 'every person who commits an offence under s. 342(1)',
     'statement': 'An offence under s. 342(1)(a) to (d) is a hybrid offence: on indictment, '
                  'imprisonment for a term not exceeding ten years (para. (e)); or on summary '
                  'conviction (para. (f)).',
     'conditions': ['the person commits an offence under any of paras. 342(1)(a) to (d)'],
     'overrides': [],
     'quote': 'is guilty of (e) an indictable offence and is liable to imprisonment for a term not '
              'exceeding ten years, or (f) an offence punishable on summary conviction.',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 10, 1)],
     'defLinks': []},
    {'id': 'CC-342-2',
     'provision': '342(2)',
     'section': '342',
     'kind': 'power',
     'actor': 'a court having jurisdiction to try the offence',
     'statement': 'An accused charged with an offence under s. 342(1) may be tried and punished by any '
                  'court having jurisdiction to try that offence in the place where the offence is '
                  'alleged to have been committed, or in the place where the accused is found, is '
                  'arrested or is in custody; subject to the consent rule for a place outside the '
                  'province of the alleged offence.',
     'conditions': ['the accused is charged with an offence under s. 342(1)',
                    'the court has jurisdiction to try that offence in the place where it is alleged '
                    'to have been committed, or where the accused is found, is arrested or is in '
                    'custody'],
     'overrides': [],
     'quote': 'An accused who is charged with an offence under subsection (1) may be tried and '
              'punished by any court having jurisdiction to try that offence in the place where the '
              'offence is alleged to have been committed or in the place where the accused is found, '
              'is arrested or is in custody, but',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342-2-CONSENT',
     'provision': '342(2)',
     'section': '342',
     'kind': 'prohibition',
     'actor': 'a person commencing proceedings',
     'statement': 'Where the place where the accused is found, is arrested or is in custody is outside '
                  'the province in which the s. 342(1) offence is alleged to have been committed, no '
                  'proceedings for that offence may be commenced in that place without the consent of '
                  'the Attorney General of that province.',
     'conditions': ['the accused is charged with an offence under s. 342(1)',
                    'the place where the accused is found, is arrested or is in custody is outside the '
                    'province in which the offence is alleged to have been committed',
                    'the Attorney General of that province has not consented'],
     'overrides': [{'kind': 'exception',
                    'target': '342(2)',
                    'targetEncoded': False,
                    'words': 'no proceedings in respect of that offence shall be commenced in that '
                             'place without the consent of the Attorney General of that province',
                    'note': 'Limits the s. 342(2) forum power for a place outside the province of the '
                            "alleged offence. The target is this rule's own subsection (the power rule "
                            'CC-342-2).'}],
     'quote': 'but where the place where the accused is found, is arrested or is in custody is outside '
              'the province in which the offence is alleged to have been committed, no proceedings in '
              'respect of that offence shall be commenced in that place without the consent of the '
              'Attorney General of that province.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342-3',
     'provision': '342(3)',
     'section': '342',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, fraudulently and without colour of right, possesses, uses, '
                  'traffics in or permits another person to use credit card data, including personal '
                  'authentication information, whether or not the data is authentic, that would enable '
                  'a person to use a credit card or to obtain the services that the issuer of a credit '
                  'card provides to credit card holders, commits a hybrid offence: on indictment, '
                  'imprisonment for a term not exceeding ten years (para. (a)), or on summary '
                  'conviction (para. (b)).',
     'conditions': ['the person possesses, uses, traffics in or permits another person to use credit '
                    'card data, including personal authentication information, whether or not the data '
                    'is authentic',
                    'the data would enable a person to use a credit card or to obtain the services '
                    'that are provided by the issuer of a credit card to credit card holders',
                    'the person acts fraudulently and without colour of right'],
     'overrides': [],
     'quote': 'Every person who, fraudulently and without colour of right, possesses, uses, traffics '
              'in or permits another person to use credit card data, including personal authentication '
              'information, whether or not the data is authentic, that would enable a person to use a '
              'credit card or to obtain the services that are provided by the issuer of a credit card '
              'to credit card holders is guilty of (a) an indictable offence and is liable to '
              'imprisonment for a term not exceeding ten years; or (b) an offence punishable on '
              'summary conviction.',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 10, 1)],
     'defLinks': ['CC-342-4-PAI', 'CC-342-4-TRAFFIC']},
    {'id': 'CC-342-4-PAI',
     'provision': '342(4)',
     'section': '342',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342, personal authentication information means a personal identification '
                  'number or any other password or information that a credit card holder creates or '
                  'adopts to be used to authenticate their identity in relation to the credit card.',
     'conditions': [],
     'overrides': [],
     'quote': 'personal authentication information means a personal identification number or any other '
              'password or information that a credit card holder creates or adopts to be used to '
              'authenticate his or her identity in relation to the credit card;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342-4-TRAFFIC',
     'provision': '342(4)',
     'section': '342',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342, traffic means, in relation to a credit card or credit card data, to '
                  'sell, export from or import into Canada, distribute or deal with in any other way.',
     'conditions': [],
     'overrides': [],
     'quote': 'traffic means, in relation to a credit card or credit card data, to sell, export from '
              'or import into Canada, distribute or deal with in any other way.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342.01-1-a',
     'provision': '342.01(1)(a)',
     'section': '342.01',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without lawful justification or excuse, makes, repairs, buys, '
                  'sells, exports from Canada, imports into Canada or possesses any instrument, '
                  'device, apparatus, material or thing that they know has been used, or know is '
                  'adapted or intended, for use in copying credit card data for use in the commission '
                  'of an offence under s. 342(3) commits a hybrid offence: on indictment, imprisonment '
                  'for a term of not more than 10 years, or on summary conviction.',
     'conditions': ['the person makes, repairs, buys, sells, exports from Canada, imports into Canada '
                    'or possesses an instrument, device, apparatus, material or thing',
                    'the person knows it has been used, or knows it is adapted or intended, for use in '
                    'the copying of credit card data for use in the commission of an offence under s. '
                    '342(3)',
                    'the person has no lawful justification or excuse'],
     'overrides': [],
     'quote': 'Every person is guilty of an indictable offence and liable to imprisonment for a term '
              'of not more than 10 years, or is guilty of an offence punishable on summary conviction, '
              'who, without lawful justification or excuse, makes, repairs, buys, sells, exports from '
              'Canada, imports into Canada or possesses any instrument, device, apparatus, material or '
              'thing that they know has been used or know is adapted or intended for use (a) in the '
              'copying of credit card data for use in the commission of an offence under subsection '
              '342(3); or',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 10, 1)],
     'defLinks': []},
    {'id': 'CC-342.01-1-b',
     'provision': '342.01(1)(b)',
     'section': '342.01',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without lawful justification or excuse, makes, repairs, buys, '
                  'sells, exports from Canada, imports into Canada or possesses any instrument, '
                  'device, apparatus, material or thing that they know has been used, or know is '
                  'adapted or intended, for use in the forging or falsifying of credit cards commits a '
                  'hybrid offence (indictment: not more than 10 years, as the s. 342.01(1) chapeau '
                  'says).',
     'conditions': ['the person makes, repairs, buys, sells, exports from Canada, imports into Canada '
                    'or possesses an instrument, device, apparatus, material or thing',
                    'the person knows it has been used, or knows it is adapted or intended, for use in '
                    'the forging or falsifying of credit cards',
                    'the person has no lawful justification or excuse'],
     'overrides': [],
     'quote': '(b) in the forging or falsifying of credit cards.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342.01-2',
     'provision': '342.01(2)',
     'section': '342.01',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'On a conviction under s. 342.01(1), any instrument, device, apparatus, material or '
                  'thing in relation to which the offence was committed, or the possession of which '
                  'constituted the offence, may, in addition to any other punishment, be ordered '
                  'forfeited to Her Majesty and then disposed of as the Attorney General directs; '
                  'subject to the limit in s. 342.01(3).',
     'conditions': ['the person is convicted of an offence under s. 342.01(1)',
                    'the thing is one in relation to which the offence was committed or the possession '
                    'of which constituted the offence'],
     'overrides': [],
     'quote': 'Where a person is convicted of an offence under subsection (1), any instrument, device, '
              'apparatus, material or thing in relation to which the offence was committed or the '
              'possession of which constituted the offence may, in addition to any other punishment '
              'that may be imposed, be ordered forfeited to Her Majesty, whereupon it may be disposed '
              'of as the Attorney General directs.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342.01-3',
     'provision': '342.01(3)',
     'section': '342.01',
     'kind': 'prohibition',
     'actor': 'the court',
     'statement': 'No order of forfeiture may be made under s. 342.01(2) in respect of any thing that '
                  'is the property of a person who was not a party to the offence under s. 342.01(1).',
     'conditions': ['the thing is the property of a person who was not a party to the offence under s. '
                    '342.01(1)'],
     'overrides': [{'kind': 'exception',
                    'target': '342.01(2)',
                    'targetEncoded': False,
                    'words': 'No order of forfeiture may be made under subsection (2)',
                    'note': 'Carves property of a non-party out of the s. 342.01(2) forfeiture '
                            'power.'}],
     'quote': 'No order of forfeiture may be made under subsection (2) in respect of any thing that is '
              'the property of a person who was not a party to the offence under subsection (1).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342.1-1-a',
     'provision': '342.1(1)(a)',
     'section': '342.1',
     'kind': 'prohibition',
     'actor': 'everyone',
     'statement': 'Everyone who, fraudulently and without colour of right, obtains, directly or '
                  'indirectly, any computer service commits a hybrid offence: on indictment, '
                  'imprisonment for a term of not more than 10 years, or on summary conviction.',
     'conditions': ['the person obtains, directly or indirectly, a computer service',
                    'the person acts fraudulently and without colour of right'],
     'overrides': [],
     'quote': 'Everyone is guilty of an indictable offence and liable to imprisonment for a term of '
              'not more than 10 years, or is guilty of an offence punishable on summary conviction '
              'who, fraudulently and without colour of right, (a) obtains, directly or indirectly, any '
              'computer service;',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 10, 1)],
     'defLinks': ['CC-342.1-2-CSERV']},
    {'id': 'CC-342.1-1-b',
     'provision': '342.1(1)(b)',
     'section': '342.1',
     'kind': 'prohibition',
     'actor': 'everyone',
     'statement': 'Everyone who, fraudulently and without colour of right, by means of an '
                  'electro-magnetic, acoustic, mechanical or other device, intercepts or causes to be '
                  'intercepted, directly or indirectly, any function of a computer system commits a '
                  'hybrid offence (indictment: not more than 10 years, as the s. 342.1(1) chapeau '
                  'says).',
     'conditions': ['the person, by means of an electro-magnetic, acoustic, mechanical or other '
                    'device, intercepts or causes to be intercepted, directly or indirectly, a '
                    'function of a computer system',
                    'the person acts fraudulently and without colour of right'],
     'overrides': [],
     'quote': '(b) by means of an electro-magnetic, acoustic, mechanical or other device, intercepts '
              'or causes to be intercepted, directly or indirectly, any function of a computer system;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-EMAD', 'CC-342.1-2-INTERCEPT', 'CC-342.1-2-FUNCTION', 'CC-342.1-2-CSYS']},
    {'id': 'CC-342.1-1-c',
     'provision': '342.1(1)(c)',
     'section': '342.1',
     'kind': 'prohibition',
     'actor': 'everyone',
     'statement': 'Everyone who, fraudulently and without colour of right, uses or causes to be used, '
                  'directly or indirectly, a computer system with intent to commit an offence under s. '
                  '342.1(1)(a) or (b) or under s. 430 (mischief) in relation to computer data or a '
                  'computer system commits a hybrid offence (indictment: not more than 10 years).',
     'conditions': ['the person uses or causes to be used, directly or indirectly, a computer system',
                    'the person intends to commit an offence under para. 342.1(1)(a) or (b), or under '
                    's. 430 in relation to computer data or a computer system',
                    'the person acts fraudulently and without colour of right'],
     'overrides': [],
     'quote': '(c) uses or causes to be used, directly or indirectly, a computer system with intent to '
              'commit an offence under paragraph (a) or (b) or under section 430 in relation to '
              'computer data or a computer system; or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CSYS', 'CC-342.1-2-CDATA']},
    {'id': 'CC-342.1-1-d',
     'provision': '342.1(1)(d)',
     'section': '342.1',
     'kind': 'prohibition',
     'actor': 'everyone',
     'statement': 'Everyone who, fraudulently and without colour of right, uses, possesses, traffics '
                  'in or permits another person to have access to a computer password that would '
                  'enable a person to commit an offence under s. 342.1(1)(a), (b) or (c) commits a '
                  'hybrid offence (indictment: not more than 10 years).',
     'conditions': ['the person uses, possesses, traffics in or permits another person to have access '
                    'to a computer password',
                    'the password would enable a person to commit an offence under para. 342.1(1)(a), '
                    '(b) or (c)',
                    'the person acts fraudulently and without colour of right'],
     'overrides': [],
     'quote': '(d) uses, possesses, traffics in or permits another person to have access to a computer '
              'password that would enable a person to commit an offence under paragraph (a), (b) or '
              '(c).',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CPASS', 'CC-342.1-2-TRAFFIC']},
    {'id': 'CC-342.1-2-CDATA',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, computer data means representations, including signs, signals or '
                  'symbols, that are in a form suitable for processing in a computer system.',
     'conditions': [],
     'overrides': [],
     'quote': 'computer data means representations, including signs, signals or symbols, that are in a '
              'form suitable for processing in a computer system;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CSYS']},
    {'id': 'CC-342.1-2-CPASS',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, computer password means any computer data by which a computer service '
                  'or computer system is capable of being obtained or used.',
     'conditions': [],
     'overrides': [],
     'quote': 'computer password means any computer data by which a computer service or computer '
              'system is capable of being obtained or used;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CDATA', 'CC-342.1-2-CSERV', 'CC-342.1-2-CSYS']},
    {'id': 'CC-342.1-2-CPROG',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, computer program means computer data representing instructions or '
                  'statements that, when executed in a computer system, causes the computer system to '
                  'perform a function.',
     'conditions': [],
     'overrides': [],
     'quote': 'computer program means computer data representing instructions or statements that, when '
              'executed in a computer system, causes the computer system to perform a function;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CDATA', 'CC-342.1-2-CSYS', 'CC-342.1-2-FUNCTION']},
    {'id': 'CC-342.1-2-CSERV',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, computer service includes data processing and the storage or retrieval '
                  'of computer data (an inclusive definition).',
     'conditions': [],
     'overrides': [],
     'quote': 'computer service includes data processing and the storage or retrieval of computer '
              'data;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CDATA']},
    {'id': 'CC-342.1-2-CSYS',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, computer system means a device, or a group of interconnected or '
                  'related devices one or more of which, (a) contains computer programs or other '
                  'computer data, and (b) by means of computer programs (i) performs logic and control '
                  'and (ii) may perform any other function.',
     'conditions': [],
     'overrides': [],
     'quote': 'computer system means a device that, or a group of interconnected or related devices '
              'one or more of which, (a) contains computer programs or other computer data, and (b) by '
              'means of computer programs, (i) performs logic and control, and (ii) may perform any '
              'other function;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CPROG', 'CC-342.1-2-CDATA', 'CC-342.1-2-FUNCTION']},
    {'id': 'CC-342.1-2-EMAD',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, electro-magnetic, acoustic, mechanical or other device means any '
                  'device or apparatus that is used or is capable of being used to intercept any '
                  'function of a computer system, but does not include a hearing aid used to correct '
                  'subnormal hearing of the user to not better than normal hearing.',
     'conditions': [],
     'overrides': [],
     'quote': 'electro-magnetic, acoustic, mechanical or other device means any device or apparatus '
              'that is used or is capable of being used to intercept any function of a computer '
              'system, but does not include a hearing aid used to correct subnormal hearing of the '
              'user to not better than normal hearing;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-INTERCEPT', 'CC-342.1-2-FUNCTION', 'CC-342.1-2-CSYS']},
    {'id': 'CC-342.1-2-FUNCTION',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, function includes logic, control, arithmetic, deletion, storage and '
                  'retrieval and communication or telecommunication to, from or within a computer '
                  'system (an inclusive definition).',
     'conditions': [],
     'overrides': [],
     'quote': 'function includes logic, control, arithmetic, deletion, storage and retrieval and '
              'communication or telecommunication to, from or within a computer system;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CSYS']},
    {'id': 'CC-342.1-2-INTERCEPT',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, intercept includes listen to or record a function of a computer '
                  'system, or acquire the substance, meaning or purport thereof (an inclusive '
                  'definition).',
     'conditions': [],
     'overrides': [],
     'quote': 'intercept includes listen to or record a function of a computer system, or acquire the '
              'substance, meaning or purport thereof;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-FUNCTION', 'CC-342.1-2-CSYS']},
    {'id': 'CC-342.1-2-TRAFFIC',
     'provision': '342.1(2)',
     'section': '342.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.1, traffic means, in respect of a computer password, to sell, export from '
                  'or import into Canada, distribute or deal with in any other way.',
     'conditions': [],
     'overrides': [],
     'quote': 'traffic means, in respect of a computer password, to sell, export from or import into '
              'Canada, distribute or deal with in any other way.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CPASS']},
    {'id': 'CC-342.2-1',
     'provision': '342.2(1)',
     'section': '342.2',
     'kind': 'prohibition',
     'actor': 'every person',
     'statement': 'Every person who, without lawful excuse, makes, possesses, sells, offers for sale, '
                  'imports, obtains for use, distributes or makes available a device designed or '
                  'adapted primarily to commit an offence under s. 342.1 or s. 430, knowing that the '
                  'device has been used or is intended to be used to commit such an offence, commits a '
                  'hybrid offence: on indictment, imprisonment for a term of not more than two years '
                  '(para. (a)), or on summary conviction (para. (b)).',
     'conditions': ['the person makes, possesses, sells, offers for sale, imports, obtains for use, '
                    'distributes or makes available a device',
                    'the device is designed or adapted primarily to commit an offence under s. 342.1 '
                    'or 430',
                    'the person knows that the device has been used or is intended to be used to '
                    'commit such an offence',
                    'the person has no lawful excuse'],
     'overrides': [],
     'quote': 'Every person who, without lawful excuse, makes, possesses, sells, offers for sale, '
              'imports, obtains for use, distributes or makes available a device that is designed or '
              'adapted primarily to commit an offence under section 342.1 or 430, knowing that the '
              'device has been used or is intended to be used to commit such an offence, is (a) guilty '
              'of an indictable offence and liable to imprisonment for a term of not more than two '
              'years; or (b) guilty of an offence punishable on summary conviction.',
     'formula': None,
     'amounts': [('maximum imprisonment on indictment, years', 2, 1)],
     'defLinks': ['CC-342.2-4']},
    {'id': 'CC-342.2-2',
     'provision': '342.2(2)',
     'section': '342.2',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'On a conviction under s. 342.2(1), in addition to any punishment imposed, any '
                  'device in relation to which the offence was committed, or the possession of which '
                  'constituted the offence, may be ordered forfeited to Her Majesty and disposed of as '
                  'the Attorney General directs; subject to the limit in s. 342.2(3).',
     'conditions': ['the person is convicted of an offence under s. 342.2(1)',
                    'the device is one in relation to which the offence was committed or the '
                    'possession of which constituted the offence'],
     'overrides': [],
     'quote': 'If a person is convicted of an offence under subsection (1), in addition to any '
              'punishment that is imposed, any device in relation to which the offence was committed '
              'or the possession of which constituted the offence may be ordered forfeited to Her '
              'Majesty and may be disposed of as the Attorney General directs.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.2-4']},
    {'id': 'CC-342.2-3',
     'provision': '342.2(3)',
     'section': '342.2',
     'kind': 'prohibition',
     'actor': 'the court',
     'statement': 'No order of forfeiture may be made under s. 342.2(2) in respect of any thing that '
                  'is the property of a person who was not a party to the offence under s. 342.2(1).',
     'conditions': ['the thing is the property of a person who was not a party to the offence under s. '
                    '342.2(1)'],
     'overrides': [{'kind': 'exception',
                    'target': '342.2(2)',
                    'targetEncoded': False,
                    'words': 'No order of forfeiture may be made under subsection (2)',
                    'note': 'Carves property of a non-party out of the s. 342.2(2) forfeiture power.'}],
     'quote': 'No order of forfeiture may be made under subsection (2) in respect of any thing that is '
              'the property of a person who was not a party to the offence under subsection (1).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-342.2-4',
     'provision': '342.2(4)',
     'section': '342.2',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 342.2, device includes (a) a component of a device and (b) a computer program '
                  'within the meaning of s. 342.1(2) (an inclusive definition).',
     'conditions': [],
     'overrides': [],
     'quote': 'In this section, device includes (a) a component of a device; and (b) a computer '
              'program within the meaning of subsection 342.1(2).',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-342.1-2-CPROG']},
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-333.2-5", "333.2(4)", "exception"),
    ("CC-335-1-OCC", "335(1.1)", "subjectTo"),
    ("CC-335-1-TAKE", "335(1.1)", "subjectTo"),
    ("CC-335-1.1", "335(1)", "exception"),
    ("CC-342-2-CONSENT", "342(2)", "exception"),
    ("CC-342.01-3", "342.01(2)", "exception"),
    ("CC-342.2-3", "342.2(2)", "exception"),
]

# No provision computes an amount: no value cases.
GOLDEN_VALUES = []

# Pre-drafting golden cases fixed from the provision text before the
# rule data was written (16 Dec 2026; see the block's golden.md and
# claim #1249).
GOLDEN = [
    ("golden_335_occupant_exception",
     '(rule_CC_335_1_1.kind == .exemption && '
     'edgeExists rules "CC-335-1.1" "335(1)" .exception && '
     'edgeExists rules "CC-335-1-OCC" "335(1.1)" .subjectTo && '
     'rule_CC_335_1_OCC.overrides.all (·.targetEncoded) && '
     'edgeExists rules "CC-335-1-TAKE" "335(1.1)" .subjectTo && '
     'rule_CC_335_1_TAKE.kind == .prohibition) = true'),
    ("golden_forfeiture_limits",
     '([("CC-333.2-5", "333.2(4)"), ("CC-342.01-3", "342.01(2)"), ("CC-342.2-3", "342.2(2)")].all (fun p => '
     'edgeExists rules p.1 p.2 .exception) && '
     '[rule_CC_333_2_5, rule_CC_342_01_3, rule_CC_342_2_3].all (fun r => '
     'r.kind == .prohibition && r.overrides.all (·.targetEncoded)) && '
     '[rule_CC_333_2_4, rule_CC_342_01_2, rule_CC_342_2_2].all (·.kind == .power)) = true'),
    ("golden_maximum_terms",
     '([(rule_CC_333_2_3, 10), (rule_CC_336, 14), (rule_CC_338_1_a, 5), (rule_CC_338_2, 10), '
     '(rule_CC_339_1_a, 5), (rule_CC_340, 10), (rule_CC_341, 2), (rule_CC_342_1_PEN, 10), '
     '(rule_CC_342_3, 10), (rule_CC_342_01_1_a, 10), (rule_CC_342_1_1_a, 10), (rule_CC_342_2_1, 2)].all '
     '(fun p => p.1.amounts.map (·.2) == [⟨p.2, 1⟩]) && '
     'rule_CC_335_1_TAKE.amounts.isEmpty && rule_CC_339_2.amounts.isEmpty) = true'),
    ("golden_333_11_consecutive",
     '(rule_CC_333_11_1.kind == .duty && rule_CC_333_11_2.kind == .duty && '
     'rule_CC_333_11_1.conditions.length == 3 && '
     'rule_CC_333_11_2.conditions.contains "the sentence is for a second or subsequent offence under s. 333.1(3) or (4)") = true'),
    ("golden_definitions_stay_in_section",
     '(rules.all (fun r => r.defLinks.all (fun l => !(["CC-342.1-2-CDATA", "CC-342.1-2-CPASS", "CC-342.1-2-CPROG", "CC-342.1-2-CSERV", "CC-342.1-2-CSYS", "CC-342.1-2-EMAD", "CC-342.1-2-FUNCTION", "CC-342.1-2-INTERCEPT", "CC-342.1-2-TRAFFIC"].contains l)) || '
     'r.sectionLabel == "342.1" || r.id == "CC-342.2-4") && '
     'rules.all (fun r => r.defLinks.all (fun l => !(["CC-342-4-PAI", "CC-342-4-TRAFFIC"].contains l)) || r.sectionLabel == "342") && '
     'rules.all (fun r => r.defLinks.all (fun l => !(["CC-339-6-CW", "CC-339-6-LUM", "CC-339-6-LE"].contains l)) || r.sectionLabel == "339") && '
     'rule_CC_342_2_4.defLinks == ["CC-342.1-2-CPROG"]) = true'),
    ("golden_342_2_forum_and_consent",
     '(rule_CC_342_2.kind == .power && rule_CC_342_2_CONSENT.kind == .prohibition && '
     'edgeExists rules "CC-342-2-CONSENT" "342(2)" .exception) = true'),
    # W1: relay-attack key fob emulators sold to car thieves.
    ("fact_w1_vehicle_theft_device_seller",
     '(rule_CC_333_2_2.kind == .prohibition && '
     'rule_CC_333_2_2.conditions.any (fun c => c == "the person has no lawful excuse") && '
     'rule_CC_333_2_3.amounts.map (·.2) == [⟨10, 1⟩] && rule_CC_333_2_4.kind == .power && '
     'edgeExists rules "CC-333.2-5" "333.2(4)" .exception) = true'),
    # W2: a card skimmer and the sale of copied card numbers and PINs.
    ("fact_w2_skimmer_and_card_data",
     '(rule_CC_342_01_1_a.kind == .prohibition && rule_CC_342_3.kind == .prohibition && '
     'rule_CC_342_3.defLinks == ["CC-342-4-PAI", "CC-342-4-TRAFFIC"] && '
     'rule_CC_342_01_2.kind == .power && '
     'edgeExists rules "CC-342.01-3" "342.01(2)" .exception) = true'),
]

EVALUATOR = """/-! ## Golden cases and worked fact patterns (kernel-checked by decide) -/
"""


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 5: "five", 10: "ten", 14: "fourteen"}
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
        "-- Generated by tools/rules_cc-theft-devices-misappropriation.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-theft-devices-misappropriation "
        "(Part IX, ss. 333.11, 333.2 and 335 to 342.2)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.TheftDevicesMisappropriation")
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
    lines.append("end CaLaw.Rules.TheftDevicesMisappropriation")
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
        f"{CHAPTER} cc-theft-devices-misappropriation: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r['formula'] is not None)} typed formulas, "
        f"rendered TheftDevicesMisappropriation.lean"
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
