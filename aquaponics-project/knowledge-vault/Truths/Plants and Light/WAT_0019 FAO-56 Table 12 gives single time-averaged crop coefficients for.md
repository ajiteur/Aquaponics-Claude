---
fact_id: "WAT_0019"
domain: "climate"
topic: "Plants and Light"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "fao_56_allen_1998"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - climate
  - candidate
  - topic/plants-light
  - topic/energy-climate
  - concept/water-use
  - species/lettuce
  - species/basil
---

# WAT_0019

> FAO-56 Table 12 gives single time-averaged crop coefficients for non-stressed, well-managed crops in subhumid climates (RHmin about 45%, u2 about 2 m/s): small vegetables Kc ini 0.7, Kc mid 1.05, Kc end 0.95; lettuce Kc mid 1.00 and Kc end 0.95; spinach Kc mid 1.00 and Kc end 0.95. Basil is not listed.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: field crops, FAO Penman-Monteith reference

## Source

- Source ID: `fao_56_allen_1998`
- Section: `unknown`
- Source type: `un_agency_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical standard (Tier 1); table read word for word.)
- Confidence: medium. Reason: Field values for a soil-grown crop with soil evaporation; a raft crop under cover has no soil evaporation and is harvested in short cycles, so the mid value is an upper estimate. Basil has no own value; the small-vegetables group is the nearest listed.
- Corroboration: single_source; `fao_56_allen_1998`
- Certainty (GRADE): moderate; downgraded for indirectness (field soil crop, not raft)
- Rank: not recorded
- Qualifiers: system type field_crops, species lettuce; small vegetables

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Basil|Basil]]
