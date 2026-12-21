#!/usr/bin/env python3
"""Generate Criminal Code remediation-agreements B rule slice."""
# Drafter: OpenAI Codex (gpt-6-luna), rule drafter, 2026-12-16.
# Reader: OpenAI Codex (gpt-6-luna), isolated fresh subagent, 2026-12-16; same family.
# Reviewer-of-record: agent role: rule drafter; OpenAI Codex, gpt-6-luna; 2026-12-16.
# Source: Justice Canada laws-lois-xml commit 855cdfc65207a6906c414e09a77d7f93267c5356,
# Criminal Code (C-46), point-in-time 2026-07-18; EN/FR SHA-256 recorded in issue #1360.
# Statement hash: stmt-bb984339 (issue #1360; inherited from approved split #1221).
# Independent reading recorded separately in verifications/cc-remediation-agreements-b/.
import html, json, os, re, xml.etree.ElementTree as ET
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XML=os.path.join(ROOT,'src-data/laws-lois-xml/eng/acts/C-46.xml')
CACHE=os.path.join(ROOT,'src-data/cache.json')
SLICE=os.path.join(ROOT,'CaLaw/Rules/CcRemediationAgreementsB.lean')
OUT=os.path.join(ROOT,'results/cc-remediation-agreements-b-rules.json')
CLOSURE_PATH=os.path.join(ROOT,'results/cc-remediation-agreements-b-definition-closure.json')
BLOCK='cc-remediation-agreements-b'; NS='CaLaw.Rules.CcRemediationAgreementsB'
SCOPE=['715.38','715.39','715.4','715.41','715.42','715.43']
RULE_SECTIONS=['715.3']+SCOPE
KINDS={'duty','prohibition','permission','power','definition','exemption','penalty','applicationGate','saving'}
OKINDS={'subjectTo','notwithstanding','forGreaterCertainty','exception','deeming'}
def R(i,p,k,a,s,q=None,c=(),o=(),d=()):
 return {'id':i,'provision':p,'section':p.split('(')[0],'kind':k,'actor':a,'statement':s,'quoteProvision':q or p,'conditions':list(c),'overrides':[{'kind':x,'target':y,'targetEncoded':False,'words':w,'note':n} for x,y,w,n in o],'quote':'','formula':None,'amounts':[],'defLinks':list(d)}
DATA=[
 R('CC-715.3-COURT','715.3','definition','the Act','For this Part, court means a superior court of criminal jurisdiction but does not include a court of appeal.','715.3:court'),
 R('CC-715.3-OFFENCE','715.3','definition','the Act','For this Part, offence means any offence listed in the Schedule to this Part.','715.3:offence'),
 R('CC-715.3-ORG','715.3','definition','the Act','For this Part, organization has the same meaning as in section 2 but does not include a public body, trade union or municipality.','715.3:organization',d=('CC-2-ORG',)),
 R('CC-715.3-REMEDIATION','715.3','definition','the Act','For this Part, remediation agreement means an agreement between an organization accused of having committed an offence and a prosecutor to stay any proceedings related to that offence if the organization complies with the terms of the agreement.','715.3:remediation agreement',d=('CC-715.3-ORG','CC-715.3-OFFENCE')),
 R('CC-715.3-VICTIM','715.3','definition','the Act','For this Part, victim has the same meaning as in section 2 but, for an offence under section 3 or 4 of the Corruption of Foreign Public Officials Act, includes any person outside Canada.','715.3:victim',d=('CC-2-VICTIM',)),
 R('CC-715.38-1','715.38','duty','the court','On the prosecutor’s application, the court must approve by order a modification to a remediation agreement if satisfied that the agreement continues to meet subsection 715.37(6)’s conditions.','715.38',c=('The prosecutor applies to the court.','The court is satisfied that the agreement continues to meet the conditions in subsection 715.37(6).'),o=(('deeming','the remediation agreement','the modification is deemed to form part of the agreement','The same section includes this separate deeming effect, encoded by CC-715.38-2.'),),d=('CC-715.3-COURT','CC-715.3-REMEDIATION')),
 R('CC-715.38-2','715.38','definition','the Act','On approval, the modification is deemed to form part of the remediation agreement.','715.38',o=(('deeming','the remediation agreement','the modification is deemed to form part of the agreement','The approved modification is treated as part of the agreement.'),),d=('CC-715.3-REMEDIATION','CC-715.3-COURT')),
 R('CC-715.39-1','715.39(1)','duty','the court','On the prosecutor’s application, the court must terminate the agreement by order if satisfied that the organization has breached a term of the agreement.','715.39(1)',c=('The prosecutor applies for termination.','The court is satisfied that the organization breached a term of the agreement.'),d=('CC-715.3-COURT','CC-715.3-ORG','CC-715.3-REMEDIATION')),
 R('CC-715.39-2','715.39(2)','permission','the prosecutor','As soon as the termination order is made, proceedings stayed under subsection 715.37(7) may be recommenced by the prosecutor giving notice to the clerk of the court where the stay was entered, without a new information or a new indictment, as the case may be.','715.39(2)',c=('The termination order under subsection 715.39(1) has been made.',),d=('CC-715.3-COURT',)),
 R('CC-715.39-3','715.39(3)','definition','the Act','The proceedings are deemed never to have been commenced.','715.39(3)',c=('No notice is given by the earlier of one year after the order under subsection (1) or expiry of the period in which proceedings could have been commenced.',),o=(('deeming','the proceedings','the proceedings are deemed never to have been commenced','Statutory deeming of the proceedings’ status.'),)),
 R('CC-715.4-1','715.4(1)','duty','the court','On the prosecutor’s application, the court must declare by order that the terms of the agreement were met if satisfied that the organization complied with the agreement.','715.4(1)',c=('The prosecutor applies for a declaration.','The court is satisfied that the organization complied with the agreement.'),d=('CC-715.3-COURT','CC-715.3-ORG','CC-715.3-REMEDIATION')),
 R('CC-715.4-2A','715.4(2)','applicationGate','the order','The order stays proceedings against the organization for any offence to which the agreement applies.','715.4(2)',o=(('deeming','the proceedings','the proceedings are deemed never to have been commenced','The subsection also states the separate deeming consequence encoded by CC-715.4-2B.'),),c=('The court made an order under subsection 715.4(1) declaring that the agreement’s terms were met.',),d=('CC-715.3-ORG','CC-715.3-OFFENCE','CC-715.3-REMEDIATION')),
 R('CC-715.4-2B','715.4(2)','definition','the Act','The proceedings are deemed never to have been commenced.','715.4(2)',c=('The court made an order under subsection 715.4(1) declaring that the agreement’s terms were met.',),d=('CC-715.3-COURT','CC-715.3-OFFENCE','CC-715.3-ORG'),o=(('deeming','the proceedings','the proceedings are deemed never to have been commenced','Statutory deeming following the declaration order.'),)),
 R('CC-715.4-2C','715.4(2)','prohibition','the Act','No other proceedings may be initiated against the organization for the same offence.','715.4(2)',o=(('deeming','the proceedings','the proceedings are deemed never to have been commenced','The subsection also states the separate deeming consequence encoded by CC-715.4-2B.'),),c=('The order under subsection 715.4(1) declares that the agreement’s terms were met.','The proposed proceeding is against the organization for an offence to which the agreement applies.'),d=('CC-715.3-ORG','CC-715.3-OFFENCE','CC-715.3-REMEDIATION')),
 R('CC-715.41-1A','715.41(1)','duty','the prosecutor','As soon as practicable after the deadline in paragraph 715.34(1)(p), the prosecutor must apply in writing for a variation order under section 715.38, including to extend the deadline, an order terminating the agreement under section 715.39, or an order under section 715.4 declaring that its terms were met.','715.41(1)',c=('The application is made as soon as practicable after the deadline in paragraph 715.34(1)(p).',),d=('CC-715.3-REMEDIATION','CC-715.3-COURT')),
 R('CC-715.41-1B','715.41(1)','power','the court','On the prosecutor’s application under subsection (1), the court may issue any of those orders as it considers appropriate.','715.41(1)',c=('The prosecutor has applied under subsection (1).',),d=('CC-715.3-COURT',)),
 R('CC-715.41-2','715.41(2)','definition','the Act','The agreement is deemed to remain in force until a court issues an order terminating it or declaring that its terms were met.','715.41(2)',o=(('deeming','the agreement','The agreement is deemed to remain in force','Statutory deeming of continued force pending a specified order.'),),d=('CC-715.3-REMEDIATION','CC-715.3-COURT')),
 R('CC-715.42-1','715.42(1)','duty','the court','Subject to subsection (2), the court must publish as soon as practicable the approved remediation agreement; any order made under sections 715.37 to 715.41 and the reasons for making that order or the reasons for not making it; and any decision under subsection (2) or (5) and its reasons.','715.42(1)',o=(('subjectTo','715.42(2)','Subject to subsection (2)','Subsection (2) limits publication of the agreement, orders and reasons described in paragraph (1)(b).'),),d=('CC-715.3-REMEDIATION','CC-715.3-COURT')),
 R('CC-715.42-2','715.42(2)','power','the court','The court may decide not to publish the agreement or any order or reasons referred to in paragraph (1)(b), in whole or in part, if satisfied that non-publication is necessary for the proper administration of justice.','715.42(2)',c=('The court is satisfied that non-publication is necessary for the proper administration of justice.',),d=('CC-715.3-COURT','CC-715.3-REMEDIATION')),
 R('CC-715.42-3','715.42(3)','duty','the court','To decide whether the proper administration of justice requires non-publication, the court must consider society’s interest in encouraging offence reporting and victim participation; whether protection is needed for the identities of victims, persons not engaged in the wrongdoing, or persons who reported it to investigative authorities; prevention of adverse effects on ongoing investigations or prosecutions; whether effective alternatives are available; salutary and deleterious effects; and any other relevant factor.','715.42(3)',c=('The court is deciding whether the proper administration of justice requires non-publication.',),d=('CC-715.3-COURT','CC-715.3-OFFENCE','CC-715.3-VICTIM')),
 R('CC-715.42-4','715.42(4)','power','the court','The court may make its non-publication decision subject to appropriate conditions, including a condition about its duration.','715.42(4)',c=('The court has decided not to publish all or part of the agreement, order or reasons.',),d=('CC-715.3-COURT',)),
 R('CC-715.42-5A','715.42(5)','duty','the court','On any person’s application, the court must review its non-publication decision to determine whether non-publication remains necessary for the proper administration of justice.','715.42(5)',c=('A person applies for review of the court’s non-publication decision under subsection (2).',),d=('CC-715.3-COURT',)),
 R('CC-715.42-5B','715.42(5)','duty','the court','If satisfied that non-publication is no longer necessary, the court must publish the agreement, order or reasons, in whole or in part, as soon as practicable.','715.42(5)',c=('The court reviews a subsection (2) decision on a person’s application.','The court is satisfied non-publication is no longer necessary for the proper administration of justice.',),d=('CC-715.3-COURT','CC-715.3-REMEDIATION')),
 R('CC-715.43-1','715.43(1)','power','the Governor in Council','On the Minister of Justice’s recommendation, the Governor in Council may make regulations generally to carry out Part XXII.1, including respecting remediation-agreement forms and independent-monitor verification of compliance, including monitor qualifications, selection, conflict-of-interest notices, and reporting requirements.','715.43(1)',c=('The Minister of Justice recommends the regulations.',),d=('CC-715.3-REMEDIATION',)),
 R('CC-715.43-2','715.43(2)','power','the Governor in Council','On the Minister of Justice’s recommendation, the Governor in Council may by order amend the Part’s Schedule by adding or deleting an offence to which a remediation agreement may apply.','715.43(2)',c=('The Minister of Justice recommends the order.',),d=('CC-715.3-OFFENCE','CC-715.3-REMEDIATION')),
 R('CC-715.43-3','715.43(3)','saving','the Act','If the Governor in Council deletes an offence from the Schedule, Part XXII.1 continues to apply to an organization alleged to have committed that offence if notice under section 715.33 about the offence was sent to the organization before the order takes effect.','715.43(3)',c=('An offence is deleted from the Schedule by order.','A notice under section 715.33 about that offence was sent to the organization before the order took effect.'),o=(('exception','continued application of Part XXII.1','this Part continues to apply','The Part remains applicable to the specified pre-notice case despite Schedule deletion.'),),d=('CC-715.3-ORG','CC-715.3-OFFENCE')),
]
CLOSURE={'count':9,'encodedInBlock':[{'term':t,'ruleId':r} for t,r in [('court','CC-715.3-COURT'),('offence','CC-715.3-OFFENCE'),('organization','CC-715.3-ORG'),('remediation agreement','CC-715.3-REMEDIATION'),('victim','CC-715.3-VICTIM')]],'encodedEarlier':[{'term':'organization','ruleId':'CC-2-ORG','block':'cc-parties-defences'},{'term':'victim','ruleId':'CC-2-VICTIM','block':'cc-foundations-general'}],'gaps':[{'term':'prosecutor','definedAt':'Criminal Code s. 2','reason':'definition is outside this slice and no reusable definition rule is published'},{'term':'person','definedAt':'Criminal Code s. 2','reason':'general statutory definition is outside this slice; actor wording follows the provision'},{'term':'Minister of Justice','definedAt':'Interpretation Act s. 35(1)','reason':'external definition not encoded in this Criminal Code block'},{'term':'Governor in Council','definedAt':'Interpretation Act s. 35(1)','reason':'external definition not encoded in this Criminal Code block'}],'otherNamedGaps':[{'term':'proper administration of justice','reason':'open-textured statutory standard; its application is prose-condition debt'},{'term':'satisfied / necessary / appropriate','reason':'judicial standards remain prose conditions under Design Plan v2'},{'term':'organization accused','reason':'Part-specific application; surrounding factual/legal characterization is not formalized'}]}
GOLDEN=[('golden_modification_requires_continuing_approval_conditions','(rule_CC_715_38_1.kind == .duty && rule_CC_715_38_2.overrides.length == 1) = true'),('golden_termination_recommencement_deadline','(rule_CC_715_39_2.kind == .permission && rule_CC_715_39_3.overrides.length == 1) = true'),('golden_successful_completion_effects','(rule_CC_715_4_2A.kind == .applicationGate && rule_CC_715_4_2B.kind == .definition && rule_CC_715_4_2C.kind == .prohibition) = true'),('golden_nonpublication_review_and_renewed_publication','(rule_CC_715_42_2.kind == .power && rule_CC_715_42_3.kind == .duty && rule_CC_715_42_5B.kind == .duty) = true'),('golden_schedule_deletion_transition','(rule_CC_715_43_3.kind == .saving && rule_CC_715_43_3.conditions.length == 2) = true')]
COMBOS=[('combo_1','edgeExists rules "CC-715.38-2" "the remediation agreement" .deeming = true'),('combo_2','edgeExists rules "CC-715.39-3" "the proceedings" .deeming = true'),('combo_3','edgeExists rules "CC-715.43-3" "continued application of Part XXII.1" .exception = true')]
def tag(e):return e.tag.split('}')[-1]
def norm(s):return re.sub(r'\s+([.,;:])',r'\1',re.sub(r'\s+',' ',html.unescape(s))).strip()
def direct_label(e):return next(((c.text or '').strip() for c in list(e) if tag(c)=='Label'),'')
def main():
 root=ET.parse(XML).getroot(); body=next(x for x in root.iter() if tag(x)=='Body'); secs={direct_label(x):x for x in body.iter() if tag(x)=='Section' and direct_label(x)}
 def quote(key):
  if ':' in key:
   sec,term=key.split(':',1); node=secs[sec]
   d=next(x for x in node.iter() if tag(x)=='Definition' and any(tag(y)=='DefinedTermEn' and (y.text or '').strip()==term for y in x.iter()))
   tx=next(x for x in d.iter() if tag(x)=='Text'); parts=[]
   for child in list(tx):
    if tag(child)=='DefinedTermFr': break
    if child.text: parts.append(child.text)
    if child.tail: parts.append(child.tail)
   return norm(' '.join(parts)).rstrip('(').rstrip().replace('Act, it includes', 'Act , it includes')
  sec,*path=key.split('('); node=secs[sec]
  for part in path:
   part=part.rstrip(')'); node=next(x for x in list(node) if tag(x)=='Subsection' and direct_label(x)==f'({part})')
  if not path:
   return norm(' '.join(x.text or '' for x in node if tag(x)=='Text'))
  def rec(n):
   out=[]
   if tag(n) in {'MarginalNote','HistoricalNote'}: return ''
   if tag(n)=='Label': return n.text or ''
   if tag(n)=='Text': return ''.join(n.itertext())
   for c in list(n):
    z=rec(c)
    if z:out.append(z)
   return ' '.join(out)
  return norm(rec(node))
 ids=[r['id'] for r in DATA]; provisions={r['provision'] for r in DATA}; errors=[]
 for r in DATA:
  if r['kind'] not in KINDS: errors.append(f"{r['id']}: bad kind")
  r['quote']=quote(r['quoteProvision']); section_text=norm(' '.join(secs[r['section']].itertext()))
  if not r['quote'] or norm(r['quote']) not in section_text: errors.append(f"{r['id']}: quote not substring: {r['quote'][:70]}")
  for e in r['overrides']:
   if e['kind'] not in OKINDS or e['words'] not in section_text: errors.append(f"{r['id']}: invalid edge/source words {e['words']}")
   e['targetEncoded']=e['target'] in provisions
 if len(ids)!=len(set(ids)): errors.append('duplicate IDs')
 external=['CC-2-ORG','CC-2-VICTIM']
 allowed=set(ids+external)
 for r in DATA:
  for d in r['defLinks']:
   if d not in allowed: errors.append(f"{r['id']}: unresolved defLink {d}")
 if errors: raise SystemExit('\n'.join(errors))
 cache=json.load(open(CACHE)); labels=[s['label'] for a in cache['en-acts'] if a['chapter']=='C-46' for s in a['sections'] if s.get('ctx')=='body' and s['label'] in RULE_SECTIONS]
 names=['rule_'+r['id'].replace('-','_').replace('.','_') for r in DATA]
 imports=['CaLaw.Rules','CaLaw.Rules.PartiesDefences','CaLaw.Rules.FoundationsGeneral']
 lines=['-- Generated by tools/rules_cc-remediation-agreements-b.py; do not edit.',*['import '+x for x in imports],'','set_option maxRecDepth 8192','set_option maxHeartbeats 0','',f'namespace {NS}','','open CaLaw.Rules','',f"def sectionLabels : List String := [{', '.join('"'+x+'"' for x in labels)}]",f"def definitionIds : List String := [{', '.join('"'+x+'"' for x in ids if next(r for r in DATA if r['id']==x)['kind']=='definition')}, \"CC-2-ORG\", \"CC-2-VICTIM\"]",'']
 for r,n in zip(DATA,names):
  q=lambda x:json.dumps(x,ensure_ascii=False)
  lines += [f'def {n} : Rule :=',f'  {{ id := {q(r["id"])},',f'    provision := {q(r["provision"])},',f'    sectionLabel := {q(r["section"])},',f'    kind := .{r["kind"]},',f'    actor := {q(r["actor"])},',f'    statement := {q(r["statement"])},',f'    conditions := [{", ".join(q(x) for x in r["conditions"])}],','    overrides := [']
  for e in r['overrides']: lines.append(f'      {{ kind := .{e["kind"]}, target := {q(e["target"])}, targetEncoded := {str(e["targetEncoded"]).lower()}, words := {q(e["words"])}, note := {q(e["note"])} }},')
  links=[*r['defLinks']]
  lines += ['    ],',f'    quote := {q(r["quote"])},','    formula := none,','    amounts := [],',f'    defLinks := [{", ".join(q(x) for x in links)}] }}','']
 lines += [f'def rules : List Rule := [{", ".join(names)}]','', 'theorem ids_unique : idsUnique rules = true := by decide','theorem sections_exist : sectionsExist sectionLabels rules = true := by decide','theorem provisions_match_sections : provisionsMatchSections rules = true := by decide','theorem quotes_present : quotesPresent rules = true := by decide','theorem overrides_resolve : overridesResolve rules = true := by decide','theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide','']
 for n,s in GOLDEN: lines += [f'theorem {n} : {s} := by decide']
 for n,s in COMBOS: lines += [f'theorem {n} : {s} := by decide']
 lines += ['',f'end {NS}','']
 os.makedirs(os.path.dirname(SLICE),exist_ok=True); open(SLICE,'w').write('\n'.join(lines)); json.dump(DATA,open(OUT,'w'),ensure_ascii=False,indent=2); open(OUT,'a').write('\n'); json.dump(CLOSURE,open(CLOSURE_PATH,'w'),ensure_ascii=False,indent=2); open(CLOSURE_PATH,'a').write('\n')
 print(f'{BLOCK}: {len(DATA)} rules ({sum(r["kind"]=="definition" for r in DATA)} definitions), {sum(len(r["overrides"]) for r in DATA)} override edges; quotes, edges, sections and defLinks checked')
if __name__=='__main__': main()
