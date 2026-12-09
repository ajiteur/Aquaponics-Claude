# Species legal status by market (research report)

Thread "List banned fish and crops by market", 2026-12-08. Asked by Ajit: a list of banned fish and seeds for India and the EU first, used as a filter in decision-making, and a check of where African catfish can be grown legally. Plan B, approved by Ajit 2026-12-08. Candidates for Approval Batch 056.

Not legal advice. A real farm checks with the local authority before it buys fish or seed.

## Method

- Web search (standard and extended), then the web-fetch tool on each official text. The container proxy refused `dof.gov.in` and `greentribunal.gov.in` for `curl` (HTTP 403); the web-fetch tool read them.
- Every quote below came from a web-fetch answer that was asked for verbatim sentences. The PDFs themselves were not opened, so every truth has an "indirectness" downgrade where this matters.
- Statuses: banned, permit needed, conditions, allowed (no restriction found), unknown (not checked). "Allowed" for a native species means no ban was found, not that a legal text was read.

## Findings

### India

| Species | Status | Source | Read |
|---|---|---|---|
| African catfish (*Clarias gariepinus*, "Thai magur") | Banned (breeding and culture, all States and UTs) | Department of Fisheries reply affidavit to the NGT, O.A. 718/2024, 3 July 2025: letters of 19.12.1997, 10.01.2013, 20.02.2019; NGT O.A. 435/2018 | Web-fetch, letter numbers quoted |
| Nile tilapia | Conditions: register with the State Fisheries Department; monosex male or sterile only; seed from registered hatcheries; RAS/BFT register, max 150 fish/m³, floating feed; no direct link to natural waters | Guidelines for Responsible Farming of Tilapia in India, revised April 2020 (Department of Fisheries) | Web-fetch, quoted |
| Common carp | Allowed (no restriction found); in composite fish culture since 1957 | FAO/NACA lecture notes 1985 | Web-fetch, quoted |
| Lettuce seed (import) | Conditions: phytosanitary certificate, additional declaration, no import permit | MICoR (Australian Government) record of India's PQ Order 2003 conditions | Web-fetch, quoted |
| Basil, lettuce, coriander, water spinach (culture) | Unknown: not checked | none | Gap |

An older, undated version of the tilapia guidelines (also on `dof.gov.in`) said "Each Farm should not be less than 1.0 Acre water spread area." The April 2020 revision says "Farms of any size are allowed to do tilapia culture." The register uses the 2020 text.

State rules (Karnataka, Tamil Nadu, Andhra Pradesh, Telangana) were not read one by one. The national catfish ban covers all States and UTs by its own words. For tilapia, the state fisheries department is the registration body. An Andhra Pradesh order on tilapia hatcheries (GO MS No. 20) was found in search but not read.

### European Union and the Netherlands

- **Union list of invasive alien species** (Implementing Regulation 2016/1141, consolidated 7 August 2025): 12 fish, none of them farmed in our model. *Clarias gariepinus*, *Oreochromis niloticus*, *Cyprinus carpio* and *Ipomoea aquatica* are not listed. Basil, lettuce and coriander are not listed.
- **Regulation 708/2007** (alien species in aquaculture, consolidated 2 April 2022): Annex IV Part A lists African catfish and common carp, so only Articles 3, 4(1) and 4(2)(a) apply to them. Nile tilapia is in Part B only (French overseas departments), so it is an alien species in mainland Europe. Article 2(7): no alien-species permit is needed for movements into a closed aquaculture facility (land-based, recirculating, escape-proof) when transport prevents escape.
- **Netherlands**: the NVWA names a permit for fish farms ("Viskwekerij: vergunning") and keeps a register of permit holders. Only the heading was readable; the permit's conditions and any small-unit exemption are gaps. The NVWA list of January 2017 shows 28 firms with exotic species in closed facilities: African catfish 12, rainbow trout 7, tilapia 5, carp (incl. koi) 5.

### Where African catfish is legal and proven

| Country | Legal | Proven |
|---|---|---|
| Nigeria | Allowed (native) | "By far the largest producer" (FAO fact sheet); aquaponic trial in Abuja (GLB_0001) |
| Netherlands | Permit needed | RAS production (FAO); 12 firms in 2017 (NVWA) |
| Hungary | Allowed (EU Annex IV) | "The most important intensively reared species" (European Commission); volume not given |
| Egypt | Allowed (native) | Farming occurs (FAO); volume not read |
| Indonesia | Allowed (not on the partial list read) | Bucket trial (GLB_0015); national volume not read |
| India | Banned | Not a legal option |

Vietnam and Malaysia host catfish aquaponic trials (GLB_0003, GLB_0005) but their legal status was not checked.

## Gaps

1. Legal status of basil, lettuce, coriander and water spinach culture in India (expected allowed; no text read).
2. State-level fish rules in the four Indian states.
3. NVWA permit conditions and whether a small aquaponic unit needs the full permit.
4. Whether a small aquaponic unit meets Article 3(3) of Regulation 708/2007 (closed facility) for tilapia.
5. Full annex of Indonesia's Permen KP 19/2020.
6. Production volume of African catfish per country (FAO FishStat).
7. Nigerian and Egyptian legal texts.

## Sources

| Source id | Citation | Tier |
|---|---|---|
| dof_ngt_affidavit_oa718_2024 | Department of Fisheries, reply affidavit, NGT O.A. 718/2024, 3 July 2025 | Tier 1 |
| ngt_order_maa_durga_2024 | NGT order 6 Feb 2024 (India Environment Portal listing) | Tier 2 |
| seafoodsource_india_catfish | SeafoodSource trade article | Tier 3 |
| dof_tilapia_guidelines_2020 | Guidelines for Responsible Farming of Tilapia in India, April 2020 | Tier 1 |
| dof_tilapia_guidelines_older | Older undated version of the same guidelines | Tier 1 (superseded) |
| fao_naca_1985_composite_fish_culture_india | FAO/NACA 1985 lecture notes | Tier 2 |
| micor_india_lactuca_seed | MICoR, India, Lactuca sativa seed | Tier 1 (foreign government database) |
| eu_2016_1141_consolidated_2025 | Implementing Regulation (EU) 2016/1141, consolidated 2025-08-07 | Tier 1 |
| eu_708_2007_consolidated_2022 | Council Regulation (EC) 708/2007, consolidated 2022-04-02 | Tier 1 |
| nvwa_exoten_aquacultuur_2017 | NVWA list of firms with exotic species, January 2017 | Tier 1 |
| nvwa_viskwekerij_vergunning | NVWA permit page for fish farms | Tier 1 |
| fao_casip_clarias_thefishsite | FAO fact sheet via The Fish Site, 2012 | Tier 2 |
| ec_aquaculture_hungary | European Commission aquaculture country page, Hungary | Tier 1 |
| kkp_ikan_invasif_extract | KKP extract on invasive fish (Indonesia) | Tier 1 (partial) |
| permen_kp_19_2020 | Permen KP 19/2020 (annex not readable) | Tier 1 |

URLs are in `data/knowledge/regulatory/species_legal_status_v0.json` under `sources`.
