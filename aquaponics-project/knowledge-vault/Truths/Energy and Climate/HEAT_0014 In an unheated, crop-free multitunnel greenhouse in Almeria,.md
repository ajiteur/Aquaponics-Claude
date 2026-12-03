---
fact_id: "HEAT_0014"
domain: "environment"
topic: "Energy and Climate"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "jimenez_ijar_44_131_whitewash"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/heating_climate_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - environment
  - candidate
  - topic/energy-climate
  - concept/greenhouse-cooling
---

# HEAT_0014

> In an unheated, crop-free multitunnel greenhouse in Almeria, whitewashing the polyethylene cover reduced air temperature and global radiation by 32 and 41 per cent, cut the average inside temperature rise from 10.8 C (control) to 7.4 C and raised vapour pressure deficit by 46%.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: multitunnel plastic greenhouse, whitewash on the cover, no crop
- location: Almeria, Spain

## Source

- Source ID: `jimenez_ijar_44_131_whitewash`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed journal (Tier 2 by impact); abstract only read.)
- Confidence: low. Reason: Abstract only, no crop, which value is temperature and which radiation is not clear. Direction agrees with the NIR-reflective coating studies (Chen 2022). Whitewash also cuts light, which lowers basil growth (BYR_0003).
- Corroboration: corroborated; `jimenez_ijar_44_131_whitewash`, `chen_2022_actahort_1353_35`
- Certainty (GRADE): low; downgraded for imprecision (abstract only), indirectness (no crop)
- Rank: not recorded
- Qualifiers: system type greenhouse, location Spain

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
