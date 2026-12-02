---
fact_id: "NITR_0001"
domain: "system_design"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "srac_454_rakocy_masser_losordo_aquaponics"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/nitrogen_cycle_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_design
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
---

# NITR_0001

> In UVI-style raft aquaponics, the raft can treat the waste of about 180 g of fish feed per m2 of grow area per day, if solids are removed before the raft.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: coupled DWC raft (UVI-style)
- condition: solids removed upstream of the raft

## Source

- Source ID: `srac_454_rakocy_masser_losordo_aquaponics`
- Section: `waste_treatment_capacity`
- Source type: `university_extension`

## Reliability

- Source tier: tier_1
- Source gate: trusted (source level E4; direct_quote; context partial)
- Confidence: medium. Reason: Extension fact sheet by UVI's lead researcher. It does not say at what TAN level this applies, or whether plant ammonium uptake is included. Cross-check: Consistent with UVI's statement that the raft gives adequate biofiltration at the design feed ratio; about 10x higher per m2 than trickling-filter and RBC biofilm rates, which are not directly comparable.
- Corroboration: single_source
- Certainty (GRADE): moderate; downgraded for imprecision (reason not classified; see confidence reason)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
