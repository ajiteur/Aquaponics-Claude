---
fact_id: "FISH_0013"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "tran_duy_2012_aquac_res"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - topic/oxygen-water-quality
  - concept/dissolved-oxygen-needs
  - concept/fish-feeding-ration
  - species/tilapia
---

# FISH_0013

> Nile tilapia fed to satiation eat less when dissolved oxygen is low, and bigger fish need more oxygen before intake stops rising: intake of fish under 100 g levelled off at about 3 mg/L, while fish over 200 g kept eating more from 2.6 to 6.0 mg/L (incipient DO about 5.5 mg/L).

## Context

- species: Nile tilapia, male
- system: aquaria, two successive experiments, four DO levels each, 16 and 20 days

## Source

- Source ID: `tran_duy_2012_aquac_res`
- Section: `Abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture Research, controlled satiation trial (Wageningen).)
- Confidence: medium. Reason: Abstract read only (full text blocked by a bot check), so the curve shape and temperature are not known; direction corroborated by Tran-Duy 2008 and Tsadik and Kutty 1987.
- Corroboration: corroborated; `tran_duy_2012_aquac_res`, `tran_duy_2008_aquaculture`, `tsadik_kutty_1987_fao`
- Certainty (GRADE): moderate; downgraded for imprecision (abstract only; two weight classes)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile and grow-out (under 100 g and over 200 g)

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 017 B1: accepted as a truth
- Record: Approval Batches 016 to 018, approved as recommended (project chat 2026-12-03 00:08 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
