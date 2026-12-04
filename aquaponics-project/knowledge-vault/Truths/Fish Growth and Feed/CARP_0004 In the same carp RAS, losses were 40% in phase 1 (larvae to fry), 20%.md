---
fact_id: "CARP_0004"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "mihaly_karnai_2025_carp_ras_hungary"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/common_carp_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-production-density
  - species/common_carp
---

# CARP_0004

> In the same carp RAS, losses were 40% in phase 1 (larvae to fry), 20% in phase 2 (nursery) and 3% in the grow-out phase (97% survival, 1,400 fish harvested).

## Context

- system: three-phase carp RAS
- location: Hungary, case-study farm model

## Source

- Source ID: `mihaly_karnai_2025_carp_ras_hungary`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Printed in the article's table; the text gives 60% for phase 1, which conflicts with the table, so phase 1 is not used.)
- Confidence: medium. Reason: Grow-out survival matches the 3% mortality in carp aquaponics (CARP_0005).
- Corroboration: corroborated; `mihaly_karnai_2025_carp_ras_hungary`, `maucieri_2019_carp_aquaponics_plos_one`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (phase 1 loss inconsistent between text and table)
- Rank: not recorded
- Qualifiers: species common_carp, system type ras

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 035 A4: accept CARP_0004
- Record: Approval Batch 035, approved as recommended (project chat 2026-12-04 18:36 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Common Carp|Common Carp]]
