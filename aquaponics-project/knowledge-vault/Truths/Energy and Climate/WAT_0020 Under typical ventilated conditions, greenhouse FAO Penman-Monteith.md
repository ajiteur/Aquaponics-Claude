---
fact_id: "WAT_0020"
domain: "climate"
topic: "Energy and Climate"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "jaafar_ahmad_2019_asce_ir_0001404"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - climate
  - accepted
  - topic/energy-climate
  - topic/system-basics
  - concept/water-use
  - concept/greenhouse-cooling
---

# WAT_0020

> Under typical ventilated conditions, greenhouse FAO Penman-Monteith reference evapotranspiration was equal to 60% of the outdoor value; solar radiation explained more than 90% of its variance, and greenhouse ETo could be predicted from outdoor ETo, extraterrestrial radiation and the ventilation rate.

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

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 031 A4: accept WAT_0020
- Record: Approval Batch 031, approved as recommended (project chat 2026-12-04 00:50 Europe/Amsterdam)

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
