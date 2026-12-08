---
fact_id: "PRB_0004"
domain: "operations"
topic: "Nitrogen Cycle"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/operating_problem_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - operations
  - accepted
  - topic/nitrogen-cycle
  - topic/system-basics
  - concept/nitrification
  - concept/aquaponics-principles
---

# PRB_0004

> FAO TP 589 (new aquaponic systems and initial management): before stocking, check that the water pump, air pump and heaters work and fix leaks; 'cycle the water for at least two days in order to let any chlorine dissipate'; after 2-3 days with no problems start cycling, 'Normally, this is a 3-6 week process'; test ammonia, nitrite and nitrate every 3-5 days; change water if ammonia becomes 'harmful for bacteria (> 4 mg/litre)'; cycling is complete 'when nitrate levels begin to rise and ammonia and nitrite levels fall close to zero'. From the fish management section: wait to stock 'until the initial cycling process is totally completed' (or stock fewer fish), 'match the temperature and pH, and always acclimatize the fish slowly', check fingerlings from a hatchery for disease, and keep small fish apart because 'adult tilapia, catfish and trout will predate their smaller siblings'.

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; every quote checked word for word on pp. 126-127, 133 and 135.)
- Confidence: medium. Reason: FAO manual start-up procedure; the stock-after-cycling rule agrees with the SRAC 282 advice to isolate new cohorts (PRB_0006).
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 048 A6: accept PRB_0004 (read in the FAO PDF)
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Aquaponics Principles|Aquaponics Principles]]
