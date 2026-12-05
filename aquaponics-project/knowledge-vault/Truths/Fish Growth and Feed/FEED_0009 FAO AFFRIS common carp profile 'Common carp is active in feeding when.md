---
fact_id: "FEED_0009"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_affris_common_carp_feeding_habits"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-temperature-response
  - concept/fish-feeding-ration
  - species/common_carp
---

# FEED_0009

> FAO AFFRIS common carp profile: 'Common carp is active in feeding when the water temperature is over 18-20 oC'; the optimum temperature of growing is between 20 and 25 C; feeding becomes less intensive at about 15-16 C; 'Feeding practically stops if the water temperature sinks under about 8 oC'; under about 5 C carp hibernate.

## Context

- system: pond culture

## Source

- Source ID: `fao_affris_common_carp_feeding_habits`
- Section: `unknown`
- Source type: `official_species_profile`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO species profile, quoted.)
- Confidence: medium. Reason: Official profile; the optimum agrees with FAO CASIP 23-30 C best growth (CARP_0001) in direction. Pond-based context.
- Corroboration: corroborated; `fao_affris_common_carp_feeding_habits`, `fao_casip_common_carp`
- Certainty (GRADE): moderate; downgraded for indirectness (pond culture)
- Rank: not recorded
- Qualifiers: species common_carp

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 039 A9: accept FEED_0009
- Record: Approval Batches 039 and 040, approved as recommended (project chat 2026-12-05 04:32 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Common Carp|Common Carp]]
