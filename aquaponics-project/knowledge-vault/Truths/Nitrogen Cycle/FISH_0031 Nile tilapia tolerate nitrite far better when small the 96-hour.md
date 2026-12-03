---
fact_id: "FISH_0031"
domain: "biology"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "atwood_2001_naja"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/nitrogen-cycle
  - topic/fish-growth-feed
  - concept/nitrite-nitrate-limits
  - species/tilapia
---

# FISH_0031

> Nile tilapia tolerate nitrite far better when small: the 96-hour median lethal concentration was 81 mg nitrite-N/L for 4.4 g fish but 8 mg/L for 91 g fish, and adding chloride (calcium or sodium chloride) protected both sizes.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: acute laboratory test

## Source

- Source ID: `atwood_2001_naja`
- Section: `abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (North American Journal of Aquaculture, standard acute toxicity test.)
- Confidence: medium. Reason: Abstract read; chloride-level LC50s (81 at 6 mg Cl/L, 338 at 375 mg Cl/L) come via Kubitza 2026. Acute lethality, not growth.
- Corroboration: corroborated; `atwood_2001_naja`, `kubitza_2026_gsa`
- Certainty (GRADE): moderate; downgraded for indirectness (acute lethality, not chronic growth)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile and adult

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Species/Tilapia|Tilapia]]
