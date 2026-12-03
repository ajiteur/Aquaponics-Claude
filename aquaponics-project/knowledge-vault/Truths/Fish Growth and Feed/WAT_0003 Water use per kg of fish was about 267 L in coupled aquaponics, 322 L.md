---
fact_id: "WAT_0003"
domain: "system_comparison"
topic: "Fish Growth and Feed"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "zhu_2024_rcr_208_107716"
source_tier: "tier_1"
source_gate: "trusted"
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
  - species/tilapia
---

# WAT_0003

> Water use per kg of fish was about 267 L in coupled aquaponics, 322 L in decoupled aquaponics and 220 L with anaerobic digestion (the same water also grew 339-368 kg of lettuce); the water exchange rate was 165-260 L per kg feed, within the 100-1000 L/kg feed range of conventional RAS.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: pilot CAP, DAP and CAP-AD aquaponics, tilapia

## Source

- Source ID: `zhu_2024_rcr_208_107716`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1).)
- Confidence: low. Reason: The L/kg feed range was read word for word; the L/kg fish values were read from a summary of Table 2 and match our own arithmetic from the stated volumes and fish biomass (322, 266, 221). Per-kg-fish figures give all water to the fish although it also grew lettuce.
- Corroboration: corroborated; `zhu_2024_rcr_208_107716`, `calone_2019_stoten_catfish_lettuce`
- Certainty (GRADE): low; downgraded for imprecision (one pilot per type), indirectness (allocation of shared water to fish only)
- Rank: not recorded
- Qualifiers: system type coupled_and_decoupled_aquaponics, species tilapia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Species/Tilapia|Tilapia]]
