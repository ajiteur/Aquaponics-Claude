---
fact_id: "FISH_0027"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "metwaly_2025_fish_physiol_biochem"
source_tier: "tier_2"
source_gate: "conditional"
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
  - species/tilapia
---

# FISH_0027

> A 74-day aquarium trial with 25 g Nile tilapia reported lower growth at 0.1 and 0.2 mg/L total ammonia nitrogen (final weight 36.9 and 24.0 g vs 45.0 g) and 47 percent mortality at 0.2 mg/L, at pH 7.5 and 26 C, which is only about 0.002 to 0.004 mg [[Reference/Explainers/Unionized Ammonia NH3|NH3]]-N/L by our conversion.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: 96 L aquaria, 50 percent daily water exchange, 3 percent body weight ration

## Source

- Source ID: `metwaly_2025_fish_physiol_biochem`
- Section: `Tables 4 and 7`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed, full text read, but ammonia was set and checked with a hobby test kit (API) that cannot resolve 0.01 to 0.2 mg/L.)
- Confidence: low. Reason: Effect level is 35 times below the El-Shafai 2004 no-effect level for un-ionised ammonia; likely a measurement or dosing problem. Kept as a conflicting record, not used in the model.
- Corroboration: conflicting; `metwaly_2025_fish_physiol_biochem`, `el_shafai_2004_aquaculture`, `lu_2023_aquac_nutr`
- Certainty (GRADE): low; downgraded for risk_of_bias (test-kit measurement below its resolution), inconsistency (conflicts with controlled NH3 trials)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile, temperature c 26, ph 7.5

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Species/Tilapia|Tilapia]]
