---
fact_id: "LET_0004"
domain: "system_design"
topic: "Plants and Light"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "srac_454_rakocy_masser_losordo"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/lettuce_crop_cycle_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - system_design
  - accepted
  - topic/plants-light
  - concept/planting-density
  - concept/feed-to-plant-ratio
  - species/lettuce
---

# LET_0004

> SRAC 454 design examples for the UVI raft system grow Bibb lettuce at 29.3 plants per square meter for three weeks at a feeding rate of 60 g per square meter per day, and green leaf lettuce at 16 plants per square meter for four weeks at 80 g per square meter per day.

## Context

- system: UVI commercial-scale coupled DWC raft (design examples)
- location: St. Croix, US Virgin Islands

## Source

- Source ID: `srac_454_rakocy_masser_losordo`
- Section: `unknown`
- Source type: `extension_publication`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Extension fact sheet by the UVI system's lead researcher (Tier 1 in the Trusted Source Map). Read via web-fetch; the first part verbatim, the later part only as a summary.)
- Confidence: medium. Reason: Worked design examples, not trial results. The Bibb density and period agree with Anderson et al. 2017 (30 plants/m2, 23 days in two of three trials).
- Corroboration: corroborated; `srac_454_rakocy_masser_losordo`, `anderson_2017_butterhead_aquaponic_ph`
- Certainty (GRADE): moderate; downgraded for indirectness (design examples, not measured trials)
- Rank: not recorded
- Qualifiers: species lettuce, system type coupled_aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 026 D4: accept LET_0004
- Record: Approval Batches 026 and 027, approved as recommended (project chat 2026-12-03 23:23 Europe/Amsterdam)

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Planting Density|Planting Density]]
- [[Concepts/Feed-to-Plant Ratio|Feed-to-Plant Ratio]]
- [[Species/Lettuce|Lettuce]]
