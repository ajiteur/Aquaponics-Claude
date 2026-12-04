---
fact_id: "FST_0007"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_affris_tilapia_table_28"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-life-stages
  - concept/fish-feeding-ration
  - species/tilapia
---

# FST_0007

> FAO AFFRIS Table 28 names tilapia stages by weight for intensive farming: early fry 0-1 g (30-10 percent of body weight a day, 8 feeds), fry 1-5 g (10-6 percent, 4 feeds), fingerling 5-20 g (6-4 percent), juvenile 20-100 g (4-3 percent, 2 feeds), grower 100-250 g (3-2 percent) and grower over 250 g (2-1.5 percent); broodstock 150-300 g.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: intensive cages, tanks and ponds

## Source

- Source ID: `fao_affris_tilapia_table_28`
- Section: `unknown`
- Source type: `official_reference_table`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO reference table; stage names and weight bands are clear, but the stocking-density cells were ambiguous in the text read and are not used.)
- Confidence: medium. Reason: Tier 1 table; the feeding bands agree with SRAC (FISH_0002). Density cells are not recorded because the table layout could not be read with certainty.
- Corroboration: corroborated; `fao_affris_tilapia_table_28`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (table layout read through a text extract)
- Rank: not recorded
- Qualifiers: species tilapia, life stage 0 g to market

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
