---
fact_id: "WARN_0003"
domain: "water_chemistry"
topic: "Nitrogen Cycle"
type: "dependency"
confidence: "high"
status: "accepted"
source_id: "nmsu_cr680_water_quality_parameters"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/warnings_and_cautions.json"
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

# WARN_0003

> Warmer water has more toxic [[Reference/Explainers/Unionized Ammonia NH3|NH3]] at a given pH than cooler water.

## Source

- Source ID: `nmsu_cr680_water_quality_parameters`
- Section: `ph_section_001`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (trusted_source)
- Confidence: high. Reason: Tier 1 extension statement of standard ammonia equilibrium chemistry; UF/IFAS FA031 states the same dependence and gives the table.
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
