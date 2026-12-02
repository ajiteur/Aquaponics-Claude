---
fact_id: "CROP_0007"
domain: "operations"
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
  - operations
  - accepted
  - topic/plants-light
  - topic/fish-growth-feed
  - concept/feed-to-plant-ratio
  - species/basil
---

# CROP_0007

> UVI daily feed input was about 81.4 and 99.6 g of fish feed per m2 of plant growing area in the two basil trials.

Note: Which value belongs to which trial is not recorded here; check the source before using either as a trial-specific value.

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
- Confidence: high. Reason: Primary UVI trial values (Tier 1); no independent second source read.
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
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Feed-to-Plant Ratio|Feed-to-Plant Ratio]]
- [[Species/Basil|Basil]]
