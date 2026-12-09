---
fact_id: "PFQ_0004"
domain: "operations"
topic: "System Basics"
type: "finding"
confidence: "low"
status: "provisional"
source_id: "kiu_teoh_ooi_2025_asmsj_20_2"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/problem_frequency_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/system-basics
  - concept/plant-pests-diseases
  - concept/fish-diseases
  - concept/energy-use
---

# PFQ_0004

> Survey of 13 commercial aquaponics farms in Malaysia (Kiu, Teoh, Ooi 2025): 'The biggest challenge faced by the aquaponics farm based on this survey (Figure 5) was plant pests and diseases (92%)', then 'financial issues (77%), nutrient imbalance, pH instability (62%)', 'marketing (46%), lack of skilful workers (46%) and fish pests and diseases (46%)', 'lack of labour force (38%), unstable electric supply (23%)', 'weather and climate change, technical problems of their aquaponics systems (23%)', 'postharvest problems (15%), sourcing good quality fish fingerlings and crop seeds (8%)'. Shares are of farms naming the challenge; no period is given.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: commercial aquaponics farms
- region: Malaysia

## Source

- Source ID: `kiu_teoh_ooi_2025_asmsj_20_2`
- Section: `unknown`
- Source type: `peer_reviewed_survey`

## Reliability

- Source tier: tier_2
- Source gate: conditional (National academy journal, labelled a preliminary study; 13 farms only. Quotes checked in the PDF.)
- Confidence: low. Reason: Pest and disease ranking agrees with Suárez-Cáceres et al. 2022 (PFQ_0001-0003). The power, nutrient and pH shares have no second survey: low.
- Corroboration: corroborated; `kiu_teoh_ooi_2025_asmsj_20_2`, `suarez_caceres_2022_aquacult_int_30_517`
- Certainty (GRADE): low; downgraded for imprecision (13 farms), indirectness (tropical commercial farms, no period)
- Rank: not recorded
- Qualifiers: system type aquaponics (mixed designs)

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Plant Pests and Diseases|Plant Pests and Diseases]]
- [[Concepts/Fish Diseases and Parasites|Fish Diseases and Parasites]]
- [[Concepts/Energy Use|Energy Use]]
