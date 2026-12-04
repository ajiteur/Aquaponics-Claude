---
fact_id: "CARP_0002"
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
  - concept/feed-conversion
  - species/common_carp
---

# CARP_0002

> In a modelled Hungarian common carp RAS (2024 prices), feed conversion was 1.05 in phase 1, 1.19 in phase 2 and 1.43 in the 215-day grow-out phase (phase 3), 1.48 kg/kg over the whole roughly 12-month cycle, at 20-22 °C water in phase 3; fish were harvested at 3,000 g.

## Context

- system: three-phase carp RAS, 96.35 m3 tanks (0.35 + 12 + 84 m3)
- location: Hungary, case-study farm model

## Source

- Source ID: `mihaly_karnai_2025_carp_ras_hungary`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed open-access journal; numbers read from the article text and tables.)
- Confidence: medium. Reason: One farm model; FCR corroborated by the 1.55-1.86 measured in carp aquaponics (CARP_0005).
- Corroboration: corroborated; `mihaly_karnai_2025_carp_ras_hungary`, `maucieri_2019_carp_aquaponics_plos_one`
- Certainty (GRADE): moderate; downgraded for indirectness (RAS at 20-22 C, 3 kg fish; aquaponic unit at warmer water may differ)
- Rank: not recorded
- Qualifiers: species common_carp, system type ras, temperature c 20-22, life stage grow-out to 3 kg

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 035 A2: accept CARP_0002
- Record: Approval Batch 035, approved as recommended (project chat 2026-12-04 18:36 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Common Carp|Common Carp]]
