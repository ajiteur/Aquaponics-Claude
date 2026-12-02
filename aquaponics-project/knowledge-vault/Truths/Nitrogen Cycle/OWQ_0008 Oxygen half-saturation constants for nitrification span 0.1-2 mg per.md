---
fact_id: "OWQ_0008"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "stenstrom_song_1991_rjwpcf_63_208"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - topic/oxygen-water-quality
  - concept/nitrification
---

# OWQ_0008

> Oxygen half-saturation constants for [[Reference/Explainers/Nitrification|nitrification]] span 0.1-2 mg/L in mixed cultures (under 0.1 in pure cultures), with about 0.45-0.56 mg/L fitted for ammonia oxidation in activated sludge at 22-25 C; the spread reflects oxygen diffusion into flocs or biofilm.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: activated sludge, review

## Source

- Source ID: `stenstrom_song_1991_rjwpcf_63_208`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed (Tier 1).)
- Confidence: medium. Reason: Two peer-reviewed sources agree near 0.5 mg/L for ammonia oxidisers, but both come from wastewater, not aquaculture biofilters; no NOB-specific value found.
- Corroboration: corroborated; `stenstrom_song_1991_rjwpcf_63_208`, `straka_2019_isme_j_13_1997`
- Certainty (GRADE): moderate; downgraded for indirectness (other species, system, scale or water than coupled tilapia aquaponics), imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: temperature c 22-25, system type activated_sludge

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
