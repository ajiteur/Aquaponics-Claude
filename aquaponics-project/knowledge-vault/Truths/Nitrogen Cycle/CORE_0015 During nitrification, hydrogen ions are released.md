---
fact_id: "CORE_0015"
domain: "water_chemistry"
topic: "Nitrogen Cycle"
type: "process"
confidence: "high"
status: "accepted"
source_id: "osu_nitrification_media_bed_hla_6729"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/atomic_facts_core.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_chemistry
  - accepted
  - topic/nitrogen-cycle
  - topic/ph-alkalinity
  - concept/nitrification-acidity
---

# CORE_0015

> During [[Reference/Explainers/Nitrification|nitrification]], hydrogen ions are released.

## Source

- Source ID: `osu_nitrification_media_bed_hla_6729`
- Section: `section_001`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (trusted_source)
- Confidence: high. Reason: Tier 1 extension statement; nitrification stoichiometry (PHB_0001) shows acid production, and UVI had to dose base routinely to hold pH (PHB_0002).
- Corroboration: corroborated; `ebeling_timmons_bisogni_2006_aquaculture_257_346`, `rakocy_ista6_uvi_update`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Oklahoma State University extension fact sheet; Tier 1 (university extension) in the Trusted Source Map.
- Cross-check: Checked against: canon truth PHB_0001 (Ebeling et al. 2006: nitrifying 1 g TAN-N consumes about 7 g alkalinity); canon truth PHB_0002 (UVI held pH 7.0-7.5 by dosing Ca(OH)2 and KOH).
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Accepted before approvals were recorded per truth: who and when are not recorded.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Acid from Nitrification|Acid from Nitrification]]
