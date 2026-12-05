---
fact_id: "FMORT_0003"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_nile_tilapia_fact_sheet_rakocy"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/water-temperature-limits
  - concept/fish-survival
  - species/tilapia
---

# FMORT_0003

> FAO's Nile tilapia fact sheet gives lower and upper lethal temperatures of 11-12 C and 42 C, and reports that in floating cages in Colombia (30 g fingerlings grown to 150-300 g in 6-8 months) streptococcal infections are a problem and survival averages 65 percent.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: general culture; cage example from Colombia

## Source

- Source ID: `fao_nile_tilapia_fact_sheet_rakocy`
- Section: `unknown`
- Source type: `official_species_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official species fact sheet, quoted.)
- Confidence: medium. Reason: The 42 C upper limit is a single fact-sheet value with no exposure time; the 65 percent cage survival matches the ASC floor (FFP_0005) and is a disease case, not a tank background rate.
- Corroboration: single_source; `fao_nile_tilapia_fact_sheet_rakocy`
- Certainty (GRADE): moderate; downgraded for indirectness (no exposure time for the lethal limit)
- Rank: not recorded
- Qualifiers: species tilapia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
