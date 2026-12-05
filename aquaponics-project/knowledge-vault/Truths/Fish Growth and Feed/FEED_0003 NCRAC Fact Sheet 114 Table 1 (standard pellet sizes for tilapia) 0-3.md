---
fact_id: "FEED_0003"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "ncrac_114_riche_garling_2003"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - species/tilapia
---

# FEED_0003

> NCRAC Fact Sheet 114 Table 1 (standard pellet sizes for tilapia): 0-3 g #00 or #0, 3-10 g #1, 10-25 g #2, 25-40 g #3, 40-100 g 3/32 inch, over 100 g 1/8 inch; 'Fish larger than 40 grams should be fed pellets'; 'Daily feed rations should be adjusted weekly between the range of 5-30 grams, and once every two weeks beyond 30 grams.' Table 2 (NRC 1993, 28 C) gives daily feed as percent of body weight: 0-1 g 30-10, 1-5 g 10-6, 5-20 g 6-4, 20-100 g 4-3, over 100 g 3-1.5.

## Context

- system: intensive recirculating tanks

## Source

- Source ID: `ncrac_114_riche_garling_2003`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Regional aquaculture center extension fact sheet; values read from the PDF text.)
- Confidence: medium. Reason: Tier 1; the ration table matches FAO AFFRIS Table 28 (FST_0007) and is close to SRAC 282 Table 1 (in the tilapia profile). Pellet-size steps differ from SRAC 282 (FEED_0004): manufacturers use different size codes.
- Corroboration: corroborated; `ncrac_114_riche_garling_2003`, `srac_282_tank_culture_tilapia_2009`, `fao_affris_tilapia_table_28`
- Certainty (GRADE): moderate; downgraded for inconsistency (pellet size codes differ between sources)
- Rank: not recorded
- Qualifiers: species tilapia, temperature c 28 (Table 2), system type recirculating aquaculture

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 039 A3: accept FEED_0003
- Record: Approval Batches 039 and 040, approved as recommended (project chat 2026-12-05 04:32 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
