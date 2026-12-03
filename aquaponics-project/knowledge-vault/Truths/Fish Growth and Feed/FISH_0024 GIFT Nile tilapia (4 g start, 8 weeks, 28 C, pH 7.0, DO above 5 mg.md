---
fact_id: "FISH_0024"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "lu_2023_aquac_nutr"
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
  - topic/nitrogen-cycle
  - concept/ammonia-toxicity
  - concept/fish-feeding-ration
  - species/tilapia
---

# FISH_0024

> GIFT Nile tilapia (4 g start, 8 weeks, 28 C, pH 7.0, DO above 5 mg/L) fed to satiation on the same diet reached 42.0 g at 0.88 mg/L un-ionised ammonia vs 68.5 g at 0.02 mg/L, with better feed efficiency (0.98 vs 0.81) and 93 vs 96 percent survival; by our arithmetic they ate about 0.48 times as much feed, so the growth loss came through appetite.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia (GIFT)
- system: indoor tanks, 50 percent water change every 2 days, NH4Cl dosed

## Source

- Source ID: `lu_2023_aquac_nutr`
- Section: `Table 2`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture Nutrition, replicated tanks; full text read.)
- Confidence: medium. Reason: Full text read, but whether 0.88 mg/L is NH3 or NH3-N is not stated, and intake is our arithmetic from weight gain and feed efficiency. One level only.
- Corroboration: conflicting; `lu_2023_aquac_nutr`, `el_sherif_el_feky_2008_via_kubitza_2026`, `el_shafai_2004_aquaculture`
- Certainty (GRADE): moderate; downgraded for imprecision (one exposure level; N basis unstated)
- Rank: not recorded
- Qualifiers: species Nile tilapia (GIFT), life stage juvenile, temperature c 28, ph 7.0

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
