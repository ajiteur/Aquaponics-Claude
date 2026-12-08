---
fact_id: "BFS_0012"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "bischoff_2015_gaa_advocate"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - water_quality
  - accepted
  - topic/nitrogen-cycle
  - concept/nitrification
---

# BFS_0012

> Bischoff, Koch, Thon and Buck (2015, Global Aquaculture Advocate), marine RAS at 14.5-16.0 C: the system stocked with fish at low density 'was completed after 10 weeks'; pre-colonised media nitrified 'almost immediately after inoculation'; a commercial bacteria solution gave a slow rise of nitrite and nitrate, lower than the other systems; nitrite levelled at 0.2-0.4 mg/L. They advise inoculating new biofilters 'by stocking the intended culture species at low density for several weeks', depending on water temperature, and say used filter media in a low-biomass system starts [[Reference/Explainers/Nitrification|nitrification]] quickly.

## Context

- system: marine recirculating aquaculture
- phase: start-up

## Source

- Source ID: `bischoff_2015_gaa_advocate`
- Section: `unknown`
- Source type: `trade_magazine_research_summary`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Research summary by the authors in a trade magazine; marine, cool water.)
- Confidence: medium. Reason: Seeding result agrees with Carmignani and Bennett (BFS_0005). The 10 weeks at 15 C against 3-5 weeks warm fits the temperature coefficient of BFS_0007. Marine, so a context split, not a freshwater value.
- Corroboration: corroborated; `bischoff_2015_gaa_advocate`, `carmignani_bennett_1977_aquaculture`, `van_hulle_2007_jctb`
- Certainty (GRADE): moderate; downgraded for indirectness (marine system)
- Rank: not recorded
- Qualifiers: system type marine RAS, temperature c 14.5-16.0

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 051 A12: accept BFS_0012
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
