---
fact_id: "CYT_0008"
domain: "operations"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "usda_ars_green_stocker_tilapia_biofloc"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/cycle_timeline_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-09"
tags:
  - truth
  - operations
  - accepted
  - topic/fish-growth-feed
  - concept/fish-life-stages
  - concept/fish-production-density
  - species/tilapia
---

# CYT_0008

> USDA-ARS Stuttgart (Green, Rawles, McEntire, Ray, Lange and Farmer; World Aquaculture Society meeting abstract, year not shown): tilapia fingerlings are 'often grown to stocker size (ca. 100-150 g/fish)' before the population is thinned for grow-out to market size; in a 78-day outdoor biofloc trial, 12.9 g hybrid tilapia stocked at 100-300 fish/m2 reached a mean of 155.2 to 81.4 g as density rose, with 94.5 % survival and 20.1-30.5 kg/m3.

## Context

- system: outdoor biofloc tanks
- phase: nursery to stocker

## Source

- Source ID: `usda_ars_green_stocker_tilapia_biofloc`
- Section: `unknown`
- Source type: `conference_abstract`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Government research centre; conference abstract, not peer-reviewed in full.)
- Confidence: medium. Reason: Stocker size sits between the FAO fingerling band 30-100 g (fish stage model) and the 250 g grower band; UVI stocked 79 g (FISH_0006). Prices and availability of stockers are not given.
- Corroboration: corroborated; `usda_ars_green_stocker_tilapia_biofloc`, `fao_tp589_somerville_2014`
- Certainty (GRADE): moderate; downgraded for indirectness (biofloc stocker production, not aquaponics)
- Rank: not recorded
- Qualifiers: system type biofloc, species tilapia (hybrid), life stage fingerling to stocker

## Approval

- Accepted. Approved by Ajit on 2026-12-09.
- Scope: Approval Batch 054 A8: accept CYT_0008
- Record: Approval Batches 054 (additions), 056, 057, 058 and 061, approved as recommended (project chat 2026-12-09 18:22 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
