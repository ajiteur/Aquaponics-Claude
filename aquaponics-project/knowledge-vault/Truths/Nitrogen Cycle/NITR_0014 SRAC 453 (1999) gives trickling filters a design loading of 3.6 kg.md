---
fact_id: "NITR_0014"
domain: "system_design"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "srac_453_1999"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/nitrogen_cycle_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_design
  - candidate
  - topic/nitrogen-cycle
  - topic/components-design
  - concept/nitrification
---

# NITR_0014

> SRAC 453 (1999) gives trickling filters a design loading of 3.6 kg feed per m3 of media per day for media generally below 330 m2/m3, with [[Reference/Explainers/Nitrification|nitrification]] of about 90 g [[Reference/Explainers/TAN|TAN]]/m3/day.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS trickling filter
- note: used as the analogue for intermittently wetted gravel beds

## Source

- Source ID: `srac_453_1999`
- Section: `Biofiltration table`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: conditional (University extension fact sheet; the TAN rate rests on unpublished data (Losordo).)
- Confidence: medium. Reason: Design criterion, not a measurement; one edition; the 2013 edition does not restate it.
- Corroboration: single_source; `srac_453_1999`
- Certainty (GRADE): moderate; downgraded for imprecision (few data points or wide range)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
