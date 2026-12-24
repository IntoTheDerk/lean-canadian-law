# Proposal: register Kamloops, B.C. municipal rules

Status: proposed, awaiting approval. Nothing in this file registers a task, creates a claim or grants a receipt.

## Problem

No B.C. municipality other than Vancouver has municipal rule tasks. Kamloops has no entry in the site task data (`data/building.json` in lean-canadian-law-site), in docs/claim-catalog.json or in docs/regional-sources.json. Contributors cannot claim Kamloops work, because the claim gate only routes registered tasks. Kamloops also differs from Vancouver in a way the model should show. The B.C. Building Code applies directly, and the City has no charter code of its own. A Kamloops task tests the "separate local authority" part of the `bc-building-code-2024` brief for an ordinary B.C. municipality.

## Proposed shape

Follow the Calgary pattern for layers 2 and 3: a building authority task, then a land use task that depends on it. At layer 4, add the same three extras Vancouver has: trees, heritage and energy steps. Each has a Kamloops counterpart.

| ID | Layer | Source | Requires |
| --- | --- | --- | --- |
| `kam-building-regulations-11-84` | 2 | City of Kamloops Building Regulations Bylaw No. 11-84, 2025 | the two NBC tasks, `bc-building-code-2024` |
| `kam-zoning-55` | 3 | City of Kamloops Zoning Bylaw No. 55 (consolidated) | the above, plus `kam-building-regulations-11-84` |
| `kam-trees-50-1` | 4 | City of Kamloops Tree Protection Bylaw No. 50-1 | the above, plus `kam-zoning-55` |
| `kam-heritage` | 4 | Kamloops Heritage Register and Heritage Commission Bylaw No. 1-39, 1997 | the above, plus `kam-zoning-55` |
| `kam-energy-step` | 4 | BC Energy Step Code levels adopted by the City of Kamloops | the above, plus `kam-zoning-55` |

Source facts, as checked on Dec 23, 2026. Each Text review must confirm them against the City's own consolidation:

- Zoning Bylaw No. 55 had first and second readings on Aug 31, 2021 and a public hearing and third reading on Sep 28, 2021. It received Ministry of Transportation and Infrastructure approval on Oct 19, 2021 and was adopted on Nov 2, 2021. The City publishes a consolidation divided into Divisions 1 to 12 and a list of amendments at https://kamloops.civicweb.net/filepro/documents/139001/. It has been amended since, including for the 2023 provincial small-scale multi-unit housing legislation.
- Building Regulations Bylaw No. 11-84, 2025 replaces Building Bylaw No. 11-80, 2006. The City states that it took effect on Apr 1, 2025. The adoption date and any later amendments still need to be confirmed from the signed bylaw.
- Tree Protection Bylaw No. 50-1 regulates cutting and removing trees, permit fees, terms and conditions, and an owner's duty to remove a hazardous tree, according to the City's bylaw summary (https://kamloops.civicweb.net/document/8156). Its consolidation date has not been checked.
- Heritage: Council adopted the Kamloops Heritage Register by resolution in 2007. It lists 20 resources, each with a Statement of Significance. The City also names Heritage Commission Bylaw No. 1-39, 1997. The register is not a bylaw, and the Commission bylaw may mostly set up an advisory body. The Text review should confirm whether enough operative rules exist, including any designation bylaws and heritage revitalization agreements, before this task is drafted. If they do not, the task should be withdrawn rather than stretched.
- Energy steps: the City states that building permits applied for on or after Jan 1, 2022 must meet Step 3 for new Part 9 residential buildings and Step 2 for new Part 3 buildings. The City page does not name the bylaw that sets these levels, and it may predate the 2024 B.C. Building Code, in force Mar 10, 2025. The Text review must identify the instrument, which is probably Bylaw 11-84, and its current levels, including any Zero Carbon Step Code level.

Repository: the owner decides. Two options follow existing practice. The first is a new `lean-kamloops-law`, as Calgary has. The second is a shared `lean-british-columbia-municipal-law`, as Edmonton has with `lean-alberta-municipal-law`. The chosen name goes in docs/regional-sources.json when the repository exists.

Out of scope for now: every Kamloops bylaw outside the building chain. Municipal tasks today hang off the building code chain, and none of the other cities has a task for these bylaws. If the tasks above work well, a later proposal could add a non-building municipal track, using Kamloops as the first case. The City lists these common regulatory bylaws as candidates: Good Neighbour 49-1, Traffic 23-30, Animal Control 34-11, Dog Responsibility 34-42, Business Licence and Regulation 9-60, Fire Prevention and Public Safety 10-44, Sign Regulations 11-77, Parks Regulation 35-66, Earthwork Control 4-19, Subdivision and Development Control 4-33, Development Cost Charges 48-100, Waterworks 12-31, Solid Waste 40-67, and Municipal Ticket Information 43-15. The list also includes the Official Community Plan and development permit areas. Each would be sized separately under docs/block-sizing.md.

Order of work, once approved:

1. The owner registers both tasks in the site repo's `data/building.json` (with `building-cities.json` if a new city entry is needed) and creates or names the repository.
2. docs/claim-catalog.json is regenerated from that site revision. It is not hand-edited, and docs/regional-sources.json gains the repository.
3. Claims stay locked until `bc-building-code-2024` holds its receipts. After that, the normal Text, Rules, Logic and Meaning layers apply, with independent review.

## Worked example

Proposed site entries for `data/building.json`, in the shape of the Calgary entries:

```json
{"id": "kam-building-regulations-11-84", "city": "kamloops", "layer": 2,
 "title": "Kamloops building permit authority",
 "sourceDoc": "City of Kamloops Building Regulations Bylaw No. 11-84, 2025",
 "repo": "<owner's choice>", "holder": null, "state": "untouched",
 "brief": "Verify the current building regulations bylaw and its relationship to the BC Building Code. Confirm adoption, amendments and scope before lifting rules.",
 "scope": "municipal",
 "titleFr": "Autorité des permis de construire à Kamloops",
 "code": "11-84",
 "briefFr": "Vérifier le règlement actuel sur la construction et son lien avec le code du bâtiment de la C.-B. Confirmer l’adoption, les modifications et la portée.",
 "issuerUrl": "https://www.kamloops.ca/"}
{"id": "kam-zoning-55", "city": "kamloops", "layer": 3,
 "title": "Zone rules in Zoning Bylaw No. 55",
 "sourceDoc": "City of Kamloops Zoning Bylaw No. 55",
 "repo": "<owner's choice>", "holder": null, "state": "untouched",
 "brief": "Write the zone, height, and setback rules of Kamloops Zoning Bylaw No. 55 in Lean.",
 "scope": "municipal",
 "titleFr": "Zonage selon le règlement 55",
 "code": "55",
 "briefFr": "Modéliser les zones, les hauteurs et les retraits du règlement 55 à Kamloops.",
 "issuerUrl": "https://kamloops.civicweb.net/filepro/documents/139001/"}
{"id": "kam-trees-50-1", "city": "kamloops", "layer": 4,
 "title": "Tree protection rules in Bylaw No. 50-1",
 "sourceDoc": "City of Kamloops Tree Protection Bylaw No. 50-1",
 "repo": "<owner's choice>", "holder": null, "state": "untouched",
 "brief": "Write the Bylaw No. 50-1 tree cutting, removal permit and hazardous tree rules in Lean.",
 "scope": "municipal",
 "titleFr": "Protection des arbres du règlement 50-1",
 "code": "50-1",
 "briefFr": "Modéliser la coupe, les permis d’abattage et les arbres dangereux du règlement 50-1.",
 "issuerUrl": "https://kamloops.civicweb.net/document/8156"}
{"id": "kam-heritage", "city": "kamloops", "layer": 4,
 "title": "Heritage protection rules",
 "sourceDoc": "Kamloops Heritage Register and Heritage Commission Bylaw No. 1-39, 1997",
 "repo": "<owner's choice>", "holder": null, "state": "untouched",
 "brief": "Confirm which Kamloops heritage instruments carry operative rules, then write the register, designation and alteration rules in Lean.",
 "scope": "municipal",
 "titleFr": "Protection du patrimoine",
 "code": "KH",
 "briefFr": "Confirmer quels instruments patrimoniaux de Kamloops contiennent des règles, puis modéliser le registre, les désignations et les modifications.",
 "issuerUrl": "https://www.kamloops.ca/recreation-culture/culture-heritage/heritage-buildings"}
{"id": "kam-energy-step", "city": "kamloops", "layer": 4,
 "title": "Energy step requirements",
 "sourceDoc": "BC Energy Step Code levels adopted by the City of Kamloops",
 "repo": "<owner's choice>", "holder": null, "state": "untouched",
 "brief": "Identify the instrument that sets Kamloops' Step Code levels, then write the levels by building part and the dates each applies in Lean.",
 "scope": "municipal",
 "titleFr": "Efficacité énergétique",
 "code": "KÉ",
 "briefFr": "Identifier l’instrument qui fixe les paliers du Step Code à Kamloops, puis modéliser les paliers par partie du code et leurs dates d’application.",
 "issuerUrl": "https://www.kamloops.ca/our-community/environment-sustainability/energy-efficient-homes-buildings/bc-energy-step-code"}
```

The resulting entry in docs/claim-catalog.json after regeneration:

```json
"kam-zoning-55": {
  "draft": "untouched", "holder": null, "missing": false,
  "repo": "<owner's choice>",
  "requires": ["nbc-part9-spatial-separation", "nbc-part3-fire-protection",
               "bc-building-code-2024", "kam-building-regulations-11-84"],
  "review": true
}
```

A first Rules block under `kam-zoning-55` would be sized under docs/block-sizing.md at claim time. One candidate is a single residential zone's density, height and setback table, kept within the 12 section trigger.
