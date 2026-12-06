---
fact_id: "OPG_0003"
domain: "operations"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "low"
status: "provisional"
source_id: "abd_el_hack_2022_ijb"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/operational_guidance.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - topic/oxygen-water-quality
  - concept/fish-feeding-ration
  - concept/dissolved-oxygen-needs
  - species/tilapia
---

# OPG_0003

> Tilapia guidance links feeding to dissolved oxygen: keep DO above 5 mg/L, feed less when DO is 3 to 5 mg/L and stop feeding at 3 mg/L or lower.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Source

- Source ID: `abd_el_hack_2022_ijb`
- Section: `unknown`
- Source type: `peer_reviewed_review_citing_extension`

## Reliability

- Source tier: tier_3
- Source gate: conditional (The rule is read second-hand through a review (Tier 3 via review); the underlying SRAC 282 is Tier 1.)
- Confidence: low. Reason: The direction is corroborated by SRAC 282 read directly (chronic DO below 3.5 mg/L cuts growth and conversion) and by satiation trials (intake falls at low DO), but the 3 and 5 mg/L feeding cut-offs themselves were only read through the review.
- Corroboration: corroborated; `abd_el_hack_2022_ijb`, `srac_282`, `tran_duy_2012_aquac_res`, `fao_tp589_somerville_2014`
- Certainty (GRADE): low; downgraded for risk_of_bias (Tier 3 source)
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Checked against canon OWQ_0001 (SRAC 282 operating DO 5.0-7.5 mg/L, accepted), OWQ_0002 (intake rises to about 5.5 mg/L in big fish, accepted) and FISH_0013 (intake falls at low DO). Not a claim of fish safety or aeration adequacy.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Tilapia|Tilapia]]
