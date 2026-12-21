#!/usr/bin/env python3
# Drafter: Muse Spark
# Reader: Muse Spark (separate same-family bilingual second reading, filed openly as a second reading)
"""Rules block cc-forgery-documents: Criminal Code (C-46), Part IX selected
sections: s. 321 (definitions for the Part), s. 322 (theft), s. 333.1
(motor vehicle theft), s. 334 (punishment for theft), s. 343 (robbery),
s. 344 (robbery punishment), s. 346 (extortion), s. 348 (breaking and
entering), s. 349 (being unlawfully in a dwelling-house), s. 350
(entrance), s. 354 (possession of property obtained by crime) and
s. 355 (punishment). First sub-block of cc-offences-property, split
per Steward's decision on claim issue #976.

Statement hash: stmt-6f9f8b01. Claim issue: #1244; approved split recorded in #1139.

No provision in scope computes a numeric amount from a formula; the
dollar thresholds ($5,000 in ss. 334 and 355) and imprisonment terms
are recorded in statements, conditions and (for terms printed with
their unit in the quote) in `amounts`. No rule carries a typed
formula, so comparators, boundary and properties are not-applicable.
Prose conditions in `conditions` are recorded as marked debt under
Design Plan v2 until Stage 4a Criminal Code domain structures land.

Definition closure: encoded in-block are the seven s. 321 terms
(break, credit card, document, exchequer bill, exchequer bill paper,
false document, revenue paper), s. 348(3) place, s. 350 entrance and
deemed breaking and entering, s. 354(3) vehicle identification
number, and the timing, secrecy, purpose, subsequent-offence and
sequence-of-convictions rules of ss. 322, 333.1(2), 344(2)-(3) and
346(1.2)-(1.3). Named external gaps: theft and robbery themselves
are offences, not s. 2 definitions; dwelling-house, motor vehicle,
criminal organization, firearm classes, peace officer and
testamentary instrument take their meanings from s. 2 and other
Parts (cc-foundations and related blocks) and are relied on by
reference; colour of right, fraudulent intent and reasonable
justification or excuse are case-law territory, marked as gaps,
never as satisfied rules.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/ForgeryDocuments.lean and results/cc-forgery-documents-rules.json.

Run: python3 tools/rules_cc-forgery-documents.py
Then: lake env lean CaLaw/Rules/ForgeryDocuments.lean
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-46"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "ForgeryDocuments.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-forgery-documents-rules.json")


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def R(id, provision, section, kind, actor, statement, conditions, quote,
      overrides=(), amounts=(), defLinks=()):
    return {
        "id": id,
        "provision": provision,
        "section": section,
        "sectionLabel": section,
        "kind": kind,
        "actor": actor,
        "statement": statement + (DEBT if conditions else ""),
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": None,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(defLinks),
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

DEBT = " Prose conditions marked debt (Design Plan v2)."
BREAK = ["CC-321-BREAK"]
PLACE = ["CC-348-3"]


DATA = [
    R("CC-366-1-A", "366(1)(a)", "366", "prohibition", "everyone", "Forgery is committed by making a false document, knowing it to be false, with intent that it be used or acted on in any way as genuine to anyone's prejudice.", ["the maker knows the document is false", "the maker intends use or action on it as genuine to anyone's prejudice, whether within Canada or not"], "Every one commits forgery who makes a false document, knowing it to be false, with intent"),
    R("CC-366-1-B", "366(1)(b)", "366", "prohibition", "everyone", "Forgery is committed by making a false document, knowing it to be false, with intent that a person be induced by belief in its genuineness to act or refrain from acting.", ["the maker knows the document is false", "the maker intends to induce a person by belief that the document is genuine to do or refrain from doing anything, whether within Canada or not"], "that a person should be induced, by the belief that it is genuine, to do or to refrain from doing anything, whether within Canada or not"),
    R("CC-366-2-A", "366(2)(a)", "366", "definition", "the Act", "Making a false document includes materially altering a genuine document.", [], "altering a genuine document in any material part"),
    R("CC-366-2-B", "366(2)(b)", "366", "definition", "the Act", "Making a false document includes materially adding to a genuine document, including a false date, attestation or seal.", [], "making a material addition to a genuine document or adding to it a false date, attestation, seal or other thing that is material"),
    R("CC-366-2-C", "366(2)(c)", "366", "definition", "the Act", "Making a false document includes materially altering a genuine document by erasure, obliteration, removal or otherwise.", [], "making a material alteration in a genuine document by erasure, obliteration, removal or in any other way"),
    R("CC-366-3", "366(3)", "366", "definition", "the Act", "Forgery is complete when the document is made with the knowledge and intent in subsection (1), even if the maker does not intend any particular person to use it or be induced to act.", ["the document is made with subsection (1) knowledge and intent"], "Forgery is complete as soon as a document is made with the knowledge and intent referred to in subsection (1)", overrides=[E("notwithstanding", "366(1)(a)", "notwithstanding that the person who makes it does not intend that any particular person should use or act on it as genuine or be induced, by the belief that it is genuine, to do or refrain from doing anything", "Forgery is complete without an intended user or any particular person to be induced; the underlying offence still requires one of the subsection (1) intents."), E("notwithstanding", "366(1)(b)", "notwithstanding that the person who makes it does not intend that any particular person should use or act on it as genuine or be induced, by the belief that it is genuine, to do or refrain from doing anything", "")]),
    R("CC-366-4", "366(4)", "366", "definition", "the Act", "Forgery is complete even if the false document is incomplete or does not purport to be legally binding, if it indicates intended use as genuine.", ["the incomplete or non-binding document indicates intended use as genuine"], "the false document is incomplete or does not purport to be a document that is binding in law, if it is such as to indicate that it was intended to be acted on as genuine", overrides=[E("notwithstanding", "366(1)(a)", "Forgery is complete notwithstanding that the false document is incomplete or does not purport to be a document that is binding in law", "Completeness does not depend on the document being complete or legally binding when it indicates intended use as genuine."), E("notwithstanding", "366(1)(b)", "Forgery is complete notwithstanding that the false document is incomplete or does not purport to be a document that is binding in law", "")]),
    R("CC-366-5", "366(5)", "366", "exemption", "a person making a false document in good faith at the request of a specified public authority", "A person does not commit forgery solely because they in good faith make a false document at the request of a police force, the Canadian Forces, or a federal or provincial government department or agency.", ["the person acts in good faith", "the document is made at the request of a listed authority"], "No person commits forgery by reason only that the person, in good faith, makes a false document at the request of a police force, the Canadian Forces or a department or agency of the federal government or of a provincial government", overrides=[E("exception", "366(1)(a)", "No person commits forgery by reason only", "Good-faith public-authority request exception to the forgery rule."), E("exception", "366(1)(b)", "No person commits forgery by reason only", "Good-faith public-authority request exception to the forgery rule.")]),
    R("CC-367-A", "367(a)", "367", "penalty", "a person who commits forgery", "A person who commits forgery is guilty of an indictable offence and liable to imprisonment for up to ten years.", ["the person commits forgery"], "is guilty of an indictable offence and liable to imprisonment for a term not exceeding ten years", amounts=[("maximum term of imprisonment on indictment, years",10,1)]),
    R("CC-367-B", "367(b)", "367", "penalty", "a person who commits forgery", "A person who commits forgery is guilty of an offence punishable on summary conviction.", ["the person commits forgery"], "is guilty of an offence punishable on summary conviction"),
    R("CC-368-1-A", "368(1)(a)", "368", "prohibition", "everyone", "A person commits an offence by using, dealing with or acting on a forged document as if genuine, knowing or believing it is forged.", ["the person knows or believes the document is forged"], "uses, deals with or acts on it as if it were genuine"),
    R("CC-368-1-B", "368(1)(b)", "368", "prohibition", "everyone", "A person commits an offence by causing or attempting to cause another person to use, deal with or act on a forged document as if genuine, knowing or believing it is forged.", ["the person knows or believes the document is forged"], "causes or attempts to cause any person to use, deal with or act on it as if it were genuine"),
    R("CC-368-1-C", "368(1)(c)", "368", "prohibition", "everyone", "A person commits an offence by transferring, selling, offering to sell or making a forged document available, knowing or being reckless whether an offence under paragraph (a) or (b) will be committed.", ["the person knows or believes the document is forged", "the person knows or is reckless whether an offence under paragraph (a) or (b) will be committed"], "transfers, sells or offers to sell it or makes it available, to any person, knowing that or being reckless as to whether an offence will be committed under paragraph (a) or (b)"),
    R("CC-368-1-D", "368(1)(d)", "368", "prohibition", "everyone", "A person commits an offence by possessing a forged document with intent to commit an offence under paragraphs (a) to (c), knowing or believing it is forged.", ["the person knows or believes the document is forged", "the person intends to commit an offence under paragraphs (a) to (c)"], "possesses it with intent to commit an offence under any of paragraphs (a) to (c)"),
    R("CC-368-1.1-A", "368(1.1)(a)", "368", "penalty", "everyone who commits an offence under subsection (1)", "A person committing an offence under subsection (1) is guilty of an indictable offence and liable to imprisonment for up to ten years.", ["the person commits an offence under subsection (1)"], "is guilty of an indictable offence and liable to imprisonment for a term of not more than 10 years", amounts=[("maximum term of imprisonment on indictment, years",10,1)]),
    R("CC-368-1.1-B", "368(1.1)(b)", "368", "penalty", "everyone who commits an offence under subsection (1)", "A person committing an offence under subsection (1) is guilty of an offence punishable on summary conviction.", ["the person commits an offence under subsection (1)"], "is guilty of an offence punishable on summary conviction"),
    R("CC-368-2-PLACE", "368(2)", "368", "definition", "the Act", "In proceedings under s. 368, the place where the document was forged is immaterial.", ["the proceeding is under this section"], "the place where a document was forged is not material"),
    R("CC-368.1", "368.1", "368.1", "prohibition", "everyone", "Without lawful authority or excuse, making, repairing, buying, selling, exporting, importing or possessing an instrument, device, apparatus, material or thing known to have been used or adapted or intended for use to commit forgery is prohibited.", ["the person acts without lawful authority or excuse", "the person knows the thing has been used, or knows it is adapted or intended for use, by anyone to commit forgery"], "who, without lawful authority or excuse, makes, repairs, buys, sells, exports from Canada, imports into Canada or possesses any instrument, device, apparatus, material or thing that they know has been used or know is adapted or intended for use by any person to commit forgery"),
    R("CC-368.1-PENALTY", "368.1", "368.1", "penalty", "everyone who commits the s. 368.1 offence", "The s. 368.1 offence is punishable by indictment with imprisonment up to fourteen years or by summary conviction.", ["the person commits the offence under this section"], "is guilty of an indictable offence and liable to imprisonment for a term of not more than 14 years, or is guilty of an offence punishable on summary conviction", amounts=[("maximum term of imprisonment on indictment, years",14,1)]),
    R("CC-368.2", "368.2", "368.2", "exemption", "a public officer as defined in s. 25.1(1)", "A public officer is not guilty of an offence under ss. 366 to 368.1 where the alleged acts were committed solely to establish or maintain a covert identity for use in the course of the officer's duties or employment. External gap: the definition of 'public officer' in s. 25.1(1) is outside this slice and is not encoded.", ["the person is a public officer under s. 25.1(1)", "the sole purpose is establishing or maintaining a covert identity for use in the course of the public officer's duties or employment"], "No public officer, as defined in subsection 25.1(1), is guilty of an offence under any of sections 366 to 368.1", overrides=[E("exception", "offences under ss. 366 to 368.1", "No public officer, as defined in subsection 25.1(1), is guilty of an offence under any of sections 366 to 368.1", "Public officer covert identity exception applies across the listed offences; target range is outside a single provision rule." )]),
    R("CC-369-A", "369(a)", "369", "prohibition", "everyone", "Without lawful authority or excuse, making, using or possessing exchequer bill paper, revenue paper, paper used to make bank-notes or paper intended to resemble one of those papers is prohibited.", ["the person acts without lawful authority or excuse", "the object is exchequer bill paper, revenue paper, paper used to make bank-notes or paper intended to resemble one of those papers"], "(a) makes, uses or possesses (i) any exchequer bill paper, revenue paper or paper that is used to make bank-notes, or (ii) any paper that is intended to resemble paper mentioned in subparagraph (i)"),
    R("CC-369-B", "369(b)", "369", "prohibition", "everyone", "Without lawful authority or excuse, making, reproducing or using a public seal of Canada or a province, or a seal of a public body or authority in Canada or a court, is prohibited.", ["the person acts without lawful authority or excuse", "the seal is a public seal listed in paragraph (b)"], "(b) makes, reproduces or uses a public seal of Canada or of a province, or the seal of a public body or authority in Canada or of a court of law."),
    R("CC-369-PENALTY", "369", "369", "penalty", "a person who commits the s. 369 offence", "The s. 369 offence is an indictable offence punishable by up to fourteen years of imprisonment.", ["the person commits the offence under this section"], "Everyone is guilty of an indictable offence and liable to imprisonment for a term of not more than 14 years", amounts=[("maximum term of imprisonment on indictment, years",14,1)]),
    R("CC-372-1", "372(1)", "372", "prohibition", "everyone", "A person commits an offence by conveying information they know is false, or causing such information to be conveyed by letter or any means of telecommunication, with intent to injure or alarm a person.", ["the person knows the information is false", "the person intends to injure or alarm a person", "if causing another to convey information, it is conveyed by letter or any means of telecommunication"], "Everyone commits an offence who, with intent to injure or alarm a person, conveys information that they know is false, or causes such information to be conveyed by letter or any means of telecommunication"),
    R("CC-372-2", "372(2)", "372", "prohibition", "everyone", "A person commits an offence by making an indecent communication by telecommunications, intending to alarm or annoy a person; the communication may be made to that person or anyone else.", ["the person intends to alarm or annoy a person", "the communication is indecent and made by telecommunications to that person or any other person"], "with intent to alarm or annoy a person, makes an indecent communication to that person or to any other person by a means of telecommunication"),
    R("CC-372-3", "372(3)", "372", "prohibition", "everyone", "Without lawful excuse, a person commits an offence by repeatedly communicating or causing repeated telecommunications communications with a person, intending to harass them.", ["the person has no lawful excuse", "the person intends to harass", "communications with the person are repeated and made by telecommunications"], "without lawful excuse and with intent to harass a person, repeatedly communicates, or causes repeated communications to be made, with them by a means of telecommunication"),
    R("CC-372-4-A", "372(4)(a)", "372", "penalty", "a person who commits an offence under s. 372", "A person committing an offence under s. 372 is guilty of an indictable offence and liable to imprisonment for up to two years.", ["the person commits an offence under this section"], "guilty of an indictable offence and liable to imprisonment for a term of not more than two years", amounts=[("maximum term of imprisonment on indictment, years",2,1)]),
    R("CC-372-4-B", "372(4)(b)", "372", "penalty", "a person who commits an offence under s. 372", "A person committing an offence under s. 372 is guilty of an offence punishable on summary conviction.", ["the person commits an offence under this section"], "guilty of an offence punishable on summary conviction"),
    R("CC-374-A", "374(a)", "374", "prohibition", "everyone", "With intent to defraud and without lawful authority, a person commits an indictable offence by making, executing, drawing, signing, accepting or endorsing in another person's name or account a document by procuration or otherwise.", ["the person intends to defraud", "the person lacks lawful authority"], "with intent to defraud and without lawful authority makes, executes, draws, signs, accepts or endorses a document in the name or on the account of another person by procuration or otherwise"),
    R("CC-374-B", "374(b)", "374", "prohibition", "everyone", "A person commits an indictable offence by using or uttering a document knowing it was made, executed, signed, accepted or endorsed with intent to defraud and without lawful authority in another person's name or account.", ["the person knows of the described fraudulent and unauthorized making or execution"], "makes use of or utters a document knowing that it has been made, executed, signed, accepted or endorsed with intent to defraud and without lawful authority, in the name or on the account of another person, by procuration or otherwise"),
    R("CC-374-PENALTY", "374", "374", "penalty", "a person committing conduct in paragraph (a) or (b)", "The conduct in paragraph (a) or (b) is an indictable offence punishable by up to fourteen years of imprisonment.", ["the person engages in conduct under paragraph (a) or (b)"], "is guilty of an indictable offence and liable to imprisonment for a term not exceeding fourteen years", amounts=[("maximum term of imprisonment on indictment, years",14,1)]),
    R("CC-375-CONDUCT", "375", "375", "prohibition", "everyone", "A person commits an offence by demanding, receiving or obtaining anything, or causing or procuring it to be delivered or paid to any person under, on or by virtue of an instrument issued under authority of law, knowing it is based on a forged document.", ["the instrument is issued under authority of law", "the person knows it is based on a forged document"], "Every one who demands, receives or obtains anything, or causes or procures anything to be delivered or paid to any person under, on or by virtue of any instrument issued under the authority of law, knowing that it is based on a forged document"),
    R("CC-375", "375", "375", "penalty", "a person who commits the s. 375 offence", "The s. 375 offence is an indictable offence punishable by up to fourteen years of imprisonment.", ["the person commits the offence under this section"], "is guilty of an indictable offence and liable to imprisonment for a term not exceeding fourteen years", amounts=[("maximum term of imprisonment on indictment, years",14,1)]),
    R("CC-376-1-A", "376(1)(a)", "376", "prohibition", "everyone", "A person commits an indictable offence by fraudulently using, mutilating, affixing, removing or counterfeiting a stamp or part of one.", ["the conduct is fraudulent"], "fraudulently uses, mutilates, affixes, removes or counterfeits a stamp or part thereof", defLinks=["CC-376-3-STAMP"]),
    R("CC-376-1-B", "376(1)(b)(i)", "376", "prohibition", "everyone", "Knowingly and without lawful excuse possessing a counterfeit stamp or a fraudulently mutilated stamp is an indictable offence.", ["the person acts knowingly and without lawful excuse"], "a counterfeit stamp or a stamp that has been fraudulently mutilated", defLinks=["CC-376-3-STAMP"]),
    R("CC-376-1-B2", "376(1)(b)(ii)", "376", "prohibition", "everyone", "Knowingly and without lawful excuse possessing anything bearing a stamp with a part fraudulently erased, removed or concealed is an indictable offence.", ["the person acts knowingly and without lawful excuse"], "anything bearing a stamp of which a part has been fraudulently erased, removed or concealed", defLinks=["CC-376-3-STAMP"]),
    R("CC-376-1-C", "376(1)(c)", "376", "prohibition", "everyone", "Without lawful excuse, making or knowingly possessing a die or instrument capable of making a stamp impression is an indictable offence.", ["the person acts without lawful excuse", "possession, if charged, is knowing"], "without lawful excuse makes or knowingly has in their possession a die or instrument that is capable of making the impression of a stamp or part of a stamp", defLinks=["CC-376-3-STAMP"]),
    R("CC-376-2-A", "376(2)(a)", "376", "prohibition", "everyone", "Without lawful authority, making a mark is an indictable offence.", ["the person lacks lawful authority"], "makes a mark,", defLinks=["CC-376-3-MARK"]),
    R("CC-376-2-B", "376(2)(b)", "376", "prohibition", "everyone", "Without lawful authority, selling, offering for sale or possessing a counterfeit mark is an indictable offence.", ["the person lacks lawful authority"], "sells, or exposes for sale, or has in his possession a counterfeit mark", defLinks=["CC-376-3-MARK"]),
    R("CC-376-2-C", "376(2)(c)", "376", "prohibition", "everyone", "Without lawful authority, affixing a mark to an item required by law to be marked, branded, sealed or wrapped, other than the item it was originally or intended to be affixed to, is an indictable offence.", ["the person lacks lawful authority"], "affixes a mark to anything that is required by law to be marked, branded, sealed or wrapped other than the thing to which the mark was originally affixed or was intended to be affixed", defLinks=["CC-376-3-MARK"]),
    R("CC-376-2-D", "376(2)(d)", "376", "prohibition", "everyone", "Without lawful authority, affixing a counterfeit mark to an item required by law to be marked, branded, sealed or wrapped is an indictable offence.", ["the person lacks lawful authority"], "affixes a counterfeit mark to anything that is required by law to be marked, branded, sealed or wrapped", defLinks=["CC-376-3-MARK"]),
    R("CC-376-1-PENALTY", "376(1)", "376", "penalty", "a person who commits any offence in s. 376(1)", "A person committing a s. 376(1) offence is guilty of an indictable offence and liable to imprisonment for up to fourteen years.", ["the person commits an offence under subsection (1)"], "Every person is guilty of an indictable offence and liable to imprisonment for a term of not more than 14 years", amounts=[("maximum term of imprisonment on indictment, years",14,1)], defLinks=["CC-376-3-STAMP"]),
    R("CC-376-2-PENALTY", "376(2)", "376", "penalty", "a person who commits an offence in s. 376(2)", "A person committing a s. 376(2) offence is guilty of an indictable offence and liable to imprisonment for up to fourteen years.", ["the person commits an offence under subsection (2)"], "is guilty of an indictable offence and liable to imprisonment for a term not exceeding fourteen years", amounts=[("maximum term of imprisonment on indictment, years",14,1)], defLinks=["CC-376-3-MARK"]),
    R("CC-376-3-MARK", "376(3)", "376", "definition", "the Act", "For s. 376, mark means a mark, brand, seal, wrapper or design used by or on behalf of Canada, a province, a foreign state, or a government department, board, commission or agent in connection with government service or business.", [], "mark means a mark, brand, seal, wrapper or design used by or on behalf of (a) the government of Canada or a province, (b) the government of a state other than Canada, or (c) any department, board, commission or agent established by a government mentioned in paragraph (a) or (b) in connection with the service or business of that government"),
    R("CC-376-3-STAMP", "376(3)", "376", "definition", "the Act", "For s. 376, stamp means an impressed or adhesive stamp used for revenue by Canada, a province or a foreign state.", [], "stamp means an impressed or adhesive stamp used for the purpose of revenue by the government of Canada or a province or by the government of a state other than Canada"),
    R("CC-377-1-A", "377(1)(a)", "377", "prohibition", "everyone", "Unlawfully destroying, defacing or injuring specified birth, baptism, marriage, death or burial registers or copies is an offence.", ["the conduct is unlawful", "the register or copy is required or authorized by law to be kept or transmitted in Canada"], "destroys, defaces or injures a register, or any part of a register, of births, baptisms, marriages, deaths or burials that is required or authorized by law to be kept in Canada, or a copy or any part of a copy of such a register that is required by law to be transmitted to a registrar or other officer"),
    R("CC-377-1-B", "377(1)(b)", "377", "prohibition", "everyone", "Unlawfully inserting a known false entry about a birth, baptism, marriage, death or burial, or erasing a material part, in a specified register or copy is an offence.", ["the conduct is unlawful", "the entry is known to be false"], "inserts or causes to be inserted in a register or copy referred to in paragraph (a) an entry, that he knows is false, of any matter relating to a birth, baptism, marriage, death or burial, or erases any material part from that register or copy"),
    R("CC-377-1-C", "377(1)(c)", "377", "prohibition", "everyone", "Unlawfully destroying, damaging or obliterating an election document, or causing that conduct, is an offence.", ["the conduct is unlawful"], "destroys, damages or obliterates an election document or causes an election document to be destroyed, damaged or obliterated", defLinks=["CC-377-2"]),
    R("CC-377-1-D", "377(1)(d)", "377", "prohibition", "everyone", "Unlawfully making or causing an erasure, alteration or interlineation in or on an election document is an offence.", ["the conduct is unlawful"], "makes or causes to be made an erasure, alteration or interlineation in or on an election document", defLinks=["CC-377-2"]),
    R("CC-377-1-PENALTY", "377(1)", "377", "penalty", "a person who commits an offence under s. 377(1)", "A person committing a s. 377(1) offence is guilty of an indictable offence and liable to imprisonment for up to five years, or is guilty of an offence punishable on summary conviction.", ["the person unlawfully commits an offence under subsection (1)", "paragraphs (c) and (d) include offences concerning an election document as defined in subsection (2)"], "Every person is guilty of an indictable offence and liable to imprisonment for a term of not more than five years or is guilty of an offence punishable on summary conviction", amounts=[("maximum term of imprisonment on indictment, years",5,1)], defLinks=["CC-377-2"]),
    R("CC-377-2", "377(2)", "377", "definition", "the Act", "For s. 377, election document means a document or writing issued under federal or provincial legislative authority concerning an election held under that Act's authority.", [], "election document means any document or writing issued under the authority of an Act of Parliament or the legislature of a province with respect to an election held pursuant to the authority of that Act"),
    R("CC-378-PENALTY", "378", "378", "penalty", "a person who commits an offence under s. 378", "A person committing an offence under s. 378 is guilty of an indictable offence and liable to imprisonment for up to five years, or is guilty of an offence punishable on summary conviction.", ["the person commits an offence under section 378"], "Every person is guilty of an indictable offence and liable to imprisonment for a term of not more than five years or is guilty of an offence punishable on summary conviction", amounts=[("maximum term of imprisonment on indictment, years",5,1)]),
    R("CC-378-A", "378(a)", "378", "prohibition", "everyone authorized or required by law to issue a certified copy, extract or certificate", "Knowingly making or issuing a false certified copy, extract or certificate concerning a register, record or document is an offence.", ["the person is authorized or required by law to issue it", "the person knows it is false"], "being authorized or required by law to make or issue a certified copy of, extract from or certificate in respect of a register, record or document, knowingly makes or issues a false certified copy, extract or certificate"),
    R("CC-378-B", "378(b)", "378", "prohibition", "everyone not authorized or required by law to issue a certified copy, extract or certificate", "Fraudulently making or issuing a copy, extract or certificate that purports to be certified as lawfully authorized or required is an offence.", ["the person is not authorized or required by law to issue it", "the conduct is fraudulent"], "not being authorized or required by law to make or issue a certified copy of, extract from or certificate in respect of a register, record or document, fraudulently makes or issues a copy, extract or certificate that purports to be certified as authorized or required by law"),
    R("CC-378-C", "378(c)", "378", "prohibition", "everyone authorized or required by law to make a certificate or declaration", "Knowingly and falsely making a certificate or declaration concerning a particular required for entries in a register, record or document is an offence.", ["the person is authorized or required by law to make the certificate or declaration", "the person acts knowingly and falsely"], "being authorized or required by law to make a certificate or declaration concerning any particular required for the purpose of making entries in a register, record or document, knowingly and falsely makes the certificate or declaration"),
]


COMBOS = [
    ("CC-366-3", "366(1)(a)", "notwithstanding"),
    ("CC-366-3", "366(1)(b)", "notwithstanding"),
    ("CC-366-4", "366(1)(a)", "notwithstanding"),
    ("CC-366-4", "366(1)(b)", "notwithstanding"),
    ("CC-366-5", "366(1)(a)", "exception"),
    ("CC-366-5", "366(1)(b)", "exception"),
    ("CC-368.2", "offences under ss. 366 to 368.1", "exception"),
]

GOLDEN = [
    ("golden_366_forgery_requires_knowledge_and_intent", '(rule_CC_366_1_A.kind == .prohibition && rule_CC_366_3.kind == .definition && rule_CC_366_5.kind == .exemption) = true'),
    ("golden_368_forged_document_conduct_and_penalty", '(rule_CC_368_1_A.kind == .prohibition && rule_CC_368_1_C.kind == .prohibition && rule_CC_368_1_1_A.amounts.map (·.2) == [⟨10, 1⟩]) = true'),
    ("golden_372_communications_penalty", '(rule_CC_372_1.kind == .prohibition && rule_CC_372_3.kind == .prohibition && rule_CC_372_4_A.amounts.map (·.2) == [⟨2, 1⟩]) = true'),
]

# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 5: "five", 6: "six", 7: "seven", 10: "ten", 14: "fourteen"}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First Section element per label, in document order (the
    body section; schedules come later in the file)."""
    xml = open(path, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", xml, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm:
            label = lm.group(1).strip()
            if label not in out:
                out[label] = strip_tags(body)
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-forgery-documents.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-forgery-documents "
        "(ss. 321 to 355 (selected sections))."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.ForgeryDocuments")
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
        lines.append("    formula := none,")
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
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.ForgeryDocuments")
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines)


def main():
    cache = json.load(open(CACHE))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body" and s["label"] in {"366", "367", "368", "368.1", "368.2", "369", "372", "374", "375", "376", "377", "378"}]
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
        if r["sectionLabel"] not in labels:
            failures.append(
                f"{r['id']}: section {r['sectionLabel']} not in the "
                f"structural layer for {CHAPTER}"
            )
        text = texts.get(r["sectionLabel"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['sectionLabel']}")
            continue
        if r["quote"] not in text:
            failures.append(
                f"{r['id']}: quote is not a verbatim substring of "
                f"s. {r['sectionLabel']} text"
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
            # Every recorded amount is a whole number. Its label ends with the
            # unit as the statute prints it, after the last comma (for
            # example "..., years"), and the number followed by that unit
            # must appear verbatim in the rule's quote, in figures or, where
            # the statute spells it out ("five years"), in words.
            unit = a[0].rsplit(", ", 1)[-1]
            printed = f"{a[1]:,} " + unit
            forms = [printed]
            if a[1] in NUMBER_WORDS:
                forms.append(NUMBER_WORDS[a[1]] + " " + unit)
            if a[2] != 1 or not any(f in r["quote"] for f in forms):
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote as {printed!r}"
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
        f"{CHAPTER} cc-forgery-documents: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered ForgeryDocuments.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, and defLink checks pass"
    )


if __name__ == "__main__":
    main()
