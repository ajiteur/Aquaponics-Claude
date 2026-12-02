---
fact_id: "PARAM_0003"
domain: "water_chemistry"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "high"
status: "accepted"
source_id: "nmsu_cr680_water_quality_parameters"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/parameter_ranges.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_chemistry
  - accepted
  - topic/nitrogen-cycle
  - topic/ph-alkalinity
  - concept/ammonia-toxicity
---

# PARAM_0003

> At 82°F, the percentage of ammonia in the toxic [[Reference/Explainers/Unionized Ammonia NH3|NH3]] form is 18% at pH 8.5.

## Source

- Source ID: `nmsu_cr680_water_quality_parameters`
- Section: `ph_section_001`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (trusted_source)
- Confidence: high. Reason: Tier 1 extension; the FA031 table at 28 C gives 15.0 percent at pH 8.4 and 21.8 percent at pH 8.6, which brackets 18 percent at pH 8.5.
- Corroboration: corroborated; `uf_ifas_fa031_ammonia_in_aquatic_systems`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: New Mexico State University extension circular CR-680; Tier 1 (university extension) in the Trusted Source Map.
- Cross-check: Checked against: UF/IFAS FA031 'Ammonia in Aquatic Systems' (Tier 2 in the Trusted Source Map), https://ask.ifas.ufl.edu/publication/FA031 (read 2026-12-01).
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Accepted before approvals were recorded per truth: who and when are not recorded.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
