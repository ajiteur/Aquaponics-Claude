---
fact_id: "WAT_0009"
domain: "system_comparison"
topic: "System Basics"
type: "comparison"
confidence: "medium"
status: "accepted"
source_id: "barbosa_2015_ijerph_12_6879"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - system_comparison
  - accepted
  - topic/system-basics
  - topic/plants-light
  - concept/water-use
  - concept/growing-methods
  - species/lettuce
---

# WAT_0009

> A model of lettuce in Yuma, Arizona gave 20 ± 3.8 L/kg/y of water for a hydroponic greenhouse (NFT, plant evapotranspiration plus 10% for flushing) against 250 ± 25 L/kg/y for conventional flood-furrow field production (965 L/m2 per crop), 13 ± 2.7 times less water, with 41 ± 6.1 vs 3.9 ± 0.21 kg/m2/y yield and 82 ± 11 times more energy.

## Context

- system: modelled hydroponic NFT greenhouse vs conventional field lettuce
- location: Yuma, Arizona

## Source

- Source ID: `barbosa_2015_ijerph_12_6879`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1).)
- Confidence: medium. Reason: Modelled, not measured, for one hot desert site; the hydroponic figure leaves out cooling-pad water. The field figure is within the global average of about 300 L/kg for vegetables (Mekonnen & Hoekstra 2011), and the hydroponic figure is close to the measured 10-21 L/kg of Calone 2019.
- Corroboration: corroborated; `barbosa_2015_ijerph_12_6879`, `mekonnen_hoekstra_2011_hess_15_1577`, `calone_2019_stoten_catfish_lettuce`
- Certainty (GRADE): moderate; downgraded for indirectness (modelled, one hot site, no cooling water)
- Rank: not recorded
- Qualifiers: system type hydroponic_vs_field, location Arizona, USA, species lettuce

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 029 A9: accept WAT_0009
- Record: Approval Batches 028 and 029, approved as recommended (project chat 2026-12-04 00:00 Europe/Amsterdam)

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Lettuce|Lettuce]]
