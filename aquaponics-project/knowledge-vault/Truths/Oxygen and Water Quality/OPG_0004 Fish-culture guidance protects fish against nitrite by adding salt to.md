---
fact_id: "OPG_0004"
domain: "operations"
topic: "Oxygen and Water Quality"
type: "guidance"
confidence: "low"
status: "provisional"
source_id: "srac_452"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/operational_guidance.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/oxygen-water-quality
  - concept/nitrite-nitrate-limits
  - species/tilapia
---

# OPG_0004

> Fish-culture guidance protects fish against nitrite by adding salt to raise chloride relative to nitrite, but the recommended ratio differs in basis: SRAC 452 gives 6-10 parts chloride per part NO2-N in its text and 5-6 in its table, and UF/IFAS gives 6 per NO2- ion with at least 20 mg/L chloride.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Source

- Source ID: `srac_452`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Tier 1 extension sources, but they disagree with each other on the basis of the ratio.)
- Confidence: low. Reason: Chloride protection is shown in tilapia (Yanbo 2006), but the dose ratio conflicts between sources and SRAC 452 contradicts itself; salt also adds sodium, which aquaponics guidance keeps below about 50 mg/L (OPG_0002), so the rule may not carry over to a plant loop. FAO TP 589 adds a third basis, 1 g salt per litre then a full water change over 2 weeks (Table 8.4, p. 138).
- Corroboration: conflicting; `srac_452`, `uf_ifas_vm86`, `yanbo_2006_fpb_32_49`, `fao_tp589_somerville_2014`
- Certainty (GRADE): low; downgraded for inconsistency (sources conflict (see confidence_reason))
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Same evidence as candidate OWQ_0027, which already carries the conflict; no new contradiction ticket opened. Conflict with the sodium rule in OPG_0002 is a reasoned caution, not a sourced finding.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Species/Tilapia|Tilapia]]
