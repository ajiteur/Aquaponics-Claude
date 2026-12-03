---
fact_id: "WAT_0007"
domain: "system_comparison"
topic: "Fish Growth and Feed"
type: "comparison"
confidence: "medium"
status: "accepted"
source_id: "calone_2019_stoten_catfish_lettuce"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - system_comparison
  - accepted
  - topic/fish-growth-feed
  - topic/system-basics
  - concept/water-use
  - concept/growing-methods
  - species/tilapia
---

# WAT_0007

> In a European catfish RAS the water balance was 555 L/day in, of which 32 L/day was lost by evaporation and 460 L/day was discarded; adding lettuce aquaponics could cut the input to the water lost by evaporation (about 50 L/day). Water use was 0.59 m3 per kg catfish, against 0.24 m3/kg reported for tilapia RAS, 0.5-0.7 m3/kg in super-intensive recirculation, about 1 m3/kg in RAS on average and up to 45 m3/kg in extensive ponds (Verdegem et al. 2006, cited).

## Context

- system: pilot catfish RAS with lettuce aquaponics, Germany

## Source

- Source ID: `calone_2019_stoten_catfish_lettuce`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1); author manuscript read.)
- Confidence: medium. Reason: Measured balance for one RAS; the tilapia, RAS and pond figures are literature values the paper cites. The RAS-to-pond gap agrees in direction with EUMOFA (RAS intake 15-25 times lower than flow-through). Published values may differ slightly from the manuscript.
- Corroboration: corroborated; `calone_2019_stoten_catfish_lettuce`, `eumofa_2020_ras_eu`, `zhu_2024_rcr_208_107716`
- Certainty (GRADE): moderate; downgraded for indirectness (catfish, cited tilapia value)
- Rank: not recorded
- Qualifiers: system type ras, species African catfish; tilapia (cited)

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 029 A7: accept WAT_0007
- Record: Approval Batches 028 and 029, approved as recommended (project chat 2026-12-04 00:00 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Tilapia|Tilapia]]
