---
fact_id: "GLB_0012"
domain: "components"
topic: "Nitrogen Cycle"
type: "component_performance"
confidence: "medium"
status: "provisional"
source_id: "zachritz_2008_aquaeng"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/global_leads_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - components
  - candidate
  - topic/nitrogen-cycle
  - topic/components-design
  - concept/nitrate-removal
  - concept/suspended-solids
  - species/tilapia
---

# GLB_0012

> Submerged surface-flow constructed wetlands after a clarifier in a commercial tilapia RAS (> 35 kg/m³, > 36 months, about 25 °C, hydraulic loading 3.03 m/day) removed TSS 67.2%, [[Reference/Explainers/TAN|TAN]] 46.0%, NO2-N 87.0% and NO3-N 40.6% by mass, with mass removal rates of 0.58 g TAN and 0.93 g NO3-N per m² per day; the wetlands appeared oxygen-limited above a TAN loading of 6.0 g/(m²·day).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Source

- Source ID: `zachritz_2008_aquaeng`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed engineering journal; abstract read.)
- Confidence: medium. Reason: Li et al. 2022 (bass ponds, vertical wetland) found 50.24% TN and 61.36% NH4-N removal, same order. The 99/95/84% removal in The Fish Site (2021) has no traceable source and is not used.
- Corroboration: conflicting; `zachritz_2008_aquaeng`, `li_2022_fmars_wetland`, `thefishsite_2021_ecotech_africa`
- Certainty (GRADE): moderate; downgraded for risk_of_bias, inconsistency
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, temperature c about 25, system type RAS + constructed wetland, scale commercial

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Nitrate Removal|Nitrate Removal]]
- [[Concepts/Suspended Solids|Suspended Solids]]
- [[Species/Tilapia|Tilapia]]
