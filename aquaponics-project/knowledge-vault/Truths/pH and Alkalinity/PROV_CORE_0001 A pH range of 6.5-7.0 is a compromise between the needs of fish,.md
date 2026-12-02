---
fact_id: "PROV_CORE_0001"
domain: "water_chemistry"
topic: "pH and Alkalinity"
type: "definition"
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
  - topic/ph-alkalinity
  - concept/ph-operating-range
---

# PROV_CORE_0001

> A pH range of 6.5-7.0 is a compromise between the needs of fish, beneficial bacteria, and plants.

**Candidate truth.** Not yet approved (`source_conditional`).

## Source

- Source ID: `nelson_pade_ph_blog`
- Section: `ph_master_factor_001`
- Source type: `commercial_manual`

## Reliability

- Source tier: tier_3
- Source gate: conditional (source_conditional)
- Confidence: medium. Reason: Tier 3 source. The compromise idea is corroborated by OSU (Tier 1), which gives 6.5 to 7.5 and 6.8 to 7.2; the exact 6.5 to 7.0 bounds are Tier 3 only (context split). Confidence lowered from high to medium on 2026-12-01.
- Corroboration: corroborated; `osu_nitrification_media_bed_hla_6729`
- Certainty (GRADE): moderate; downgraded for indirectness (indirect evidence (other system, species, scale or derived))
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Nelson and Pade commercial blog; Tier 3 (commercial) in the Trusted Source Map, needs Tier 1-2 corroboration.
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/pH Operating Range|pH Operating Range]]
