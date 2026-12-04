---
fact_id: "CARP_0003"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "mihaly_karnai_2025_carp_ras_hungary"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/common_carp_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-production-density
  - species/common_carp
---

# CARP_0003

> The same Hungarian carp RAS produced 4.2 t of market carp a year; the grow-out phase reached a specific gross yield of 50.00 kg/m3 in 84 m3 of tanks (biomass rising from 2.1 to 50 kg/m3 at 17 fish/m3). Over all 96.35 m3 of tanks this is about 43.6 kg/m3/yr (our arithmetic).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: three-phase carp RAS, one grow-out cycle a year
- location: Hungary, case-study farm model

## Source

- Source ID: `mihaly_karnai_2025_carp_ras_hungary`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed planning model of one farm.)
- Confidence: low. Reason: Single source; production per m3 depends on market size and temperature. No second intensive carp tank figure was found.
- Corroboration: single_source; `mihaly_karnai_2025_carp_ras_hungary`
- Certainty (GRADE): low; downgraded for imprecision (one farm model), indirectness (3 kg fish, temperate water)
- Rank: not recorded
- Qualifiers: species common_carp, system type ras, temperature c 20-22

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Common Carp|Common Carp]]
