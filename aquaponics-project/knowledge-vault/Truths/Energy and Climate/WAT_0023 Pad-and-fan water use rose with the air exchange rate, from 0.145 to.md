---
fact_id: "WAT_0023"
domain: "environment"
topic: "Energy and Climate"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "sabeh_2006_actahort_719_46"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - environment
  - accepted
  - topic/energy-climate
  - concept/water-use
  - concept/greenhouse-cooling
---

# WAT_0023

> Pad-and-fan water use rose with the air exchange rate, from 0.145 to 0.387 g m-2 s-1 as air exchange rose from 0.017 to 0.079 m3 m-2 s-1 (about 12.5-33.4 L/m2/day if sustained, our arithmetic); at the control setting it was 14.8 L/m2/day against 8.9 L/m2/day for tomato irrigation (Tucson summer, 38.5 C, 15% RH).

## Context

- system: greenhouse, pad-and-fan cooling, variable ventilation rate
- location: Tucson, Arizona, USA

## Source

- Source ID: `sabeh_2006_actahort_719_46`
- Section: `unknown`
- Source type: `peer_reviewed_conference`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed symposium paper (Tier 1); abstract read.)
- Confidence: medium. Reason: Measured in one greenhouse; abstract only. Same research group as WAT_0022, so not independent, but Tsafaras 2021 gives the same order (up to 20-35 L/m2/day in Riyadh summer). Our psychrometric arithmetic for Tucson conditions (about 1 L/m2/h at 8 cfm/ft2) agrees.
- Corroboration: corroborated; `sabeh_2006_actahort_719_46`, `sabeh_2011_tasabe_54_1069`, `tsafaras_2021_agwat_250_106807`
- Certainty (GRADE): moderate; downgraded for indirectness (hot dry summer, not tropical)
- Rank: not recorded
- Qualifiers: system type greenhouse, location USA (semi-arid)

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 032 A2: accept WAT_0023
- Record: Approval Batches 032 and 034, approved as recommended (project chat 2026-12-04 17:35 Europe/Amsterdam)

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
