---
fact_id: "BFS_0005"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "carmignani_bennett_1977_aquaculture"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - water_quality
  - accepted
  - topic/nitrogen-cycle
  - concept/nitrification
---

# BFS_0005

> Carmignani and Bennett (1977, Aquaculture 11:85-88), closed aquaculture system: 'Seeding of new biological filters with nitrifying bacteria is effective in reducing activation time of the new filters'; seeded filters started in an average of 10.7 days against 22.2 days for unseeded controls.

## Context

- system: closed aquaculture system
- phase: start-up

## Source

- Source ID: `carmignani_bennett_1977_aquaculture`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed; read from the abstract only (temperature and seed size not in the abstract).)
- Confidence: medium. Reason: Losordo and DeLong (BFS_0002) and Bischoff et al. (BFS_0012: pre-colonised media nitrified 'almost immediately') agree that seeding shortens start-up. Abstract only, so the conditions are unknown.
- Corroboration: corroborated; `carmignani_bennett_1977_aquaculture`, `losordo_delong_2015_gaa_advocate_part2`, `bischoff_2015_gaa_advocate`
- Certainty (GRADE): moderate; downgraded for imprecision (abstract only)
- Rank: not recorded
- Qualifiers: system type closed aquaculture system

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 051 A5: accept BFS_0005
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
