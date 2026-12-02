---
fact_id: "PROV_CORE_0004"
domain: "biology"
topic: "pH and Alkalinity"
type: "process"
confidence: "medium"
status: "provisional"
source_id: "nelson_pade_ph_blog"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/provisional_core_candidates.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/ph-alkalinity
  - topic/nitrogen-cycle
  - concept/ph-operating-range
---

# PROV_CORE_0004

> When pH decreases and becomes more acidic, nitrifying bacteria performance is affected.

**Candidate truth.** Not yet approved (`source_conditional`).

## Source

- Source ID: `nelson_pade_ph_blog`
- Section: `ph_master_factor_001`
- Source type: `commercial_manual`

## Reliability

- Source tier: tier_3
- Source gate: conditional (source_conditional)
- Confidence: medium. Reason: Tier 3 source; SRAC 454 (NITR_0004: practically stops below pH 6.0) and Tyson 2008 (PHB_0006) agree on the direction. Confidence lowered from high to medium on 2026-12-01.
- Corroboration: corroborated; `srac_454_rakocy_masser_losordo_aquaponics`, `tyson_2008_hortscience_43_719`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (weaker source (Tier 3 or unclear method))
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Nelson and Pade commercial blog; Tier 3 (commercial) in the Trusted Source Map, needs Tier 1-2 corroboration.
- Cross-check: Checked against: SRAC 454, https://pods.okstate.edu/fact-sheets/SRAC-454pod.pdf (read 2026-12-01; first 40% verbatim); canon truth PHB_0006 (Tyson 2008: nitrification about four times faster at pH 8 than pH 6).
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/pH Operating Range|pH Operating Range]]
