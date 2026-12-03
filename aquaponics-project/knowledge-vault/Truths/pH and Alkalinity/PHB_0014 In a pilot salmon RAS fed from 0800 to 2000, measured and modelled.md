---
fact_id: "PHB_0014"
domain: "water_quality"
topic: "pH and Alkalinity"
type: "finding"
confidence: "low"
status: "provisional"
source_id: "biorxiv_2024_06_28_600787_ras_alkalinity_model"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/ph_buffer_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/ph-alkalinity
  - topic/oxygen-water-quality
  - concept/dissolved-co2
  - concept/fish-feeding-ration
---

# PHB_0014

> In a pilot salmon RAS fed from 08:00 to 20:00, measured and modelled daily CO2 peaks came toward the end of the feeding period, with the lowest pH at the daily CO2 peak; the authors modelled a peak about 55% above the pre-feeding CO2 production rate and state that CO2 excretion over a 12 h feeding regime has not been reported in the literature.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Atlantic salmon (model parameters)
- system: pilot RAS, 1 m3 tank, moving-bed biofilter, degasser, 17 ppt
- note: preprint; the 55% is a modelling choice, not a measurement

## Source

- Source ID: `biorxiv_2024_06_28_600787_ras_alkalinity_model`
- Section: `unknown`
- Source type: `preprint`

## Reliability

- Source tier: tier_3
- Source gate: conditional (bioRxiv preprint (doi:10.1101/2024.06.28.600787), not peer-reviewed; brackish salmon RAS.)
- Confidence: low. Reason: Timing agrees with tilapia respirometry (PHB_0013) in direction; the size is a model choice and the system is not aquaponics.
- Corroboration: single_source; `biorxiv_2024_06_28_600787_ras_alkalinity_model`, `moffatt_2022_fphys_13_966447`
- Certainty (GRADE): low; downgraded for inconsistency (single source, consistency not checkable), risk_of_bias (Tier 3 source (preprint))
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved CO2|Dissolved CO2]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
