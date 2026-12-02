---
fact_id: "PHB_0001"
domain: "water_chemistry"
topic: "pH and Alkalinity"
type: "parameter"
confidence: "high"
status: "accepted"
source_id: "ebeling_timmons_bisogni_2006_aquaculture_257_346"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/ph_buffer_facts.json"
approved_by: "Ajit"
approved_date: "2026-11-26"
tags:
  - truth
  - water_chemistry
  - accepted
  - topic/ph-alkalinity
  - topic/nitrogen-cycle
  - concept/nitrification-acidity
---

# PHB_0001

> Nitrifying 1 g of [[Reference/Explainers/TAN|TAN]]-N consumes about 7.05 g of alkalinity as CaCO3 when bacterial growth is included (7.14 g without it); the same reaction uses 4.18 g O2 and gives off 5.85 g CO2 per g N.

## Context

- system: freshwater RAS and biofilters
- scope: autotrophic nitrification stoichiometry (Eq. 14)

## Source

- Source ID: `ebeling_timmons_bisogni_2006_aquaculture_257_346`
- Section: `Eq. 14`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed RAS engineering paper, widely used.)
- Confidence: high. Reason: Standard stoichiometry; the no-growth value from the US EPA manual agrees within 1 percent.
- Corroboration: corroborated; `ebeling_timmons_bisogni_2006_aquaculture_257_346`, `us_epa_625_4_73_004a_via_cwea`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-11-26.
- Scope: truth PHB_0001 (C1: Tier 1, medium or high, corroborated)
- Record: Approval Batch 006, approved as recommended (thread message 2026-11-26 23:13 Europe/Amsterdam)

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Acid from Nitrification|Acid from Nitrification]]
