# Price Drivers

What sets the sale price of tilapia, basil and lettuce, what could change it, and what the grower is likely to be paid. Written by hand, 2026-12-04. All truths here are candidates in [[Project/Approvals/Approval Batch 034|Approval Batch 034]].

Evidence: `data/sources/research_reports/markdown/Crop and fish price drivers.md`. Concept: [[Concepts/Market Prices|Market Prices]]. Price candidates: `data/catalog/candidates_batch_034_v0.jsonl`.

**Warning:** break-even prices below come from the model. They are scenario estimates, not validated. Costs exclude transport, own labour, land and packaging.

## The price a grower gets

| Product | Market | Channel | Price | With / without VAT or GST | Truths |
|---|---|---|---|---|---|
| Tilapia | India | Bulk farm-gate (whole, dead or chilled) | Rs 60-154/kg | same (fresh fish nil GST) | [[Truths/Costs and Economics/PRC_0001 A 2022 Business Standard report, citing a CII-WorldFish tilapia study|PRC_0001]], [[Truths/Costs and Economics/PRC_0002 In a survey of 180 aquaculture farmers in six Kerala districts|PRC_0002]], [[Truths/Costs and Economics/PRC_0005 GIFT tilapia farmers near Pune told a 2020 news report that their|PRC_0005]], [[Truths/Costs and Economics/PRC_0021 Under Indian GST, fresh or chilled fish (HSN 0302) has a nil rate and|PRC_0021]] |
| Tilapia | India | Live, sold direct | Rs 194-250/kg | same | [[Truths/Costs and Economics/PRC_0002 In a survey of 180 aquaculture farmers in six Kerala districts|PRC_0002]], [[Truths/Costs and Economics/PRC_0005 GIFT tilapia farmers near Pune told a 2020 news report that their|PRC_0005]] |
| Tilapia | Netherlands | Farm-gate | **not found (gap, UQ-024)** | — | — |
| Tilapia | Netherlands | Frozen import floor (China, CFR) | EUR 3.10-3.45/kg whole | import price | [[Truths/Costs and Economics/PRC_0009 The FAO GLOBEFISH European Fish Price Report for May 2026 lists|PRC_0009]] |
| Tilapia | Netherlands | Retail fillet | EUR 19.19-25.00/kg | about EUR 17.61-22.94 excl. 9 % BTW | [[Truths/Costs and Economics/PRC_0011 Dutch retail prices for tilapia fillet read in December 2026 were EUR|PRC_0011]] |
| Lettuce | India | B2B iceberg, Bengaluru | Rs 25-81/kg (median 65) | same (exempt) | [[Truths/Costs and Economics/PRC_0019 Bengaluru B2B listings read in December 2026 priced iceberg lettuce|PRC_0019]] |
| Lettuce | India | Hydroponic or aquaponic growers | Rs 80-180/kg | same | [[Truths/Costs and Economics/PRC_0019 Bengaluru B2B listings read in December 2026 priced iceberg lettuce|PRC_0019]] |
| Lettuce | Netherlands | Wholesaler (Rungis) | EUR 0.78-0.91/head | excl. VAT; 0.85-0.99 with 9 % | [[Truths/Costs and Economics/PRC_0017 The French wholesale market news service (RNM, FranceAgriMer)|PRC_0017]] |
| Basil | India | Approved band (Ajit) | Rs 100-250/kg | GST on fresh herbs not confirmed | [[Truths/Costs and Economics/PRC_0020 The HoReCa platform Hyperpure listed generic basil leaves at Rs 12|PRC_0020]] |
| Basil | Netherlands | Approved band (CBI, 2020 data) | EUR 7-9/kg | — | [[Truths/Costs and Economics/PRC_0017 The French wholesale market news service (RNM, FranceAgriMer)|PRC_0017]], [[Truths/Costs and Economics/PRC_0018 Trade reports say European winter basil depends on air-freighted|PRC_0018]] |

## Does the fish loop pay? (scenario estimate, not validated)

- **India:** the fish loop needs about Rs 109/kg (decoupled, mid) or Rs 124-167/kg (coupled). Bulk farm-gate is Rs 60-154/kg. So in bulk the fish pay only in the upper half of the band. Sold live and direct, at Rs 194-250/kg, they pay in both units. See [[Learnings/Decoupled Loop Check|Decoupled Loop Check]] and [[Learnings/Fish Loop Check|Fish Loop Check]].
- **Netherlands:** the fish loop needs about EUR 9.4/kg (decoupled) or EUR 10.2-10.5/kg (coupled). That is three times the frozen import floor and half the retail fillet price. Only a direct channel can reach it, and no direct-channel price is known.

## What sets a price

Treat a sale price as: base market price × channel × product form × size grade × season × label. Each factor comes from the market's own data. This keeps the engine location-agnostic.

| Driver | Effect | Truths |
|---|---|---|
| Channel | Bulk to retail or HoReCa is about 1.3-2.5x | [[Truths/Costs and Economics/PRC_0005 GIFT tilapia farmers near Pune told a 2020 news report that their|PRC_0005]], [[Truths/Costs and Economics/PRC_0019 Bengaluru B2B listings read in December 2026 priced iceberg lettuce|PRC_0019]], [[Truths/Costs and Economics/PRC_0003 The same Kerala survey names the drivers of live-fish prices|PRC_0003]] |
| Product form | Live tilapia +26 % over chilled | [[Truths/Costs and Economics/PRC_0002 In a survey of 180 aquaculture farmers in six Kerala districts|PRC_0002]] |
| Size grade | Buyers pay more for, or demand, bigger fish | [[Truths/Costs and Economics/PRC_0013 In Guangdong, China (2024), processing plants cut the price for|PRC_0013]], [[Truths/Costs and Economics/PRC_0001 A 2022 Business Standard report, citing a CII-WorldFish tilapia study|PRC_0001]] |
| Freshness | Buyers see chilled fish as inferior; basil is cold-sensitive | [[Truths/Costs and Economics/PRC_0003 The same Kerala survey names the drivers of live-fish prices|PRC_0003]] |
| Season (supply) | European winter basil is flown in from East Africa | [[Truths/Costs and Economics/PRC_0018 Trade reports say European winter basil depends on air-freighted|PRC_0018]] |
| Season (demand) | Religious months cut fish prices 20-30 % | [[Truths/Costs and Economics/PRC_0007 Fish demand and prices in Indian markets fall in religious months|PRC_0007]] |
| Competing supply | Cheap fish from other states or countries caps the price | [[Truths/Costs and Economics/PRC_0006 A February 2021 trade news item reported that tilapia in Kerala fell|PRC_0006]], [[Truths/Costs and Economics/PRC_0009 The FAO GLOBEFISH European Fish Price Report for May 2026 lists|PRC_0009]] |
| Substitutes | Pangasius in Europe; carp and sea fish in India | [[Truths/Costs and Economics/PRC_0010 CBI's 2018 tilapia market study says pangasius is tilapia's main|PRC_0010]], [[Truths/Costs and Economics/PRC_0001 A 2022 Business Standard report, citing a CII-WorldFish tilapia study|PRC_0001]] |
| Wild-catch shocks | Fishing bans raise demand for farmed fish | [[Truths/Costs and Economics/PRC_0008 During Kerala's 2025 monsoon trawling ban, sea fish became scarce and|PRC_0008]] |
| Consumer image | Aversion can collapse demand | [[Truths/Costs and Economics/PRC_0004 A Telangana tilapia and carp farmer (Khammam district) told a 2024|PRC_0004]] |
| Labels | No EU organic for aquaponic plants; ASC needed in NW European retail; stated "aquaponic" premium 10-25 % | [[Truths/Costs and Economics/PRC_0014 The European Commission states that EU rules do not allow|PRC_0014]], [[Truths/Costs and Economics/PRC_0010 CBI's 2018 tilapia market study says pangasius is tilapia's main|PRC_0010]], [[Truths/Costs and Economics/PRC_0015 In a UK survey of 588 consumers (Feb-Apr 2022), over 43% were willing|PRC_0015]], [[Truths/Costs and Economics/PRC_0016 In 2017 interviews with 14 Nairobi restaurants, hotels and retailers,|PRC_0016]] |
| Logistics and disruption | Air freight, fuel, war and weather move import prices | [[Truths/Costs and Economics/PRC_0018 Trade reports say European winter basil depends on air-freighted|PRC_0018]] |
| Export and processor demand | Export orders raise, and fewer factory orders lower, farm-gate prices | [[Truths/Costs and Economics/PRC_0012 A Vietnamese seafood trade site reports that tilapia farm-gate prices|PRC_0012]], [[Truths/Costs and Economics/PRC_0013 In Guangdong, China (2024), processing plants cut the price for|PRC_0013]] |
| Tax | India nil GST on fresh fish and vegetables; NL 9 % BTW on food | [[Truths/Costs and Economics/PRC_0021 Under Indian GST, fresh or chilled fish (HSN 0302) has a nil rate and|PRC_0021]] |

## What could change prices

- A new direct channel for the grower (live sales, restaurant contracts, a farm shop). This is the only lever the grower controls.
- Religious and festival calendars, and fishing bans.
- Air-freight capacity, fuel and conflicts on air routes.
- Cheap supply from other states or countries.
- A change in consumer image or a food-safety scare.
- Certification and tax rule changes.
- New export markets.

## Gaps

- Netherlands whole fresh tilapia price (buyer quote, or the Twente tilapia farm).
- Karnataka official fish prices (NFDB weekly reports; not reachable from the cloud environment).
- Basil bunch weight and lettuce head mass, to convert per-bunch and per-head prices to kg.
- A monthly price series for season effects.
- GST on live fish and fresh herbs.

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Concepts/Market Prices|Market Prices]]
- [[Project/Approvals/Approval Batch 034|Approval Batch 034]]
