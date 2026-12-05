---
fact_id: "NBAL_0001"
domain: "biology"
topic: "Nitrogen Cycle"
type: "observation"
confidence: "low"
status: "provisional"
source_id: "solis_toapanta_fisher_gomez_2020_hortscience"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/nitrogen_balance_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/nitrogen-cycle
  - concept/plant-nitrogen-uptake
  - species/basil
---

# NBAL_0001

> Solis-Toapanta, Fisher and Gomez (2020) grew basil in small hydroponic systems for 8 weeks; greenhouse shoot growth over time fitted a quadratic curve (indoor growth a linear one), and after week 4 the greenhouse plants took up all the N supplied every two weeks (about 1400 mg per system), while indoor plants took up less than 50 percent of it.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale DWC hydroponics, 4 plants per 7.6 L system
- climate: greenhouse 29/24 C day/night, DLI about 26 mol/m2/day; indoors 21 C, DLI 9

## Source

- Source ID: `solis_toapanta_fisher_gomez_2020_hortscience`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed journal with DOI; read from the publisher PDF.)
- Confidence: low. Reason: The paper prints the growth and uptake curves only as figures, with no coefficients, so the curve shape (quadratic) is taken from the text and the model's k = 2 is our simplification. Hydroponic, not aquaponic; small systems grown from transplant, while UVI basil is cut and regrown.
- Corroboration: single_source; `solis_toapanta_fisher_gomez_2020_hortscience`
- Certainty (GRADE): low; downgraded for indirectness (hydroponic transplant-to-harvest trial, not cut-and-regrow aquaponic basil), imprecision (curve read from text, no coefficients)
- Rank: not recorded
- Qualifiers: species basil, life stage transplant to 8 weeks, system type hydroponic DWC

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
- [[Species/Basil|Basil]]
