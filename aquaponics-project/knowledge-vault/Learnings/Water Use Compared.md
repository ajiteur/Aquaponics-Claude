# Water Use Compared

How many litres of water a unit buys per kg of crop and fish, what causes the loss, and how aquaponics compares with other growing methods. Written by hand, 2026-12-03. All truths here are candidates in [[Project/Approvals/Approval Batch 029|Approval Batch 029]].

Evidence: `data/sources/research_reports/markdown/Aquaponics water use per kg compared.md`. Concept: [[Concepts/Water Use per kg|Water Use per kg]].

## Litres of water bought per kg of fresh product

| Method | Lettuce | Basil | Fish | Truths | Limits |
|---|---|---|---|---|---|
| Field, flood-furrow (Arizona, modelled) | 250 ± 25 | not found | — | [[Truths/System Basics/WAT_0009 A model of lettuce in Yuma, Arizona gave 20 ± 3.8 L per kg per y of|WAT_0009]] | Irrigation only |
| Global vegetable average | about 300 | not found | — | [[Truths/System Basics/WAT_0010 The global average water footprint of vegetables is roughly 300 m3|WAT_0010]] | Includes rain and grey water |
| Hydroponic greenhouse (modelled) | 20 ± 3.8 | not found | — | [[Truths/System Basics/WAT_0009 A model of lettuce in Yuma, Arizona gave 20 ± 3.8 L per kg per y of|WAT_0009]] | No cooling-pad water |
| Hydroponic, measured side by side | about 10-21 | not found | — | [[Truths/Plants and Light/WAT_0008 In catfish-lettuce aquaponics compared with hydroponics, water use|WAT_0008]] | |
| Indoor chamber (LED) | about 15.5 | about 27.6 | — | [[Truths/Plants and Light/WAT_0011 In growth chambers under red and blue LEDs (21-day cycle, 100 plants|WAT_0011]] | Derived, indicative |
| Coupled aquaponics | 10-30 | bench only | 220-267 | [[Truths/System Basics/WAT_0001 In a 3-month comparison of three tilapia-lettuce aquaponic systems,|WAT_0001]], [[Truths/Fish Growth and Feed/WAT_0003 Water use per kg of fish was about 267 L in coupled aquaponics, 322 L|WAT_0003]], [[Truths/Plants and Light/WAT_0008 In catfish-lettuce aquaponics compared with hydroponics, water use|WAT_0008]], [[Truths/System Basics/WAT_0012 A coupled flathead grey mullet-lettuce aquaponic unit of 7.1 m3 with|WAT_0012]] | |
| Decoupled aquaponics | 38 | not found | 322 | [[Truths/System Basics/WAT_0001 In a 3-month comparison of three tilapia-lettuce aquaponic systems,|WAT_0001]], [[Truths/Fish Growth and Feed/WAT_0003 Water use per kg of fish was about 267 L in coupled aquaponics, 322 L|WAT_0003]] | Transpired water can be recovered ([[Truths/System Basics/WAT_0014 Decoupled ASTAF-PRO aquaponics minimises water use by condensing the|WAT_0014]]) |
| Aquaponics + sludge digester | 14 | not found | 220 | [[Truths/System Basics/WAT_0001 In a 3-month comparison of three tilapia-lettuce aquaponic systems,|WAT_0001]] | |
| UVI aquaponics (fact sheet) | about 63 | not found | — | [[Truths/Published Systems/WAT_0005 A UVI commercial aquaponic system (about 29,000 gallons) needed a|WAT_0005]] | Tier 3 |
| RAS, fish only | — | — | 240-1,000 | [[Truths/Fish Growth and Feed/WAT_0007 In a European catfish RAS the water balance was 555 L per day in, of|WAT_0007]] | |
| Danish trout farms (partial recirculation) | — | — | up to 3,600 | [[Truths/Fish Growth and Feed/WAT_0013 Danish model-type III recirculating trout farms use a maximum of|WAT_0013]] | Read from a summary |
| Extensive pond | — | — | up to 45,000 | [[Truths/Fish Growth and Feed/WAT_0007 In a European catfish RAS the water balance was 555 L per day in, of|WAT_0007]] | Cited value |

**Our model (scenario estimate, not validated), with the water balance (Batch 030):** coupled basil 83 L/kg in Karnataka and 135 L/kg in the Netherlands (48 and 56 L/kg of basil and fish together). Decoupled 76 L/kg. No-fish 30 L/kg. Before the balance, the 1.5 % rule gave 59-104 and 115-200 L/kg. See the [[Learnings/Simulation Findings Log|Simulation Findings Log]], 2026-12-03.

**Allocation warning:** one volume of water grows both fish and plants. Show water per kg of plant, per kg of fish and per kg of both. Do not add them.

## What causes the loss

- **Daily make-up is 1-3 % of system volume in most sources** ([[Truths/Published Systems/WAT_0005 A UVI commercial aquaponic system (about 29,000 gallons) needed a|WAT_0005]], [[Truths/System Basics/WAT_0006 An extension aquaponics manual says typically 1-3% of total system|WAT_0006]], [[Truths/System Basics/WAT_0001 In a 3-month comparison of three tilapia-lettuce aquaponic systems,|WAT_0001]]). The rate depends on climate, season and crop.
- **When sludge is drained, sludge water is the largest loss:** 40-48 % of the refill water ([[Truths/Components and Design/WAT_0002 In the same comparison, fish sludge was the largest single water loss|WAT_0002]]).
- **When nothing is drained, plant transpiration is 77-87 % of the loss** ([[Truths/Plants and Light/WAT_0004 In an indoor bench-scale koi-basil deep water culture system with no|WAT_0004]], [[Truths/Components and Design/WAT_0002 In the same comparison, fish sludge was the largest single water loss|WAT_0002]]). Evaporation from open water makes up the rest.
- **Aquaponics and hydroponics use the same water per plant.** Aquaponics uses about 20 % more per kg because its yield is lower ([[Truths/Plants and Light/WAT_0008 In catfish-lettuce aquaponics compared with hydroponics, water use|WAT_0008]]).

## What it changes

1. Built 2026-12-03 (candidate, [[Project/Approvals/Approval Batch 030|Approval Batch 030]]): make-up water is a balance of transpiration, fish-side evaporation, sludge water, hydroponic flush and exchange (`src/water_balance.py`). The configurator, the fish-loop and decoupled checks show L/day and L/kg. The farm day snapshot and the dashboard show litres per day by cause.
2. Transpiration follows the site climate from 2026-12-04 (candidate, [[Project/Approvals/Approval Batch 031|Approval Batch 031]]): FAO-56 Hargreaves ET0 × greenhouse factor × crop factor. Karnataka coupled basil 102 L/kg (1.47 %/day); NL 148 L/kg (1.11 %/day).
3. Still open:
   - fish-side evaporation does not follow climate yet;
   - cooling-pad water is not counted;
   - the daily snapshot has no climate table.

## Gaps

- no measured basil L/kg at commercial scale;
- no water split at UVI scale or in a warm, dry climate;
- no primary crop transpiration coefficient;
- no cooling-pad water figure;
- the lettuce row of the global water footprint tables was not read;
- the Kloas 2015 full text was not read.

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Learnings/Growing Methods Compared|Growing Methods Compared]]
- [[Learnings/Fish Loop Check|Fish Loop Check]]
- [[Learnings/Decoupled Loop Check|Decoupled Loop Check]]
