---
fact_id: "FST_0005"
domain: "operations"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - operations
  - accepted
  - topic/fish-growth-feed
  - concept/fish-life-stages
  - species/tilapia
---

# FST_0005

> FAO TP 589: newly stocked fingerling-sized fish weigh about 50 g; for tilapia in good water at 25 C it takes 6-8 months to grow from 50 g to a 500 g harvest size; a staggered method keeps three cohorts in one tank and about every three months harvests the 500 g fish and restocks 50 g fingerlings; size classes are kept apart (floating frames) because adult tilapia prey on smaller siblings.

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical paper, read from a full-text mirror; the mirror's summary says "6-8 weeks" while the body text and Table 8.2 say months.)
- Confidence: medium. Reason: Tier 1 manual; 50 g stocking matches the UVI nursery output and 500 g matches the NFDB plan, but the 6-8 months is a round planning figure, and the mirror has one internal typo (weeks vs months).
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `uvi_aes_tilapia_nursery_page`, `nfdb_ras_recent_trends`
- Certainty (GRADE): moderate; downgraded for imprecision (round planning figures)
- Rank: not recorded
- Qualifiers: species tilapia, temperature c 25, system type small-scale aquaponics, life stage 50-500 g

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 036 A5: accept FST_0005
- Record: Approval Batches 036, 037 and 038, approved as recommended (project chat 2026-12-05 01:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Tilapia|Tilapia]]
