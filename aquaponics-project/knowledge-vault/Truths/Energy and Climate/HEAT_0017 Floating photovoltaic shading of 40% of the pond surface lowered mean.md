---
fact_id: "HEAT_0017"
domain: "environment"
topic: "Energy and Climate"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "lee_2025_fishes_10_490"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/heating_climate_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - environment
  - candidate
  - topic/energy-climate
  - topic/fish-growth-feed
  - concept/water-temperature-control
---

# HEAT_0017

> Floating photovoltaic shading of 40% of the pond surface lowered mean water temperature and the daily temperature range compared with no shade, without reducing final body weight; survival was higher with shade (Japanese and Asian sea bass, two outdoor pond trials).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: outdoor earthen ponds, floating PV shading 0 vs 40%
- location: Taiwan

## Source

- Source ID: `lee_2025_fishes_10_490`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1); abstract only.)
- Confidence: low. Reason: Abstract only, no degree values, one pond per treatment, not tilapia. Direction agrees with Dayrit 2023.
- Corroboration: corroborated; `lee_2025_fishes_10_490`, `dayrit_2023_fishes_8_322`
- Certainty (GRADE): low; downgraded for imprecision (abstract only), indirectness (not tilapia)
- Rank: not recorded
- Qualifiers: system type pond, species Lateolabrax japonicus; Lates calcarifer

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Water Temperature Control and Measurement|Water Temperature Control and Measurement]]
