---
fact_id: "WAT_0022"
domain: "environment"
topic: "Energy and Climate"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "sabeh_2011_tasabe_54_1069"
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
  - topic/system-basics
  - concept/water-use
  - concept/greenhouse-cooling
---

# WAT_0022

> In a single-span tomato greenhouse in Tucson, Arizona (March-October 2006), pad-and-fan cooling used 1,450 L/m2 against 780 L/m2 for irrigation (about 65% of the water, our arithmetic), with a pad-and-fan peak of 11 L/m2/day against 4.3-7.2 L/m2/day for irrigation; water use efficiency was 30 kg/m3 for irrigation, 16 kg/m3 for pad-and-fan and 11 kg/m3 in total.

## Context

- system: single-span greenhouse, tomato, pad-and-fan cooling
- location: Tucson, Arizona, USA (semi-arid)

## Source

- Source ID: `sabeh_2011_tasabe_54_1069`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1); abstract and summary read.)
- Confidence: medium. Reason: Measured over eight months in one greenhouse in a hot, dry climate. Agrees with the same group's 2006 measurement (14.8 vs 8.9 L/m2/day) and with Tsafaras 2021 in Riyadh (cooling 72-85% of greenhouse water). Semi-arid climate, so the share is higher than in a milder or more humid site.
- Corroboration: corroborated; `sabeh_2011_tasabe_54_1069`, `sabeh_2006_actahort_719_46`, `tsafaras_2021_agwat_250_106807`
- Certainty (GRADE): moderate; downgraded for indirectness (tomato, semi-arid desert climate)
- Rank: not recorded
- Qualifiers: system type greenhouse, location USA (semi-arid)

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 032 A1: accept WAT_0022
- Record: Approval Batches 032 and 034, approved as recommended (project chat 2026-12-04 17:35 Europe/Amsterdam)

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
