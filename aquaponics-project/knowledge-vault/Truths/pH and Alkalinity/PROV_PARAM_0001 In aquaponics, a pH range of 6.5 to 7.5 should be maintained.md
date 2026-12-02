---
fact_id: "PROV_PARAM_0001"
domain: "water_chemistry"
topic: "pH and Alkalinity"
type: "parameter"
confidence: "high"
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
  - topic/ph-alkalinity
  - concept/ph-operating-range
---

# PROV_PARAM_0001

> In aquaponics, a pH range of 6.5 to 7.5 should be maintained.

**Candidate truth.** Not yet approved (`guideline_or_recommendation_language`).

## Source

- Source ID: `osu_nitrification_media_bed_hla_6729`
- Section: `section_001`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (trusted_source)
- Confidence: high. Reason: Tier 1 extension; overlaps Nelson and Pade's 6.5 to 7.0 and UVI's operating 7.0 to 7.5 (PHB_0002). Ranges differ by context, so treat as guidance, not a limit.
- Corroboration: corroborated; `nelson_pade_ph_blog`, `rakocy_ista6_uvi_update`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Oklahoma State University extension fact sheet; Tier 1 (university extension) in the Trusted Source Map.
- Cross-check: Checked against: canon truth PHB_0002 (UVI held pH 7.0-7.5 by dosing Ca(OH)2 and KOH).
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/pH Operating Range|pH Operating Range]]
