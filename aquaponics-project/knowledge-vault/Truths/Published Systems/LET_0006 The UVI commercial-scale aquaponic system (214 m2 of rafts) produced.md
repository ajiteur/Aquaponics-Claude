---
fact_id: "LET_0006"
domain: "operations"
topic: "Published Systems"
type: "finding"
confidence: "medium"
status: "provisional"
source_id: "uvi_aquaponic_system_design"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/lettuce_crop_cycle_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/published-systems
  - topic/plants-light
  - concept/planting-density
  - species/lettuce
---

# LET_0006

> The UVI commercial-scale aquaponic system (214 m2 of rafts) produced leaf lettuce at 1,404 cases a year, 24-30 heads per case and 27 cases a week, with staggered planting; no head or case mass is given.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: UVI commercial-scale coupled DWC raft, six hydroponic tanks, 214 m2
- location: St. Croix, US Virgin Islands, tropical

## Source

- Source ID: `uvi_aquaponic_system_design`
- Section: `unknown`
- Source type: `extension_publication`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Summary sheet by the UVI research group; UVI system reports are Tier 1 in the Trusted Source Map.)
- Confidence: medium. Reason: SRAC 454 (same group) gives 1,400 cases of lettuce a year for the same system, so the count agrees; without head mass it gives heads, not kg (1,404 x 24-30 / 214 = 157-197 heads/m2/yr, our arithmetic).
- Corroboration: corroborated; `uvi_aquaponic_system_design`, `srac_454_rakocy_masser_losordo`
- Certainty (GRADE): moderate; downgraded for indirectness (same research group for both sources; no mass)
- Rank: not recorded
- Qualifiers: species lettuce, system type coupled_aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Published Systems/Published Systems|Published Systems]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Planting Density|Planting Density]]
- [[Species/Lettuce|Lettuce]]
