#!/usr/bin/env python3
"""Criminal Code Part X, ss. 394–401. Claim #1786, parent #1671 / #976.
Drafter: OpenAI Codex GPT-6.
Reader: independent OpenAI Codex GPT-6 bilingual reader.
"""
from pathlib import Path
import hashlib
import json
from accounting import norm, load_sections, packet_element

ROOT=Path(__file__).resolve().parents[1]
BLOCK="cc-minerals-books-prospectus"
MODULE="CcMineralsBooksProspectus"
SCOPE=["394","394.1","395","396","397","398","399","400","401"]
P="CC-2-PERSON"
M="CC-2-VALUABLE-MINERAL"
J="CC-2-JUSTICE"
PO="CC-2-PO"
PUB="CC-2-PUBO"
VS="CC-2-VS"
PROP="CC-2-PROP"
CO="CC-400-2"
DATA=[]
def add(id, provision, kind, actor, statement, quote, conditions=(), links=(), edges=(), amounts=()):
    DATA.append(dict(id="CC-"+id,provision=provision,section=provision.split("(")[0],
      kind=kind,actor=actor,statement=statement,quote=quote,conditions=list(conditions),
      defLinks=list(links),overrides=[dict(kind=k,target=t,targetEncoded=False,words=w,note="") for k,t,w in edges],
      amounts=[list(a) for a in amounts],formula=None))
def offence(id, provision, statement, quote, conditions=(), links=()):
    add(id,provision,"prohibition","the person",statement,quote,conditions,(P,*links))
def penalty(id, provision, quote, years, conditions):
    add(id,provision,"penalty","the convicted person",
        ("Indictable offence with imprisonment up to "+str(years)+" years." if years else "Offence punishable on summary conviction."),
        quote,conditions,amounts=(("maximumImprisonmentYears",years,1),) if years else ())
def penalties(id, provision, years, condition):
    word={5:"five",10:"10"}[years]
    q="an indictable offence and liable to imprisonment for a term of not more than "+word+" years"
    penalty(id+"-A",provision+"(a)",q,years,(condition,))
    penalty(id+"-B",provision+"(b)","an offence punishable on summary conviction",None,(condition,))
holder="The person holds a lease or licence issued under an Act relating to mining valuable minerals or by the owner of land supposed to contain them."
offence("394-1-A-I","394(1)(a)(i)","By a fraudulent device or contrivance, defrauding or attempting to defraud a person of valuable minerals obtained under or reserved by the lease or licence is prohibited.",
    "any valuable minerals obtained under or reserved by the lease or licence",(holder,),(M,))
offence("394-1-A-II","394(1)(a)(ii)","By a fraudulent device or contrivance, defrauding or attempting to defraud a person of money or valuable interest or thing payable in respect of valuable minerals obtained or rights reserved by the lease or licence is prohibited.",
    "any money or valuable interest or thing payable in respect of valuable minerals obtained or rights reserved by the lease or licence",(holder,),(M,))
offence("394-1-B","394(1)(b)","Fraudulently concealing or making a false statement about the amount of valuable minerals obtained under the lease or licence is prohibited.",
    "fraudulently conceal or make a false statement with respect to the amount of valuable minerals obtained under the lease or licence",(holder,),(M,))
offence("394-2","394(2)","Selling an unrefined, partly refined, uncut or otherwise unprocessed valuable mineral is prohibited except for the owner, owner's agent or someone otherwise acting under lawful authority.",
    "No person, other than the owner or the owner’s agent or someone otherwise acting under lawful authority, shall sell any valuable mineral that is unrefined, partly refined, uncut or otherwise unprocessed",("The seller is not the owner, the owner's agent or otherwise acting under lawful authority.",),(M,))
offence("394-3","394(3)","Buying an unrefined, partly refined, uncut or otherwise unprocessed valuable mineral from someone the buyer has reason to believe is not its owner, the owner's agent or otherwise lawfully authorized is prohibited.",
    "No person shall buy any valuable mineral that is unrefined, partly refined, uncut or otherwise unprocessed from anyone who the person has reason to believe is not the owner or the owner’s agent or someone otherwise acting under lawful authority",(),(M,))
add("394-4-A","394(4)(a)","applicationGate","the court",
    "In proceedings relating to subsection (2) or (3), a seller is presumed not to be the mineral's owner, the owner's agent or otherwise lawfully authorized, absent evidence raising a reasonable doubt to the contrary.",
    "in the case of a sale, the seller is not the owner of the valuable mineral or the owner’s agent or someone otherwise acting under lawful authority",
    ("The proceeding relates to subsection (2) or (3).","The presumption applies only in the absence of evidence raising a reasonable doubt to the contrary."),(M,))
add("394-4-B","394(4)(b)","applicationGate","the court",
    "In proceedings relating to subsection (2) or (3), the purchaser is presumed to have had reason at purchase to believe the seller was not the owner, owner's agent or otherwise lawfully authorized, absent evidence raising a reasonable doubt to the contrary.",
    "in the case of a purchase, the purchaser, when buying the valuable mineral, had reason to believe that the seller was not the owner of the mineral or the owner’s agent or someone otherwise acting under lawful authority",
    ("The proceeding relates to subsection (2) or (3).","The presumption applies only in the absence of evidence raising a reasonable doubt to the contrary."),(M,))
penalties("394-5","394(5)",5,"The person contravenes subsection (1), (2) or (3).")
add("394-6","394(6)","power","the court",
    "On conviction of an offence under section 394, the court may order anything by means of or in relation to which the offence was committed forfeited to the Crown, subject to subsection (7).",
    "the court may order anything by means of or in relation to which the offence was committed, on such conviction, to be forfeited to Her Majesty",
    ("The person is convicted under this section.","Subsection (7) limits real property forfeiture."),(P,PROP))
add("394-7","394(7)","exemption","the court",
    "Subsection (6) excludes real property unless built or significantly modified to facilitate commission of an offence under section 394.",
    "Subsection (6) does not apply to real property other than real property built or significantly modified for the purpose of facilitating the commission of an offence under this section",
    ("The property is real property not built or significantly modified for that purpose.",),(PROP,),
    (("exception","394(6)","Subsection (6) does not apply to real property"),))
offence("394.1-1","394.1(1)","Possessing an unrefined, partly refined, uncut or otherwise unprocessed valuable mineral that was stolen or dealt with contrary to section 394 is prohibited.",
    "No person shall possess any valuable mineral that is unrefined, partly refined, uncut or otherwise unprocessed that has been stolen or dealt with contrary to section 394",(),(M,))
add("394.1-2","394.1(2)","applicationGate","the court",
    "Reasonable grounds to believe the mineral was stolen or dealt with contrary to section 394 are proof of that fact absent evidence raising a reasonable doubt to the contrary.",
    "Reasonable grounds to believe that the valuable mineral has been stolen or dealt with contrary to section 394 are, in the absence of evidence raising a reasonable doubt to the contrary, proof that the valuable mineral has been stolen or dealt with contrary to section 394",
    ("The reasonable grounds concern theft or dealing contrary to section 394.","The proof rule is subject to evidence raising a reasonable doubt to the contrary."),(M,))
penalties("394.1-3","394.1(3)",5,"The person contravenes subsection (1).")
add("394.1-4","394.1(4)","power","the court",
    "On conviction under section 394.1 the court may order forfeiture to the Crown of anything by means of or in relation to which the offence was committed, subject to subsection (5).",
    "the court may, on that conviction, order that anything by means of or in relation to which the offence was committed be forfeited to Her Majesty",
    ("The person is convicted under section 394.1.","Subsection (5) limits real property forfeiture."),(P,PROP))
add("394.1-5","394.1(5)","exemption","the court",
    "Subsection (4) excludes real property unless built or significantly modified to facilitate commission of an offence under subsection (3), as the text specifies.",
    "Subsection (4) does not apply to real property, other than real property built or significantly modified for the purpose of facilitating the commission of an offence under subsection (3)",
    ("The property is real property not built or significantly modified for that purpose.",),(PROP,),
    (("exception","394.1(4)","Subsection (4) does not apply to real property"),))
add("395-1","395(1)","power","a justice",
    "A justice may issue a warrant authorizing a peace officer or named public officer to search the places or persons in the information.",
    "the justice may issue a warrant authorizing a peace officer or a public officer, if the public officer is named in it, to search any of the places or persons mentioned in the information",
    ("A peace officer lays written information under oath before a justice, or a public officer so appointed or designated does so.",
     "For the public-officer route, the appointment or designation is to administer or enforce federal or provincial law.",
     "The public officer's duties include enforcement of this Act or another Act of Parliament.",
     "The justice is satisfied there are reasonable grounds to believe valuable minerals are deposited in a place or held by a person contrary to this Act or another Act of Parliament."),(J,PO,PUB,M))
add("395-1.1-A","395(1.1)","permission","the executing officer",
    "A warrant under subsection (1) may be executed anywhere in Canada.",
    "A warrant issued under subsection (1) may be executed at any place in Canada",
    ("The warrant is issued under subsection (1).","The executing officer has authority to act in that capacity in the place of execution."),(PO,PUB))
add("395-1.1-B","395(1.1)","applicationGate","the executing officer",
    "A named public officer or any peace officer executing the warrant must have authority to act in that capacity where it is executed.",
    "A public officer named in the warrant, or any peace officer, who executes the warrant must have authority to act in that capacity in the place where the warrant is executed",
    ("The officer executes a warrant under subsection (1).",),(PO,PUB))
add("395-2-SEIZE","395(2)","duty","the searching officer",
    "Anything mentioned in subsection (1) found on search must be seized and brought before a justice of the province where the warrant was issued who has jurisdiction.",
    "it shall be seized and brought before a justice of the province in which the warrant was issued who has jurisdiction in the matter",
    ("On search, anything mentioned in subsection (1) is found.",),(J,))
add("395-2-A","395(2)(a)","duty","the justice",
    "The justice must order detention for an inquiry or trial, or make the applicable disposition under paragraph (b) if it is not detained.",
    "that it be detained for the purposes of an inquiry or a trial",
    ("The seized thing is brought before the competent justice under subsection (2).",),(J,))
add("395-2-B-I","395(2)(b)(i)","duty","the justice",
    "If the thing is not detained for an inquiry or trial, the justice must order restoration to the owner where the owner can be ascertained.",
    "that it be restored to the owner",
    ("The thing is not detained for inquiry or trial.","The owner can be ascertained."),(J,P))
add("395-2-B-II","395(2)(b)(ii)","duty","the justice",
    "If the thing is not detained for an inquiry or trial and the owner cannot be ascertained, the justice must order forfeiture to the Crown in right of the province where proceedings take place.",
    "that it be forfeited to Her Majesty in right of the province in which the proceedings take place if the owner cannot be ascertained",
    ("The thing is not detained for inquiry or trial.","The owner cannot be ascertained."),(J,P))
add("395-3","395(3)","permission","a person appealing an order",
    "An appeal from an order under subsection (2)(b) lies in the manner of a summary conviction appeal under Part XXVII, whose appeal provisions apply.",
    "An appeal lies from an order made under paragraph (2)(b) in the manner in which an appeal lies in summary conviction proceedings under Part XXVII",
    ("The order is made under paragraph (2)(b).",))
offence("396-1-A","396(1)(a)",
    "Adding anything to or removing anything from an existing or prospective mine, mining claim or oil well with fraudulent intent to affect an assay, test or valuation made or to be made for it is an offence.",
    "adds anything to or removes anything from any existing or prospective mine, mining claim or oil well with a fraudulent intent to affect the result of an assay, a test or a valuation that has been made or is to be made with respect to the mine, mining claim or oil well")
offence("396-1-B","396(1)(b)",
    "Adding to, removing from or tampering with a sample or material taken, being taken or about to be taken from an existing or prospective mine, mining claim or oil well for assay, test or valuation is an offence when done with fraudulent intent to affect the result.",
    "adds anything to, removes anything from or tampers with a sample or material that has been taken or is being or is about to be taken from any existing or prospective mine, mining claim or oil well for the purpose of being assayed, tested or otherwise valued, with a fraudulent intent to affect the result of the assay, test or valuation")
penalty("396-1-A-P","396(1)","guilty of an indictable offence and liable to imprisonment for a term of not more than 10 years",10,
    ("An offence under paragraph 396(1)(a) or (b) is established.",))
penalty("396-1-B-P","396(1)","or is guilty of an offence punishable on summary conviction",None,
    ("An offence under paragraph 396(1)(a) or (b) is established.",))
for suffix,quote,condition in [
    ("A","something has been added to or removed from anything to which subsection (1) applies","Evidence shows something was added to or removed from anything to which subsection (1) applies."),
    ("B","anything to which subsection (1) applies has been tampered with","Evidence shows anything to which subsection (1) applies was tampered with.")]:
    add("396-2-"+suffix,"396(2)("+suffix.lower()+")","applicationGate","the court",
        "In proceedings under subsection (1), "+("evidence that something was added to or removed from anything to which subsection (1) applies" if suffix=="A" else "evidence that anything to which subsection (1) applies was tampered with")+" is proof of fraudulent intent to affect an assay, test or valuation result in the absence of any evidence to the contrary.",
        quote,(condition,"There is no evidence to the contrary."))
offence("397-1-A","397(1)(a)",
    "With intent to defraud, destroying, mutilating, altering, falsifying or making a false entry in a book, paper, writing, valuable security or document is an offence.",
    "destroys, mutilates, alters, falsifies or makes a false entry in a book, paper, writing, valuable security or document",
    ("The person intends to defraud.",),(VS,))
offence("397-1-B","397(1)(b)",
    "With intent to defraud, omitting a material particular from or altering one in a book, paper, writing, valuable security or document is an offence.",
    "omits a material particular from, or alters a material particular in, a book, paper, writing, valuable security or document",
    ("The person intends to defraud.",),(VS,))
penalty("397-1-A-P","397(1)","guilty of an indictable offence and liable to imprisonment for a term of not more than five years",5,
    ("An offence under subsection 397(1) is established.",))
penalty("397-1-B-P","397(1)","or is guilty of an offence punishable on summary conviction",None,
    ("An offence under subsection 397(1) is established.",))
offence("397-2","397(2)",
    "Being privy to commission of a subsection (1) offence with intent to defraud one's creditors is an offence.",
    "with intent to defraud their creditors, is privy to the commission of an offence under subsection (1)",
    ("The person is privy to a subsection 397(1) offence and intends to defraud their creditors.",))
penalties("397-2-P","397(2)",5,"An offence under subsection 397(2) is established.")
offence("398","398",
    "Falsifying an employment record by any means, including punching a time clock, with intent to deceive is an offence punishable on summary conviction.",
    "with intent to deceive, falsifies an employment record by any means, including the punching of a time clock")
add("398-P","398","penalty","the convicted person",
    "The offence is punishable on summary conviction.",
    "is guilty of an offence punishable on summary conviction",
    ("The person falsifies an employment record by any means with intent to deceive.",))
for suffix,quote,condition in [
    ("A","any sum of money collected by him or entrusted to his care","The false statement or return concerns money collected by or entrusted to the person."),
    ("B","any balance of money in his hands or under his control","The false statement or return concerns a balance of money in the person's hands or under their control.")]:
    offence("399-"+suffix,"399("+suffix.lower()+")",
        "A person entrusted with receipt, custody or management of any part of the public revenues knowingly furnishing a false statement or return of "+("any sum collected by or entrusted to their care" if suffix=="A" else "any balance in their hands or under their control")+" commits an offence.",
        quote,("The person is entrusted with receipt, custody or management of any part of the public revenues.","The person knowingly furnishes a false statement or return." ,condition))
penalty("399-A-P","399","guilty of an indictable offence and liable to imprisonment for a term of not more than five years",5,
    ("An offence under section 399 is established.",))
penalty("399-B-P","399","or is guilty of an offence punishable on summary conviction",None,
    ("An offence under section 399 is established.",))
base="The person makes, circulates or publishes a prospectus, statement or account, written or oral, knowing it is false in a material particular."
for suffix,prov,quote,intent in [
    ("A","400(1)(a)","to induce persons, whether ascertained or not, to become shareholders or partners in a company","to induce persons, ascertained or not, to become shareholders or partners in a company"),
    ("B","400(1)(b)","to deceive or defraud the members, shareholders or creditors, whether ascertained or not, of a company","to deceive or defraud a company's members, shareholders or creditors, ascertained or not"),
    ("C-I","400(1)(c)(i)","entrust or advance anything to a company","to induce any person to entrust or advance anything to a company"),
    ("C-II","400(1)(c)(ii)","enter into any security for the benefit of a company","to induce any person to enter into any security for the benefit of a company")]:
    offence("400-"+suffix,prov,"Making, circulating or publishing a prospectus, statement or account known to be materially false, with intent "+intent+", is an offence.",
        quote,(base,"The person acts with intent "+intent+"."),(CO,))
penalty("400-A-P","400(1)","guilty of an indictable offence and liable to imprisonment for a term of not more than 10 years",10,
    ("An offence under subsection 400(1) is established.",))
penalty("400-B-P","400(1)","or is guilty of an offence punishable on summary conviction",None,
    ("An offence under subsection 400(1) is established.",))
add("400-2","400(2)","definition","the Act",
    "For section 400, company means a syndicate, body corporate or company, whether existing or proposed to be created.",
    "company means a syndicate, body corporate or company, whether existing or proposed to be created")
offence("401-1","401(1)",
    "By a false or misleading representation, knowingly obtaining or attempting to obtain carriage of anything by any person into a country, province, district or other place, whether or not within Canada, where its importation or transportation is unlawful in the circumstances is an offence.",
    "by means of a false or misleading representation, knowingly obtains or attempts to obtain the carriage of anything by any person into a country, province, district or other place, whether or not within Canada, where the importation or transportation of it is, in the circumstances of the case, unlawful")
penalty("401-1-P","401(1)","is guilty of an offence punishable on summary conviction",None,
    ("An offence under subsection 401(1) is established.",))
add("401-2","401(2)","duty","the person responsible for disposal",
    "On conviction under subsection (1), anything by means of or in relation to which the offence was committed is forfeited to the Crown in addition to punishment and must be disposed of as the court directs.",
    "anything by means of or in relation to which the offence was committed, on such conviction, in addition to any punishment that is imposed, is forfeited to Her Majesty and shall be disposed of as the court may direct",
    ("The person is convicted under subsection 401(1).",),(P,))
add("401-2-POWER","401(2)","power","the court",
    "The court may direct disposal of a thing forfeited on conviction under subsection 401(1).",
    "shall be disposed of as the court may direct",
    ("The thing is forfeited under subsection 401(2).",),(P,))

# Retain bilingual differences where their consequences depend on interpretation.
for r in DATA:
    if r["id"]=="CC-397-2":
        r["statement"]+=" The French text uses contribue à l’accomplissement; reserve cases turning on the difference from the English 'is privy to'."
    if r["id"] in ("CC-394-4-A","CC-394-4-B"):
        r["defLinks"].append(P)
    if r["id"] in ("CC-400-A-P","CC-400-B-P"):
        r["defLinks"].append(CO)
    if r["id"] in ("CC-394-6","CC-394.1-4"):
        r["defLinks"].remove(PROP)
    if r["id"] in ("CC-394-4-A","CC-394-4-B","CC-394.1-2","CC-396-2-A","CC-396-2-B"):
        r["statement"]+=" The applicationGate kind carries the evidentiary presumption or proof convention; it creates no offence."
    if r["id"]=="CC-394.1-2":
        r["statement"]+=" This is an evidentiary rule and does not replace the possession requirement in subsection (1)."
    if r["id"]=="CC-395-1":
        r["defLinks"].append(P)
        r["statement"]+=" The public officer must meet the appointment or designation and enforcement-duty requirements stated in this subsection."
    if r["id"]=="CC-400-C-II":
        r["statement"]+=" The term is 'security' (French garantie), distinct from 'valuable security' in section 397."

def ls(s):
    return '"'+s.replace('\\','\\\\').replace('"','\\"')+'"'

def write_lean():
    imports=["import CaLaw.Rules","import CaLaw.Rules.CcAppealsSupremeCourt",
      "import CaLaw.Rules.CcJuryTrialEvidence","import CaLaw.Rules.CcJuryPriorConvictionsJurisdiction",
      "import CaLaw.Rules.CcAssaults","import CaLaw.Rules.FoundationsGeneral"]
    lines=[f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
      "-- Claim #1786, parent #1671, statement stmt-464bad8c.",*imports,"",
      "set_option maxRecDepth 16384","",f"namespace CaLaw.Rules.{MODULE}","open CaLaw.Rules",""]
    ident=lambda s:"rule_"+s.replace("-","_").replace(".","_dot_")
    for r in DATA:
        edges=", ".join(f'{{ kind := .{e["kind"]}, target := {ls(e["target"])}, targetEncoded := {str(e["targetEncoded"]).lower()}, words := {ls(e["words"])}, note := {ls(e["note"])} }}' for e in r["overrides"])
        amts=", ".join(f'({ls(a[0])}, ⟨{a[1]}, {a[2]}⟩)' for a in r["amounts"])
        lines += [f'def {ident(r["id"])} : Rule :=',f'  {{ id := {ls(r["id"])},',
          f'    provision := {ls(r["provision"])}, sectionLabel := {ls(r["section"])}, kind := .{r["kind"]},',
          f'    actor := {ls(r["actor"])}, statement := {ls(r["statement"])},',
          f'    conditions := [{", ".join(map(ls,r["conditions"]))}],',
          f'    overrides := [{edges}], quote := {ls(r["quote"])}, formula := none,',
          f'    amounts := [{amts}], defLinks := [{", ".join(map(ls,r["defLinks"]))}] }}',""]
    defs=["CcAppealsSupremeCourt.rule_CC_2_PERSON.id","CcJuryTrialEvidence.rule_CC_2_VALUABLE_MINERAL.id",
      "CcJuryPriorConvictionsJurisdiction.rule_CC_2_JUSTICE.id","CcAssaults.rule_CC_2_PO.id",
      "CcAssaults.rule_CC_2_PUBO.id","FoundationsGeneral.rule_CC_2_VS.id","FoundationsGeneral.rule_CC_2_PROP.id"]
    defs += [ident(r["id"])+".id" for r in DATA if r["kind"]=="definition"]
    lines += [f'def definitionIds : List String := [{", ".join(defs)}]',
      f'def sectionLabels : List String := [{", ".join(map(ls,SCOPE))}]',
      f'def rules : List Rule := [{", ".join(ident(r["id"]) for r in DATA)}]',
      "theorem ids_unique : idsUnique rules = true := by decide",
      "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
      "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
      "theorem quotes_present : quotesPresent rules = true := by decide",
      "theorem overrides_resolve : overridesResolve rules = true := by decide",
      "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide"]
    for name,id,kind in [
      ("mineral_sale","394-2","prohibition"),("possession","394.1-1","prohibition"),
      ("mineral_presumption","394.1-2","applicationGate"),("warrant","395-1","power"),
      ("seizure","395-2-SEIZE","duty"),("assay_intent","396-2-A","applicationGate"),
      ("books","397-1-A","prohibition"),("employment","398","prohibition"),
      ("public_revenue","399-A","prohibition"),("company","400-2","definition"),
      ("forfeiture","401-2","duty")]:
        lines.append(f"theorem {name} : {ident('CC-'+id)}.kind = .{kind} := by decide")
    lines += [f"end CaLaw.Rules.{MODULE}",""]
    (ROOT/"CaLaw/Rules"/f"{MODULE}.lean").write_text("\n".join(lines))

def main():
    for rel,want in {
      "eng/acts/C-46.xml":"acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518",
      "fra/lois/C-46.xml":"b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"
    }.items():
        assert hashlib.sha256((ROOT/"src-data/laws-lois-xml"/rel).read_bytes()).hexdigest()==want
    sources={lang:load_sections(ROOT/"src-data/laws-lois-xml"/rel,set(SCOPE)) for lang,rel in
      [("en","eng/acts/C-46.xml"),("fr","fra/lois/C-46.xml")]}
    ids={r["id"] for r in DATA}; assert len(ids)==len(DATA)
    golden=json.loads((ROOT/"results"/f"{BLOCK}-golden.json").read_text())
    assert len(golden)>=3 and len({g["id"] for g in golden})==len(golden)
    for case in golden:
        assert case["facts"] and case["expected"] and set(case["rules"])<=ids
    provisions={r["provision"] for r in DATA}
    for r in DATA:
        for lang,(sections,parents) in sources.items():
            el=sections[r["section"]]
            packet=packet_element(el,parents,r)
            if packet is None and r["section"]==r["provision"]: packet=el
            assert packet is not None,(lang,r["id"],r["provision"])
            if lang=="en":
                txt=norm(" ".join(packet.itertext()))
                assert norm(r["quote"]) in txt,(r["id"],r["quote"])
                for edge in r["overrides"]:
                    assert norm(edge["words"]) in txt,(r["id"],edge)
                    edge["targetEncoded"]=edge["target"] in provisions
    write_lean()
    (ROOT/"results"/f"{BLOCK}-rules.json").write_text(json.dumps(DATA,indent=1,ensure_ascii=False)+"\n")
    print(f"{BLOCK}: {len(DATA)} rules, {sum(len(r['defLinks']) for r in DATA)} links, {sum(len(r['conditions']) for r in DATA)} conditions")
if __name__=="__main__":main()
