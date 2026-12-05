---
fact_id: "FEED_0001"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "ncrac_114_riche_garling_2003"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - species/tilapia
---

# FEED_0001

> NCRAC Fact Sheet 114: 'Fry should be fed as many as 8-10 times a day'; 'Fingerlings also grow fast and should be fed at least four times a day'; the fact sheet says the optimal interval between feedings is 4-5 hours, depending on the energy and composition of the diet.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: intensive recirculating tanks

## Source

- Source ID: `ncrac_114_riche_garling_2003`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Regional aquaculture center extension fact sheet; values read from the PDF text.)
- Confidence: medium. Reason: Tier 1 extension guidance; the counts agree with FAO AFFRIS Table 28 (8 feeds for early fry, 4 for fry, 2 for juveniles, FST_0007) and FAO TP 589 (two or three meals for bigger fish, FEED_0005). It gives no count for fish above fingerling size.
- Corroboration: corroborated; `ncrac_114_riche_garling_2003`, `fao_affris_tilapia_table_28`, `fao_tp589_somerville_2014_farmhub`
- Certainty (GRADE): moderate; downgraded for imprecision (counts are guidance, not a trial result)
- Rank: not recorded
- Qualifiers: species tilapia, life stage fry and fingerlings, system type recirculating aquaculture

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
