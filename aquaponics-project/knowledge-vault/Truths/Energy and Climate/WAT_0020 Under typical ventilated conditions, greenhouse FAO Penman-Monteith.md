---
fact_id: "WAT_0020"
domain: "climate"
topic: "Energy and Climate"
type: "measurement"
confidence: "medium"
status: "provisional"
source_id: "jaafar_ahmad_2019_asce_ir_0001404"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - climate
  - candidate
  - topic/energy-climate
  - topic/system-basics
  - concept/water-use
  - concept/greenhouse-cooling
---

# WAT_0020

> Under typical ventilated conditions, greenhouse FAO Penman-Monteith reference evapotranspiration was equal to 60% of the outdoor value; solar radiation explained more than 90% of its variance, and greenhouse ETo could be predicted from outdoor ETo, extraterrestrial radiation and the ventilation rate.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: ventilated polycarbonate greenhouse vs outdoor reference
- location: Lebanon (two sites)

## Source

- Source ID: `jaafar_ahmad_2019_asce_ir_0001404`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed ASCE journal (Tier 1); abstract read.)
- Confidence: medium. Reason: Polycarbonate greenhouse at a subhumid coastal and a semiarid inland site. Agrees with Orgaz 2005 (evaporative demand 30-40% lower inside an unheated plastic greenhouse, a ratio of 0.6-0.7). Unventilated or heated houses behave differently.
- Corroboration: corroborated; `jaafar_ahmad_2019_asce_ir_0001404`, `orgaz_2005_agwat_72_81`
- Certainty (GRADE): moderate; downgraded for indirectness (one greenhouse type, abstract only)
- Rank: not recorded
- Qualifiers: system type greenhouse, location Lebanon

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
