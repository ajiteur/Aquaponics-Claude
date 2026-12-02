---
fact_id: "FISH_0011"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "schrama_2012_bjn"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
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

# FISH_0011

> Nile tilapia (75 to 170 g, 27.7 C, recirculation) fed about 30 and 80 percent of satiation needed about 1.1 to 1.7 g feed per kg^0.8 body weight per day just for upkeep (our arithmetic on Table 2); maintenance energy was 56 to 62 kJ ME per kg^0.8 per day at 28 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia, male GMT
- system: 200 L aquaria on one recirculation system, purified fat or starch diets

## Source

- Source ID: `schrama_2012_bjn`
- Section: `Table 2; Results and Discussion`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (British Journal of Nutrition, measured balance trial.)
- Confidence: low. Reason: Table 2 and the maintenance energy read verbatim, but the g feed upkeep is our two-point arithmetic, the feed basis is probably dry matter, and aquaponic and pond sources imply higher apparent upkeep.
- Corroboration: single_source; `schrama_2012_bjn`
- Certainty (GRADE): low; downgraded for indirectness (indirect evidence (other system, species, scale or derived))
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
