---
fact_id: "PROV_PARAM_0005"
domain: "water_chemistry"
topic: "pH and Alkalinity"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "nelson_pade_ph_blog"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/provisional_parameter_ranges.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_chemistry
  - candidate
  - topic/ph-alkalinity
  - topic/nitrogen-cycle
  - concept/ph-operating-range
---

# PROV_PARAM_0005

> At pH 6.2, [[Reference/Explainers/Nitrification|nitrification]] begins to slow down.

**Candidate truth.** Not yet approved (`source_conditional`).

## Source

- Source ID: `nelson_pade_ph_blog`
- Section: `ph_master_factor_001`
- Source type: `commercial_manual`

## Reliability

- Source tier: tier_3
- Source gate: conditional (source_conditional)
- Confidence: medium. Reason: Tier 3 source for the pH 6.2 threshold. The direction is supported by SRAC 454 (NITR_0004: nitrification practically stops below 6.0) and Tyson 2008 (PHB_0006), but no Tier 1-2 source gives 6.2. Confidence lowered from high to medium on 2026-12-01.
- Corroboration: single_source
- Certainty (GRADE): moderate; downgraded for risk_of_bias (weaker source (Tier 3 or unclear method))
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Nelson and Pade commercial blog; Tier 3 (commercial) in the Trusted Source Map, needs Tier 1-2 corroboration.
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/pH Operating Range|pH Operating Range]]
