---
fact_id: "GLB_0015"
domain: "water"
topic: "Oxygen and Water Quality"
type: "water_quality_observation"
confidence: "low"
status: "provisional"
source_id: "florentia_2025_maiyah"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/global_leads_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water
  - candidate
  - topic/oxygen-water-quality
  - concept/dissolved-oxygen-needs
---

# GLB_0015

> In an unaerated 80 L budikdamber bucket (70 L water) stocked with 30-50 Clarias gariepinus (7-9 cm) in Indonesia, measured DO was 0.2-0.3 mg/L, ammonia 3.00-3.42 mg/L and temperature 25.6-26.1 °C, with 50% water exchange every 2 days; survival and growth were not reported.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Source

- Source ID: `florentia_2025_maiyah`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Small local journal, weak design.)
- Confidence: low. Reason: Other budikdamber sources conflict on water-change interval (3-4 d news quote vs 10-14 d community paper) and survival (Ngefak 2025 text vs figure). This value does not show the bucket is safe; it shows very low DO without aeration.
- Corroboration: conflicting; `florentia_2025_maiyah`, `khodijah_2022_kultivasi`, `ngefak_2025_akuatik`
- Certainty (GRADE): low; downgraded for risk_of_bias, inconsistency
- Rank: not recorded
- Qualifiers: species Clarias gariepinus, temperature c 25.6-26.1, system type bucket aquaponics, no aerator, scale household

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
