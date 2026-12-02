---
fact_id: "CORE_0017"
domain: "water_chemistry"
topic: "pH and Alkalinity"
type: "dependency"
confidence: "high"
status: "accepted"
source_id: "nmsu_cr680_water_quality_parameters"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/atomic_facts_core.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_chemistry
  - accepted
  - topic/ph-alkalinity
  - topic/nitrogen-cycle
---

# CORE_0017

> The ratio of [[Reference/Explainers/Unionized Ammonia NH3|NH3]] to NH4+ in water depends on [[Reference/Explainers/pH|pH]].

## Source

- Source ID: `nmsu_cr680_water_quality_parameters`
- Section: `ph_section_001`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (trusted_source)
- Confidence: high. Reason: Tier 1 extension statement of standard ammonia equilibrium chemistry; UF/IFAS FA031 states the same dependence and gives the table.
- Corroboration: corroborated; `uf_ifas_fa031_ammonia_in_aquatic_systems`
- Why this tier: New Mexico State University extension circular CR-680; Tier 1 (university extension) in the Trusted Source Map.
- Cross-check: Checked against: UF/IFAS FA031 'Ammonia in Aquatic Systems' (Tier 2 in the Trusted Source Map), https://ask.ifas.ufl.edu/publication/FA031 (read 2026-12-01).
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Accepted before approvals were recorded per truth: who and when are not recorded.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
