---
fact_id: "OWQ_0027"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "yanbo_2006_fpb_32_49"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - topic/oxygen-water-quality
  - concept/nitrite-nitrate-limits
  - species/tilapia
---

# OWQ_0027

> Chloride protects tilapia against nitrite: raising chloride from 35 to 70 mg/L raised the nitrite 96-hour LC50 of 1.8 g fish from 28.18 to 44.67 mg/L; recommended chloride-to-nitrite ratios differ in basis (SRAC 452: 6-10 per NO2-N in text, 5-6 in its table; UF/IFAS: 6 per NO2- ion).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: lab toxicity test; pond guidance

## Source

- Source ID: `yanbo_2006_fpb_32_49`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed plus extension (Tier 1).)
- Confidence: low. Reason: Direction is consistent; the LC50 unit basis is unstated and the dosing ratios differ about 3.3-fold depending on NO2-N vs NO2- basis.
- Corroboration: conflicting; `yanbo_2006_fpb_32_49`, `srac_452`, `uf_ifas_vm86`
- Certainty (GRADE): low; downgraded for inconsistency (sources disagree or use different bases), risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, life stage 1.8 g juveniles

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Species/Tilapia|Tilapia]]
