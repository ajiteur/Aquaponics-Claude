---
fact_id: "LET_0001"
domain: "system_design"
topic: "Plants and Light"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "anderson_2017_butterhead_aquaponic_ph"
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
  - species/lettuce
---

# LET_0001

> In a Cornell aquaponic raft trial, butterhead lettuce (cv. Flandria) was grown at 30 plants per square meter, propagated 12 days in rockwool, and harvested 43 days (Trial 1, summer) or 35 days (Trials 2 and 3) after seeding, for a target head of about 150 g.

## Context

- system: coupled aquaponic floating raft tubs fed from a 2,200 L koi RAS; hydroponic controls in the same raft tubs
- location: Cornell glass greenhouse, Ithaca, New York; DLI about 14.2 mol/m2/day with HPS light; three trials June to November

## Source

- Source ID: `anderson_2017_butterhead_aquaponic_ph`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed open-access journal (MDPI Horticulturae); printed tables read verbatim via web-fetch.)
- Confidence: medium. Reason: Printed methods of one controlled study. SRAC 454 gives 29.3 plants/m2 and three weeks in a UVI raft for Bibb lettuce, which agrees. Transplant-to-harvest (31 and 23 days) is our arithmetic.
- Corroboration: corroborated; `anderson_2017_butterhead_aquaponic_ph`, `srac_454_rakocy_masser_losordo`
- Certainty (GRADE): moderate; downgraded for indirectness (koi, not tilapia; temperate greenhouse with supplementary light)
- Rank: not recorded
- Qualifiers: species lettuce, system type coupled_aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 026 D1: accept LET_0001
- Record: Approval Batches 026 and 027, approved as recommended (project chat 2026-12-03 23:23 Europe/Amsterdam)

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Planting Density|Planting Density]]
- [[Species/Lettuce|Lettuce]]
