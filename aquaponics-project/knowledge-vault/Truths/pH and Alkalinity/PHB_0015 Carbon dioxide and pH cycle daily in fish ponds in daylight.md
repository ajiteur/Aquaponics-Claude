---
fact_id: "PHB_0015"
domain: "water_quality"
topic: "pH and Alkalinity"
type: "mechanism"
confidence: "medium"
status: "provisional"
source_id: "srac_464_wurts_durborow_1992"
source_tier: "tier_2"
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
  - concept/ph-operating-range
---

# PHB_0015

> Carbon dioxide and pH cycle daily in fish ponds: in daylight photosynthesis lowers CO2 and raises pH, at night respiration raises CO2 and lowers pH; the pH of well-buffered pond water normally fluctuates between 6.5 and 9, and a desirable total alkalinity for fish culture is 75-200 mg/L as CaCO3.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: earthen fish ponds with phytoplankton
- note: direction only for aquaponics; shaded raft loops have far less algae

## Source

- Source ID: `srac_464_wurts_durborow_1992`
- Section: `unknown`
- Source type: `extension_guide`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Extension publication (Wurts & Durborow 1992, SRAC 464), about ponds, not RAS or aquaponics.)
- Confidence: medium. Reason: Direction is standard carbonate chemistry and agrees with the qualitative statement in Fandino Pelayo et al. 2025 (aquaponics, PID pH control); no rate for an aquaponic loop was found.
- Corroboration: corroborated; `srac_464_wurts_durborow_1992`, `fandino_pelayo_2025_sei_7_2_521`
- Certainty (GRADE): moderate; downgraded for indirectness (see confidence_reason)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved CO2|Dissolved CO2]]
- [[Concepts/pH Operating Range|pH Operating Range]]
