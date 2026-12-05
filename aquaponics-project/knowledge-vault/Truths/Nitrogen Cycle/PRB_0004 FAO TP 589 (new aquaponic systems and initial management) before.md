---
fact_id: "PRB_0004"
domain: "operations"
topic: "Nitrogen Cycle"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014_farmhub"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/operating_problem_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/nitrogen-cycle
  - topic/system-basics
  - concept/nitrification
  - concept/aquaponics-principles
---

# PRB_0004

> FAO TP 589 (new aquaponic systems and initial management): before stocking, check that the water pump, air pump and heaters work and fix leaks; 'cycle the water for at least two days in order to let any chlorine dissipate'; after 2-3 days with no problems start cycling, 'Normally, this is a 3-6 week process'; test ammonia, nitrite and nitrate every 3-5 days; change water if ammonia exceeds 4 mg/litre; cycling is complete 'when nitrate levels begin to rise and ammonia and nitrite levels fall close to zero'. From the fish management section: wait to stock 'until the initial cycling process is totally completed' (or stock fewer fish), 'match the temperature and pH, and always acclimatize the fish slowly', check fingerlings from a hatchery for disease, and keep small fish apart because 'adult tilapia, catfish and trout will predate their smaller siblings'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014_farmhub`
- Section: `unknown`
- Source type: `official_manual`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO Fisheries and Aquaculture Technical Paper 589 (Somerville et al. 2014), read through the FarmHub reproduction ('reproduced with permission') because the FAO host is blocked from the cloud container; wording not checked line by line against the FAO PDF.)
- Confidence: medium. Reason: FAO manual start-up procedure; the stock-after-cycling rule agrees with the SRAC 282 advice to isolate new cohorts (PRB_0006).
- Corroboration: corroborated; `fao_tp589_somerville_2014_farmhub`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read through a reproduction, not the FAO PDF)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Aquaponics Principles|Aquaponics Principles]]
