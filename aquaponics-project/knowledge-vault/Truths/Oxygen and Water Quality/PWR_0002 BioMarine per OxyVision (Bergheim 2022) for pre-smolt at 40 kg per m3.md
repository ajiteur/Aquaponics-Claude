---
fact_id: "PWR_0002"
domain: "operations"
topic: "Oxygen and Water Quality"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "bergheim_2022_fishfarmingexpert_ras_oxygen"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/power_cut_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/oxygen-water-quality
  - concept/dissolved-oxygen-needs
  - concept/fish-survival
---

# PWR_0002

> BioMarine/OxyVision (Bergheim 2022): for pre-smolt at 40 kg/m3 and 12 C with no emergency oxygen, DO falls below 5 mg/L 'less than one hour after the emergency situation arose', the critical level occurring 'after approximately 40 minutes' at routine consumption; 'extreme stress can cause a corresponding reduction within 15 minutes', with 'total oxygen deficiency after 25 minutes'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS, salmon pre-smolt
- temperature: 12 C

## Source

- Source ID: `bergheim_2022_fishfarmingexpert_ras_oxygen`
- Section: `unknown`
- Source type: `trade_press`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Trade article by a vendor of emergency oxygen (Tier 3); modelled times, not measured.)
- Confidence: low. Reason: Salmon at 12 C, not tilapia; used only to show that stress roughly halves the time, as the meal peak does in the model.
- Corroboration: corroborated; `srac_452`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: temperature c 12, system type recirculating_aquaculture

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
