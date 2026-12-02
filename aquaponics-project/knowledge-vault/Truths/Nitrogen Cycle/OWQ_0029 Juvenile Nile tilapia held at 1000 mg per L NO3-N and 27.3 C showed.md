---
fact_id: "OWQ_0029"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "monsees_2017_aquac_res_48_3482"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - topic/oxygen-water-quality
  - concept/nitrite-nitrate-limits
  - species/tilapia
---

# OWQ_0029

> Juvenile Nile tilapia held at 1000 mg/L NO3-N and 27.3 C showed 62.5 percent survival and 29 percent lower growth rate, and the authors advise keeping nitrate below 500 mg/L NO3-N.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS

## Source

- Source ID: `monsees_2017_aquac_res_48_3482`
- Section: `unknown`
- Source type: `trade_summary_of_peer_reviewed`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Trade summary of a peer-reviewed study, Tier 3 until the paper is read.)
- Confidence: low. Reason: Full text not read; trade summary only. Extension limits are lower (SRAC 452 about 300, FAO under 400) with unclear N basis.
- Corroboration: single_source; `monsees_2017_aquac_res_48_3482`
- Certainty (GRADE): low; downgraded for inconsistency (single source, consistency not checkable), risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: temperature c 27.3, species Oreochromis niloticus, life stage juveniles

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Species/Tilapia|Tilapia]]
