# Many species: legal status and prices, first pass

Written 2026-12-09 by Claude (thread "Add many crops and fish to the catalogue"). Candidates in Approval Batch 058.
Scope: legal status and price card fields only, for the Option A shortlist. The run fields (growth, temperature, nutrients) wait for the whole-system gap audit template (Batch 057).
Every value is a candidate. Not legal advice. Prices are inputs for scenario estimates only, not validated.

## Shortlist (Option A, not yet approved by Ajit)

Crops: water spinach, pak choi, Swiss chard, mint, tomato, amaranth, kale, watercress, cucumber, pepper.
Fish: African catfish (already in the register), rainbow trout, pangasius (striped catfish), rohu, barramundi.

## 1. Legal status

| Species | India | EU | Netherlands | Truths |
|---|---|---|---|---|
| Rainbow trout | Allowed (PMMSY support in coldwater states) | Allowed (Annex IV Part A) | Permit needed (all fish farms) | LEG_0012, 0014, 0015, 0016 |
| Pangasius | Allowed, no ban found (named culture species) | Conditions: alien, closed facility | Permit needed | LEG_0012, 0013, 0015 |
| Rohu | Allowed (native) | Conditions: alien, closed facility | Permit needed | LEG_0012, 0015 |
| Barramundi | Allowed (native; named for brackish water) | Conditions: alien, closed facility | Permit needed | LEG_0012, 0015 |
| African catfish | Banned (Batch 056) | Allowed | Permit needed | LEG_0001, 0004 |
| Water spinach | Allowed, no ban found (low confidence) | Allowed | Allowed | LEG_0003, 0017 |
| Other 9 crops | Not checked | Allowed (not on the invasive list) | Allowed | LEG_0013 |

Sources read (web-fetch tool, 2026-12-09):

- Regulation (EC) 708/2007, consolidated 2022, Annex IV Part A (EUR-Lex). 25 species; trout, catfish and carp are listed; pangasius, barramundi and rohu are not.
- Implementing Regulation (EU) 2016/1141, consolidated 2025 (EUR-Lex). None of the new crops or fish is on the Union list.
- NVWA register of firms with exotics in closed facilities, January 2017. 7 trout firms; no barramundi, pangasius or rohu firm.
- Department of Fisheries Annual Report 2025 (dof.gov.in). Names pangasius, rohu, rainbow trout and sea bass as culture species.
- PIB release 18 October 2026. Trout about 5,000 MT a year, PMMSY support.
- Global Seafood Alliance 2016 (Tier 3). "pangasius and Nile tilapia were legally introduced".
- Gupta et al. 2022 (PMC9340702). Water spinach listed for Kerala and Tamil Nadu.

Conflict found: the DoF Annual Report 2025 says the Government "has permitted only culture of Genetically Improved Farmed Tilapia in closed or confined water resources". The 2020 tilapia guideline (LEG_0002) says "Nile tilapia or improved strains". The tilapia row is not changed; this is flagged for Ajit (Batch 058 C2).

Not checked: India crop culture for the 9 other crops (no national list found); seed import rules for any new crop (India PQ Order 2003, EU plant health for tomato and pepper seed); Indian state rules; the EU closed-facility test for a small unit.

## 2. Prices

| Species | Market | Value | Channel | Source (tier) | Truth |
|---|---|---|---|---|---|
| Rainbow trout | India | Rs 500/kg; seed Rs 10 each (10 g) | NFDB planning model | NFDB brochure (1) | SPP_0001 |
| Rainbow trout | NL (EU proxy) | EUR 4.24-5.90/kg ex-farm, 2023 | ex-farm DK, FR, IT | EUMOFA (1) | SPP_0002 |
| Rohu | India | fingerling Rs 4 each (61-100 mm), 2023 | hatchery | ICAR-CIFA (1) | SPP_0003 |
| Rohu | India | Rs 181-300/kg, Oct 2025 | wholesale | Tridge (3) | SPP_0004 |
| Pangasius | India | Rs 38/kg, 2011-12 (historic) | farm-gate | Mugaonkar 2019 (1) | SPP_0005 |
| Pangasius | NL | EUR 2.12-3.95/kg frozen fillet, 2024 | import benchmark | EUMOFA (1) | SPP_0006 |
| Barramundi | India | US$ 6.95-9.15/kg; seed US$ 0.37-0.49 | market | Divu et al. 2024 (1) | SPP_0007 |
| Barramundi | India | seed Rs 5-10.5 each (1-2.4 cm) | hatchery | ICAR-CIBA (1) | SPP_0008 |
| Tomato, capsicum, cucumber, amaranth | India | Rs 48-52, 45, 32, 38 per kg, 8 Dec 2026 | level unclear | OneIndia (3) | SPP_0009 |
| Cucumber, sweet pepper, tomato | NL (Belgian proxy) | EUR 0.57/piece, 0.66-0.84/kg, 0.91-1.40/kg, Oct 2025 | auction producer | VBT (2) | SPP_0010 |

Tax: fresh fish and fresh vegetables have nil GST in India (PRC_0021). Dutch food VAT is 9 % (tax_rules.netherlands); producer and ex-farm prices are read as excluding VAT. Fish seed GST is not recorded.

Price lines: `data/catalog/candidates_batch_058_v0.jsonl` (16 lines, not wired into the cost view).

## 3. Gaps (missing stays missing)

- African catfish sale and fingerling price, Netherlands (only a 1996 price of 4 guilders/kg was found; not used).
- Current pangasius price, India (only 2011-12).
- Rohu, pangasius and barramundi prices in the Netherlands; trout fingerling price in the Netherlands.
- Prices of pak choi, Swiss chard, kale, watercress, mint and water spinach in both markets; amaranth in the Netherlands.
- Seed price of every new crop.
- NFDB weekly fish price reports (Tier 1) could not be read: the container fetch and the built-in browser both failed on nfdb.gov.in.

## 4. Method notes

- Prices are kept in the source currency. No exchange rate is applied.
- A proxy market (EU for NL trout, Belgium for NL vegetables) is labelled as a context split, not as a Dutch value.
- One-day or one-week prices are labelled low or very low confidence.
