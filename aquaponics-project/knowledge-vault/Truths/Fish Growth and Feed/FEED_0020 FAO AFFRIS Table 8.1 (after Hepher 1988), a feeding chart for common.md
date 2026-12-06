---
fact_id: "FEED_0020"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_affris_common_carp_table8_1_pond_feeding_chart"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - species/common_carp
---

# FEED_0020

> FAO AFFRIS Table 8.1 (after Hepher 1988), a feeding chart for common carp in ponds in summer (water over 20 C), gives daily feed in grams per stocked fish by fish weight and stocking density (2,000-50,000 fish/ha): 20-50 g: 1-3 g; 50-100 g: 2-4 g; 100-200 g: 6-9 g; 200-300 g: 10-12 g; 500-600 g: 15-19 g; 900-1,000 g: 17-21 g; 1,100-1,200 g: 18-22 g per fish per day. Feed protein rises with density and size (12-30 %).

## Context

- system: carp ponds, summer, supplementary feed

## Source

- Source ID: `fao_affris_common_carp_table8_1_pond_feeding_chart`
- Section: `unknown`
- Source type: `official_reference_table`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO reference table citing Hepher (1988).)
- Confidence: medium. Reason: Per fish this is about 4-6 % of body weight at 150 g, 2.7-3.5 % at 550 g and 1.8-2.2 % at 950 g (our arithmetic at band midpoints). Agrees with Roy and Mraz (FEED_0019).
- Corroboration: corroborated; `fao_affris_common_carp_table8_1_pond_feeding_chart`, `roy_mraz_2025_frov_methodics_211`
- Certainty (GRADE): moderate; downgraded for indirectness (pond fish with natural food; low-protein feeds)
- Rank: not recorded
- Qualifiers: species common_carp, temperature c >20, life stage 20-1,200 g, system type earthen pond

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 047: accept FEED_0020
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Common Carp|Common Carp]]
