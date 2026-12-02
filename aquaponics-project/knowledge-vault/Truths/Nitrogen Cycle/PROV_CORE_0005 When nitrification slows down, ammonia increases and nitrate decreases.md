---
fact_id: "PROV_CORE_0005"
domain: "water_chemistry"
topic: "Nitrogen Cycle"
type: "process"
confidence: "medium"
status: "provisional"
source_id: "nelson_pade_ph_blog"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/provisional_core_candidates.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_chemistry
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
---

# PROV_CORE_0005

> When [[Reference/Explainers/Nitrification|nitrification]] slows down, ammonia increases and nitrate decreases.

**Candidate truth.** Not yet approved (`source_conditional`).

## Source

- Source ID: `nelson_pade_ph_blog`
- Section: `ph_master_factor_001`
- Source type: `commercial_manual`

## Reliability

- Source tier: tier_3
- Source gate: conditional (source_conditional)
- Confidence: medium. Reason: Tier 3 source. It follows logically from slower nitrification, but no Tier 1-2 source stating it was read. Confidence lowered from high to medium on 2026-12-01.
- Corroboration: single_source
- Certainty (GRADE): moderate; downgraded for risk_of_bias (weaker source (Tier 3 or unclear method))
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Nelson and Pade commercial blog; Tier 3 (commercial) in the Trusted Source Map, needs Tier 1-2 corroboration.
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
