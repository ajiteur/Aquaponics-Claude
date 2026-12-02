---
fact_id: "OWQ_0010"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "high"
status: "accepted"
source_id: "ebeling_timmons_bisogni_2006_aquaculture_257_346"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-02"
tags:
  - truth
  - water_quality
  - accepted
  - topic/nitrogen-cycle
  - topic/oxygen-water-quality
  - concept/nitrification
  - concept/oxygen-demand
---

# OWQ_0010

> Nitrifying one gram of [[Reference/Explainers/TAN|TAN]]-N uses 4.18 g O2 and 7.05 g alkalinity as CaCO3 when bacterial cell growth is included (4.57 g O2 and 7.14 g CaCO3 without it) and releases 5.85 g CO2; TAN produced is feed x protein fraction x 0.092.

## Context

- system: RAS, autotrophic nitrification

## Source

- Source ID: `ebeling_timmons_bisogni_2006_aquaculture_257_346`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed (Tier 1).)
- Confidence: high. Reason: Peer-reviewed stoichiometry; the 0.092 TAN factor and about 3 percent of feed agree with SRAC 451. 4.18 and 4.57 are different bases, not a conflict.
- Corroboration: corroborated; `ebeling_timmons_bisogni_2006_aquaculture_257_346`, `timmons_ista7_loading_growth_slides`, `srac_451`
- Certainty (GRADE): high
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 013 C1: accepted as a truth
- Record: Approval Batch 013, approved as recommended (project chat 2026-12-02 16:53 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
