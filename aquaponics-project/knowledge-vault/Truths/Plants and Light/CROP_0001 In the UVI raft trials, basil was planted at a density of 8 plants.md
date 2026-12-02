---
fact_id: "CROP_0001"
domain: "system_design"
topic: "Plants and Light"
type: "parameter"
confidence: "high"
status: "accepted"
source_id: "rakocy_2004_uvi_tilapia_basil_acta_hort_648"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/crop_cycle_facts.json"
approved_by: "Ajit"
approved_date: "2026-11-25"
tags:
  - truth
  - system_design
  - accepted
  - topic/plants-light
  - concept/planting-density
  - species/basil
---

# CROP_0001

> In the UVI raft trials, basil was planted at a density of 8 plants/m2 in batch, staggered and field production.

## Context

- species: basil (Genovese)
- system: UVI coupled DWC raft, 214 m2
- location: St. Croix, USVI, tropical, outdoor

## Source

- Source ID: `rakocy_2004_uvi_tilapia_basil_acta_hort_648`
- Section: `materials_methods_results_tables_2_to_6`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (primary_research_source_already_cited_in_basil_corroboration_report)
- Confidence: high. Reason: Primary measurement from the UVI system (Tier 1). The Basil corroboration report and VR3 truths restate the same UVI study, so they are not independent.
- Corroboration: single_source
- Certainty (GRADE): moderate; downgraded for inconsistency (single source, consistency not checkable)
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Primary UVI research paper (Rakocy et al. 2004); UVI system reports are Tier 1 in the Trusted Source Map, and the same paper is already Tier 1 as rakocy_2004_tilapia_basil.
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Accepted. Approved by Ajit on 2026-11-25.
- Scope: UVI basil crop-cycle values from Rakocy et al. 2004 and ISTA6

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Planting Density|Planting Density]]
- [[Species/Basil|Basil]]
