---
fact_id: "PRB_0003"
domain: "operations"
topic: "Components and Design"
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
  - topic/components-design
  - concept/pumps-aeration
  - concept/system-sizing
---

# PRB_0003

> FAO TP 589 (essential components): 'Submersible water pumps will break if they are run without water; never run a pump dry'; without water movement 'fish can suffer and die within a few hours'; with the pump in the fish tank, lift it off the bottom 'so that the tank can never be pumped dry' and use a standpipe to keep a minimum level; the recommended layout puts the pump in a sump of one-fourth to one-third of the fish tank volume, so leaks do not drain the fish tank; place the pump where it can be reached, and clean its internal filter every 2-3 weeks; 'up to 5 percent of the total flow rate can be lost at each pipe connection'; 'A 30 mm pipe has twice the flow of a 20 mm pipe'; use at least two air stones, clean them with chlorine solution and then mild acid, and replace them 'when the flow of bubbles is inconsistent'; 'a combination AC/DC air pump' keeps air running in a power cut; a venturi can back up the air pump.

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
- Confidence: medium. Reason: FAO manual design guidance; dry-running and power-loss risks are corroborated by SRAC 282 (PRB_0006) and grower reports (PRB_0007). The flow-loss figures are rules of thumb.
- Corroboration: corroborated; `fao_tp589_somerville_2014_farmhub`, `srac_282_tank_culture_tilapia_2009`, `ecofilms_battery_backup`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read through a reproduction, not the FAO PDF), imprecision (rules of thumb)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
