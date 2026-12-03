---
fact_id: "WAT_0011"
domain: "system_comparison"
topic: "Plants and Light"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "pennisi_2020_scihort_272_109508"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_comparison
  - candidate
  - topic/plants-light
  - topic/system-basics
  - concept/water-use
  - concept/supplemental-lighting
  - species/lettuce
  - species/basil
---

# WAT_0011

> In growth chambers under red and blue LEDs (21-day cycle, 100 plants/m2, one 1 L hydroponic jar per plant), water use rose with light from 0.48 to 0.95 L per lettuce plant and from 0.38 to 0.69 L per basil plant; at 250 umol/m2/s shoot fresh weight was 61.1 g lettuce and 25.0 g basil, about 15.5 L/kg lettuce and 27.6 L/kg basil (our arithmetic).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: indoor growth chambers, individual hydroponic jars
- location: Bologna, Italy

## Source

- Source ID: `pennisi_2020_scihort_272_109508`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1).)
- Confidence: low. Reason: Water values are 'data not shown' in the paper, and the lettuce 0.95 L is a mean over 200-300 umol/m2/s, so the per-kg values are indicative. Closed chambers, no evaporation from open water and no condensate recovery counted. Lettuce value is close to the 20 L/kg hydroponic model (Barbosa 2015).
- Corroboration: corroborated; `pennisi_2020_scihort_272_109508`, `barbosa_2015_ijerph_12_6879`
- Certainty (GRADE): low; downgraded for indirectness (chamber, single-plant jars), imprecision (data not shown, derived per kg)
- Rank: not recorded
- Qualifiers: system type indoor_hydroponic, location Italy, species lettuce; basil

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Supplemental Lighting|Supplemental Lighting]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Basil|Basil]]
