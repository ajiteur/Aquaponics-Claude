---
fact_id: "OPG_0002"
domain: "operations"
topic: "pH and Alkalinity"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "srac_454"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/operational_guidance.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - operations
  - accepted
  - topic/ph-alkalinity
  - concept/base-dosing
---

# OPG_0002

> Aquaponics guidance does not use sodium bicarbonate to raise pH or alkalinity, to keep sodium below about 50 mg/L for the plants; the bases used instead are calcium hydroxide and potassium hydroxide (SRAC 454, FAO 589), potassium carbonate (Cornell, daily 1 M K2CO3 to hold pH 7.0) or calcium hydroxide with potassium bicarbonate (Savidov).

## Source

- Source ID: `srac_454`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Tier 1 extension guidance, matched by FAO 589 and two research systems.)
- Confidence: medium. Reason: Two extension sources agree on avoiding sodium; the alternative bases come from single research systems each. The sodium figure is guidance, not a measured plant-damage threshold.
- Corroboration: corroborated; `srac_454`, `fao_tp_589`, `vandam_2017_horticulturae_3_32`, `savidov_2005_alberta`
- Certainty (GRADE): moderate; downgraded for indirectness (guidance or extension advice, not a measured trial result (see confidence_reason))
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Overlaps canon PHB_0005 (accepted), which records the same sodium rule inside an alkalinity range; this truth records it as an operating rule and adds the other bases. SRAC 452's RAS rule of 0.17-0.20 kg NaHCO3 per kg feed does not carry over to the plant loop.

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 020 A2: accepted as a truth
- Record: Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Alkalinity and Base Dosing|Alkalinity and Base Dosing]]
