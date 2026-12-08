---
fact_id: "PRB_0003"
domain: "operations"
topic: "Components and Design"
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
  - topic/components-design
  - concept/pumps-aeration
  - concept/system-sizing
---

# PRB_0003

> FAO TP 589 (essential components): 'Submersible water pumps will break if they are run without water; never run a pump dry'; without water movement 'fish can suffer and die within a few hours'; with the pump in the fish tank, lift it off the bottom 'so that the tank can never be pumped dry' and use a standpipe to keep a minimum level; the recommended layout puts the pump in a sump of 'between one-fourth and one-third of the volume of the fish tank', so leaks do not drain the fish tank; place the pump where it can be reached, and clean its internal filter every 2-3 weeks; 'up to 5 percent of the total flow rate can be lost at each pipe connection'; 'A 30 mm pipe has twice the flow of a 20 mm pipe'; for a 1 000 litre fish tank use 'at least two air lines, also called injectors, with air stones' in the fish tank and one in the biofilter; clean air stones first with a chlorine solution and then, if necessary, with a very mild acid, or replace them 'when the flow of bubbles is inconsistent'; 'a combination AC/DC air pump' keeps air running in a power cut; Venturi siphons 'can also serve as a redundancy for fish tank aeration if the air pump fails'.

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; every quote checked word for word on pp. 44 and 49-53.)
- Confidence: medium. Reason: FAO manual design guidance; dry-running and power-loss risks are corroborated by SRAC 282 (PRB_0006) and grower reports (PRB_0007). The flow-loss figures are rules of thumb.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `srac_282_tank_culture_tilapia_2009`, `ecofilms_battery_backup`
- Certainty (GRADE): moderate; downgraded for imprecision (rules of thumb)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 048 A5: accept PRB_0003 (read in the FAO PDF)
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
