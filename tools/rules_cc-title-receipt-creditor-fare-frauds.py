#!/usr/bin/env python3
"""Criminal Code Part X, ss. 385–390, 392–393. Claim #1794.
Drafter: OpenAI Codex GPT-6.
Reader: independent OpenAI Codex GPT-6 bilingual reader.
"""
from pathlib import Path
import json,hashlib
from accounting import norm,load_sections,packet_element

ROOT=Path(__file__).resolve().parents[1]
BLOCK="cc-title-receipt-creditor-fare-frauds"
MODULE="CcTitleReceiptCreditorFareFrauds"
SCOPE=["385","386","387","388","389","390","392","393"]
P="CC-2-PERSON"
PROP="CC-2-PROP"
VS="CC-2-VS"
AG="CC-2-AG"
DATA=[]
def add(id,provision,kind,actor,statement,quote,conditions=(),links=(),edges=(),amounts=()):
    DATA.append(dict(id="CC-"+id,provision=provision,section=provision.split("(")[0],
      kind=kind,actor=actor,statement=statement,quote=quote,conditions=list(conditions),
      defLinks=list(links),overrides=[dict(kind=k,target=t,targetEncoded=False,words=w,note="") for k,t,w in edges],
      amounts=[list(a) for a in amounts],formula=None))
def offence(id,provision,statement,quote,conditions=(),links=()):
    add(id,provision,"prohibition","the person",statement,quote,conditions,(P,*links))
def penalties(id,provision,years,condition):
    word={2:"two",5:"five"}[years]
    add(id+"-A",provision,"penalty","the convicted person","Indictable offence with imprisonment up to "+word+" years.",
        "guilty of an indictable offence and liable to imprisonment for a term of not more than "+word+" years",
        (condition,),amounts=(("maximumImprisonmentYears",years,1),))
    add(id+"-B",provision,"penalty","the convicted person","Offence punishable on summary conviction.",
        "is guilty of an offence punishable on summary conviction",(condition,))

holder="The person is a vendor, mortgagor or hypothecary debtor of property, a chose in action or an incorporeal right, or the lawyer, notary, agent or mandatary of such a person."
demand="Before completion of the purchase, mortgage or hypothec, the person is served with a written demand for an abstract of title by or on behalf of the purchaser, mortgagee or hypothecary creditor."
offence("385-1-A","385(1)(a)",
    "With intent to defraud and to induce acceptance of the offered or produced title, concealing a material settlement, deed, will, other instrument or act, or an encumbrance on title, from the purchaser, mortgagee or hypothecary creditor is an offence.",
    "with intent to defraud and for the purpose of inducing the purchaser, mortgagee or hypothecary creditor to accept the title offered or produced to them, conceals from them any settlement, deed, will or other instrument or act material to the title, or any encumbrance on the title",
    (holder,demand),(PROP,))
offence("385-1-B","385(1)(b)","Falsifying a pedigree on which the title depends is an offence for the specified person served with the demand.",
    "falsifies any pedigree on which the title depends",(holder,demand),(PROP,))
penalties("385-1-P","385(1)",2,"An offence under paragraph 385(1)(a) or (b) is established.")
add("385-2","385(2)","applicationGate","the prosecutor",
    "Proceedings under section 385 cannot be instituted without the Attorney General's consent.",
    "No proceedings shall be instituted under this section without the consent of the Attorney General",
    ("The Attorney General consents to institution of proceedings under section 385.",),(AG,),
    (("exception","385","without the consent of the Attorney General"),))
context="The person acts as principal, agent or mandatary in a proceeding to register title to real or immovable property, or in a transaction relating to real or immovable property that is or is proposed to be registered."
mental="The person acts knowingly and with intent to deceive."
offence("386-A","386(a)","Making a material false statement or representation in the specified registration context knowingly and with intent to deceive is an offence.",
    "makes a material false statement or representation",(context,mental),(PROP,))
offence("386-B","386(b)","Suppressing or concealing a material document, fact, matter or information from a judge, registrar, or person employed by or assisting the registrar in that context is an offence when done knowingly and with intent to deceive.",
    "suppresses or conceals from a judge or registrar, or any person employed by or assisting the registrar, any material document, fact, matter or information",(context,mental),(PROP,))
offence("386-C","386(c)","Being privy to an act in paragraph (a) or (b) in the specified registration context is an offence when done knowingly and with intent to deceive.",
    "is privy to anything mentioned in paragraph (a) or (b)",(context,mental),(PROP,))
penalties("386-P","386",5,"An offence under paragraph 386(a), (b) or (c) is established.")
offence("387","387","Fraudulently selling all or part of real property while knowing of an unregistered prior sale or existing unregistered grant, mortgage, hypothec, lien or encumbrance of or on it is an offence.",
    "knowing of an unregistered prior sale or of an existing unregistered grant, mortgage, hypothec, lien or encumbrance of or on real property, fraudulently sells the property or any part of it",(),(PROP,))
add("387-P-A","387(a)","penalty","the convicted person","Indictable offence with imprisonment up to two years.",
    "an indictable offence and liable to imprisonment for a term of not more than two years",("An offence under section 387 is established.",),amounts=(("maximumImprisonmentYears",2,1),))
add("387-P-B","387(b)","penalty","the convicted person","Offence punishable on summary conviction.",
    "an offence punishable on summary conviction",("An offence under section 387 is established.",))
offence("388-A","388(a)",
    "Knowingly giving a person a writing purporting to be a receipt or acknowledgment of property before it is delivered to or received by the giver, with intent to mislead, injure or defraud any person, known or unknown, is an offence.",
    "with intent to mislead, injure or defraud any person, whether or not that person is known to him, gives to a person anything in writing that purports to be a receipt for or an acknowledgment of property that has been delivered to or received by him, before the property referred to in the purported receipt or acknowledgment has been delivered to or received by him",(),(PROP,))
offence("388-B","388(b)","Knowingly accepting, transmitting or using a purported receipt or acknowledgment to which paragraph (a) applies is an offence.",
    "accepts, transmits or uses a purported receipt or acknowledgment to which paragraph (a) applies",
    ("The receipt or acknowledgment is one described in paragraph 388(a).",))
penalties("388-P","388",2,"An offence under paragraph 388(a) or (b) is established.")
offence("389-1-A","389(1)(a)",
    "After shipping or delivering a thing to a warehouse keeper, factor, agent or carrier, a person commits an offence by disposing of it inconsistently with the agreement with the consignee, intending to deceive, defraud or injure the consignee, where the consignee advanced money or gave valuable security on it.",
    "having shipped or delivered to the keeper of a warehouse or to a factor, an agent or a carrier anything on which the consignee thereof has advanced money or has given valuable security, thereafter, with intent to deceive, defraud or injure the consignee, disposes of it in a manner that is different from and inconsistent with any agreement that has been made in that behalf between him and the consignee",(),(VS,))
offence("389-1-B","389(1)(b)",
    "Knowingly and wilfully aiding or assisting a person to make a disposition covered by paragraph (a), for the purpose of deceiving, defrauding or injuring the consignee, is an offence.",
    "knowingly and wilfully aids or assists any person to make a disposition of anything to which paragraph (a) applies for the purpose of deceiving, defrauding or injuring the consignee",
    ("The disposition is one to which paragraph 389(1)(a) applies.",),(VS,))
penalties("389-1-P","389(1)",2,"An offence under paragraph 389(1)(a) or (b) is established.")
add("389-2","389(2)","exemption","the person",
    "No offence under section 389 occurs where, before the inconsistent disposition, the person pays or tenders to the consignee the full amount of money or valuable security advanced.",
    "No person is guilty of an offence under this section where, before disposing of anything in a manner that is different from and inconsistent with any agreement that has been made in that behalf between him and the consignee, he pays or tenders to the consignee the full amount of money or valuable security that the consignee has advanced",
    ("Payment or tender is made before the inconsistent disposition.","The payment or tender is the full amount of money or valuable security advanced."),(P,VS),
    (("exception","389","No person is guilty of an offence under this section"),))
offence("390-A","390(a)","Knowingly making a false statement in a receipt, certificate or acknowledgment for a thing usable for a purpose mentioned in the Bank Act is an offence.",
    "knowingly makes a false statement in any receipt, certificate or acknowledgment for anything that may be used for a purpose mentioned in the Bank Act")
offence("390-B","390(b)",
    "Knowingly alienating or parting with, or failing to deliver to the holder or owner, the property mentioned in the receipt, certificate or acknowledgment is an offence in the specified circumstances.",
    "without the consent in writing of the holder or endorsee or the production and delivery of the receipt, certificate or acknowledgment, alienates or parts with, or does not deliver to the holder or owner the property mentioned in the receipt, certificate or acknowledgment",
    ("The document is a receipt, certificate or acknowledgment for a thing usable for a purpose mentioned in the Bank Act.",
     "The person has given it to another, knows a person employed by them has given it to another, or has obtained and endorsed or assigned it to another.",
     "The person acts knowingly.",
     "There is neither written consent of the holder or endorsee nor production and delivery of the document."),(PROP,))
penalties("390-P","390",2,"An offence under paragraph 390(a) or (b) is established.")
offence("392-A-I","392(a)(i)","With intent to defraud their creditors, making or causing a gift, conveyance, assignment, sale, transfer or delivery of their property is an offence.",
    "makes or causes to be made any gift, conveyance, assignment, sale, transfer or delivery of his property",("The person intends to defraud their creditors.",),(PROP,))
offence("392-A-II","392(a)(ii)","Removing, concealing or disposing of their property with intent to defraud their creditors is an offence.",
    "removes, conceals or disposes of any of his property",("The person intends to defraud their creditors.",),(PROP,))
offence("392-B","392(b)","Receiving property by means of or in relation to which an offence under paragraph (a) has been committed, with intent that someone should defraud their creditors, is an offence.",
    "with intent that any one should defraud his creditors, receives any property by means of or in relation to which an offence has been committed under paragraph (a)",(),(PROP,))
penalties("392-P","392",2,"An offence under paragraph 392(a) or (b) is established.")
for id,quote,act in [
    ("A","fails to collect it","failing to collect the fare, toll, ticket or admission"),
    ("B","collects less than the proper amount payable in respect thereof","collecting less than the proper amount payable"),
    ("C","accepts any valuable consideration for failing to collect it or for collecting less than the proper amount payable in respect thereof","accepting valuable consideration for failing to collect it or collecting less than the proper amount")]:
    offence("393-1-"+id,"393(1)("+id.lower()+")",
        "A person whose duty is to collect a fare, toll, ticket or admission commits an offence by intentionally "+act+".",
        quote,("The person has the duty to collect the fare, toll, ticket or admission.","The act is intentional."))
penalties("393-1-P","393(1)",2,"An offence under subsection 393(1) is established.")
for id,quote,act in [
    ("A","for failing to collect it","failing to collect it"),
    ("B","for collecting an amount less than the amount payable in respect thereof","collecting less than the amount payable")]:
    offence("393-2-"+id,"393(2)("+id.lower()+")",
        "Giving or offering valuable consideration to a person charged with collecting a fare, toll, ticket or admission fee for "+act+" is an offence.",
        quote,("The recipient is charged with collecting the fare, toll, ticket or admission fee.",))
penalties("393-2-P","393(2)",2,"An offence under subsection 393(2) is established.")
offence("393-3","393(3)","Unlawfully obtaining transportation by land, water or air by false pretence or fraud is an offence.",
    "by any false pretence or fraud, unlawfully obtains transportation by land, water or air")
add("393-3-P","393(3)","penalty","the convicted person","Offence punishable on summary conviction.",
    "is guilty of an offence punishable on summary conviction",("An offence under subsection 393(3) is established.",))

for r in DATA:
    if r["id"]=="CC-386-C":
        r["statement"]+=" French uses ‘contribue à faire’ for the English ‘is privy to’. Outcomes turning on the difference remain reserved."
    if r["id"]=="CC-390-B":
        r["statement"]+=" The French text similarly sets out the giving, employee-knowledge and endorsement or assignment routes. Cases turning on the scope of the consent or production qualification remain reserved."
    if r["id"]=="CC-392-B":
        r["statement"]+=" The creditor pronoun is retained from the source; any ambiguity about its referent is reserved."

def ls(s):return '"'+s.replace('\\','\\\\').replace('"','\\"')+'"'
def write_lean():
    imports=["import CaLaw.Rules","import CaLaw.Rules.CcAppealsSupremeCourt","import CaLaw.Rules.FoundationsGeneral"]
    lines=[f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
      "-- Claim #1794, parent #1671, statement stmt-464bad8c.",*imports,"",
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
    defs=["CcAppealsSupremeCourt.rule_CC_2_PERSON.id","FoundationsGeneral.rule_CC_2_PROP.id",
      "FoundationsGeneral.rule_CC_2_VS.id","FoundationsGeneral.rule_CC_2_AG.id"]
    lines += [f'def definitionIds : List String := [{", ".join(defs)}]',
      f'def sectionLabels : List String := [{", ".join(map(ls,SCOPE))}]',
      f'def rules : List Rule := [{", ".join(ident(r["id"]) for r in DATA)}]',
      "theorem ids_unique : idsUnique rules = true := by decide",
      "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
      "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
      "theorem quotes_present : quotesPresent rules = true := by decide",
      "theorem overrides_resolve : overridesResolve rules = true := by decide",
      "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide"]
    for name,id,kind in [("consent","385-2","applicationGate"),("title","385-1-A","prohibition"),
      ("registration","386-C","prohibition"),("sale","387","prohibition"),("receipt","388-A","prohibition"),
      ("saving","389-2","exemption"),("bank","390-B","prohibition"),("creditors","392-B","prohibition"),
      ("fare","393-1-C","prohibition"),("transport","393-3","prohibition")]:
        lines.append(f"theorem {name} : {ident('CC-'+id)}.kind = .{kind} := by decide")
    lines += [f"end CaLaw.Rules.{MODULE}",""]
    (ROOT/"CaLaw/Rules"/f"{MODULE}.lean").write_text("\n".join(lines))
def main():
    for rel,want in {"eng/acts/C-46.xml":"acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518",
      "fra/lois/C-46.xml":"b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"}.items():
        assert hashlib.sha256((ROOT/"src-data/laws-lois-xml"/rel).read_bytes()).hexdigest()==want
    sources={lang:load_sections(ROOT/"src-data/laws-lois-xml"/rel,set(SCOPE)) for lang,rel in
      [("en","eng/acts/C-46.xml"),("fr","fra/lois/C-46.xml")]}
    ids={r["id"] for r in DATA};assert len(ids)==len(DATA)
    provisions={r["provision"] for r in DATA}
    golden=json.loads((ROOT/"results"/f"{BLOCK}-golden.json").read_text())
    for c in golden:assert c["facts"] and c["expected"] and set(c["rules"])<=ids
    for r in DATA:
        for lang,(sections,parents) in sources.items():
            el=sections[r["section"]];packet=packet_element(el,parents,r)
            if packet is None and r["section"]==r["provision"]:packet=el
            assert packet is not None,(lang,r["id"])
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
