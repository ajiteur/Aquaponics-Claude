---
fact_id: "WAT_0024"
domain: "environment"
topic: "Energy and Climate"
type: "measurement"
confidence: "medium"
status: "provisional"
source_id: "tsafaras_2021_agwat_250_106807"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - environment
  - candidate
  - topic/energy-climate
  - topic/system-basics
  - concept/water-use
  - concept/greenhouse-cooling
---

# WAT_0024

> In Riyadh (desert) tomato greenhouses, evaporative cooling took 85% and 72% of all greenhouse water in a standard (L) and an improved-design (M) greenhouse; summer cooling water reached up to 35 and 20 L/m2/day, and cooling water per kg tomato was 89 and 45 L against 15.9 and 17.7 L for irrigation. The improved design (shading, better insulation and control) cut total water from 6,443 to 4,435 L/m2 per season.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: hydroponic tomato greenhouses, pad wall and fog cooling
- location: Riyadh, Saudi Arabia (desert)

## Source

- Source ID: `tsafaras_2021_agwat_250_106807`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1); open PDF read in part.)
- Confidence: medium. Reason: Measured in two commercial-scale research greenhouses for one season. Desert climate, so cooling needs are far higher than in Bengaluru. Agrees with Sabeh 2011 (cooling about two-thirds of water in Arizona) and cites Sabeh 2011 at 62 L/kg tomato for cooling.
- Corroboration: corroborated; `tsafaras_2021_agwat_250_106807`, `sabeh_2011_tasabe_54_1069`
- Certainty (GRADE): moderate; downgraded for indirectness (desert climate, tomato)
- Rank: not recorded
- Qualifiers: system type greenhouse, location Saudi Arabia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
