---
fact_id: "NCD_0005"
domain: "plants"
topic: "Plants and Light"
type: "range"
confidence: "low"
status: "provisional"
source_id: "nguyen_2019_agronomy_9_224"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/nursery_condition_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - plants
  - candidate
  - topic/plants-light
  - concept/seedling-nursery
  - species/coriander
---

# NCD_0005

> Nguyen et al. (2019) raised coriander seedlings in sponge cubes (2.3 x 2.3 x 2.8 cm) under 150 µmol/m2/s for 16 h (DLI about 8.6 mol/m2/d, our arithmetic), air 25/22 C (light/dark), 60-80 percent relative humidity and 400 ppm CO2; nutrient solution (Otsuka formulation, EC 0.6 dS/m, pH 6.0) from 10 days after sowing; transplant to hydroponics at 18 days after sowing.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: plant factory

## Source

- Source ID: `nguyen_2019_agronomy_9_224`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed; seedling conditions are the method, not a tested treatment.)
- Confidence: low. Reason: Method values from one plant-factory lab; the same lab used the same seedling set-up in 2020 (Agronomy 10:413). Day 18 transplant agrees with the 11-19 day coriander range in the species sizing catalog.
- Corroboration: single_source; `nguyen_2019_agronomy_9_224`
- Certainty (GRADE): low; downgraded for indirectness (plant factory method, not a tested optimum)
- Rank: not recorded
- Qualifiers: species coriander, temperature c 25/22, system type plant factory propagation

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
- [[Species/Coriander|Coriander]]
