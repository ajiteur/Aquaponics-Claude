---
fact_id: "FEED_0022"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - species/tilapia
---

# FEED_0022

> FAO TP 589 (section 8.4.1, fish feeding and growth rates, tilapia in a 1 000 litre tank): 'newly stocked fingerling-sized fish weigh about 50 grams. Juvenile fish can be fed about 3 percent of their body weight per day'; 40 fingerlings 'would weigh 2 000 g, and together they would eat approximately 60 g of fish feed per day'; after 2-3 months the fish weigh 80-100 g each (3 200-4 000 g) and 'should be able to eat 80-100 g of feed per day' (about 2.5 percent, our arithmetic); at 500 g each (20 000 g) they 'eat 200 g of fish feed per day' (1 percent, our arithmetic). 'Continue to feed the fish as much as they will eat, but increase the ration slowly to prevent wasted food.' 'For tilapia grown in good water quality at 25 °C, it takes 6-8 months to grow from as stocking size of 50 g to a harvest size of 500 g.'

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; quotes checked word for word.)
- Confidence: medium. Reason: Official FAO manual for small-scale aquaponics. Context split with SRAC 282 tank culture (FEED_0004 and the model size table): FAO's 3 percent for 50 g juveniles is the low end of the SRAC 18-75 g band (3-5 percent), and FAO's 1 percent at 500 g sits below the SRAC band above 150 g (1.5-3 percent) but matches its text for market-size fish ('usually 1.0 to 1.5 percent of the biomass'). FAO gives a worked example, not a trial; FAO rations are a cautious small-unit case.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for imprecision (worked example, not a measured trial)
- Rank: not recorded
- Qualifiers: species tilapia, life stage fingerling to harvest (50-500 g), system type small-scale aquaponics, temperature c 25

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 048 C1: accept FEED_0022
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
