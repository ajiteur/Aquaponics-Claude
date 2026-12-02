---
fact_id: "OWQ_0044"
domain: "water_quality"
topic: "Plants and Light"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "mattson_2016_gpn_cornell_leafy_greens"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/plants-light
  - topic/energy-climate
  - concept/water-temperature-limits
  - species/lettuce
---

# OWQ_0044

> Lettuce air setpoints of about 24/19 C day/night at 50-70 percent humidity are recommended for controlled environments, while a growth-chamber note found yield greatest at 28-30 C air, falling steeply above 31 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: CEA

## Source

- Source ID: `mattson_2016_gpn_cornell_leafy_greens`
- Section: `unknown`
- Source type: `trade_article_by_extension`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Extension-authored trade article and agency note, Tier 2.)
- Confidence: low. Reason: Practice setpoints and one chamber note differ (light and CO2 conditions differ); air, not water, temperature.
- Corroboration: conflicting; `mattson_2016_gpn_cornell_leafy_greens`, `usda_ars_2004_hydroponic_lettuce_yields`
- Certainty (GRADE): low; downgraded for inconsistency (sources disagree or use different bases), indirectness (other species, system, scale or water than coupled tilapia aquaponics)
- Rank: not recorded
- Qualifiers: species Lactuca sativa

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Species/Lettuce|Lettuce]]
