#!/usr/bin/env python3
# Drafting family: Anthropic Claude (Claude Code, Opus 5.5)
# Reading family: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cc-sentencing-dispositions-surcharges: Criminal Code (C-46),
Part XXIII, ss. 735 to 737.1: fines on organizations (s. 735), fine
option programs (s. 736), the victim surcharge (s. 737) and the court's
duty to consider restitution (s. 737.1). Child 5 of the split approved on
claim issue #1280; claimed as issue #1303.

Statement hash: stmt-7f28dbe9 (the parent hash from claim issue #1280,
under which this child was claimed).
Claim issue: #1303.

Source: Justice Canada laws-lois-xml commit
855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/C-46.xml and
fra/lois/C-46.xml (lims:pit-date 2026-07-18, current-date 2026-07-21).

Typed formula: s. 737(2)(a), the victim surcharge on an offence for which
a fine is imposed = 30% of that fine (variable fineImposed). The
para. (b) amounts ($100 summary, $200 indictable, where no fine is
imposed) and the s. 735(1)(b) organization maximum (one hundred thousand
dollars, printed in words) are fixed amounts recorded in amounts without a
formula. Prose conditions in `conditions` are recorded as marked debt
under Design Plan v2.

Definition closure: encoded in-block is undue hardship (s. 737(2.2), for
s. 737(2.1)). Relied on by reference: default of payment (s. 734(3)) and
ss. 734 to 734.8 (cc-sentencing-dispositions-fines), s. 730 discharges
(cc-sentencing-dispositions-discharge), ss. 738 and 739 restitution
orders (cc-sentencing-dispositions-restitution), Form 34.1 (Part XXVIII),
the s. 2 terms organization, offender and victim, and the Controlled
Drugs and Substances Act and Cannabis Act. Named gaps: appropriate
agreement, admissible to a program, gravity of the offence and degree of
responsibility, reasonable time, readily ascertainable, and anything that
lives in case law.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links, amounts and formulas, and
renders CaLaw/Rules/SentencingSurcharges.lean and
results/cc-sentencing-dispositions-surcharges-rules.json.

Run: python3 tools/rules_cc-sentencing-dispositions-surcharges.py
Then: lake env lean CaLaw/Rules/SentencingSurcharges.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "SentencingSurcharges.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-sentencing-dispositions-surcharges-rules.json")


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
    {'id': 'CC-735-1-a',
     'provision': '735(1)(a)',
     'section': '735',
     'kind': 'penalty',
     'actor': 'an organization that is convicted of an offence',
     'statement': 'An organization that is convicted of an indictable offence is liable, in lieu of '
                  'any imprisonment that is prescribed as punishment for that offence, to be fined in '
                  'an amount that is in the discretion of the court, except where otherwise provided '
                  'by law.',
     'conditions': ['the organization is convicted of an offence',
                    'the offence is an indictable offence',
                    'no other provision of law provides otherwise'],
     'overrides': [{'kind': 'subjectTo',
                    'target': "other provisions of law fixing an organization's fine",
                    'targetEncoded': False,
                    'words': 'except where otherwise provided by law',
                    'note': 'Another law may provide a different fine.'},
                   {'kind': 'exception',
                    'target': 'imprisonment prescribed as punishment for the offence',
                    'targetEncoded': False,
                    'words': 'in lieu of any imprisonment that is prescribed as punishment for that '
                             'offence',
                    'note': 'An organization is fined instead of imprisoned.'}],
     'quote': 'An organization that is convicted of an offence is liable, in lieu of any imprisonment '
              'that is prescribed as punishment for that offence, to be fined in an amount, except '
              'where otherwise provided by law, (a) that is in the discretion of the court, where the '
              'offence is an indictable offence; or',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-735-1-b',
     'provision': '735(1)(b)',
     'section': '735',
     'kind': 'penalty',
     'actor': 'an organization that is convicted of an offence',
     'statement': 'An organization that is convicted of a summary conviction offence is liable, in '
                  'lieu of any imprisonment that is prescribed as punishment for that offence, to be '
                  'fined in an amount not exceeding one hundred thousand dollars, except where '
                  'otherwise provided by law.',
     'conditions': ['the organization is convicted of an offence',
                    'the offence is a summary conviction offence',
                    'no other provision of law provides otherwise'],
     'overrides': [{'kind': 'subjectTo',
                    'target': "other provisions of law fixing an organization's fine",
                    'targetEncoded': False,
                    'words': 'except where otherwise provided by law',
                    'note': 'Another law may provide a different fine.'},
                   {'kind': 'exception',
                    'target': 'imprisonment prescribed as punishment for the offence',
                    'targetEncoded': False,
                    'words': 'in lieu of any imprisonment that is prescribed as punishment for that '
                             'offence',
                    'note': 'An organization is fined instead of imprisoned.'}],
     'quote': 'An organization that is convicted of an offence is liable, in lieu of any imprisonment '
              'that is prescribed as punishment for that offence, to be fined in an amount, except '
              'where otherwise provided by law, (a) that is in the discretion of the court, where the '
              'offence is an indictable offence; or (b) not exceeding one hundred thousand dollars, '
              'where the offence is a summary conviction offence.',
     'formula': None,
     'amounts': [('maximum fine on summary conviction, dollars in words', 100000, 1)],
     'defLinks': []},
    {'id': 'CC-735-1.1',
     'provision': '735(1.1)',
     'section': '735',
     'kind': 'duty',
     'actor': 'a court that imposes a fine under s. 735(1) or under any other Act of Parliament',
     'statement': 'A court that imposes a fine under s. 735(1) or under any other Act of Parliament '
                  'must make an order that clearly sets out (a) the amount of the fine, (b) the manner '
                  'in which it is to be paid, (c) the time or times by which the fine, or any portion '
                  'of it, must be paid, and (d) any other terms respecting payment that the court '
                  'deems appropriate.',
     'conditions': ['the court imposes a fine under s. 735(1) or under any other Act of Parliament'],
     'overrides': [],
     'quote': 'A court that imposes a fine under subsection (1) or under any other Act of Parliament '
              'shall make an order that clearly sets out (a) the amount of the fine; (b) the manner in '
              'which the fine is to be paid; (c) the time or times by which the fine, or any portion '
              'of it, must be paid; and (d) any other terms respecting the payment of the fine that '
              'the court deems appropriate.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-735-2',
     'provision': '735(2)',
     'section': '735',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'Section 734.6 (civil enforcement by filing the order) applies, with any '
                  'modifications that are required, when an organization fails to pay the fine in '
                  'accordance with the terms of the order.',
     'conditions': ['an organization fails to pay the fine in accordance with the terms of the order'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '734.6',
                    'targetEncoded': False,
                    'words': 'Section 734.6 applies',
                    'note': 'Civil enforcement (cc-sentencing-dispositions-fines) extends to unpaid '
                            'organization fines.'}],
     'quote': 'Section 734.6 applies, with any modifications that are required, when an organization '
              'fails to pay the fine in accordance with the terms of the order.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-736-1-a',
     'provision': '736(1)(a)',
     'section': '736',
     'kind': 'permission',
     'actor': 'an offender who is fined under s. 734',
     'statement': 'An offender who is fined under s. 734 may, whether or not the offender is serving a '
                  'term of imprisonment imposed in default of payment of the fine, discharge the fine '
                  'in whole or in part by earning credits for work performed during a period not '
                  'greater than two years in a program established for that purpose by the lieutenant '
                  'governor in council of the province in which the fine was imposed, if the offender '
                  'is admissible to such a program.',
     'conditions': ['the offender is fined under s. 734',
                    'the program is established by the lieutenant governor in council of the province '
                    'in which the fine was imposed',
                    'the credits are earned for work performed during a period not greater than two '
                    'years',
                    'the offender is admissible to the program'],
     'overrides': [],
     'quote': 'An offender who is fined under section 734 may, whether or not the offender is serving '
              'a term of imprisonment imposed in default of payment of the fine, discharge the fine in '
              'whole or in part by earning credits for work performed during a period not greater than '
              'two years in a program established for that purpose by the lieutenant governor in '
              'council (a) of the province in which the fine was imposed, or (b) of the province in '
              'which the offender resides, where an appropriate agreement is in effect between the '
              'government of that province and the government of the province in which the fine was '
              'imposed, if the offender is admissible to such a program.',
     'formula': None,
     'amounts': [('maximum period for earning credits, years', 2, 1)],
     'defLinks': []},
    {'id': 'CC-736-1-b',
     'provision': '736(1)(b)',
     'section': '736',
     'kind': 'permission',
     'actor': 'an offender who is fined under s. 734',
     'statement': 'An offender who is fined under s. 734 may, whether or not the offender is serving a '
                  'term of imprisonment imposed in default of payment of the fine, discharge the fine '
                  'in whole or in part by earning credits for work performed during a period not '
                  'greater than two years in a program established for that purpose by the lieutenant '
                  'governor in council of the province in which the offender resides, where an '
                  'appropriate agreement is in effect between the government of that province and the '
                  'government of the province in which the fine was imposed, if the offender is '
                  'admissible to such a program.',
     'conditions': ['the offender is fined under s. 734',
                    'the program is established by the lieutenant governor in council of the province '
                    'in which the offender resides',
                    'the credits are earned for work performed during a period not greater than two '
                    'years',
                    'an appropriate agreement is in effect between the government of that province and '
                    'the government of the province in which the fine was imposed',
                    'the offender is admissible to the program'],
     'overrides': [],
     'quote': 'An offender who is fined under section 734 may, whether or not the offender is serving '
              'a term of imprisonment imposed in default of payment of the fine, discharge the fine in '
              'whole or in part by earning credits for work performed during a period not greater than '
              'two years in a program established for that purpose by the lieutenant governor in '
              'council (a) of the province in which the fine was imposed, or (b) of the province in '
              'which the offender resides, where an appropriate agreement is in effect between the '
              'government of that province and the government of the province in which the fine was '
              'imposed, if the offender is admissible to such a program.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-736-2-RATE',
     'provision': '736(2)',
     'section': '736',
     'kind': 'duty',
     'actor': 'a fine option program referred to in s. 736(1)',
     'statement': 'A program referred to in s. 736(1) must determine the rate at which credits are '
                  'earned.',
     'conditions': [],
     'overrides': [],
     'quote': 'A program referred to in subsection (1) shall determine the rate at which credits are '
              'earned',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-736-2-OTHER',
     'provision': '736(2)',
     'section': '736',
     'kind': 'permission',
     'actor': 'a fine option program referred to in s. 736(1)',
     'statement': 'A program referred to in s. 736(1) may provide for the manner of crediting any '
                  'amounts earned against the fine and any other matters necessary for or incidental '
                  'to carrying out the program.',
     'conditions': [],
     'overrides': [],
     'quote': 'and may provide for the manner of crediting any amounts earned against the fine and any '
              'other matters necessary for or incidental to carrying out the program.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-736-3',
     'provision': '736(3)',
     'section': '736',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Credits earned for work performed as provided by s. 736(1) are deemed, for the '
                  'purposes of the Criminal Code, to be payment in respect of a fine.',
     'conditions': ['the credits are earned for work performed as provided by s. 736(1)'],
     'overrides': [{'kind': 'deeming',
                    'target': 'payment in respect of a fine',
                    'targetEncoded': False,
                    'words': 'be deemed to be payment in respect of a fine',
                    'note': 'Credits count as payment of the fine throughout the Act.'}],
     'quote': 'Credits earned for work performed as provided by subsection (1) shall, for the purposes '
              'of this Act, be deemed to be payment in respect of a fine.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-736-4',
     'provision': '736(4)',
     'section': '736',
     'kind': 'permission',
     'actor': "an offender whose fine's proceeds belong to Her Majesty in right of Canada",
     'statement': 'Where, by virtue of s. 734.4(2), the proceeds of a fine belong to Her Majesty in '
                  'right of Canada, the offender may discharge the fine in whole or in part in a fine '
                  'option program of a province under s. 736(1), where an appropriate agreement is in '
                  'effect between the government of the province and the Government of Canada.',
     'conditions': ['the proceeds of the fine belong to Her Majesty in right of Canada by virtue of s. '
                    '734.4(2)',
                    'an appropriate agreement is in effect between the government of the province and '
                    'the Government of Canada',
                    'the offender is admissible to the program and earns the credits for work '
                    'performed during a period not greater than two years, as s. 736(1) provides'],
     'overrides': [],
     'quote': 'Where, by virtue of subsection 734.4(2), the proceeds of a fine belong to Her Majesty '
              'in right of Canada, an offender may discharge the fine in whole or in part in a fine '
              'option program of a province pursuant to subsection (1), where an appropriate agreement '
              'is in effect between the government of the province and the Government of Canada.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-1',
     'provision': '737(1)',
     'section': '737',
     'kind': 'duty',
     'actor': 'an offender who is convicted, or discharged under s. 730, of an offence under the '
              'Criminal Code, the Controlled Drugs and Substances Act or the Cannabis Act',
     'statement': 'An offender who is convicted, or discharged under s. 730, of an offence under the '
                  'Criminal Code, the Controlled Drugs and Substances Act or the Cannabis Act must pay '
                  'a victim surcharge for each offence, in addition to any other punishment imposed on '
                  'the offender.',
     'conditions': ['the offender is convicted, or discharged under s. 730, of an offence under the '
                    'Criminal Code, the Controlled Drugs and Substances Act or the Cannabis Act'],
     'overrides': [],
     'quote': 'An offender who is convicted, or discharged under section 730, of an offence under this '
              'Act, the Controlled Drugs and Substances Act or the Cannabis Act shall pay a victim '
              'surcharge for each offence, in addition to any other punishment imposed on the '
              'offender.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-2-a',
     'provision': '737(2)(a)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'The amount of the victim surcharge in respect of an offence for which a fine is '
                  'imposed on the offender is 30% of that fine (variable fineImposed: the fine imposed '
                  'on the offender for the offence).',
     'conditions': ['a fine is imposed on the offender for the offence'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '737(2.1)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2.1) and (3)',
                    'note': 'The waiver or reduction power governs the amount.'},
                   {'kind': 'subjectTo',
                    'target': '737(3)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2.1) and (3)',
                    'note': 'The increase power governs the amount.'}],
     'quote': 'Subject to subsections (2.1) and (3), the amount of the victim surcharge in respect of '
              'an offence is (a) 30% of any fine that is imposed on the offender for the offence; or',
     'formula': {'rate': ['30/100', {'var': 'fineImposed'}]},
     'amounts': [('rate of the fine, %', 30, 100)],
     'defLinks': []},
    {'id': 'CC-737-2-b-i',
     'provision': '737(2)(b)(i)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If no fine is imposed on the offender for an offence punishable by summary '
                  'conviction, the amount of the victim surcharge in respect of that offence is $100.',
     'conditions': ['no fine is imposed on the offender for the offence',
                    'the offence is punishable by summary conviction'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '737(2.1)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2.1) and (3)',
                    'note': 'The waiver or reduction power governs the amount.'},
                   {'kind': 'subjectTo',
                    'target': '737(3)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2.1) and (3)',
                    'note': 'The increase power governs the amount.'}],
     'quote': 'Subject to subsections (2.1) and (3), the amount of the victim surcharge in respect of '
              'an offence is (a) 30% of any fine that is imposed on the offender for the offence; or '
              '(b) if no fine is imposed on the offender for the offence, (i) $100 in the case of an '
              'offence punishable by summary conviction, and',
     'formula': None,
     'amounts': [('surcharge where no fine is imposed, summary conviction, $', 100, 1)],
     'defLinks': []},
    {'id': 'CC-737-2-b-ii',
     'provision': '737(2)(b)(ii)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If no fine is imposed on the offender for an offence punishable by indictment, the '
                  'amount of the victim surcharge in respect of that offence is $200.',
     'conditions': ['no fine is imposed on the offender for the offence',
                    'the offence is punishable by indictment'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '737(2.1)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2.1) and (3)',
                    'note': 'The waiver or reduction power governs the amount.'},
                   {'kind': 'subjectTo',
                    'target': '737(3)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2.1) and (3)',
                    'note': 'The increase power governs the amount.'}],
     'quote': 'Subject to subsections (2.1) and (3), the amount of the victim surcharge in respect of '
              'an offence is (a) 30% of any fine that is imposed on the offender for the offence; or '
              '(b) if no fine is imposed on the offender for the offence, (i) $100 in the case of an '
              'offence punishable by summary conviction, and (ii) $200 in the case of an offence '
              'punishable by indictment.',
     'formula': None,
     'amounts': [('surcharge where no fine is imposed, indictment, $', 200, 1)],
     'defLinks': []},
    {'id': 'CC-737-2.1',
     'provision': '737(2.1)',
     'section': '737',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'Despite s. 737(1), the court may, on application of the offender or on its own '
                  'motion, order an offender to pay no victim surcharge, or to pay a reduced amount, '
                  'if it is satisfied that the victim surcharge (a) would cause undue hardship to the '
                  'offender, or (b) would not cause undue hardship to the offender but would be '
                  'disproportionate to the gravity of the offence or the degree of responsibility of '
                  'the offender.',
     'conditions': ['the offender applies, or the court acts on its own motion',
                    'the court is satisfied that the victim surcharge would cause undue hardship to '
                    'the offender, or that it would not cause undue hardship but would be '
                    'disproportionate to the gravity of the offence or the degree of responsibility of '
                    'the offender'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': '737(1)',
                    'targetEncoded': False,
                    'words': 'Despite subsection (1)',
                    'note': 'The court may relieve the offender of the s. 737(1) surcharge duty in '
                            'whole or in part.'}],
     'quote': 'Despite subsection (1), the court may, on application of the offender or on its own '
              'motion, order an offender to pay no victim surcharge, or to pay a reduced amount, if it '
              'is satisfied that the victim surcharge (a) would cause undue hardship to the offender; '
              'or (b) would not cause undue hardship to the offender but would be disproportionate to '
              'the gravity of the offence or the degree of responsibility of the offender.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-737-2.2']},
    {'id': 'CC-737-2.2',
     'provision': '737(2.2)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For the purposes of s. 737(2.1), undue hardship means the offender is unable to pay '
                  "a victim surcharge on account of the offender's precarious financial circumstances, "
                  'including because of their unemployment, homelessness, lack of assets or '
                  'significant financial obligations towards their dependants.',
     'conditions': ['for the purposes of s. 737(2.1)'],
     'overrides': [],
     'quote': 'For the purposes of subsection (2.1), undue hardship means the offender is unable to '
              'pay a victim surcharge on account of the offender’s precarious financial circumstances, '
              'including because of their unemployment, homelessness, lack of assets or significant '
              'financial obligations towards their dependants.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-2.3',
     'provision': '737(2.3)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For the purposes of s. 737(2.2), the imprisonment of the offender alone does not '
                  'constitute undue hardship.',
     'conditions': ['for the purposes of s. 737(2.2)'],
     'overrides': [{'kind': 'forGreaterCertainty',
                    'target': '737(2.2)',
                    'targetEncoded': False,
                    'words': 'For greater certainty',
                    'note': 'Imprisonment alone is outside undue hardship.'}],
     'quote': 'For greater certainty, for the purposes of subsection (2.2), the imprisonment of the '
              'offender alone does not constitute undue hardship.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-737-2.2']},
    {'id': 'CC-737-2.4',
     'provision': '737(2.4)',
     'section': '737',
     'kind': 'duty',
     'actor': 'the court',
     'statement': 'When the court makes an order under s. 737(2.1), it must state its reasons in the '
                  'record of the proceedings.',
     'conditions': ['the court makes an order under s. 737(2.1)'],
     'overrides': [],
     'quote': 'When the court makes an order under subsection (2.1), the court shall state its reasons '
              'in the record of the proceedings.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-3',
     'provision': '737(3)',
     'section': '737',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'The court may order an offender to pay a victim surcharge in an amount exceeding '
                  'that set out in s. 737(2) if it considers it appropriate in the circumstances and '
                  'is satisfied that the offender is able to pay the higher amount.',
     'conditions': ['the court considers it appropriate in the circumstances',
                    'the court is satisfied that the offender is able to pay the higher amount'],
     'overrides': [],
     'quote': 'The court may order an offender to pay a victim surcharge in an amount exceeding that '
              'set out in subsection (2) if the court considers it appropriate in the circumstances '
              'and is satisfied that the offender is able to pay the higher amount.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-4',
     'provision': '737(4)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'The victim surcharge imposed in respect of an offence is payable within the time '
                  'established by the lieutenant governor in council of the province in which it is '
                  'imposed or, if no time has been so established, within a reasonable time after its '
                  'imposition.',
     'conditions': ['a victim surcharge is imposed in respect of an offence',
                    'the reasonable-time rule applies only if the lieutenant governor in council of '
                    'the province has established no time'],
     'overrides': [],
     'quote': 'The victim surcharge imposed in respect of an offence is payable within the time '
              'established by the lieutenant governor in council of the province in which the '
              'surcharge is imposed. If no time has been so established, the surcharge is payable '
              'within a reasonable time after its imposition.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-5',
     'provision': '737(5)',
     'section': '737',
     'kind': 'duty',
     'actor': 'the province in which the surcharge is imposed',
     'statement': 'A victim surcharge must be applied for the purposes of providing such assistance to '
                  'victims of offences as the lieutenant governor in council of the province in which '
                  'the surcharge is imposed may direct from time to time.',
     'conditions': [],
     'overrides': [],
     'quote': 'A victim surcharge shall be applied for the purposes of providing such assistance to '
              'victims of offences as the lieutenant governor in council of the province in which the '
              'surcharge is imposed may direct from time to time.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-5-DIRECT',
     'provision': '737(5)',
     'section': '737',
     'kind': 'power',
     'actor': 'the lieutenant governor in council of the province in which the surcharge is imposed',
     'statement': 'The lieutenant governor in council of the province in which a victim surcharge is '
                  'imposed may direct from time to time the assistance to victims of offences for '
                  'which the surcharge is applied.',
     'conditions': [],
     'overrides': [],
     'quote': 'as the lieutenant governor in council of the province in which the surcharge is imposed '
              'may direct from time to time.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-6',
     'provision': '737(6)',
     'section': '737',
     'kind': 'duty',
     'actor': 'the court',
     'statement': 'The court must cause to be given to the offender a written notice setting out (a) '
                  'the amount of the victim surcharge, (b) the manner in which it is to be paid, (c) '
                  'the time by which it must be paid, and (d) the procedure for applying for a change '
                  'in any terms referred to in paras. (b) and (c) in accordance with s. 734.3.',
     'conditions': ['a victim surcharge is imposed on the offender'],
     'overrides': [],
     'quote': 'The court shall cause to be given to the offender a written notice setting out (a) the '
              'amount of the victim surcharge; (b) the manner in which the victim surcharge is to be '
              'paid; (c) the time by which the victim surcharge must be paid; and (d) the procedure '
              'for applying for a change in any terms referred to in paragraphs (b) and (c) in '
              'accordance with section 734.3.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-7',
     'provision': '737(7)',
     'section': '737',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'Subsections 734(3) to (7) and ss. 734.3, 734.5, 734.7, 734.8 and 736 apply, with '
                  'any modifications that the circumstances require, in respect of a victim surcharge '
                  'imposed under s. 737.',
     'conditions': ['a victim surcharge is imposed under s. 737'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '734(3)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734(4)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734(5)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734(6)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734(7)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734.3',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734.5',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734.7',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '734.8',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '736(1)(a)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '736(1)(b)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '736(2)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '736(3)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'},
                   {'kind': 'subjectTo',
                    'target': '736(4)',
                    'targetEncoded': False,
                    'words': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and '
                             '736 apply',
                    'note': 'Extended to the victim surcharge.'}],
     'quote': 'Subsections 734(3) to (7) and sections 734.3, 734.5, 734.7, 734.8 and 736 apply, with '
              'any modifications that the circumstances require, in respect of a victim surcharge '
              'imposed under this section',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-7-a',
     'provision': '737(7)(a)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In applying ss. 734(3) to (7), 734.3, 734.5, 734.7, 734.8 and 736 to a victim '
                  'surcharge, a reference in any of those provisions to fine, other than in s. '
                  '734.8(5), is read as a reference to victim surcharge.',
     'conditions': ['the provision is applied in respect of a victim surcharge under s. 737(7)',
                    'the reference is not in s. 734.8(5)'],
     'overrides': [{'kind': 'deeming',
                    'target': 'references to fine in ss. 734(3) to (7), 734.3, 734.5, 734.7, 734.8 and '
                              '736',
                    'targetEncoded': False,
                    'words': 'must be read as if it were a reference to',
                    'note': 'Fine is read as victim surcharge, except in s. 734.8(5).'}],
     'quote': 'a reference in any of those provisions to “fine”, other than in subsection 734.8(5), '
              'must be read as if it were a reference to “victim surcharge”; and',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-7-b',
     'provision': '737(7)(b)',
     'section': '737',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In applying ss. 734(3) to (7), 734.3, 734.5, 734.7, 734.8 and 736 to a victim '
                  'surcharge, the notice provided under s. 737(6) is deemed to be an order made under '
                  's. 734.1.',
     'conditions': ['the provision is applied in respect of a victim surcharge under s. 737(7)'],
     'overrides': [{'kind': 'deeming',
                    'target': '734.1',
                    'targetEncoded': False,
                    'words': 'is deemed to be an order made under section 734.1',
                    'note': 'The surcharge notice stands in for the fine order of s. 734.1.'}],
     'quote': 'the notice provided under subsection (6) is deemed to be an order made under section '
              '734.1.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737-8',
     'provision': '737(8)',
     'section': '737',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'Subsections 737(2.1) to (2.4) apply to any offender who is sentenced for an offence '
                  'under the Criminal Code, the Controlled Drugs and Substances Act or the Cannabis '
                  'Act that was committed after the day on which those subsections come into force.',
     'conditions': ['the offender is sentenced for an offence under the Criminal Code, the Controlled '
                    'Drugs and Substances Act or the Cannabis Act',
                    'the offence was committed after the day on which s. 737(2.1) to (2.4) came into '
                    'force'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '737(2.1)',
                    'targetEncoded': False,
                    'words': 'Subsections (2.1) to (2.4) apply',
                    'note': 'Limits the relief provisions to offences committed after they came into '
                            'force.'},
                   {'kind': 'subjectTo',
                    'target': '737(2.2)',
                    'targetEncoded': False,
                    'words': 'Subsections (2.1) to (2.4) apply',
                    'note': 'Limits the relief provisions to offences committed after they came into '
                            'force.'},
                   {'kind': 'subjectTo',
                    'target': '737(2.3)',
                    'targetEncoded': False,
                    'words': 'Subsections (2.1) to (2.4) apply',
                    'note': 'Limits the relief provisions to offences committed after they came into '
                            'force.'},
                   {'kind': 'subjectTo',
                    'target': '737(2.4)',
                    'targetEncoded': False,
                    'words': 'Subsections (2.1) to (2.4) apply',
                    'note': 'Limits the relief provisions to offences committed after they came into '
                            'force.'}],
     'quote': 'Subsections (2.1) to (2.4) apply to any offender who is sentenced for an offence under '
              'this Act, the Controlled Drugs and Substances Act or the Cannabis Act that was '
              'committed after the day on which those subsections come into force.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737.1-1',
     'provision': '737.1(1)',
     'section': '737.1',
     'kind': 'duty',
     'actor': 'the court that sentences or discharges the offender',
     'statement': 'If an offender is convicted or is discharged under s. 730 of an offence, the court '
                  'that sentences or discharges the offender must, in addition to any other measure '
                  'imposed on the offender, consider making a restitution order under s. 738 or 739.',
     'conditions': ['the offender is convicted, or discharged under s. 730, of an offence'],
     'overrides': [],
     'quote': 'If an offender is convicted or is discharged under section 730 of an offence, the court '
              'that sentences or discharges the offender, in addition to any other measure imposed on '
              'the offender, shall consider making a restitution order under section 738 or 739.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737.1-2',
     'provision': '737.1(2)',
     'section': '737.1',
     'kind': 'duty',
     'actor': 'the court',
     'statement': 'As soon as feasible after a finding of guilt and in any event before imposing the '
                  'sentence, the court must inquire of the prosecutor if reasonable steps have been '
                  'taken to provide the victims with an opportunity to indicate whether they are '
                  'seeking restitution for their losses and damages, the amount of which must be '
                  'readily ascertainable.',
     'conditions': ['there is a finding of guilt', 'the sentence has not yet been imposed'],
     'overrides': [],
     'quote': 'As soon as feasible after a finding of guilt and in any event before imposing the '
              'sentence, the court shall inquire of the prosecutor if reasonable steps have been taken '
              'to provide the victims with an opportunity to indicate whether they are seeking '
              'restitution for their losses and damages, the amount of which must be readily '
              'ascertainable.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737.1-3',
     'provision': '737.1(3)',
     'section': '737.1',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'On application of the prosecutor or on its own motion, the court may adjourn the '
                  'proceedings to permit the victims to indicate whether they are seeking restitution '
                  'or to establish their losses and damages, if it is satisfied that the adjournment '
                  'would not interfere with the proper administration of justice.',
     'conditions': ['the prosecutor applies, or the court acts on its own motion',
                    'the court is satisfied that the adjournment would not interfere with the proper '
                    'administration of justice'],
     'overrides': [],
     'quote': 'On application of the prosecutor or on its own motion, the court may adjourn the '
              'proceedings to permit the victims to indicate whether they are seeking restitution or '
              'to establish their losses and damages, if the court is satisfied that the adjournment '
              'would not interfere with the proper administration of justice.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737.1-4-a',
     'provision': '737.1(4)',
     'section': '737.1',
     'kind': 'permission',
     'actor': 'victims and other persons',
     'statement': 'Victims and other persons may indicate whether they are seeking restitution by '
                  'completing Form 34.1 in Part XXVIII or a form approved for that purpose by the '
                  'lieutenant governor in council of the province in which the court is exercising its '
                  'jurisdiction, or by using any other method approved by the court.',
     'conditions': [],
     'overrides': [],
     'quote': 'Victims and other persons may indicate whether they are seeking restitution by '
              'completing Form 34.1 in Part XXVIII or a form approved for that purpose by the '
              'lieutenant governor in council of the province in which the court is exercising its '
              'jurisdiction or by using any other method approved by the court,',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737.1-4-b',
     'provision': '737.1(4)',
     'section': '737.1',
     'kind': 'duty',
     'actor': 'victims and other persons seeking restitution',
     'statement': 'Victims and other persons who are seeking restitution must establish their losses '
                  'and damages, the amount of which must be readily ascertainable, in the same manner '
                  '(Form 34.1, a provincially approved form, or a method approved by the court).',
     'conditions': ['the victim or other person is seeking restitution'],
     'overrides': [],
     'quote': 'and, if they are seeking restitution, shall establish their losses and damages, the '
              'amount of which must be readily ascertainable, in the same manner.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-737.1-5',
     'provision': '737.1(5)',
     'section': '737.1',
     'kind': 'duty',
     'actor': 'the court',
     'statement': 'If a victim seeks restitution and the court does not make a restitution order, the '
                  'court must include in the record a statement of its reasons for not doing so.',
     'conditions': ['a victim seeks restitution', 'the court does not make a restitution order'],
     'overrides': [],
     'quote': 'If a victim seeks restitution and the court does not make a restitution order, it shall '
              'include in the record a statement of the court’s reasons for not doing so.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-737-2-a", "737(2.1)", "subjectTo"),
    ("CC-737-2-a", "737(3)", "subjectTo"),
    ("CC-737-2-b-i", "737(2.1)", "subjectTo"),
    ("CC-737-2-b-ii", "737(3)", "subjectTo"),
    ("CC-737-2.1", "737(1)", "notwithstanding"),
    ("CC-737-2.3", "737(2.2)", "forGreaterCertainty"),
    ("CC-737-7-b", "734.1", "deeming"),
]

# Value cases for the s. 737(2)(a) formula, fixed before drafting
# (golden.md V1 to V4) and the worked fact pattern W1.
GOLDEN_VALUES = [
    ("golden_737_2_a_fine_1000", "CC-737-2-a", {"fineImposed": "1000"}, "300"),
    ("golden_737_2_a_fine_250", "CC-737-2-a", {"fineImposed": "250"}, "75"),
    ("golden_737_2_a_fine_1234_50", "CC-737-2-a", {"fineImposed": "1234.50"}, "370.35"),
    ("golden_737_2_a_no_fine", "CC-737-2-a", {"fineImposed": "0"}, "0"),
    ("fact_w1_fined_offence", "CC-737-2-a", {"fineImposed": "2000"}, "600"),
]

GOLDEN = [
    # G1: every amount rule is subject to the waiver and increase powers.
    ("golden_737_2_subject_to",
     '(["CC-737-2-a", "CC-737-2-b-i", "CC-737-2-b-ii"].all (fun i => '
     'edgeExists rules i "737(2.1)" .subjectTo && edgeExists rules i "737(3)" .subjectTo) && '
     '[rule_CC_737_2_a, rule_CC_737_2_b_i, rule_CC_737_2_b_ii].all (·.overrides.all (·.targetEncoded))) = true'),
    # G1, para. (b): fixed amounts, no formula.
    ("golden_737_2_b_fixed_amounts",
     '(rule_CC_737_2_b_i.amounts.map (·.2) == [⟨100, 1⟩] && rule_CC_737_2_b_ii.amounts.map (·.2) == [⟨200, 1⟩] && '
     'rule_CC_737_2_b_i.formula.isNone && rule_CC_737_2_b_ii.formula.isNone && '
     'rule_CC_737_2_a.conditions.contains "a fine is imposed on the offender for the offence") = true'),
    # G2: the waiver or reduction power.
    ("golden_737_2_1_waiver",
     '(rule_CC_737_2_1.kind == .power && edgeExists rules "CC-737-2.1" "737(1)" .notwithstanding && '
     'rule_CC_737_2_1.defLinks == ["CC-737-2.2"]) = true'),
    # G3: undue hardship, and imprisonment alone.
    ("golden_737_undue_hardship",
     '(rule_CC_737_2_2.kind == .definition && edgeExists rules "CC-737-2.3" "737(2.2)" .forGreaterCertainty && '
     'rules.all (fun r => !(r.defLinks.contains "CC-737-2.2") || r.id == "CC-737-2.1" || r.id == "CC-737-2.3")) = true'),
    # G4: organization fines.
    ("golden_735_organizations",
     '(rule_CC_735_1_a.kind == .penalty && rule_CC_735_1_a.amounts.isEmpty && rule_CC_735_1_a.formula.isNone && '
     'rule_CC_735_1_b.amounts.map (·.2) == [⟨100000, 1⟩] && rule_CC_735_1_b.formula.isNone) = true'),
    # G5: fine option programs.
    ("golden_736_fine_option",
     '(rule_CC_736_1_a.amounts.map (·.2) == [⟨2, 1⟩] && rule_CC_736_1_a.kind == .permission && '
     'rule_CC_736_1_b.kind == .permission && rule_CC_736_3.kind == .definition) = true'),
    # G6: enforcement borrowed from the fines provisions.
    ("golden_737_7_enforcement",
     '(rule_CC_737_7.kind == .applicationGate && '
     'rule_CC_737_7_a.conditions.contains "the reference is not in s. 734.8(5)" && '
     'edgeExists rules "CC-737-7-b" "734.1" .deeming) = true'),
    # G7: restitution duties of the court.
    ("golden_737_1_restitution",
     '([rule_CC_737_1_1, rule_CC_737_1_2, rule_CC_737_1_5].all (·.kind == .duty) && '
     'rule_CC_737_1_3.kind == .power) = true'),
    # W1: two indictable offences, one fined $2,000, one not fined.
    ("fact_w1_two_offences",
     '(amountEq (amountAdd (surchargeOnFine ⟨2000, 1⟩) ((rule_CC_737_2_b_ii.amounts.map (·.2)).headD ⟨0, 1⟩)) ⟨800, 1⟩) = true'),
    # W2: undue hardship relief with reasons.
    ("fact_w2_undue_hardship",
     '(rule_CC_737_2_b_i.amounts.map (·.2) == [⟨100, 1⟩] && rule_CC_737_2_1.kind == .power && '
     'rule_CC_737_2_4.kind == .duty && edgeExists rules "CC-737-2.3" "737(2.2)" .forGreaterCertainty) = true'),
]


from fractions import Fraction as _Fr
def _lean(x):
    _f = _Fr(x)
    return "⟨%d, %d⟩" % (_f.numerator, _f.denominator)


# The value cases above, as kernel theorems on the slice's own evaluator.
for _n, _rid, _env, _want in GOLDEN_VALUES:
    GOLDEN.append((_n + "_kernel",
        "(amountEq (%s %s) %s) = true" % ("surchargeOnFine", " ".join(_lean(_env[a]) for a in ['fineImposed']), _lean(_want))))

EVALUATOR = """/-! ## Evaluation of the typed formula -/

/-- The value of a rule's typed formula under an environment (zero for
    a rule with no formula). -/
def ev (r : Rule) (env : List (String × Amount)) : Amount :=
  evalExpr env (r.formula.getD (.lit ⟨0, 1⟩))

/-- s. 737(2)(a): the victim surcharge on an offence for which a fine is
    imposed, from that fine. -/
def surchargeOnFine (fine : Amount) : Amount :=
  ev rule_CC_737_2_a [("fineImposed", fine)]
"""


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 5: "five", 8: "eight", 10: "ten", 14: "fourteen"}
# Amounts the statute prints only in words, by value.
PRINTED_IN_WORDS = {100000: "one hundred thousand dollars"}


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
        "-- Generated by tools/rules_cc-sentencing-dispositions-surcharges.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-sentencing-dispositions-surcharges "
        "(Part XXIII, ss. 735 to 737.1)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.SentencingSurcharges")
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
    lines.append("end CaLaw.Rules.SentencingSurcharges")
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
        f"{CHAPTER} cc-sentencing-dispositions-surcharges: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r['formula'] is not None)} typed formulas, "
        f"rendered SentencingSurcharges.lean"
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
