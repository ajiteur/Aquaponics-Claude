---
fact_id: "PROV_PARAM_0002"
domain: "water_chemistry"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "osu_nitrification_media_bed_hla_6729"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/provisional_parameter_ranges.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_chemistry
  - candidate
---

# PROV_PARAM_0002

> A moderate [[Reference/Explainers/pH|pH]] range of 6.8 to 7.2 is often recommended for aquaponics.

**Candidate truth.** Not yet approved (`guideline_or_recommendation_language`).

## Source

- Source ID: `osu_nitrification_media_bed_hla_6729`
- Section: `section_001`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (trusted_source)
- Confidence: medium. Reason: Tier 1 extension, and the same source says it may be too restrictive (PROV_WARN_0001); sits inside Nelson and Pade's broader compromise range. Confidence lowered from high to medium on 2026-12-01.
- Corroboration: corroborated; `nelson_pade_ph_blog`
- Why this tier: Oklahoma State University extension fact sheet; Tier 1 (university extension) in the Trusted Source Map.
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Related Notes

- [[Truths/Water Chemistry/Water Chemistry|Water Chemistry]]
- [[Truths/Truths|Truths]]
- [[Sources/Source Register|Source Register]]
