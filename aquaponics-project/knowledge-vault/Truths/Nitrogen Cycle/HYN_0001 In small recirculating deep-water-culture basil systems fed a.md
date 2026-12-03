---
fact_id: "HYN_0001"
domain: "plant_nutrition"
topic: "Nitrogen Cycle"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "solis_toapanta_2020_basil_hydroponics"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/hydroponic_nutrient_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - plant_nutrition
  - candidate
  - topic/nitrogen-cycle
  - topic/costs-economics
  - concept/plant-nitrogen-uptake
  - concept/growing-methods
  - species/basil
---

# HYN_0001

> In small recirculating deep-water-culture basil systems fed a 10N-3.4P-13.3K water-soluble fertiliser at 178 mg/L N every two weeks, greenhouse plants took up all the N supplied after week 4, while plants grown indoors took up less than 50% of the N provided (Solis-Toapanta, Fisher & Gomez 2020).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: hydroponic DWC, 7.6 L, four plants
- species: basil (Genovese Compact)
- location: Florida greenhouse and indoor room

## Source

- Source ID: `solis_toapanta_2020_basil_hydroponics`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed (Tier 2: small trial). The sentences were read from the PDF text; the uptake figure itself (Fig. 4) was not readable.)
- Confidence: low. Reason: One small study with two settings; the indoor figure reflects slow growth rather than solution dumping. No commercial-scale N recovery figure was found.
- Corroboration: single_source; `solis_toapanta_2020_basil_hydroponics`
- Certainty (GRADE): low; downgraded for imprecision (one small trial, two settings), indirectness (7.6 L hobby-scale units, not a commercial raft)
- Rank: not recorded
- Qualifiers: species basil, system type hydroponic_dwc

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Basil|Basil]]
