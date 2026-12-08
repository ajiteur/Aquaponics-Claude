---
fact_id: "GLB_0003"
domain: "fish"
topic: "Fish Growth and Feed"
type: "growth_trial"
confidence: "low"
status: "provisional"
source_id: "tran_2023_tnu_jst"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/global_leads_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - fish
  - candidate
  - topic/fish-growth-feed
  - concept/fish-survival
  - concept/fish-temperature-response
  - species/tilapia
---

# GLB_0003

> In a flood-and-drain aquaponic unit (1 m³ tank, 250 L mechanical filter, 250 L Kaldnes biofilter, eight clay-pebble trays of 0.9 x 0.6 m, 27.4-31.1 °C, pH 7.5-8.3, 40% crude-protein feed) in Bac Lieu, Vietnam, Clarias gariepinus grew from 4.06 g to 228.99 g in about 70 days (92% survival); in separate runs, Oreochromis niloticus grew from 5.55 g to 78.83 g (90%) and Channa striata from 3.47 g to 88.18 g (87%).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Source

- Source ID: `tran_2023_tnu_jst`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Local peer-reviewed journal, descriptive, no replicates or statistics reported.)
- Confidence: low. Reason: Clarias growth agrees with Oladimeji 2020 and Endut 2016. Species ran in different seasons (Aug 2019-Jun 2020), so the comparison between species is confounded; FCR and DO not reported.
- Corroboration: corroborated; `tran_2023_tnu_jst`, `oladimeji_2020_fsn`, `endut_2016_mjas`
- Certainty (GRADE): low; downgraded for risk_of_bias, risk_of_bias
- Rank: not recorded
- Qualifiers: temperature c 27.4-31.1, ph 7.5-8.3, system type flood-and-drain media bed, scale pilot

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
