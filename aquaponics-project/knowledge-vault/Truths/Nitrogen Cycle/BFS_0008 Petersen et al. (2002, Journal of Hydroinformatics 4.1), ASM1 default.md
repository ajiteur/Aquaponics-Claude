---
fact_id: "BFS_0008"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "measurement"
confidence: "medium"
status: "provisional"
source_id: "petersen_2002_asm1_calibration"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
---

# BFS_0008

> Petersen et al. (2002, Journal of Hydroinformatics 4.1), ASM1 default autotroph values at 10 C: maximum specific growth rate 0.3 per day, decay 0.05 per day, K_NH 1.0 g NH4-N/m3, K_O,A 0.4 g O2/m3, yield 0.24 g cell COD per g N oxidised.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: activated sludge model ASM1
- phase: kinetics

## Source

- Source ID: `petersen_2002_asm1_calibration`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed; the defaults are the IWA ASM1 values.)
- Confidence: medium. Reason: The decay-to-growth ratio (0.17) is used, not the absolute rates. Not checked against the original IWA report; wastewater sludge, not aquaponic biofilm.
- Corroboration: single_source; `petersen_2002_asm1_calibration`
- Certainty (GRADE): moderate; downgraded for indirectness (wastewater model)
- Rank: not recorded
- Qualifiers: temperature c 10, system type wastewater model

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
