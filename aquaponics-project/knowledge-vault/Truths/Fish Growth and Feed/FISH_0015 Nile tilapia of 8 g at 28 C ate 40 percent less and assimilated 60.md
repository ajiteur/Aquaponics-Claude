---
fact_id: "FISH_0015"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "tsadik_kutty_1987_fao"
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
  - concept/feed-conversion
  - species/tilapia
---

# FISH_0015

> Nile tilapia of 8 g at 28 C ate 40 percent less and assimilated 60 percent less food when dissolved oxygen fell from about 7 mg/L to about 1.5 mg/L, and FCR rose from 1.45 to 6.75; relative growth was 0.032 to 0.034 g/g/day at high DO, 0.014 at 3.4 mg/L and 0.004 to 0.006 at 1.1 to 1.3 mg/L.

## Context

- species: Nile tilapia
- system: static aquaria, 8 fish per treatment, 35 days

## Source

- Source ID: `tsadik_kutty_1987_fao`
- Section: `Abstract and Table I`
- Source type: `fao_working_paper`

## Reliability

- Source tier: tier_2
- Source gate: trusted (FAO ARAC working paper reporting a controlled experiment; full text read.)
- Confidence: medium. Reason: Full text read; old, small static-aquarium trial. Its 3.4 mg/L growth loss is larger than Tran-Duy 2012 implies for small fish (context split recorded in oxygen_response).
- Corroboration: corroborated; `tsadik_kutty_1987_fao`, `tran_duy_2008_aquaculture`
- Certainty (GRADE): moderate; downgraded for indirectness (small fish, static aquaria, 1987)
- Rank: not recorded
- Qualifiers: temperature c 28, species Nile tilapia, life stage fingerling

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 017 B2: accepted as a truth
- Record: Approval Batches 016 to 018, approved as recommended (project chat 2026-12-03 00:08 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Tilapia|Tilapia]]
