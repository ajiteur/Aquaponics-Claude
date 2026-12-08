---
fact_id: "BFS_0002"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "design_reference"
confidence: "high"
status: "accepted"
source_id: "srac_4502_delong_losordo_2012"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - water_quality
  - accepted
  - topic/nitrogen-cycle
  - concept/nitrification
  - concept/base-dosing
---

# BFS_0002

> SRAC 4502 (DeLong and Losordo 2012), fishless start: 'Add sufficient ammonium hydroxide to raise the total ammonia level to between 3 and 5 mg/L'; 60 ml of 10 % household ammonia raises 3,785 L by about 1.6 mg/L; 'Increase system alkalinity to about 150 mg/L initially', with better Nitrobacter establishment 'at a higher alkalinity of about 200 to 250 mg/L'; pH 'A range of 6.8 to 7.2 is best'; temperature no more than 2 to 3 C above the culture temperature; worked example at 28 C. Losordo and DeLong (2015): 'The most effective way to introduce bacteria is to move media from an acclimated system'; ammonia rises then falls, and 'After a lag period, nitrite concentration begins to increase and then declines'.

## Context

- system: recirculating aquaculture
- phase: start-up

## Source

- Source ID: `srac_4502_delong_losordo_2012`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (USDA regional aquaculture center fact sheet by RAS engineers.)
- Confidence: high. Reason: The 3-5 mg/L dose matches Tyson and Simonne (BFS_0003) and the draft startup anchors in nitrification_models.json; the alkalinity and pH advice matches the existing draft record. Gives no start-up time in days.
- Corroboration: corroborated; `srac_4502_delong_losordo_2012`, `tyson_simonne_2014_hs1252`, `losordo_delong_2015_gaa_advocate_part2`
- Certainty (GRADE): high
- Rank: not recorded
- Qualifiers: system type RAS, temperature c 28, ph 6.8-7.2

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 051 A2: accept BFS_0002
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Alkalinity and Base Dosing|Alkalinity and Base Dosing]]
