---
fact_id: "WAT_0013"
domain: "system_comparison"
topic: "Fish Growth and Feed"
type: "comparison"
confidence: "low"
status: "provisional"
source_id: "eumofa_2020_ras_eu"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_comparison
  - candidate
  - topic/fish-growth-feed
  - topic/system-basics
  - concept/water-use
  - concept/growing-methods
---

# WAT_0013

> Danish model-type III recirculating trout farms use a maximum of about 3,600 L of new water per kg of fish produced, with water intake roughly 15-25 times lower than traditional flow-through farms; fully recirculating RAS are defined as systems with a recycle ratio above 90%.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Danish model-type III trout farms, partial recirculation
- location: Denmark

## Source

- Source ID: `eumofa_2020_ras_eu`
- Section: `unknown`
- Source type: `official_eu_report`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Official EU market observatory report (Tier 2), read from a third-party mirror.)
- Confidence: low. Reason: Read from an extracted summary of the PDF, not word for word. Trout farms with partial recirculation, so the figure is far above the 240-1,000 L/kg of intensive RAS in Calone 2019.
- Corroboration: corroborated; `eumofa_2020_ras_eu`, `calone_2019_stoten_catfish_lettuce`
- Certainty (GRADE): low; downgraded for indirectness (trout, partial recirculation, read from a summary)
- Rank: not recorded
- Qualifiers: system type ras, location Denmark, species rainbow trout

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
