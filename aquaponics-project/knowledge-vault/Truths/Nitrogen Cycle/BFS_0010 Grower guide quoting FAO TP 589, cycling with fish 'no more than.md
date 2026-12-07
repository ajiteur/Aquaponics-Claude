---
fact_id: "BFS_0010"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_aquaponicsdiyer_reproduction"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
  - concept/nitrite-nitrate-limits
  - concept/fish-production-density
  - species/tilapia
---

# BFS_0010

> Grower guide quoting FAO TP 589, cycling with fish: 'no more than about 1 kg of fish per cubic meter (264 gallons), fed very lightly'; after stocking, FAO 'recommends water changes if either rises above 1 mg/L' (ammonia or nitrite). The guide itself advises to 'keep the ammonia at about 1 to 2 ppm' in a fishless start, to test every two or three days, and says borrowed media 'greatly decreases' the time; per FAO, bottled bacteria 'can be expensive and are ultimately unnecessary'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics
- phase: start-up

## Source

- Source ID: `fao_tp589_aquaponicsdiyer_reproduction`
- Section: `unknown`
- Source type: `grower_guide_quoting_fao`

## Reliability

- Source tier: tier_3
- Source gate: conditional (FAO quotes read through a grower guide, not the PDF; the guide's own advice is Tier 3.)
- Confidence: medium. Reason: FAO PRB_0004 says to stock fewer fish if not cycled; Colorado gives 20 % of stocking density (BFS_0004); Bischoff et al. 'low density' (BFS_0012). The 1 mg/L water-change level conflicts with the model's mature TAN at full feed (about 1.5 mg/L), so the model uses the FAO 4 mg/L level for TAN.
- Corroboration: corroborated; `fao_tp589_aquaponicsdiyer_reproduction`, `fao_tp589_somerville_2014`, `colorado_aquaponics_sawyer_slides`, `bischoff_2015_gaa_advocate`
- Certainty (GRADE): moderate; downgraded for indirectness (read through a reproduction)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
