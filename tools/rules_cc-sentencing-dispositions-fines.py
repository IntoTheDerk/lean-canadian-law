#!/usr/bin/env python3
# Drafting family: Anthropic Claude (Claude Code, Opus 5.5)
# Reading family: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cc-sentencing-dispositions-fines: Criminal Code (C-46),
Part XXIII, ss. 734 to 734.8: the power to fine and the ability-to-pay
limit (s. 734(1) and (2)), default of payment and the deemed default term
(s. 734(3) to (5)), moneys found on the offender, provincial regulations
and application to other Acts (s. 734(6) to (8)), the terms of the fine
order (s. 734.1), the court's obligations (s. 734.2), changes to the order
(s. 734.3), proceeds (s. 734.4), licence sanctions (s. 734.5), civil
enforcement (s. 734.6), warrants of committal (s. 734.7) and part payment
(s. 734.8). Child 4 of the split approved on claim issue #1280; claimed as
issue #1302.

Statement hash: stmt-7f28dbe9 (the parent hash from claim issue #1280,
under which this child was claimed).
Claim issue: #1302.

Source: Justice Canada laws-lois-xml commit
855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/C-46.xml and
fra/lois/C-46.xml (lims:pit-date 2026-07-18, current-date 2026-07-21).
Section 734.5(c) is in force from 2026 (2026, c. 11, s. 41).

No typed formulas. The s. 734(5)(a) default term is a fraction rounded
down to a whole number of days whose denominator is a variable (eight
times the provincial minimum hourly wage), and the s. 734.8(2) reduction
is a proportion; the formula language has no division or rounding, so
both stay in prose with their literal amounts recorded in amounts and
checked against the quotes. Prose conditions in `conditions` are recorded
as marked debt under Design Plan v2.

Definition closure: encoded in-block are default of payment (s. 734(3),
for ss. 734 to 737) and penalty (s. 734.8(1), in s. 734.8 only). Relied on
by reference: the s. 736 fine option program (cc-sentencing-dispositions-
surcharges), the s. 737 victim surcharge (same), ss. 482 and 482.1 (court
rules), Parts XVI and XVIII (compelling appearance), and the s. 2 terms
organization, Attorney General and offender. Named gaps: provincial
minimum hourly wage, costs and charges of committing and conveying (set
by provincial regulation under s. 734(7)), revenue law of Canada, licence,
permit or other similar instrument, reasonable excuse, and anything that
lives in case law (for example, how ability to pay is assessed).

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/SentencingFines.lean and
results/cc-sentencing-dispositions-fines-rules.json.

Run: python3 tools/rules_cc-sentencing-dispositions-fines.py
Then: lake env lean CaLaw/Rules/SentencingFines.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "SentencingFines.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-sentencing-dispositions-fines-rules.json")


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
    {'id': 'CC-734-1-a',
     'provision': '734(1)(a)',
     'section': '734',
     'kind': 'power',
     'actor': 'a court that convicts a person, other than an organization, of an offence',
     'statement': 'A court that convicts a person, other than an organization, of an offence may fine '
                  'the offender by making an order under s. 734.1, in addition to or in lieu of any '
                  'other sanction that the court is authorized to impose, if the punishment for the '
                  'offence does not include a minimum term of imprisonment.',
     'conditions': ['the court convicts a person, other than an organization, of an offence',
                    'the punishment for the offence does not include a minimum term of imprisonment'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '734(2)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (2)',
                    'note': 'The ability-to-pay limit governs the fining power.'}],
     'quote': 'Subject to subsection (2), a court that convicts a person, other than an organization, '
              'of an offence may fine the offender by making an order under section 734.1 (a) if the '
              'punishment for the offence does not include a minimum term of imprisonment, in addition '
              'to or in lieu of any other sanction that the court is authorized to impose; or',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734-1-b',
     'provision': '734(1)(b)',
     'section': '734',
     'kind': 'power',
     'actor': 'a court that convicts a person, other than an organization, of an offence',
     'statement': 'A court that convicts a person, other than an organization, of an offence whose '
                  'punishment includes a minimum term of imprisonment may fine the offender by making '
                  'an order under s. 734.1, in addition to any other sanction that the court is '
                  'required or authorized to impose.',
     'conditions': ['the court convicts a person, other than an organization, of an offence',
                    'the punishment for the offence includes a minimum term of imprisonment'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '734(2)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (2)',
                    'note': 'The ability-to-pay limit governs the fining power (error pattern 48: the '
                            'chapeau reaches both paragraphs).'}],
     'quote': 'Subject to subsection (2), a court that convicts a person, other than an organization, '
              'of an offence may fine the offender by making an order under section 734.1 (a) if the '
              'punishment for the offence does not include a minimum term of imprisonment, in addition '
              'to or in lieu of any other sanction that the court is authorized to impose; or (b) if '
              'the punishment for the offence includes a minimum term of imprisonment, in addition to '
              'any other sanction that the court is required or authorized to impose.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734-2',
     'provision': '734(2)',
     'section': '734',
     'kind': 'prohibition',
     'actor': 'the court',
     'statement': 'A court may fine an offender under s. 734 only if it is satisfied that the offender '
                  'is able to pay the fine or discharge it under s. 736, except when the punishment '
                  'for the offence includes a minimum fine or the fine is imposed in lieu of a '
                  'forfeiture order.',
     'conditions': ['the court proposes to fine an offender under s. 734',
                    'the punishment for the offence does not include a minimum fine',
                    'the fine is not imposed in lieu of a forfeiture order',
                    'the court is not satisfied that the offender is able to pay the fine or discharge '
                    'it under s. 736'],
     'overrides': [],
     'quote': 'Except when the punishment for an offence includes a minimum fine or a fine is imposed '
              'in lieu of a forfeiture order, a court may fine an offender under this section only if '
              'the court is satisfied that the offender is able to pay the fine or discharge it under '
              'section 736.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734-3',
     'provision': '734(3)',
     'section': '734',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For the purposes of s. 734 and ss. 734.1 to 737, a person is in default of payment '
                  'of a fine if the fine has not been paid in full by the time set out in the order '
                  'made under s. 734.1.',
     'conditions': [],
     'overrides': [],
     'quote': 'For the purposes of this section and sections 734.1 to 737, a person is in default of '
              'payment of a fine if the fine has not been paid in full by the time set out in the '
              'order made under section 734.1.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734-4',
     'provision': '734(4)',
     'section': '734',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Where an offender is fined under s. 734, a term of imprisonment, determined in '
                  'accordance with s. 734(5), is deemed to be imposed in default of payment of the '
                  'fine.',
     'conditions': ['the offender is fined under s. 734'],
     'overrides': [{'kind': 'deeming',
                    'target': 'term of imprisonment in default of payment of the fine',
                    'targetEncoded': False,
                    'words': 'shall be deemed to be imposed in default of payment of the fine',
                    'note': 'A term of imprisonment is deemed imposed in default; its length is fixed '
                            'by s. 734(5).'}],
     'quote': 'Where an offender is fined under this section, a term of imprisonment, determined in '
              'accordance with subsection (5), shall be deemed to be imposed in default of payment of '
              'the fine.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734-5',
     'provision': '734(5)',
     'section': '734',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'The term of imprisonment in default of payment under s. 734(4) is the lesser of (a) '
                  'the number of days that corresponds to a fraction, rounded down to the nearest '
                  'whole number, whose numerator is the unpaid amount of the fine plus the costs and '
                  'charges of committing and conveying the defaulter to prison (calculated under '
                  'regulations made under s. 734(7)) and whose denominator is eight times the '
                  'provincial minimum hourly wage, at the time of default, in the province in which '
                  'the fine was imposed, and (b) the maximum term of imprisonment that the court could '
                  'itself impose on conviction or, if the punishment for the offence does not include '
                  'a term of imprisonment, five years for an indictable offence or two years less a '
                  'day for a summary conviction offence.',
     'conditions': ['the offender is fined under s. 734 and a term of imprisonment is deemed imposed '
                    'in default of payment under s. 734(4)'],
     'overrides': [],
     'quote': 'The term of imprisonment referred to in subsection (4) is the lesser of (a) the number '
              'of days that corresponds to a fraction, rounded down to the nearest whole number, of '
              'which (i) the numerator is the unpaid amount of the fine plus the costs and charges of '
              'committing and conveying the defaulter to prison, calculated in accordance with '
              'regulations made under subsection (7), and (ii) the denominator is equal to eight times '
              'the provincial minimum hourly wage, at the time of default, in the province in which '
              'the fine was imposed, and (b) the maximum term of imprisonment that the court could '
              'itself impose on conviction or, if the punishment for the offence does not include a '
              'term of imprisonment, five years in the case of an indictable offence or two years less '
              'a day in the case of a summary conviction offence.',
     'formula': None,
     'amounts': [('multiple of the provincial minimum hourly wage in the denominator, times', 8, 1),
                 ('cap where the offence carries no imprisonment, indictable offence, years', 5, 1),
                 ('cap where the offence carries no imprisonment, summary conviction offence, less a '
                  'day, years',
                  2,
                  1)],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734-6',
     'provision': '734(6)',
     'section': '734',
     'kind': 'power',
     'actor': 'the court making the order',
     'statement': 'The court making the order may direct that all or any part of a fine imposed under '
                  's. 734 be taken out of moneys found in the possession of the offender at the time '
                  'of the arrest, if it is satisfied that ownership of or right to possession of those '
                  'moneys is not disputed by claimants other than the offender.',
     'conditions': ['a fine is imposed under s. 734',
                    'the moneys were found in the possession of the offender at the time of the arrest '
                    'of the offender',
                    'the court is satisfied that ownership of or right to possession of those moneys '
                    'is not disputed by claimants other than the offender'],
     'overrides': [],
     'quote': 'All or any part of a fine imposed under this section may be taken out of moneys found '
              'in the possession of the offender at the time of the arrest of the offender if the '
              'court making the order, on being satisfied that ownership of or right to possession of '
              'those moneys is not disputed by claimants other than the offender, so directs.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734-7',
     'provision': '734(7)',
     'section': '734',
     'kind': 'power',
     'actor': 'the lieutenant governor in council of a province',
     'statement': 'The lieutenant governor in council of a province may make regulations respecting '
                  'the calculation of the costs and charges referred to in s. 734(5)(a)(i) and in s. '
                  '734.8(1)(b).',
     'conditions': [],
     'overrides': [],
     'quote': 'The lieutenant governor in council of a province may make regulations respecting the '
              'calculation of the costs and charges referred to in subparagraph (5)(a)(i) and in '
              'paragraph 734.8(1)(b).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734-8',
     'provision': '734(8)',
     'section': '734',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'Section 734, ss. 734.1 to 734.8 and s. 736 apply to a fine imposed under any Act of '
                  'Parliament.',
     'conditions': ['the fine is imposed under an Act of Parliament'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '734(1)(a)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734(1)(b)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734(2)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734(3)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734(4)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734(5)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734(6)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734(7)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.1',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.2(1)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.2(2)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.3',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.4(1)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.4(2)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.4(3)(a)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.4(3)(b)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.5(a)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.5(b)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.5(c)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.6(1)(c)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.6(1)(d)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.6(2)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.7(1)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.7(2)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.7(2.1)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.7(3)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.7(4)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.8(1)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.8(2)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.8(3)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.8(4)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '734.8(5)',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'},
                   {'kind': 'subjectTo',
                    'target': '736',
                    'targetEncoded': False,
                    'words': 'This section and sections 734.1 to 734.8 and 736 apply',
                    'note': 'Extended to fines under any Act of Parliament.'}],
     'quote': 'This section and sections 734.1 to 734.8 and 736 apply to a fine imposed under any Act '
              'of Parliament',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734-8-EXC',
     'provision': '734(8)',
     'section': '734',
     'kind': 'exemption',
     'actor': 'the Act',
     'statement': 'Subsections 734(4) and (5) do not apply to a fine imposed under another Act of '
                  'Parliament if the term of imprisonment in default of payment of the fine provided '
                  'for in that Act or regulation is (a) calculated by a different method or (b) '
                  'specified, either as a minimum or a maximum.',
     'conditions': ['the fine is imposed under an Act of Parliament other than the Criminal Code',
                    'the term of imprisonment in default of payment provided for in that Act or '
                    'regulation is calculated by a different method, or is specified either as a '
                    'minimum or a maximum'],
     'overrides': [{'kind': 'exception',
                    'target': '734(4)',
                    'targetEncoded': False,
                    'words': 'subsections (4) and (5) do not apply',
                    'note': 'Withdraws the deemed default term where the other Act provides its own.'},
                   {'kind': 'exception',
                    'target': '734(5)',
                    'targetEncoded': False,
                    'words': 'subsections (4) and (5) do not apply',
                    'note': 'Withdraws the default-term calculation where the other Act provides its '
                            'own (error pattern 52).'}],
     'quote': 'except that subsections (4) and (5) do not apply if the term of imprisonment in default '
              'of payment of the fine provided for in that Act or regulation is (a) calculated by a '
              'different method; or (b) specified, either as a minimum or a maximum.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.1',
     'provision': '734.1',
     'section': '734.1',
     'kind': 'duty',
     'actor': 'a court that fines an offender under s. 734',
     'statement': 'A court that fines an offender under s. 734 must do so by making an order that '
                  'clearly sets out (a) the amount of the fine, (b) the manner in which it is to be '
                  'paid, (c) the time or times by which the fine, or any portion of it, must be paid, '
                  'and (d) any other terms respecting payment that the court deems appropriate.',
     'conditions': ['the court fines an offender under s. 734'],
     'overrides': [],
     'quote': 'A court that fines an offender under section 734 shall do so by making an order that '
              'clearly sets out (a) the amount of the fine; (b) the manner in which the fine is to be '
              'paid; (c) the time or times by which the fine, or any portion thereof, must be paid; '
              'and (d) such other terms respecting the payment of the fine as the court deems '
              'appropriate.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.2-1',
     'provision': '734.2(1)',
     'section': '734.2',
     'kind': 'duty',
     'actor': 'a court that makes an order under s. 734.1',
     'statement': 'A court that makes an order under s. 734.1 must (a) cause a copy of the order to be '
                  'given to the offender, (b) explain the substance of ss. 734 to 734.8 and 736 to the '
                  'offender, (c) cause an explanation to be given to the offender of the procedure for '
                  'applying under s. 734.3 for a change to the optional conditions and of any '
                  'available fine option programs referred to in s. 736 and the procedure to apply for '
                  'admission to them, and (d) take reasonable measures to ensure that the offender '
                  'understands the order and the explanations.',
     'conditions': ['the court makes an order under s. 734.1'],
     'overrides': [],
     'quote': 'A court that makes an order under section 734.1 shall (a) cause a copy of the order to '
              'be given to the offender; (b) explain the substance of sections 734 to 734.8 and 736 to '
              'the offender; (c) cause an explanation to be given to the offender of the procedure for '
              'applying under section 734.3 for a change to the optional conditions and of any '
              'available fine option programs referred to in section 736 as well as the procedure to '
              'apply for admission to them; and (d) take reasonable measures to ensure that the '
              'offender understands the order and the explanations.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.2-2',
     'provision': '734.2(2)',
     'section': '734.2',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'A failure to comply with s. 734.2(1) does not affect the validity of the order.',
     'conditions': ['the court fails to comply with s. 734.2(1)'],
     'overrides': [{'kind': 'forGreaterCertainty',
                    'target': '734.2(1)',
                    'targetEncoded': False,
                    'words': 'For greater certainty',
                    'note': 'A breach of the s. 734.2(1) duties leaves the fine order valid.'}],
     'quote': 'For greater certainty, a failure to comply with subsection (1) does not affect the '
              'validity of the order.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.3-CHANGE',
     'provision': '734.3',
     'section': '734.3',
     'kind': 'power',
     'actor': 'a court that makes an order under s. 734.1, or a person designated by name or by title '
              'of office by that court',
     'statement': 'A court that makes an order under s. 734.1, or a person designated by that court by '
                  'name or by title of office, may, on application by or on behalf of the offender, '
                  'change any term of the order except the amount of the fine, subject to any rules '
                  'made by the court under s. 482 or 482.1.',
     'conditions': ['an application is made by or on behalf of the offender',
                    'the term to be changed is not the amount of the fine'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '482',
                    'targetEncoded': False,
                    'words': 'subject to any rules made by the court under section 482 or 482.1',
                    'note': 'Court rules under s. 482 (outside this block) govern the power.'},
                   {'kind': 'subjectTo',
                    'target': '482.1',
                    'targetEncoded': False,
                    'words': 'subject to any rules made by the court under section 482 or 482.1',
                    'note': 'Court rules under s. 482.1 (outside this block) govern the power.'}],
     'quote': 'A court that makes an order under section 734.1, or a person designated either by name '
              'or by title of office by that court, may, on application by or on behalf of the '
              'offender, subject to any rules made by the court under section 482 or 482.1, change any '
              'term of the order except the amount of the fine,',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.3-READ',
     'provision': '734.3',
     'section': '734.3',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'A reference in ss. 734, 734.1, 734.2, 734.3 and 734.6 to an order is read as '
                  'including a reference to the order as changed under s. 734.3.',
     'conditions': ['the reference to an order is in s. 734, 734.1, 734.2, 734.3 or 734.6',
                    'the order has been changed under s. 734.3'],
     'overrides': [{'kind': 'deeming',
                    'target': '734(1)(a)',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734(1)(b)',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734(3)',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734.1',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734.2(1)',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734.2(2)',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734.3',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734.6(1)(c)',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'},
                   {'kind': 'deeming',
                    'target': '734.6(1)(d)',
                    'targetEncoded': False,
                    'words': 'shall be read as including a reference to the order as changed under '
                             'this section',
                    'note': 'A reference to the order includes the order as changed.'}],
     'quote': 'any reference in this section and sections 734, 734.1, 734.2 and 734.6 to an order '
              'shall be read as including a reference to the order as changed under this section.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.4-1-BELONG',
     'provision': '734.4(1)',
     'section': '734.4',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If a fine or forfeiture is imposed, or an amount set out in an undertaking, release '
                  'order or recognizance is forfeited, and no provision other than s. 734.4 is made by '
                  'law for the application of the proceeds, the proceeds belong to Her Majesty in '
                  'right of the province in which the fine or forfeiture was imposed or the amount was '
                  'forfeited.',
     'conditions': ['a fine or forfeiture is imposed, or an amount set out in an undertaking, release '
                    'order or recognizance is forfeited',
                    'no provision, other than s. 734.4, is made by law for the application of the '
                    'proceeds'],
     'overrides': [],
     'quote': 'If a fine or forfeiture is imposed or an amount set out in an undertaking, release '
              'order or recognizance is forfeited and no provision, other than this section, is made '
              'by law for the application of the proceeds, the proceeds belong to Her Majesty in right '
              'of the province in which the fine or forfeiture was imposed or the amount was '
              'forfeited,',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.4-1-PAY',
     'provision': '734.4(1)',
     'section': '734.4',
     'kind': 'duty',
     'actor': 'the person who receives the proceeds',
     'statement': 'The person who receives proceeds that belong to Her Majesty in right of a province '
                  'under s. 734.4(1) must pay them to the treasurer of that province.',
     'conditions': ['the proceeds belong to Her Majesty in right of the province under s. 734.4(1)',
                    'the person receives the proceeds'],
     'overrides': [],
     'quote': 'and shall be paid by the person who receives them to the treasurer of that province.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.4-2-BELONG',
     'provision': '734.4(2)',
     'section': '734.4',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'The proceeds described in s. 734.4(1) belong to Her Majesty in right of Canada if '
                  '(a) the fine or forfeiture is imposed (i) in respect of a contravention of a '
                  'revenue law of Canada, (ii) in respect of a breach of duty or malfeasance in office '
                  'by an officer or employee of the Government of Canada, or (iii) in respect of any '
                  'proceedings instituted at the instance of the Government of Canada in which that '
                  'government bears the costs of prosecution, or (b) an amount set out in an '
                  'undertaking, release order or recognizance is forfeited in connection with '
                  'proceedings mentioned in para. (a).',
     'conditions': ['a fine or forfeiture is imposed, or an amount set out in an undertaking, release '
                    'order or recognizance is forfeited, and no provision, other than s. 734.4, is '
                    'made by law for the application of the proceeds',
                    'the fine or forfeiture is imposed in respect of a contravention of a revenue law '
                    'of Canada, a breach of duty or malfeasance in office by an officer or employee of '
                    'the Government of Canada, or proceedings instituted at the instance of the '
                    'Government of Canada in which that government bears the costs of prosecution; or '
                    'the amount set out in an undertaking, release order or recognizance is forfeited '
                    'in connection with proceedings mentioned in s. 734.4(2)(a)'],
     'overrides': [{'kind': 'exception',
                    'target': '734.4(1)',
                    'targetEncoded': False,
                    'words': 'The proceeds described in subsection (1) belong to Her Majesty in right '
                             'of Canada',
                    'note': 'Proceeds of federal fines and forfeitures go to Canada instead of the '
                            'province.'}],
     'quote': 'The proceeds described in subsection (1) belong to Her Majesty in right of Canada and '
              'must be paid by the person who receives them to the Receiver General if, as the case '
              'may be, (a) the fine or forfeiture is imposed (i) in respect of a contravention of a '
              'revenue law of Canada, (ii) in respect of a breach of duty or malfeasance in office by '
              'an officer or employee of the Government of Canada, or (iii) in respect of any '
              'proceedings instituted at the instance of the Government of Canada in which that '
              'government bears the costs of prosecution; or (b) an amount set out in an undertaking, '
              'release order or recognizance is forfeited in connection with proceedings mentioned in '
              'paragraph (a).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.4-2-PAY',
     'provision': '734.4(2)',
     'section': '734.4',
     'kind': 'duty',
     'actor': 'the person who receives the proceeds',
     'statement': 'The person who receives proceeds that belong to Her Majesty in right of Canada '
                  'under s. 734.4(2) must pay them to the Receiver General.',
     'conditions': ['the proceeds belong to Her Majesty in right of Canada under s. 734.4(2)',
                    'the person receives the proceeds'],
     'overrides': [],
     'quote': 'and must be paid by the person who receives them to the Receiver General',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.4-3-a',
     'provision': '734.4(3)(a)',
     'section': '734.4',
     'kind': 'power',
     'actor': 'the lieutenant governor in council of a province',
     'statement': 'If a provincial, municipal or local authority bears, in whole or in part, the '
                  'expense of administering the law under which a fine or forfeiture is imposed, or '
                  'under which proceedings are taken in which an amount set out in an undertaking, '
                  'release order or recognizance is forfeited, the lieutenant governor in council of a '
                  'province may direct that the proceeds that belong to Her Majesty in right of the '
                  'province be paid to that authority.',
     'conditions': ['a provincial, municipal or local authority bears, in whole or in part, the '
                    'expense of administering the law under which the fine or forfeiture is imposed or '
                    'under which the proceedings are taken',
                    'the proceeds belong to Her Majesty in right of the province'],
     'overrides': [{'kind': 'exception',
                    'target': '734.4(1)',
                    'targetEncoded': False,
                    'words': 'may direct that the proceeds that belong to Her Majesty in right of the '
                             'province shall be paid to that authority',
                    'note': 'A direction redirects provincial proceeds from the provincial treasurer '
                            'to the authority.'}],
     'quote': 'If a provincial, municipal or local authority bears, in whole or in part, the expense '
              'of administering the law under which a fine or forfeiture is imposed or under which '
              'proceedings are taken in which an amount set out in an undertaking, release order or '
              'recognizance is forfeited, (a) the lieutenant governor in council of a province may '
              'direct that the proceeds that belong to Her Majesty in right of the province shall be '
              'paid to that authority; and',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.4-3-b',
     'provision': '734.4(3)(b)',
     'section': '734.4',
     'kind': 'power',
     'actor': 'the Governor in Council',
     'statement': 'If a provincial, municipal or local authority bears, in whole or in part, the '
                  'expense of administering the law under which a fine or forfeiture is imposed, or '
                  'under which proceedings are taken in which an amount set out in an undertaking, '
                  'release order or recognizance is forfeited, the Governor in Council may direct that '
                  'the proceeds that belong to Her Majesty in right of Canada be paid to that '
                  'authority.',
     'conditions': ['a provincial, municipal or local authority bears, in whole or in part, the '
                    'expense of administering the law under which the fine or forfeiture is imposed or '
                    'under which the proceedings are taken',
                    'the proceeds belong to Her Majesty in right of Canada'],
     'overrides': [{'kind': 'exception',
                    'target': '734.4(2)',
                    'targetEncoded': False,
                    'words': 'may direct that the proceeds that belong to Her Majesty in right of '
                             'Canada shall be paid to that authority',
                    'note': 'A direction redirects federal proceeds from the Receiver General to the '
                            'authority.'}],
     'quote': 'If a provincial, municipal or local authority bears, in whole or in part, the expense '
              'of administering the law under which a fine or forfeiture is imposed or under which '
              'proceedings are taken in which an amount set out in an undertaking, release order or '
              'recognizance is forfeited, (a) the lieutenant governor in council of a province may '
              'direct that the proceeds that belong to Her Majesty in right of the province shall be '
              'paid to that authority; and (b) the Governor in Council may direct that the proceeds '
              'that belong to Her Majesty in right of Canada shall be paid to that authority.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.5-a',
     'provision': '734.5(a)',
     'section': '734.5',
     'kind': 'power',
     'actor': 'the person responsible, by or under an Act of the legislature of the province, for '
              'issuing, renewing or suspending a licence, permit or other similar instrument in '
              'relation to the offender',
     'statement': 'If an offender is in default of payment of a fine whose proceeds belong to Her '
                  'Majesty in right of a province under s. 734.4(1), the person responsible, by or '
                  'under an Act of the legislature of the province, for issuing, renewing or '
                  'suspending a licence, permit or other similar instrument in relation to the '
                  'offender may refuse to issue or renew, or may suspend, the licence, permit or other '
                  'instrument until the fine is paid in full, proof of which lies on the offender.',
     'conditions': ['the offender is in default of payment of a fine',
                    'the proceeds of the fine belong to Her Majesty in right of a province by virtue '
                    'of s. 734.4(1)'],
     'overrides': [],
     'quote': 'If an offender is in default of payment of a fine, (a) where the proceeds of the fine '
              'belong to Her Majesty in right of a province by virtue of subsection 734.4(1), the '
              'person responsible, by or under an Act of the legislature of the province, for issuing, '
              'renewing or suspending a licence, permit or other similar instrument in relation to the '
              'offender may refuse to issue or renew or may suspend the licence, permit or other '
              'instrument until the fine is paid in full, proof of which lies on the offender;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.5-b',
     'provision': '734.5(b)',
     'section': '734.5',
     'kind': 'power',
     'actor': 'the person responsible, by or under an Act of Parliament, for issuing or renewing a '
              'licence, permit or other similar instrument in relation to the offender',
     'statement': 'If an offender is in default of payment of a fine whose proceeds belong to Her '
                  'Majesty in right of Canada under s. 734.4(2), the person responsible, by or under '
                  'an Act of Parliament, for issuing or renewing a licence, permit or other similar '
                  'instrument in relation to the offender may refuse to issue or renew, or may '
                  'suspend, the licence, permit or other instrument until the fine is paid in full, '
                  'proof of which lies on the offender.',
     'conditions': ['the offender is in default of payment of a fine',
                    'the proceeds of the fine belong to Her Majesty in right of Canada by virtue of s. '
                    '734.4(2)'],
     'overrides': [],
     'quote': 'If an offender is in default of payment of a fine, (a) where the proceeds of the fine '
              'belong to Her Majesty in right of a province by virtue of subsection 734.4(1), the '
              'person responsible, by or under an Act of the legislature of the province, for issuing, '
              'renewing or suspending a licence, permit or other similar instrument in relation to the '
              'offender may refuse to issue or renew or may suspend the licence, permit or other '
              'instrument until the fine is paid in full, proof of which lies on the offender; (b) '
              'where the proceeds of the fine belong to Her Majesty in right of Canada by virtue of '
              'subsection 734.4(2), the person responsible, by or under an Act of Parliament, for '
              'issuing or renewing a licence, permit or other similar instrument in relation to the '
              'offender may refuse to issue or renew or may suspend the licence, permit or other '
              'instrument until the fine is paid in full, proof of which lies on the offender; or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.5-c',
     'provision': '734.5(c)',
     'section': '734.5',
     'kind': 'power',
     'actor': 'the person responsible, by or under an Act of the legislature of a province, for '
              'issuing, renewing or suspending a licence, permit or other similar instrument in '
              'relation to the offender',
     'statement': 'If an offender is in default of payment of a fine whose proceeds belong to His '
                  'Majesty in right of Canada under s. 734.4(2), the person responsible, by or under '
                  'an Act of the legislature of a province, for issuing, renewing or suspending a '
                  'licence, permit or other similar instrument in relation to the offender may refuse '
                  'to issue or renew, or may suspend, the licence, permit or other instrument until '
                  'the fine is paid in full, proof of which lies on the offender.',
     'conditions': ['the offender is in default of payment of a fine',
                    'the proceeds of the fine belong to His Majesty in right of Canada by virtue of s. '
                    '734.4(2)'],
     'overrides': [],
     'quote': 'If an offender is in default of payment of a fine, (a) where the proceeds of the fine '
              'belong to Her Majesty in right of a province by virtue of subsection 734.4(1), the '
              'person responsible, by or under an Act of the legislature of the province, for issuing, '
              'renewing or suspending a licence, permit or other similar instrument in relation to the '
              'offender may refuse to issue or renew or may suspend the licence, permit or other '
              'instrument until the fine is paid in full, proof of which lies on the offender; (b) '
              'where the proceeds of the fine belong to Her Majesty in right of Canada by virtue of '
              'subsection 734.4(2), the person responsible, by or under an Act of Parliament, for '
              'issuing or renewing a licence, permit or other similar instrument in relation to the '
              'offender may refuse to issue or renew or may suspend the licence, permit or other '
              'instrument until the fine is paid in full, proof of which lies on the offender; or (c) '
              'where the proceeds of the fine belong to His Majesty in right of Canada by virtue of '
              'subsection 734.4(2), the person responsible, by or under an Act of the legislature of a '
              'province, for issuing, renewing or suspending a licence, permit or other similar '
              'instrument in relation to the offender may refuse to issue or renew or may suspend the '
              'licence, permit or other instrument until the fine is paid in full, proof of which lies '
              'on the offender.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.6-1-c',
     'provision': '734.6(1)(c)',
     'section': '734.6',
     'kind': 'power',
     'actor': 'the Attorney General of the province to whom the proceeds of the fine or forfeiture '
              'belong',
     'statement': 'Where an offender is in default of payment of a fine, or a forfeiture imposed by '
                  'law is not paid as required by the order imposing it, then, in addition to any '
                  'other method provided by law for recovering the fine or forfeiture, the Attorney '
                  'General of the province to whom the proceeds belong may, by filing the order, enter '
                  'as a judgment the amount of the fine or forfeiture, and costs, if any, in any civil '
                  'court in Canada that has jurisdiction to enter a judgment for that amount.',
     'conditions': ['the offender is in default of payment of a fine, or a forfeiture imposed by law '
                    'is not paid as required by the order imposing it',
                    'the proceeds of the fine or forfeiture belong to the province'],
     'overrides': [],
     'quote': 'Where (a) an offender is in default of payment of a fine, or (b) a forfeiture imposed '
              'by law is not paid as required by the order imposing it, then, in addition to any other '
              'method provided by law for recovering the fine or forfeiture, (c) the Attorney General '
              'of the province to whom the proceeds of the fine or forfeiture belong, or (d) the '
              'Attorney General of Canada, where the proceeds of the fine or forfeiture belong to Her '
              'Majesty in right of Canada, may, by filing the order, enter as a judgment the amount of '
              'the fine or forfeiture, and costs, if any, in any civil court in Canada that has '
              'jurisdiction to enter a judgment for that amount.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.6-1-d',
     'provision': '734.6(1)(d)',
     'section': '734.6',
     'kind': 'power',
     'actor': 'the Attorney General of Canada',
     'statement': 'Where an offender is in default of payment of a fine, or a forfeiture imposed by '
                  'law is not paid as required by the order imposing it, and the proceeds belong to '
                  'Her Majesty in right of Canada, then, in addition to any other method provided by '
                  'law for recovering the fine or forfeiture, the Attorney General of Canada may, by '
                  'filing the order, enter as a judgment the amount of the fine or forfeiture, and '
                  'costs, if any, in any civil court in Canada that has jurisdiction to enter a '
                  'judgment for that amount.',
     'conditions': ['the offender is in default of payment of a fine, or a forfeiture imposed by law '
                    'is not paid as required by the order imposing it',
                    'the proceeds of the fine or forfeiture belong to Her Majesty in right of Canada'],
     'overrides': [],
     'quote': 'Where (a) an offender is in default of payment of a fine, or (b) a forfeiture imposed '
              'by law is not paid as required by the order imposing it, then, in addition to any other '
              'method provided by law for recovering the fine or forfeiture, (c) the Attorney General '
              'of the province to whom the proceeds of the fine or forfeiture belong, or (d) the '
              'Attorney General of Canada, where the proceeds of the fine or forfeiture belong to Her '
              'Majesty in right of Canada, may, by filing the order, enter as a judgment the amount of '
              'the fine or forfeiture, and costs, if any, in any civil court in Canada that has '
              'jurisdiction to enter a judgment for that amount.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.6-2',
     'provision': '734.6(2)',
     'section': '734.6',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'An order entered as a judgment under s. 734.6 is enforceable in the same manner as '
                  'if it were a judgment obtained by the Attorney General of the province or the '
                  'Attorney General of Canada, as the case may be, in civil proceedings.',
     'conditions': ['the order is entered as a judgment under s. 734.6'],
     'overrides': [{'kind': 'deeming',
                    'target': 'judgment obtained by the Attorney General in civil proceedings',
                    'targetEncoded': False,
                    'words': 'as if it were a judgment obtained by the Attorney General',
                    'note': 'The filed order is enforced as a civil judgment of the Attorney '
                            'General.'}],
     'quote': 'An order that is entered as a judgment under this section is enforceable in the same '
              'manner as if it were a judgment obtained by the Attorney General of the province or the '
              'Attorney General of Canada, as the case may be, in civil proceedings.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.7-1',
     'provision': '734.7(1)',
     'section': '734.7',
     'kind': 'prohibition',
     'actor': 'the court',
     'statement': 'Where time has been allowed for payment of a fine, the court must not issue a '
                  'warrant of committal in default of payment of the fine (a) until the time allowed '
                  'for payment of the fine in full has expired, and (b) unless the court is satisfied '
                  'that the mechanisms provided by ss. 734.5 and 734.6 are not appropriate in the '
                  'circumstances, or that the offender has, without reasonable excuse, refused to pay '
                  'the fine or discharge it under s. 736.',
     'conditions': ['time has been allowed for payment of the fine',
                    'the time allowed for payment of the fine in full has not expired, or the court is '
                    'not satisfied that the mechanisms provided by ss. 734.5 and 734.6 are not '
                    'appropriate in the circumstances and is not satisfied that the offender has, '
                    'without reasonable excuse, refused to pay the fine or discharge it under s. 736'],
     'overrides': [],
     'quote': 'Where time has been allowed for payment of a fine, the court shall not issue a warrant '
              'of committal in default of payment of the fine (a) until the expiration of the time '
              'allowed for payment of the fine in full; and (b) unless the court is satisfied (i) that '
              'the mechanisms provided by sections 734.5 and 734.6 are not appropriate in the '
              'circumstances, or (ii) that the offender has, without reasonable excuse, refused to pay '
              'the fine or discharge it under section 736.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.7-2',
     'provision': '734.7(2)',
     'section': '734.7',
     'kind': 'duty',
     'actor': 'the court',
     'statement': 'Where no time has been allowed for payment of a fine and a warrant committing the '
                  'offender to prison for default of payment is issued, the court must state in the '
                  'warrant the reason for immediate committal.',
     'conditions': ['no time has been allowed for payment of the fine',
                    'a warrant committing the offender to prison for default of payment of the fine is '
                    'issued'],
     'overrides': [],
     'quote': 'Where no time has been allowed for payment of a fine and a warrant committing the '
              'offender to prison for default of payment of the fine is issued, the court shall state '
              'in the warrant the reason for immediate committal.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.7-2.1',
     'provision': '734.7(2.1)',
     'section': '734.7',
     'kind': 'duty',
     'actor': 'the court issuing the warrant of committal',
     'statement': 'The period of imprisonment in default of payment of the fine must be specified in a '
                  'warrant of committal referred to in s. 734.7(1) or (2).',
     'conditions': ['a warrant of committal referred to in s. 734.7(1) or (2) is issued'],
     'overrides': [],
     'quote': 'The period of imprisonment in default of payment of the fine shall be specified in a '
              'warrant of committal referred to in subsection (1) or (2).',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.7-3',
     'provision': '734.7(3)',
     'section': '734.7',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'The provisions of Parts XVI and XVIII with respect to compelling the appearance of '
                  'an accused before a justice apply, with such modifications as the circumstances '
                  'require, to proceedings under s. 734.7(1)(b).',
     'conditions': ['the proceedings are under s. 734.7(1)(b)'],
     'overrides': [{'kind': 'subjectTo',
                    'target': 'Part XVI',
                    'targetEncoded': False,
                    'words': 'The provisions of Parts XVI and XVIII with respect to compelling the '
                             'appearance of an accused before a justice apply',
                    'note': 'Part XVI (outside this block) governs compelling appearance in these '
                            'proceedings.'},
                   {'kind': 'subjectTo',
                    'target': 'Part XVIII',
                    'targetEncoded': False,
                    'words': 'The provisions of Parts XVI and XVIII with respect to compelling the '
                             'appearance of an accused before a justice apply',
                    'note': 'Part XVIII (outside this block) governs compelling appearance in these '
                            'proceedings.'}],
     'quote': 'The provisions of Parts XVI and XVIII with respect to compelling the appearance of an '
              'accused before a justice apply, with such modifications as the circumstances require, '
              'to proceedings under paragraph (1)(b).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.7-4',
     'provision': '734.7(4)',
     'section': '734.7',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'The imprisonment of an offender for default of payment of a fine terminates the '
                  'operation of ss. 734.5 and 734.6 in relation to that fine.',
     'conditions': ['the offender is imprisoned for default of payment of the fine'],
     'overrides': [{'kind': 'exception',
                    'target': '734.5(a)',
                    'targetEncoded': False,
                    'words': 'terminates the operation of sections 734.5 and 734.6',
                    'note': 'Ends the provincial licence sanction for that fine.'},
                   {'kind': 'exception',
                    'target': '734.5(b)',
                    'targetEncoded': False,
                    'words': 'terminates the operation of sections 734.5 and 734.6',
                    'note': 'Ends the federal licence sanction for that fine.'},
                   {'kind': 'exception',
                    'target': '734.5(c)',
                    'targetEncoded': False,
                    'words': 'terminates the operation of sections 734.5 and 734.6',
                    'note': 'Ends the provincial licence sanction on federal-proceeds fines.'},
                   {'kind': 'exception',
                    'target': '734.6(1)(c)',
                    'targetEncoded': False,
                    'words': 'terminates the operation of sections 734.5 and 734.6',
                    'note': 'Ends civil enforcement by the provincial Attorney General for that fine.'},
                   {'kind': 'exception',
                    'target': '734.6(1)(d)',
                    'targetEncoded': False,
                    'words': 'terminates the operation of sections 734.5 and 734.6',
                    'note': 'Ends civil enforcement by the Attorney General of Canada for that fine.'},
                   {'kind': 'exception',
                    'target': '734.6(2)',
                    'targetEncoded': False,
                    'words': 'terminates the operation of sections 734.5 and 734.6',
                    'note': 'Ends the enforceability of a filed order for that fine.'}],
     'quote': 'The imprisonment of an offender for default of payment of a fine terminates the '
              'operation of sections 734.5 and 734.6 in relation to that fine.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.8-1',
     'provision': '734.8(1)',
     'section': '734.8',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In s. 734.8, penalty means the aggregate of (a) the fine and (b) the costs and '
                  'charges of committing and conveying the defaulter to prison, calculated in '
                  'accordance with regulations made under s. 734(7) (variables fine and '
                  'committalCosts).',
     'conditions': [],
     'overrides': [],
     'quote': 'In this section, penalty means the aggregate of (a) the fine, and (b) the costs and '
              'charges of committing and conveying the defaulter to prison, calculated in accordance '
              'with regulations made under subsection 734(7).',
     'formula': {'add': [{'var': 'fine'}, {'var': 'committalCosts'}]},
     'amounts': [],
     'defLinks': ['CC-734-3']},
    {'id': 'CC-734.8-2',
     'provision': '734.8(2)',
     'section': '734.8',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'On payment of a part of the penalty, whether made before or after the execution of '
                  'a warrant of committal, the term of imprisonment in default of payment of a fine is '
                  'reduced by the number of days that bears the same proportion to the number of days '
                  'in the term as the part paid bears to the total penalty.',
     'conditions': ['a part of the penalty is paid, before or after the execution of a warrant of '
                    'committal'],
     'overrides': [],
     'quote': 'The term of imprisonment in default of payment of a fine shall, on payment of a part of '
              'the penalty, whether the payment was made before or after the execution of a warrant of '
              'committal, be reduced by the number of days that bears the same proportion to the '
              'number of days in the term as the part paid bears to the total penalty.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734-3', 'CC-734.8-1']},
    {'id': 'CC-734.8-3-a',
     'provision': '734.8(3)',
     'section': '734.8',
     'kind': 'prohibition',
     'actor': 'the person to whom a part payment is offered under s. 734.8',
     'statement': 'No amount offered in part payment of a penalty may be accepted after the execution '
                  'of a warrant of committal unless it is sufficient to secure a reduction of sentence '
                  'of one day, or a whole number multiple of one day.',
     'conditions': ['the amount offered in part payment of a penalty would be accepted after the '
                    'execution of a warrant of committal',
                    'the amount is not sufficient to secure a reduction of sentence of one day or a '
                    'whole number multiple of one day'],
     'overrides': [],
     'quote': 'No amount offered in part payment of a penalty shall be accepted after the execution of '
              'a warrant of committal unless it is sufficient to secure a reduction of sentence of one '
              'day, or a whole number multiple of one day,',
     'formula': None,
     'amounts': [('minimum reduction of sentence a part payment after committal must secure, in days, '
                  'number',
                  1,
                  1)],
     'defLinks': ['CC-734.8-1']},
    {'id': 'CC-734.8-3-b',
     'provision': '734.8(3)',
     'section': '734.8',
     'kind': 'prohibition',
     'actor': 'the person to whom a part payment is offered under s. 734.8',
     'statement': 'After the execution of a warrant of committal, no part payment of a penalty may be '
                  'accepted until any fee that is payable in respect of the warrant or its execution '
                  'has been paid.',
     'conditions': ['the part payment would be accepted after the execution of a warrant of committal',
                    'a fee is payable in respect of the warrant or its execution and has not been '
                    'paid'],
     'overrides': [],
     'quote': 'No amount offered in part payment of a penalty shall be accepted after the execution of '
              'a warrant of committal unless it is sufficient to secure a reduction of sentence of one '
              'day, or a whole number multiple of one day, and no part payment shall be accepted until '
              'any fee that is payable in respect of the warrant or its execution has been paid.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-734.8-1']},
    {'id': 'CC-734.8-4',
     'provision': '734.8(4)',
     'section': '734.8',
     'kind': 'permission',
     'actor': "the offender, or a person paying on the offender's behalf",
     'statement': 'Payment under s. 734.8 may be made to the person that the Attorney General directs '
                  'or, if the offender is imprisoned, to the person who has lawful custody of the '
                  'prisoner or to any other person that the Attorney General directs.',
     'conditions': ['the payment is made under s. 734.8',
                    'payment to the person who has lawful custody of the prisoner is available only if '
                    'the offender is imprisoned'],
     'overrides': [],
     'quote': 'Payment may be made under this section to the person that the Attorney General directs '
              'or, if the offender is imprisoned, to the person who has lawful custody of the prisoner '
              'or to any other person that the Attorney General directs.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-734.8-5',
     'provision': '734.8(5)',
     'section': '734.8',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'A payment under s. 734.8 is applied first to the payment in full of costs and '
                  'charges, then to the payment in full of any victim surcharge imposed under s. 737, '
                  'and then to payment of any part of the fine that remains unpaid.',
     'conditions': ['a payment is made under s. 734.8'],
     'overrides': [],
     'quote': 'A payment under this section shall be applied firstly to the payment in full of costs '
              'and charges, secondly to the payment in full of any victim surcharge imposed under '
              'section 737, and then to payment of any part of the fine that remains unpaid.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-734-1-a", "734(2)", "subjectTo"),
    ("CC-734-1-b", "734(2)", "subjectTo"),
    ("CC-734-8-EXC", "734(4)", "exception"),
    ("CC-734-8-EXC", "734(5)", "exception"),
    ("CC-734.2-2", "734.2(1)", "forGreaterCertainty"),
    ("CC-734.7-4", "734.5(a)", "exception"),
    ("CC-734.7-4", "734.6(1)(c)", "exception"),
]

# Value cases for the s. 734.8(1) penalty (added after the round 1 reading,
# which found the aggregate expressible; W2 of golden.md).
GOLDEN_VALUES = [
    ("fact_w2_penalty", "CC-734.8-1", {"fine": "1900", "committalCosts": "100"}, "2000"),
    ("golden_734_8_1_no_costs", "CC-734.8-1", {"fine": "1200", "committalCosts": "0"}, "1200"),
]

# Pre-drafting golden cases fixed from the provision text before the
# rule data was written (16 Dec 2026; see the block's golden.md and
# claim #1302).
GOLDEN = [
    # G1: the fining power is subject to the ability-to-pay limit on both paragraphs.
    ("golden_734_1_subject_to_2",
     '([rule_CC_734_1_a, rule_CC_734_1_b].all (fun r => r.kind == .power && '
     'r.conditions.contains "the court convicts a person, other than an organization, of an offence") && '
     'edgeExists rules "CC-734-1-a" "734(2)" .subjectTo && edgeExists rules "CC-734-1-b" "734(2)" .subjectTo && '
     'rule_CC_734_1_a.overrides.all (·.targetEncoded) && rule_CC_734_1_b.overrides.all (·.targetEncoded)) = true'),
    # G2: ability to pay is a limit on the court, with its two carve-outs as conditions.
    ("golden_734_2_ability_to_pay",
     '(rule_CC_734_2.kind == .prohibition && '
     'rule_CC_734_2.conditions.contains "the punishment for the offence does not include a minimum fine" && '
     'rule_CC_734_2.conditions.contains "the fine is not imposed in lieu of a forfeiture order") = true'),
    # G3: application to fines under other Acts, and the default-term exception.
    ("golden_734_8_other_acts",
     '(rule_CC_734_8.kind == .applicationGate && rule_CC_734_8_EXC.kind == .exemption && '
     'edgeExists rules "CC-734-8-EXC" "734(4)" .exception && edgeExists rules "CC-734-8-EXC" "734(5)" .exception && '
     'rule_CC_734_8_EXC.overrides.length == 2 && rule_CC_734_8_EXC.overrides.all (·.targetEncoded)) = true'),
    # G4: the default term carries its amounts and no typed formula.
    ("golden_734_5_default_term",
     '(rule_CC_734_5.formula.isNone && rule_CC_734_5.amounts.map (·.2) == [⟨8, 1⟩, ⟨5, 1⟩, ⟨2, 1⟩] && '
     'rule_CC_734_8_2.formula.isNone && rules.all (fun r => r.formula.isNone || r.id == "CC-734.8-1")) = true'),
    # G5: imprisonment ends the licence and civil-enforcement mechanisms.
    ("golden_734_7_4_terminates",
     '(["734.5(a)", "734.5(b)", "734.5(c)", "734.6(1)(c)", "734.6(1)(d)"].all (fun t => '
     'edgeExists rules "CC-734.7-4" t .exception) && rule_CC_734_7_4.overrides.all (·.targetEncoded)) = true'),
    # G6: the part-payment acceptance limits are prohibitions.
    ("golden_734_8_3_limits",
     '([rule_CC_734_8_3_a, rule_CC_734_8_3_b].all (fun r => r.kind == .prohibition && r.defLinks == ["CC-734.8-1"])) = true'),
    # G7: a failure of the s. 734.2(1) duties leaves the order valid.
    ("golden_734_2_validity",
     '(rule_CC_734_2_1.kind == .duty && edgeExists rules "CC-734.2-2" "734.2(1)" .forGreaterCertainty) = true'),
    # G8: penalty is linked only inside s. 734.8; default of payment only inside ss. 734 to 737.
    ("golden_definitions_stay_in_scope",
     '(rules.all (fun r => !(r.defLinks.contains "CC-734.8-1") || r.sectionLabel == "734.8") && '
     'rules.all (fun r => r.defLinks.all (fun l => l == "CC-734-3" || l == "CC-734.8-1")) && '
     'rule_CC_734_3.kind == .definition && rule_CC_734_8_1.kind == .definition) = true'),
    # W1: an unpaid provincial fine: licence, civil judgment, committal limits, then termination.
    ("fact_w1_unpaid_provincial_fine",
     '(rule_CC_734_5_a.kind == .power && rule_CC_734_6_1_c.kind == .power && '
     'rule_CC_734_7_1.kind == .prohibition && '
     '[rule_CC_734_5_a, rule_CC_734_6_1_c, rule_CC_734_7_1].all (·.defLinks.contains "CC-734-3") && '
     'edgeExists rules "CC-734.7-4" "734.5(a)" .exception && '
     'edgeExists rules "CC-734.7-4" "734.6(1)(c)" .exception) = true'),
    # W2: part payment after committal: whole days only, proportional reduction, order of application.
    ("fact_w2_part_payment",
     '(rule_CC_734_8_2.kind == .definition && rule_CC_734_8_2.defLinks == ["CC-734-3", "CC-734.8-1"] && '
     'rule_CC_734_8_3_a.kind == .prohibition && rule_CC_734_8_5.kind == .definition && '
     'rule_CC_734_8_4.kind == .permission) = true'),
]


from fractions import Fraction as _Fr
def _lean(x):
    _f = _Fr(x)
    return "⟨%d, %d⟩" % (_f.numerator, _f.denominator)


# The value cases above, as kernel theorems on the slice's own evaluator.
for _n, _rid, _env, _want in GOLDEN_VALUES:
    GOLDEN.append((_n + "_kernel",
        "(amountEq (%s %s) %s) = true" % ("penaltyOf", " ".join(_lean(_env[a]) for a in ['fine', 'committalCosts']), _lean(_want))))

EVALUATOR = """/-! ## Evaluation of the typed formula -/

/-- The value of a rule's typed formula under an environment (zero for
    a rule with no formula). -/
def ev (r : Rule) (env : List (String × Amount)) : Amount :=
  evalExpr env (r.formula.getD (.lit ⟨0, 1⟩))

/-- s. 734.8(1): the penalty, from the fine and the costs and charges of
    committing and conveying the defaulter to prison. -/
def penaltyOf (fine costs : Amount) : Amount :=
  ev rule_CC_734_8_1 [("fine", fine), ("committalCosts", costs)]
"""


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {1: "one", 2: "two", 5: "five", 8: "eight", 10: "ten", 14: "fourteen"}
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
        "-- Generated by tools/rules_cc-sentencing-dispositions-fines.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-sentencing-dispositions-fines "
        "(Part XXIII, ss. 734 to 734.8)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.SentencingFines")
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
    lines.append("end CaLaw.Rules.SentencingFines")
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
        f"{CHAPTER} cc-sentencing-dispositions-fines: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r['formula'] is not None)} typed formulas, "
        f"rendered SentencingFines.lean"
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
