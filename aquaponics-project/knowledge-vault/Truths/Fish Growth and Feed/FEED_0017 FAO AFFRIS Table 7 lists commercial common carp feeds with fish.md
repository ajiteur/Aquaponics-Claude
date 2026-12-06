---
fact_id: "FEED_0017"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_affris_common_carp_table7_commercial_feeds"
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
  - concept/fish-life-stages
  - species/common_carp
---

# FEED_0017

> FAO AFFRIS Table 7 lists commercial common carp feeds with fish weight and feed size. For tank or cage culture: Aller Aqua carp starter 1 g: 0.5-1 mm; 1-3 g: 0.9-1.6 mm; 2-20 g: 1.3-2 mm; carp grower 1, 15-300 g: 2-4 mm. Coppens CarpCo crumbles <0.2-10 g: 0.2-1.5 mm; Carpco Start Premium 2-15 g: 1-1.5 mm; Carpco Excellent 8-15 g: 1.5 mm; Carpco Grower EF1 15-50 g: 2 mm; Carpco grower and standard feeds 50-2,000 g: 3-6 mm. Pond feeds: Aller Aqua grower 3, 250-1,500 g: 5 mm; Haltap fingerling 3-50 g: 0.5-3 mm, grower 50-1,500 g: 0.5-5 mm.

## Context

- system: commercial carp feeds, tank/cage and pond

## Source

- Source ID: `fao_affris_common_carp_table7_commercial_feeds`
- Section: `unknown`
- Source type: `official_reference_table`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO reference table that compiles manufacturer product data.)
- Confidence: medium. Reason: Two manufacturers agree on the size steps; matches Huisman's pellet use by weight (FEED_0016). Product ranges overlap, so band edges are a reading, not a rule.
- Corroboration: corroborated; `fao_affris_common_carp_table7_commercial_feeds`, `huisman_1974_carp_thesis_wageningen`
- Certainty (GRADE): moderate; downgraded for imprecision (overlapping product weight ranges)
- Rank: not recorded
- Qualifiers: species common_carp, life stage fry to 2,000 g

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 047: accept FEED_0017
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Common Carp|Common Carp]]
