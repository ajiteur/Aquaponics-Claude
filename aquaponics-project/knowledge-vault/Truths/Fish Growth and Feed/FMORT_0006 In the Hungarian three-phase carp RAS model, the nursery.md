---
fact_id: "FMORT_0006"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "mihaly_karnai_2025_carp_ras_hungary"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-survival
  - species/common_carp
---

# FMORT_0006

> In the Hungarian three-phase carp RAS model, the nursery (post-rearing) phase took fish from 1.05 g to 120 g in 90 days with 20 percent mortality, and the grow-out phase took fish from 120 g to 3 kg in 215 days (table; the text says 35 weeks) with 97 percent survival.

## Context

- system: three-phase carp RAS

## Source

- Source ID: `mihaly_karnai_2025_carp_ras_hungary`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed; phase durations read from the article text and table.)
- Confidence: medium. Reason: Adds phase lengths to CARP_0004 (same source). Grow-out survival matches the 3 percent loss in carp aquaponics (CARP_0005); the grow-out length is printed two ways.
- Corroboration: corroborated; `mihaly_karnai_2025_carp_ras_hungary`, `maucieri_2019_carp_aquaponics_plos_one`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (grow-out length printed two ways)
- Rank: not recorded
- Qualifiers: species common_carp, system type ras

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 043: accept FMORT_0006
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Common Carp|Common Carp]]
