---
fact_id: "NUR_0006"
domain: "biology"
topic: "Plants and Light"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "fao_2014_somerville_small_scale_aquaponics"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/nursery_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/plants-light
  - concept/seedling-nursery
  - species/lettuce
  - species/basil
---

# NUR_0006

> The FAO small-scale aquaponics manual gives for lettuce: 'Germination time and temperature: 3-7 days; 13-21 °C'; seedlings 'transplanted in aquaponic units at three weeks when plants have at least 2-3 true leaves'; 'Growth time: 24-32 days (longer for some varieties)'. For basil: seeds need 'a reasonably high and stable temperature to initiate germination (20-25 °C)', germination 6-7 days; 'Transplant new seedlings into the aquaponic unit when the seedlings have 4-5 true leaves'; 'Growth time: 5-6 weeks (start harvesting when plant is 15 cm)'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics (media bed, NFT, DWC)

## Source

- Source ID: `fao_2014_somerville_small_scale_aquaponics`
- Section: `unknown`
- Source type: `un_agency_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO manual (Tier 1), but the FAO PDF host was blocked from the container; the text was read from a third-party mirror that names the FAO title and authors. Not checked against the FAO PDF.)
- Confidence: medium. Reason: The only aquaponic source with transplant stages for both crops. Its basil leaf stage (4-5) is older than the raft trial's 2-3 true leaves (NUR_0008): a context split on plant size, not averaged.
- Corroboration: corroborated; `fao_2014_somerville_small_scale_aquaponics`, `aces_anr2954_transplant_production`, `ciriello_2023_plants_basil_raft`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read from a mirror, not the FAO original)
- Rank: not recorded
- Qualifiers: system type aquaponic_small_scale

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Basil|Basil]]
