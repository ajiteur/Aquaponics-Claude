# Crop and fish price drivers: tilapia, basil and lettuce

Research pass, 2026-12-04 (thread "Research what drives crop and fish prices"). Requested by Ajit on 2026-12-04: deep research on prices, tilapia farm-gate first, then basil and lettuce, and "what are the factors that determine prices and what could change the pricing".

Status: every value here is a **candidate** in Approval Batch 034. Truths are `PRC_0001` to `PRC_0021` in `data/knowledge/atomic_facts/price_driver_facts.json`. Price candidates are in `data/catalog/candidates_batch_034_v0.jsonl`. Nothing here is wired into the configurator yet.

Comparisons with break-even prices below are **scenario estimates, not validated**. Cost figures exclude transport, own labour, land and packaging.

## 1. Short answer

- **India, tilapia:** the commodity farm-gate price is about **Rs 60-154/kg** (whole fish, sold in bulk). Live fish sold direct get about **Rs 194-250/kg**. The fish loop needs about Rs 109/kg (decoupled, mid) or Rs 124-167/kg (coupled). So the fish pay only in the upper half of the bulk band, or with a live direct channel.
- **Netherlands, tilapia:** no farm-gate price for fresh whole tilapia exists in public sources. Imported frozen whole tilapia costs **EUR 3.10-3.45/kg**. Retail fillet sells at **EUR 19-25/kg**. The break-even (about EUR 9.4-10.5/kg) lies between. Only a direct channel (restaurants, ethnic shops, own sales) can reach it. This stays a gap (UQ-024).
- **Lettuce:** India now has a price: iceberg **Rs 25-81/kg** (B2B Bengaluru, median Rs 65); hydroponic and aquaponic growers ask **Rs 80-180/kg**. Netherlands: wholesaler price **EUR 0.78-0.91 per head** (Rungis, Sep 2025), against a producer auction range of EUR 0.19-0.72 (UE_0008).
- **Basil:** the approved bands hold (India Rs 100-250/kg; Netherlands EUR 7-9/kg). Rungis gives EUR 0.50 per bunch, but no bunch weight, so no per-kg refresh. Winter supply in Europe depends on air freight from East Africa, which makes winter prices volatile.
- **The biggest price driver for a small grower is the sales channel**, not the market average. Across sources, the step from bulk to direct or HoReCa is about 1.3x to 2.5x.

## 2. Method

1. Read what the repo holds on prices (catalog `running_inputs`, `unit_configuration_candidates_v0.json`, `india_state_location_inputs_v0.json`, `pricing_models.json`, UQ-024, UE_0006 to UE_0008).
2. Searched official series first (NFDB, FAO GLOBEFISH, RNM/FranceAgriMer, CBI, European Commission), then peer-reviewed studies, then trade press, then listings.
3. Recorded tier, confidence, reason and corroboration for each value (`AGENTS.md` 6A).
4. Kept the drivers as general factors, so the engine can use them for any market. India and the Netherlands are test markets only.

**Blocked sources:** the NFDB weekly fish price PDFs (`nfdb.gov.in/PDF/WEEKLY/...`) and the FAO December 2025 report could not be read from this environment (proxy 403 / client error). The NFDB series is the best official source for Indian wholesale and retail fish prices by city. Ajit can download one from his PC.

## 3. What determines a price (general framework)

The engine should treat a sale price as **base market price × channel × product form × grade × season × label**, with each factor taken from the market's own data. The table lists each driver, what it does and the evidence.

| Driver | What it does | Direction and size (where measured) | Evidence |
|---|---|---|---|
| **Channel** (bulk trader, wholesale, HoReCa, retail, direct) | Each step adds margin and logistics; a grower who sells closer to the consumer keeps more | Pune: retail 1.7x wholesale (tilapia). Bengaluru lettuce: HoReCa platform about 2.5x the B2B median. Kerala: small-lot sales to retailers added up to 20% income | PRC_0005, PRC_0019, PRC_0003 |
| **Product form** (live, chilled whole, gutted, fillet; loose kg, bunch, head, pot) | Live fish carry a premium; fillets carry processing cost and yield loss | Kerala: live tilapia +25.8% over chilled; +26-33% across species | PRC_0002 |
| **Size grade** | Buyers pay more per kg for bigger fish, and some refuse small fish | China 2024: wet markets paid only for fish over 0.7 kg; buyers required 0.75 kg with 30% over 1 kg. India: farm-gate "depending on size" | PRC_0013, PRC_0001 |
| **Freshness and shelf life** | Consumers see chilled fish as inferior to live; basil is sensitive to cold and handling | 52.6% of Kerala farmers said buyers asked for live fish. Basil keeps best near 10 °C | PRC_0003, UE_0007 |
| **Season (supply)** | Local supply peaks lower prices; off-season imports raise them | European basil: summer local supply, winter air-freight imports from Kenya, Ethiopia and Israel | PRC_0018, UE_0007 |
| **Season (demand, religious calendar)** | Meat-free months cut fish demand | Chennai: fish prices -20-30% at the start of Purattasi. Odisha: half the stalls shut in Shravan | PRC_0007 |
| **Competing supply (other regions, imports)** | Cheap supply from elsewhere caps the local price | Kerala tilapia fell from Rs 250 to Rs 110-140/kg on fish from other states. EU frozen import floor EUR 3.10/kg | PRC_0006, PRC_0009 |
| **Substitutes** | Buyers switch between similar fish on price | Europe: pangasius is tilapia's main competitor, mainly on price. India: carp and sea fish prices drive interest in tilapia | PRC_0010, PRC_0001 |
| **Wild-catch shocks** | A fishing ban or poor catch raises demand for farmed fish | Kerala trawling ban (monsoon) raised sales of farmed tilapia | PRC_0008 |
| **Consumer perception** | A bad image can collapse demand | Telangana farmer: tilapia Rs 10-20/kg vs carp Rs 80-100 because of aversion to tilapia (one anecdote) | PRC_0004 |
| **Labels and certification** | Can add a premium or be an entry ticket | EU: aquaponic and hydroponic plants cannot be sold as organic. ASC is a buyer requirement in Dutch and German retail. Stated premium for "aquaponic": about 23% (UK, 43% of buyers) and 10-25% (Kenya buyers) | PRC_0014, PRC_0010, PRC_0015, PRC_0016 |
| **Logistics cost and disruption** | Air freight, fuel and handling feed into import prices | March 2026: war cut Kenya-Europe cargo by nearly 50%; rain cut Kenyan basil supply by over 30% | PRC_0018 |
| **Export demand** | New export buyers lift farm-gate prices | Vietnam 2025: tilapia farm-gate 15,000 to 36,000 VND/kg on US demand (seller-side source) | PRC_0012 |
| **Processor demand** | Fewer factory orders cut the price to farmers | China 2024: processing price CNY 8.6 to 7.2/kg | PRC_0013 |
| **Tax** | VAT or GST sits between the price paid and the price kept | India: fresh fish and fresh vegetables nil GST. Netherlands: food at 9% BTW | PRC_0021, `tax_rules.netherlands` |
| **Market access and distance** | Far markets lower the chance of a sale and raise transport loss | Kerala: sale probability falls with distance; transport mortality lowers live prices | PRC_0003 |

**What could change prices in future** (each one is a driver from the table, moving):

- A new channel for the grower (live sales, restaurant contracts, a farm shop). This is the lever a grower controls.
- Religious and festival calendars (India), and Lent or holiday demand (Europe). Not measured for tilapia.
- Fishing bans and wild-catch failures (India monsoon ban).
- Air-freight capacity, fuel prices and conflicts on air routes (European winter basil).
- Inflow of cheap fish from other states or countries (Andhra Pradesh to Kerala; China to the EU).
- A change in consumer image (positive marketing, or a food-safety scare).
- Certification rules (EU organic stays closed to aquaponic plants; ASC demand in NW Europe).
- Tax changes (Indian GST schedule revisions in 2025; Dutch BTW).
- Export openings (Vietnam's US exports doubled farm-gate prices).

## 4. Tilapia

### 4.1 India

| Channel | Product form | Price (Rs/kg) | Year, place | Source | Tier, confidence |
|---|---|---|---|---|---|
| Farm-gate | Whole, by size | 60-90 | 2022, national | Business Standard citing CII-WorldFish (PRC_0001) | Tier 2 via news, low |
| Market | Whole | 80-150 | 2022, national | Same | Tier 2 via news, low |
| Cost of production | — | 40-65 | 2022, national | Same | Tier 2 via news, low |
| Wholesale | Whole, 500 g | 150 | 2020, Pune | Bridge Chronicle (PRC_0005) | Tier 3, low |
| Farmer retail | Whole, 500 g | 250 | 2020, Pune | Same | Tier 3, low |
| Farmer realisation | Chilled whole | 153.81 | ≤2023, Kerala (n = 180) | Nair et al. 2024 (PRC_0002) | Tier 1, medium |
| Farmer realisation | Live | 193.52 | ≤2023, Kerala | Same | Tier 1, medium |
| Not stated | — | 250 → 110-140 | 2021, Kerala | Agro & Food (PRC_0006) | Tier 3, low |
| Farm sale | — | 10-20 | 2024, Telangana | GFM, one farmer (PRC_0004) | Tier 3 anecdote, very low |
| Live bulk to restaurants | Live | 250 (excl. taxes) | Bengaluru, listing | Already in catalog (Batch 016) | Tier 3, low |
| Retail | — | 320 | Bengaluru | Already in catalog notes (kept out) | Tier 3, low |

GST: fresh or chilled fish (HSN 0302) is nil-rated, so the with-GST and without-GST prices are the same (PRC_0021). Live fish (HSN 0301) was not confirmed.

**Proposed split (Batch 034 B1, B2):**

- `farm_gate_bulk`: **Rs 60-154/kg**. Base case for a new grower without a live-sale channel.
- `live_direct`: **Rs 194-250/kg**. Upside case. It needs a buyer network, live transport and the grower's time.

**Against the break-even (scenario estimate, not validated):** the decoupled unit needs Rs 109/kg (mid, range 98-133); the coupled unit needs Rs 124-167/kg. The midpoint of the bulk band is about Rs 107. So in bulk the fish loop is at best break-even in the decoupled unit and loses money in the coupled unit. With live direct sales it pays in both.

### 4.2 Netherlands

| Channel | Product form | Price (EUR/kg) | Excl. VAT | Year | Source | Tier, confidence |
|---|---|---|---|---|---|---|
| Import CFR Spain, China origin | Frozen, gutted, 200-500 g | 3.10 | 3.10 (import price) | May 2026 | FAO GLOBEFISH (PRC_0009) | Tier 1, medium |
| Same | Frozen, >800 g | 3.45 | 3.45 | May 2026 | Same | Tier 1, medium |
| Same | Frozen fillet, 70-200 g | 4.35-4.75 | same | May 2026 | Same | Tier 1, medium |
| EU import average | Frozen fillet | 2.66 | same | 2017 | CBI 2018 (PRC_0010) | Tier 1, low (old) |
| Retail | Thawed fillet, ASC, Indonesia | 19.19 | 17.61 at 9% | 2025-26 | Jumbo (PRC_0011) | Tier 3 |
| Retail | Chilled fillet, China | 21.90 | 20.09 at 9% | 2025 | Bal Vismeesters | Tier 3 |
| Retail | Fresh fillet, Twente-farmed | 25.00 incl. BTW | 22.94 | 2025-26 | Vishandel Wennekes | Tier 3 |
| Retail (2018) | Defrosted fillet, ASC | 22.22 | — | 2018 | CBI 2018 | Tier 1, low (old) |

No farm-gate or wholesale price for whole fresh tilapia was found. A whole-fish price cannot be derived from fillet prices without a sourced fillet yield and retail margin, so none is derived here.

**Market structure (CBI 2018, PRC_0010):** pangasius competes on price; ASC is a buyer requirement for Dutch and German retail and food service; whole tilapia is bought mainly by African communities. A small Dutch grower would therefore sell whole fresh fish to ethnic shops, restaurants or direct customers, not to supermarkets.

**Against the break-even (scenario estimate):** about EUR 9.4/kg decoupled and EUR 10.2-10.5/kg coupled. That is about three times the frozen import floor and about half the retail fillet price. A Twente farm sells fresh fillets through a fishmonger, which suggests a direct channel exists, but its price to the farm is unknown. **Next step:** a buyer quote, or ask that farm.

## 5. Lettuce

| Market | Channel | Product | Price | Excl. VAT/GST | Year | Source | Tier, confidence |
|---|---|---|---|---|---|---|---|
| India, Bengaluru | B2B listing | Iceberg | Rs 25-81/kg, median 65 (19 sellers) | same (exempt) | Sep 2026 | IndiaMART (PRC_0019) | Tier 3, low |
| India, Bengaluru | B2B listing | All types | Rs 25-180/kg, median about 80 (22 sellers) | same | Oct 2026 | IndiaMART | Tier 3, low |
| India, Bengaluru | Hydroponic or aquaponic growers | Leafy, red oak | Rs 80-180/kg | same | Oct 2026 | IndiaMART | Tier 3, low |
| India | HoReCa platform | All types, delivered | Rs 95-234/kg, median 168 | same | 2026 | Hyperpure | Tier 3, low |
| France (Rungis) | Wholesaler | French cat. I (butterhead, batavia, oak leaf) | EUR 9.38 per 12 heads (0.78/head) | HT | Sep 2025 | RNM (PRC_0017) | Tier 1, medium |
| France (Rungis) | Wholesaler | Dutch iceberg | EUR 9.11 per 10 heads (0.91/head) | HT | Sep 2025 | RNM | Tier 1, medium |
| Belgium (Flanders) | Producer auction | 'Sla' | EUR 0.19-0.72/head | producer | 2024-25 | VBT (UE_0008, pending) | Tier 1, low |

Lettuce in the Netherlands sells per head, but the configurator counts kg. A sourced head mass is needed to convert. This is a gap; no conversion is made here.

Drivers specific to lettuce: channel (auction vs wholesaler vs HoReCa), head size and grade (category I), type (iceberg vs specialty leafy), and in India the "hydroponic" or "exotic" label, which moves a head from the Rs 25-81 band to Rs 80-180.

## 6. Basil

| Market | Channel | Product | Price | Year | Source | Tier, confidence |
|---|---|---|---|---|---|---|
| Netherlands (approved) | Importing wholesaler | Box, kg | EUR 7-9/kg | 2020 data | CBI 2024 (UE_0006), Batch 001 | Tier 1, low |
| France (Rungis) | Wholesaler | French basil, bunch | EUR 5.00 per 10 bunches excl. VAT | Sep 2025 | RNM (PRC_0017) | Tier 1, medium |
| Karnataka (approved) | Mixed | Fresh, processed, organic | Rs 100-250/kg | 2026 | Ajit, Batch 001 | user-supplied, medium |
| Bengaluru | B2B listing | Fresh Italian | Rs 65-180/kg | 2025 | IndiaMART (sensitivity) | Tier 3, medium |
| India | HoReCa platform | Basil leaves / hydroponic Italian, 100 g | Rs 120/kg / Rs 360/kg | 2026 | Hyperpure (PRC_0020) | Tier 3, very low |

Basil drivers: season and origin (European summer local, winter air freight from Kenya, Ethiopia, Israel, Morocco; PRC_0018); air-freight capacity and fuel (March 2026 disruption); cold sensitivity and shelf life (keep near 10 °C; UE_0007); pack format (bunch, loose kg, potted, retail pack); and in India the "Italian" and "hydroponic" labels.

## 7. Labels: organic and "aquaponic"

- **EU organic is closed to aquaponic plants.** The European Commission states that hydroponic plants cannot be marketed as organic (except plants that grow naturally in water), and that this applies to aquaponics (PRC_0014). An organic premium is therefore not available in the Netherlands for basil or lettuce.
- **"Aquaponic" as its own label:** stated willingness to pay is about 23% more among the 43% of UK consumers who would pay a premium (PRC_0015), and 10-25% among Nairobi trade buyers (PRC_0016). These are stated, not paid, premiums. Use them only as an upside sensitivity case, never as a base price.
- **India:** Ajit's basil band already includes "organic" at the top. Indian organic rules for soilless crops were not checked in this pass.

## 8. Gaps

| Gap | Why it matters | How to close it |
|---|---|---|
| Karnataka tilapia farm-gate price (official) | Decides whether the fish loop pays in bulk | NFDB weekly price report (blocked here; Ajit can download), Karnataka Fisheries Department, or two buyer quotes for 0.5 kg live tilapia |
| Netherlands whole fresh tilapia price | No price at all between EUR 3 import and EUR 19-25 retail fillet | Buyer quote from an ethnic wholesaler or restaurant; ask the Twente tilapia farm |
| Basil bunch weight (Rungis) | Needed to turn EUR 0.50/bunch into EUR/kg and refresh the 2020-based EUR 7-9 | Sourced bunch standard, or a Dutch wholesale price list |
| Lettuce head mass | Netherlands lettuce sells per head; the engine counts kg | Sourced head mass for the cultivar and grade |
| Seasonal price index | Season is a known driver, but no monthly series was read | RNM monthly series (basil, lettuce), NFDB weekly series (fish) |
| GST on live fish and fresh herbs | Tax view for India sale prices | CBIC rate notification |
| Fillet yield of tilapia | Needed before any whole-fish value is read from fillet prices | Sourced processing yield |

## 9. Sources

| Source id | Citation | Tier | Used for |
|---|---|---|---|
| business_standard_2022_tilapia_india | Mukherjee S, Business Standard, 5 Dec 2022, citing CII-WorldFish and Aquaconnect | Tier 2 via news | India farm-gate, market and cost |
| nair_2024_ijf_live_fish_kerala | Nair et al. 2024, Indian J. Fish. 71(3):96-101 | Tier 1 | Live vs chilled tilapia, drivers |
| bridge_chronicle_2020_gift_pune | Srivastava A, The Bridge Chronicle, 30 Jan 2020 | Tier 3 | Pune wholesale and retail |
| gfm_2024_tilapia_india | Bhattacharjee P, Good Food Movement, 16 Jul 2024 | Tier 3 | Consumer aversion anecdote |
| agronfood_2021_cheap_imports_kerala | Agro & Food Processing, 27 Feb 2021 | Tier 3 | Inter-state supply effect |
| dtnext_2025_purattasi_kasimedu, orissapost_2025_shravan | DT Next 21 Sep 2025; Orissa Post 5 Aug 2025 | Tier 3 | Religious-month demand |
| onmanorama_2025_trawling_ban | Onmanorama, 17 Jul 2025 | Tier 3 | Trawling ban demand |
| fao_globefish_epr_2026_05 | FAO GLOBEFISH European Fish Price Report 05/2026 | Tier 1 | EU import floor |
| cbi_2018_tilapia_europe | CBI, Exporting tilapia to Europe, updated 25 Sep 2018 | Tier 1 | EU market structure |
| gsa_2014_tilapia_eu_trade | Global Seafood Alliance Advocate, 2 Nov 2014 | Tier 3 | EU import prices 2010-2013 (cross-check) |
| nl_retail_tilapia_fillet_2026 | Jumbo, Bal Vismeesters, Vishandel Wennekes listings | Tier 3 | NL retail fillet |
| vnseafoodinsider_2025_tilapia | VN Seafood Insider, 18 Jul 2025 | Tier 3 | Export demand driver |
| aquaasiapac_2025_tilapia_china | Aqua Culture Asia Pacific, 8 Feb 2025 | Tier 2 | Size grade, processor demand |
| ec_organic_production_hydroponics | European Commission, Organic production and products | Tier 1 | EU organic exclusion |
| fruscella_2021_organic_aquaponics_eu | Fruscella, Kotzen, Milliken 2021, Reviews in Aquaculture, doi 10.1111/raq.12539 | Tier 1 | Cross-check of the organic exclusion |
| davis_2024_aquacult_int_wtp_uk | Davis et al. 2024, Aquaculture International 33:30 | Tier 1 | WTP for aquaponic products |
| vangorcum_2019_aquacult_int_kenya | van Gorcum, Goddek, Keesman 2019, Aquaculture International 27:1231-1237 | Tier 1 | WTP, trade buyers |
| rnm_rungis_2025_09_grossistes | RNM / FranceAgriMer, Rungis cours grossistes, Sep 2025 | Tier 1 | Basil bunch, lettuce per head |
| freshplaza_basil_supply_2023_2026 | FreshPlaza, 14 Jul 2023, 12 Mar 2026, 29 Oct 2026 | Tier 3 | Basil winter supply, disruption |
| indiamart_hyperpure_lettuce_bengaluru_2026 | IndiaMART Bengaluru city pages; Hyperpure search | Tier 3 | India lettuce |
| hyperpure_basil_2026 | Hyperpure basil search | Tier 3 | India basil HoReCa |
| cleartax_gst_fish_vegetables | ClearTax GST pages (fish HSN 0302; fruits and vegetables) | Tier 3 | India GST |

Read 2026-12-04. Retail and B2B listings are asking prices on the read date.
