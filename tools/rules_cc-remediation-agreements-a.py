#!/usr/bin/env python3
"""Generate Criminal Code remediation agreements A."""
# Drafter: OpenAI Codex GPT-6, 2026-12-19.
# Reader: separate source reading and Gemini review recorded in verifications.
# Claim #1778, statement stmt-4b3d5212. Justice Canada XML 855cdfc65207a6906c414e09a77d7f93267c5356
import json, os, re, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
XML=ROOT/'src-data/laws-lois-xml/eng/acts/C-46.xml'
def tag(e): return e.tag.split('}')[-1]
def label(e): return next(((c.text or '').strip() for c in e if tag(c)=='Label'),'')
def norm(s): return re.sub(r'\s+([.,;:])',r'\1',' '.join(s.split())).strip()
def text(e): return norm(' '.join(e.itertext()))
root=ET.parse(XML).getroot()
body=next(e for e in root.iter() if tag(e)=='Body')
secs={label(e):e for e in body.iter() if tag(e)=='Section' and label(e)}
def node(p):
 sec,*path=p.split('('); e=secs[sec]
 for part in path:
  e=next(c for c in e if tag(c) in ('Subsection','Paragraph','Subparagraph') and label(c)=='('+part.rstrip(')')+')')
 return e
def R(i,p,k,a,s,c=(),d=(),o=()):
 e=node(p)
 # Only operative text, without marginal notes or history.
 def operative(n):
  if tag(n) in ('MarginalNote','HistoricalNote','Label'): return ''
  if tag(n)=='Text': return ''.join(n.itertext())
  return ' '.join(operative(c) for c in n)
 q=norm(operative(e))
 return dict(id='CC-'+i,provision=p,section=p.split('(')[0],kind=k,actor=a,statement=s,conditions=list(c),overrides=list(o),quote=q,formula=None,amounts=[],defLinks=list(d))
def edge(k,t,w,n=''): return dict(kind=k,target=t,targetEncoded=False,words=w,note=n)
D=[]
def add(*a,**kw): D.append(R(*a,**kw))
org='CC-715-3-ORGANIZATION'; off='CC-715-3-OFFENCE'; agr='CC-715-3-AGREEMENT'; vic='CC-715-3-VICTIM'; court='CC-715-3-COURT'
add('715.3-2','715.3(2)','permission','a third party','A third party outside section 2.2 may act on a victim’s behalf for this Part if the court authorizes it at the victim’s request or where the prosecutor considers it appropriate.',('The third party is not referred to in section 2.2.','The victim requests it or the prosecutor considers it appropriate.','The court authorizes the third party.'),(court,vic,'CC-2-PROSECUTOR'))
objs=[
'Denounce the organization’s wrongdoing and harm caused to victims or the community.',
'Hold the organization accountable through effective, proportionate and dissuasive penalties.',
'Promote respect for the law by requiring corrective measures and a compliance culture.',
'Encourage voluntary disclosure of the wrongdoing.',
'Provide reparations for harm to victims or the community.',
'Reduce harm to persons who did not engage in the wrongdoing while holding responsible those individuals who did.']
for j,s in enumerate(objs):
 p='715.31('+chr(97+j)+')'
 add('715.31-'+chr(97+j),p,'applicationGate','the Act','The purpose of the Part is to establish a remediation agreement regime for organizations alleged to have committed an offence, with this objective. '+s,(),(org,agr))
add('715.32-1','715.32(1)','permission','the prosecutor','The prosecutor may enter negotiations for a remediation agreement with an organization alleged to have committed an offence when the conditions in paragraphs (a) to (d) are met.',('The organization is alleged to have committed an offence.','All conditions in paragraphs (a) to (d) are met.'),(org,off,agr,'CC-2-PROSECUTOR'))
conditions=[
'The prosecutor considers there is a reasonable prospect of conviction for the offence.',
'The prosecutor considers the act or omission did not cause and was not likely to cause serious bodily harm or death, or injury to national defence or national security, and was not committed for the benefit of, at the direction of, or in association with a criminal organization or terrorist group.',
'The prosecutor considers negotiating to be in the public interest and appropriate in the circumstances.',
'The Attorney General has consented to negotiation.']
for j,s in enumerate(conditions):
 ch=chr(97+j)
 add('715.32-1-'+ch,'715.32(1)('+ch+')','applicationGate','the prosecutor',s,(),('CC-2-AG',) if j==3 else ())
factors=[
'How the act or omission forming the basis of the offence came to investigative authorities’ attention.',
'The nature and gravity of the act or omission and its impact on any victim.',
'The degree of senior officers’ involvement in the act or omission.',
'Whether the organization disciplined any involved person, including by termination of employment.',
'Whether the organization made reparations or took other measures to remedy harm and prevent similar acts or omissions.',
'Whether the organization identified or expressed willingness to identify any person involved in related wrongdoing.',
'Whether the organization or any representative was convicted, sanctioned by a regulatory body, or entered a previous remediation agreement or other settlement in Canada or elsewhere for similar acts or omissions.',
'Whether the organization or any representative is alleged to have committed other offences, including offences outside the schedule.',
'Any other factor the prosecutor considers relevant.']
for j,s in enumerate(factors):
 ch=chr(97+j)
 add('715.32-2-'+ch,'715.32(2)('+ch+')','duty','the prosecutor','For paragraph 715.32(1)(c), the prosecutor must consider '+s[0].lower()+s[1:],(),(vic,) if j==1 else (org,off) if j in (2,3,4,5,6,7) else ())
add('715.32-3','715.32(3)','prohibition','the prosecutor','For alleged offences under section 3 or 4 of the Corruption of Foreign Public Officials Act, the prosecutor must not consider national economic interest, potential effect on relations with a state other than Canada, or the identity of the organization or individual involved.',('The organization is alleged to have committed an offence under section 3 or 4 of the Corruption of Foreign Public Officials Act.',),(org,), (edge('notwithstanding','715.32(2)(i)','Despite paragraph (2)(i)'),))
add('715.33-1','715.33(1)','duty','the prosecutor','If the prosecutor wishes to negotiate a remediation agreement, the prosecutor must give the organization written notice of the offer to negotiate containing the matters in paragraphs (a) to (j).',('The prosecutor wishes to negotiate a remediation agreement.',),(org,agr,'CC-2-PROSECUTOR'))
notices=[
'A summary description of the offence to which the agreement would apply.',
'An indication that the negotiation process is voluntary.',
'An indication of the legal effects of the agreement.',
'An indication that agreement to the notice terms explicitly waives inclusion of the negotiation period and the period the agreement is in force in assessing reasonable delay from charge to end of trial.',
'An indication that negotiations must be in good faith and the organization must provide all information requested by the prosecutor that it knows or can obtain through reasonable efforts, including information identifying persons involved in the act or omission or related wrongdoing.',
'An indication of how information disclosed during negotiations may be used, subject to subsection (2).',
'A warning that knowingly making false or misleading statements or providing false or misleading information during negotiations may lead to recommencement or prosecution for obstruction of justice.',
'An indication that either party may withdraw by written notice to the other.',
'An indication that both parties must make reasonable efforts to identify any victim as soon as practicable.',
'A deadline to accept the offer according to the notice terms.']
for j,s in enumerate(notices):
 ch=chr(97+j)
 add('715.33-1-'+ch,'715.33(1)('+ch+')','duty','the prosecutor','The written invitation must include '+s[0].lower()+s[1:],(),(vic,) if j==8 else (org,) if j in (3,4,5) else ())
add('715.33-2','715.33(2)','prohibition','the Act','An admission, confession or statement accepting responsibility for a given act or omission made by the organization during negotiations is inadmissible against it in related civil or criminal proceedings, except material in the statement of facts or admission of responsibility under paragraphs 715.34(1)(a) and (b) if an agreement is reached and approved by the court.',('The statement was made by the organization during negotiations.','The proceedings relate to the given act or omission.'),(org,agr,court),(edge('exception','admissibility bar','except those contained in the statement of facts or admission of responsibility','The exception requires agreement and court approval.'),))
# Existing definitions are supplied by the approval slice and general Code slices.
imports=['CaLaw.Rules','CaLaw.Rules.CcRemediationAgreementsApproval']
# Use only imported provider IDs. Definitions in 715.3(1) are already encoded.
# Purpose statements follow the rule-shape definition convention.
for r in D:
 i=r['id']
 if i.startswith('CC-715.31-'):
  r['kind']='definition'
  r['actor']='the Act'
  r['defLinks'].append(off)
  if i in ('CC-715.31-a','CC-715.31-e'): r['defLinks'].append(vic)
 if i in ('CC-715.32-1-a','CC-715.32-1-b'):
  r['defLinks'] += ['CC-2-PROSECUTOR',off]
 if i=='CC-715.32-1-c': r['defLinks'] += ['CC-2-PROSECUTOR',agr]
 if i=='CC-715.32-1-d': r['defLinks'].append(agr)
 if i=='CC-715.32-2-g': r['defLinks'].append(agr)
 if i in ('CC-715.33-1-a','CC-715.33-1-c','CC-715.33-1-d','CC-715.33-1-e'):
  r['defLinks'].append(agr)

# Link the terms used in the chapeaux and in each operative paragraph.
for r in D:
 i=r['id']
 if i=='CC-715.32-1-d':
  r['actor']='the Attorney General'
  r['defLinks']=['CC-2-AG',agr]
 if i.startswith('CC-715.32-2-'):
  ch=i.rsplit('-',1)[-1]
  r['defLinks']=[d for d in r['defLinks'] if d!=off]
  r['defLinks'].append('CC-2-PROSECUTOR')
  if ch=='a': r['defLinks'].append(off)
  if ch=='b': r['defLinks'].append(vic)
  if ch in ('g','h'):
   r['statement']+=' The reference to offences includes offences beyond the Part schedule.'
 if i=='CC-715.32-3': r['defLinks']+=['CC-2-PROSECUTOR',off]
 if i=='CC-715.33-1-a': r['defLinks'].append(off)
 if i=='CC-715.33-1-e':
  r['defLinks']=[org,'CC-2-PROSECUTOR',off]

for r in D:
 if r['id']=='CC-715.32-1': r['defLinks'].append('CC-2-AG')
 if r['id']=='CC-715.32-2-g':
  r['statement']=r['statement'].replace(' The reference to offences includes offences beyond the Part schedule.','')
 r['defLinks']=list(dict.fromkeys(r['defLinks']))
for r in D:
 if r['id']=='CC-715.32-2-g':
  r['defLinks'].append(off)
  r['statement']=('For paragraph 715.32(1)(c), the prosecutor must consider whether the organization or any representative was convicted of an offence or sanctioned by a regulatory body, or whether the organization entered a previous remediation agreement or other settlement in Canada or elsewhere for similar acts or omissions. French uses the plural for entering the agreement, potentially including agents. The scope difference remains unresolved. The Part defines offence by the schedule; the effect of the reference to convictions elsewhere remains open. Section 2 defines representative; its provider remains a named gap.')
# Section 715.3(1) and (2) are already encoded by the approval slice.
D=[r for r in D if r['id']!='CC-715.3-2']
for r in D:
 if r['id'] in ('CC-715.33-1','CC-715.33-1-f'):
  r['overrides'].append(edge('subjectTo','715.33(2)','subject to subsection (2)','Use of disclosed information is subject to the admissions rule. The chapeau repeats the paragraph edge for source accounting.'))
ids=[r['id'] for r in D]
for r in D:
 for e in r['overrides']:
  e['targetEncoded']=e['target'] in {x['provision'] for x in D}
assert len(ids)==len(set(ids))
q=lambda s:json.dumps(s,ensure_ascii=False)
names=['rule_'+i.replace('-','_').replace('.','_') for i in ids]
lines=['-- Generated by tools/rules_cc-remediation-agreements-a.py. Do not edit.',*['import '+i for i in imports],'','set_option maxRecDepth 16384','set_option maxHeartbeats 0','','namespace CaLaw.Rules.CcRemediationAgreementsA','','open CaLaw.Rules','',
'def sectionLabels : List String := ["715.3", "715.31", "715.32", "715.33"]',
'def definitionIds : List String := ['+', '.join(q(x) for x in [court,off,org,agr,vic,'CC-2-PROSECUTOR','CC-2-AG'])+']','']
for r,n in zip(D,names):
 lines += [f'def {n} : Rule :=',f'  {{ id := {q(r["id"])},',f'    provision := {q(r["provision"])},',f'    sectionLabel := {q(r["section"])},',f'    kind := .{r["kind"]},',f'    actor := {q(r["actor"])},',f'    statement := {q(r["statement"])},',f'    conditions := [{", ".join(q(x) for x in r["conditions"])}],','    overrides := [']
 for e in r['overrides']:
  lines.append(f'      {{ kind := .{e["kind"]}, target := {q(e["target"])}, targetEncoded := {str(e["targetEncoded"]).lower()}, words := {q(e["words"])}, note := {q(e["note"])} }},')
 lines += ['    ],',f'    quote := {q(r["quote"])},','    formula := none,','    amounts := [],',f'    defLinks := [{", ".join(q(x) for x in r["defLinks"])}] }}','']
lines += [f'def rules : List Rule := [{", ".join(names)}]','',
 'theorem ids_unique : idsUnique rules = true := by decide',
 'theorem sections_exist : sectionsExist sectionLabels rules = true := by decide',
 'theorem provisions_match_sections : provisionsMatchSections rules = true := by decide',
 'theorem quotes_present : quotesPresent rules = true := by decide',
 'theorem overrides_resolve : overridesResolve rules = true := by decide',
 'theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide',
 'theorem golden_negotiation_permission : (rule_CC_715_32_1.kind == .permission && rule_CC_715_32_3.kind == .prohibition) = true := by decide',
 'theorem golden_invitation_and_admissions : (rule_CC_715_33_1.kind == .duty && rule_CC_715_33_2.overrides.length == 1) = true := by decide',
 '', 'end CaLaw.Rules.CcRemediationAgreementsA','']
(ROOT/'CaLaw/Rules/CcRemediationAgreementsA.lean').write_text('\n'.join(lines))
(ROOT/'results/cc-remediation-agreements-a-rules.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n')
print(f'cc-remediation-agreements-a: {len(D)} rules, {sum(len(r["overrides"]) for r in D)} edges, {sum(len(r["defLinks"]) for r in D)} definition links, {sum(len(r["conditions"]) for r in D)} conditions')
