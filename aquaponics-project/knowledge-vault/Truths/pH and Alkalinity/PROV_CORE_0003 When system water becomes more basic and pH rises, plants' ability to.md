---
fact_id: "PROV_CORE_0003"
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
  - topic/plants-light
  - concept/ph-nutrient-availability
---

# PROV_CORE_0003

> When system water becomes more basic and pH rises, plants' ability to uptake specific nutrients needed for healthy growth is limited.

**Candidate truth.** Not yet approved (`source_conditional`).

## Source

- Source ID: `nelson_pade_ph_blog`
- Section: `ph_master_factor_001`
- Source type: `commercial_manual`

## Reliability

- Source tier: tier_3
- Source gate: conditional (source_conditional)
- Confidence: medium. Reason: Tier 3 source; e-GRO (Tier 1) says micronutrient availability falls as pH rises, and the Basil corroboration report says Fe uptake is inhibited above pH 6.5. Confidence lowered from high to medium on 2026-12-01.
- Corroboration: corroborated; `uky_egro_managing_micronutrients_hydroponics`
- Certainty (GRADE): moderate; downgraded for indirectness (indirect evidence (other system, species, scale or derived))
- Rank: not recorded
- Qualifiers: not recorded
- Why this tier: Nelson and Pade commercial blog; Tier 3 (commercial) in the Trusted Source Map, needs Tier 1-2 corroboration.
- Cross-check: Checked against: e-GRO Alert 'Managing micronutrients in hydroponic culture' (University of Kentucky extension), https://greenhousehort.ca.uky.edu/sites/greenhousehort.ca.uky.edu/files/2022-03/Managinf%20Micronutrients%20in%20Hydroponic%20Culture.pdf (read 2026-12-01).
- Reliability check added 2026-12-01 by Claude (vault audit thread); accepted by Ajit on 2026-12-01.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/pH and Nutrient Availability|pH and Nutrient Availability]]
