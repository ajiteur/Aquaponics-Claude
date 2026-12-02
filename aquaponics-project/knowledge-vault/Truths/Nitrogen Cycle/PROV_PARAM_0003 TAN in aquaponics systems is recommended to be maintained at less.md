---
fact_id: "PROV_PARAM_0003"
domain: "operations"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "nmsu_cr680_water_quality_parameters"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/provisional_parameter_ranges.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/nitrogen-cycle
  - concept/ammonia-toxicity
---

# PROV_PARAM_0003

> [[Reference/Explainers/TAN|TAN]] in aquaponics systems is recommended to be maintained at less than 1 ppm.

**Candidate truth.** Not yet approved (`guideline_or_recommendation_language`).

## Source

- Source ID: `nmsu_cr680_water_quality_parameters`
- Section: `ph_section_001`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (trusted_source)
- Confidence: medium. Reason: Tier 1 extension guideline; the Water Chemistry corroboration report repeats NMSU only, and no second source with the same limit was read. Confidence lowered from high to medium on 2026-12-01.
- Corroboration: single_source
- Certainty (GRADE): moderate; downgraded for imprecision (few data points or wide range)
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: New Mexico State University extension circular CR-680; Tier 1 (university extension) in the Trusted Source Map.
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
