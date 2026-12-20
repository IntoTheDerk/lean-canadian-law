#!/usr/bin/env python3
"""Criminal Code Part X securities and trade secrets. Claim #1779.
Parent statement stmt-464bad8c, retained #1671 and #976.
Drafter: OpenAI Codex GPT-6.
Reader: separate OpenAI Codex GPT-6 bilingual reader.
"""
from pathlib import Path
import hashlib
import json
import xml.etree.ElementTree as ET
from accounting import norm

ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-securities-market-trade-secrets"
MODULE = "CcSecuritiesMarketTradeSecrets"
SCOPE = ["382", "382.1", "383", "384", "391"]
PERSON = "CC-2-PERSON"
GOODS = "CC-379"
INFO = "CC-382.1-4"
SECRET = "CC-391-5"
DATA = []

def add(suffix, provision, kind, actor, statement, quote, conditions=(), links=(), edges=(), amounts=()):
    DATA.append(dict(id="CC-"+suffix, provision=provision, section=provision.split("(")[0],
        kind=kind, actor=actor, statement=statement, quote=quote, conditions=list(conditions),
        defLinks=list(links), overrides=[dict(kind=k,target=t,targetEncoded=False,words=w,note="") for k,t,w in edges],
        amounts=[list(a) for a in amounts], formula=None))

def offence(suffix, provision, statement, quote, conditions=(), links=()):
    add(suffix,provision,"prohibition","the person",statement,quote,conditions,(PERSON,*links))

def penalty(suffix, provision, statement, quote, conditions=(), amounts=()):
    add(suffix,provision,"penalty","the person convicted",statement,quote,conditions,(),(),amounts)

add("382-PENALTY","382","penalty","the person",
    "The offence is indictable with imprisonment up to 10 years or punishable on summary conviction.",
    "guilty of an indictable offence and liable to imprisonment for a term of not more than 10 years",
    ("The person commits one of the acts in paragraphs 382(a) to (c) with the required intent.",),amounts=(("maximumImprisonmentYears",10,1),))
market = "Through the facility of a stock exchange, curb market or other market, with intent to create a false or misleading appearance of active public trading in a security or with intent to create a false or misleading appearance with respect to its market price."
offence("382-A","382(a)","A transaction in the security involving no change in beneficial ownership is an offence with the market and intent predicates.",
    "effects a transaction in the security that involves no change in the beneficial ownership thereof",(market,))
offence("382-B","382(b)","Entering a purchase order with knowledge of a matching sale order is an offence with the market and intent predicates.",
    "enters an order for the purchase of the security, knowing that an order of substantially the same size at substantially the same time and at substantially the same price for the sale of the security has been or will be entered by or for the same or different persons",
    (market,"The person knows a sale order of substantially the same size, time and price has been or will be entered by or for the same or different persons."))
offence("382-C","382(c)","Entering a sale order with knowledge of a matching purchase order is an offence with the market and intent predicates.",
    "enters an order for the sale of the security, knowing that an order of substantially the same size at substantially the same time and at substantially the same price for the purchase of the security has been or will be entered by or for the same or different persons",
    (market,"The person knows a purchase order of substantially the same size, time and price has been or will be entered by or for the same or different persons."))

trade="The person directly or indirectly buys or sells a security, knowingly using inside information."
sources=[
 ("A","possess by virtue of being a shareholder of the issuer of that security","The person possesses it as a shareholder of the issuer of the security."),
 ("B","possess by virtue of, or obtained in the course of, their business or professional relationship with that issuer","The person possesses it by virtue of, or obtained it in the course of, their business or professional relationship with the issuer."),
 ("C","possess by virtue of, or obtained in the course of, a proposed takeover or reorganization of, or amalgamation, merger or similar business combination with, that issuer","The person possesses it by virtue of, or obtained it in the course of, a proposed takeover or reorganization of, or amalgamation, merger or similar business combination with, the issuer."),
 ("D","possess by virtue of, or obtained in the course of, their employment, office, duties or occupation with that issuer or with a person referred to in paragraphs (a) to (c)","The person possesses it by virtue of, or obtained it in the course of, employment, office, duties or occupation with the issuer or a person in paragraphs (a) to (c)."),
 ("E","obtained from a person who possesses or obtained the information in a manner referred to in paragraphs (a) to (d)","The person obtained it from someone who possesses or obtained it in a manner in paragraphs (a) to (d).")]
for letter,quote,condition in sources:
    offence("382.1-1-"+letter,"382.1(1)("+letter.lower()+")",trade,quote,(condition,),(INFO,))
penalty("382.1-1-PENALTY","382.1(1)","Indictable offence with imprisonment up to 10 years or summary conviction.",
    "guilty of an indictable offence and liable to imprisonment for a term of not more than 10 years",
    ("An offence under subsection 382.1(1) is established.",),(("maximumImprisonmentYears",10,1),))
offence("382.1-2","382.1(2)","Knowingly conveying inside information to another person is an offence where the required risk is known.",
    "a person who knowingly conveys inside information that they possess or obtained in a manner referred to in subsection (1) to another person",
    ("The person possesses the information or obtained it in a manner in subsection (1).",
     "The person knows there is a risk the recipient will use it to buy or sell directly or indirectly a related security, or may convey it to another person who may buy or sell such a security."),
    (INFO,))
add("382.1-2-EX","382.1(2)","exemption","the person",
    "The tipping offence excepts communication necessary in the course of business.",
    "Except when necessary in the course of business",("The communication is necessary in the course of business.",),(),
    (("exception","382.1(2)","Except when necessary in the course of business"),))
penalty("382.1-2-A","382.1(2)(a)","Indictable offence with imprisonment up to 5 years.",
    "an indictable offence and liable to imprisonment for a term not exceeding five years",
    ("An offence under subsection 382.1(2) is established.",),(("maximumImprisonmentYears",5,1),))
penalty("382.1-2-B","382.1(2)(b)","The offence may be prosecuted on summary conviction.",
    "an offence punishable on summary conviction",("An offence under subsection 382.1(2) is established.",))
add("382.1-3","382.1(3)","saving","the Act",
    "An act authorized, required or not prohibited by an applicable federal or provincial Act or regulation is not an offence under this section.",
    "an act is not an offence under this section if it is authorized or required, or is not prohibited",
    ("The Act or regulation is federal or provincial and applicable to the act.",),(),
    (("forGreaterCertainty","382.1","For greater certainty"),))
add("382.1-4","382.1(4)","definition","the Act",
    "Inside information relates to or affects the issuer of a security or a security issued or about to be issued by that issuer.",
    "inside information means information relating to or affecting the issuer of a security or a security that they have issued, or are about to issue",
    ("It has not been generally disclosed.","It could reasonably be expected to significantly affect the market price or value of a security of the issuer."))
sale = "The person intends to gain or profit from a rise or fall in the price of stock of an incorporated or unincorporated company or undertaking, in or outside Canada, or of goods, wares or merchandise."
offence("383-1-A","383(1)(a)","Making, signing or authorizing an oral or written contract purporting to buy or sell the stock or merchandise without a bona fide intention to acquire or sell it is an offence.",
    "makes or signs, or authorizes to be made or signed, any contract or agreement, oral or written",
    (sale,"There is no bona fide intention to acquire or sell the shares or merchandise, as applicable."),(GOODS,))
offence("383-1-B","383(1)(b)","Making, signing or authorizing an oral or written contract purporting to buy or sell stock or merchandise without delivery and without a bona fide intention to make or receive delivery is an offence.",
    "in respect of which no delivery of the thing sold or purchased is made or received",
    (sale,"No delivery is made or received and there is no bona fide intention to make or receive delivery, as applicable."),(GOODS,))
penalty("383-1-PENALTY","383(1)","Indictable offence with imprisonment up to 5 years or summary conviction.",
    "guilty of an indictable offence and liable to imprisonment for a term of not more than five years",
    ("An offence under subsection 383(1) is established.",),(("maximumImprisonmentYears",5,1),))
add("383-EX","383(1)","exemption","the broker",
    "Section 383 does not apply when a broker receives delivery for the purchaser, even if the broker retains or pledges it as security for an advance of all or part of the purchase money.",
    "This section does not apply if a broker, on behalf of a purchaser, receives delivery",
    ("The broker receives delivery on behalf of a purchaser.",),(),(("exception","383","This section does not apply if a broker"),))
add("383-2","383(2)","applicationGate","the accused",
    "In proceedings under section 383 the accused bears the burden of proving bona fide intent to acquire or sell, or to deliver or receive delivery, as applicable.",
    "the burden of proof of a bona fide intention to acquire or to sell",
    ("It is established that the accused made or signed the contract or agreement for sale or purchase of stock or merchandise, or acted, aided or abetted in making or signing it.",),(GOODS,))
offence("384-1","384(1)","A person in a listed brokerage role commits an offence by subsequently selling or causing sale of the shares for an account in which the person, firm, partner, corporation or director has a direct or indirect interest, where the sale otherwise than unintentionally reduces holdings below the shares the broker should carry for all customers.",
    "if the effect of the sale is, otherwise than unintentionally, to reduce the amount of those shares",
    ("The person is an individual, member or employee of a partnership, or director, officer or employee of a corporation.",
     "The person, partnership or corporation is employed by a customer as broker to buy and carry on margin shares of a company or undertaking, incorporated or unincorporated, in or outside Canada.",
     "The later sale is for an account with the specified direct or indirect interest."))
penalty("384-2-A","384(2)(a)","Indictable offence with imprisonment up to 5 years.",
    "an indictable offence and liable to imprisonment for a term of not more than five years",
    ("The person commits an offence under subsection 384(1).",),(("maximumImprisonmentYears",5,1),))
penalty("384-2-B","384(2)(b)","The offence may be prosecuted on summary conviction.",
    "an offence punishable on summary conviction",("The person commits an offence under subsection 384(1).",))
offence("391-1","391(1)","Knowingly obtaining, communicating or making available a trade secret by deceit, falsehood or other fraudulent means is an offence.",
    "by deceit, falsehood or other fraudulent means, knowingly obtains a trade secret or communicates or makes available a trade secret",(),(SECRET,))
offence("391-2","391(2)","Knowingly obtaining, communicating or making available a trade secret knowing it was obtained by an offence under subsection (1) is an offence.",
    "knowingly obtains a trade secret or communicates or makes available a trade secret knowing that it was obtained by the commission of an offence under subsection (1)",(),(SECRET,))
penalty("391-3-A","391(3)(a)","Indictable offence with imprisonment up to 14 years.",
    "an indictable offence and is liable to imprisonment for a term not exceeding 14 years",
    ("An offence under subsection 391(1) or (2) is established.",),(("maximumImprisonmentYears",14,1),))
penalty("391-3-B","391(3)(b)","The offence may be prosecuted on summary conviction.",
    "an offence punishable on summary conviction",("An offence under subsection 391(1) or (2) is established.",))
add("391-4","391(4)","exemption","the person",
    "No offence under subsection (1) or (2) occurs if the trade secret was obtained by independent development or by reason only of reverse engineering.",
    "no person commits an offence under subsection (1) or (2) if the trade secret was obtained by independent development or by reason only of reverse engineering",
    ("The trade secret was obtained by independent development or solely by reverse engineering.",),(SECRET,),
    (("forGreaterCertainty","391(1) or (2)","For greater certainty"),))
add("391-5","391(5)","definition","the Act",
    "For section 391, a trade secret is information meeting all three conditions in paragraphs (a) to (c).",
    "For the purpose of this section, trade secret means any information that")
for suffix,statement,quote in [
    ("A","The information is not generally known in the trade or business that uses or may use it.","is not generally known in the trade or business that uses or may use that information"),
    ("B","The information has economic value from not being generally known.","has economic value from not being generally known"),
    ("C","The information is subject to reasonable efforts in the circumstances to maintain secrecy.","is the subject of efforts that are reasonable under the circumstances to maintain its secrecy")]:
    add("391-5-"+suffix,"391(5)("+suffix.lower()+")","definition","the Act",statement,quote)

# Every paragraph is a component of its local definition.
for suffix,statement,quote in [
    ("A","The information has not been generally disclosed.","has not been generally disclosed"),
    ("B","The information could reasonably be expected to significantly affect the market price or value of a security of the issuer.","could reasonably be expected to significantly affect the market price or value of a security of the issuer")]:
    add("382.1-4-"+suffix,"382.1(4)("+suffix.lower()+")","definition","the Act",statement,quote)

# Shared subsection text carries these references on each associated record.
for r in DATA:
    if r["id"] in ("CC-382.1-1-PENALTY", "CC-382.1-2-EX"):
        r["defLinks"].append(INFO)
    if r["id"] == "CC-383-2":
        r["statement"] += " The applicationGate kind records the evidentiary burden convention; it does not create a substantive offence."
    if r["id"] == "CC-382.1-4-A":
        r["statement"] += " French refers to information not previously disclosed; reserve outcomes turning on the difference from general disclosure."
    if r["id"] == "CC-391-4":
        r["defLinks"].append(PERSON)
        r["overrides"] = [dict(kind="forGreaterCertainty", target=t, targetEncoded=False,
            words="For greater certainty", note="Independent development or reverse engineering alone limits these offences." if t == "391(1)" else "")
            for t in ("391(1)", "391(2)")]
    if r["id"] == "CC-382.1-1-PENALTY":
        r["quote"] = "guilty of an indictable offence and liable to imprisonment for a term of not more than 10 years or is guilty of an offence punishable on summary conviction"
    if r["id"] == "CC-383-1-PENALTY":
        r["quote"] = "guilty of an indictable offence and liable to imprisonment for a term of not more than five years or is guilty of an offence punishable on summary conviction"
    if r["id"] == "CC-382.1-2-EX":
        r["defLinks"].append(PERSON)
        r["statement"] += " English refers to the course of business and French to the person's professional activities. Reserve outcomes turning on the difference."
    if r["id"] == "CC-382.1-2":
        r["statement"] += " English describes knowledge of a risk; French uses vraisemblablement for the recipient's use or onward communication. Reserve outcomes turning on that difference."
    if r["id"] == "CC-382.1-4":
        r["statement"] += " English says not generally disclosed; French says not previously disclosed. Reserve outcomes turning on the difference."
    if r["id"] == "CC-383-1-PENALTY":
        r["overrides"].append(dict(kind="exception", target="383", targetEncoded=False,
            words="This section does not apply if a broker", note="Section-wide broker delivery exception repeated for the full subsection accounting packet; the separate exemption rule states its effect."))

def main():
    import importlib.util
    for rel,want in {
        "eng/acts/C-46.xml":"acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518",
        "fra/lois/C-46.xml":"b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679",
    }.items():
        assert hashlib.sha256((ROOT/"src-data/laws-lois-xml"/rel).read_bytes()).hexdigest()==want
    from accounting import load_sections, packet_element
    sources={lang:load_sections(ROOT/"src-data/laws-lois-xml"/rel,set(SCOPE)) for lang,rel in
        [("en","eng/acts/C-46.xml"),("fr","fra/lois/C-46.xml")]}
    ids={r["id"] for r in DATA}; assert len(ids)==len(DATA)
    golden=json.loads((ROOT/"results"/f"{BLOCK}-golden.json").read_text())
    assert len(golden)>=3 and len({g["id"] for g in golden})==len(golden)
    for case in golden:
        assert case["facts"] and case["expected"] and set(case["rules"]) <= ids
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

def ls(s):
    return '"'+s.replace('\\','\\\\').replace('"','\\"')+'"'

def write_lean():
    imports=["import CaLaw.Rules","import CaLaw.Rules.CcAppealsSupremeCourt","import CaLaw.Rules.CcFraudSentencingOrders"]
    lines=[f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Claim #1779, parent #1671, statement stmt-464bad8c.",*imports,"",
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
    defs=["CcAppealsSupremeCourt.rule_CC_2_PERSON.id","CcFraudSentencingOrders.rule_CC_379.id"]
    defs += [ident(r["id"])+".id" for r in DATA if r["kind"]=="definition"]
    lines += [f'def definitionIds : List String := [{", ".join(defs)}]',
        f'def sectionLabels : List String := [{", ".join(map(ls,SCOPE))}]',
        f'def rules : List Rule := [{", ".join(ident(r["id"]) for r in DATA)}]',
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "theorem market_penalty_kind : rule_CC_382_PENALTY.kind = .penalty := by decide",
        "theorem trade_secret_exemption : rule_CC_391_4.kind = .exemption := by decide",
        "theorem inside_information_definition : rule_CC_382_dot_1_4.kind = .definition := by decide",
        "theorem insider_trade_prohibition : rule_CC_382_dot_1_1_A.kind = .prohibition := by decide",
        "theorem tipping_exception : rule_CC_382_dot_1_2_EX.kind = .exemption := by decide",
        "theorem tipping_exception_edge : edgeExists rules \"CC-382.1-2-EX\" \"382.1(2)\" .exception = true := by decide",
        "theorem broker_delivery_exception : rule_CC_383_EX.kind = .exemption := by decide",
        "theorem broker_burden : rule_CC_383_2.kind = .applicationGate := by decide",
        "theorem broker_offence : rule_CC_384_1.kind = .prohibition := by decide",
        "theorem trade_secret_prior_knowledge : rule_CC_391_2.kind = .prohibition := by decide",
        f"end CaLaw.Rules.{MODULE}",""]
    (ROOT/"CaLaw/Rules"/f"{MODULE}.lean").write_text("\n".join(lines))

if __name__=="__main__": main()
