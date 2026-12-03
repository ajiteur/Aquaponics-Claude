---
fact_id: "FISH_0025"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "el_sherif_el_feky_2008_via_kubitza_2026"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - topic/nitrogen-cycle
  - concept/ammonia-toxicity
  - species/tilapia
---

# FISH_0025

> Nile tilapia of 19 g under continuous un-ionised ammonia gained 97, 93, 72 and 42 percent of the control's weight at 0.01, 0.05, 0.1 and 0.15 mg [[Reference/Explainers/Unionized Ammonia NH3|NH3]]/L; a trade review uses this to set 0.05 mg NH3/L as the limit for tilapia.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: not recorded

## Source

- Source ID: `el_sherif_el_feky_2008_via_kubitza_2026`
- Section: `Kubitza 2026 Table 3`
- Source type: `trade_article`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Primary study (El-Sherif and El-Feky 2008) not read; values via a Tier 3 trade review by a known aquaculture author.)
- Confidence: low. Reason: Secondary source; the review mixes NH3 and NH3-N. Direction and onset agree with El-Shafai 2004; steepness conflicts with Lu 2023.
- Corroboration: conflicting; `el_sherif_el_feky_2008_via_kubitza_2026`, `el_shafai_2004_aquaculture`, `lu_2023_aquac_nutr`
- Certainty (GRADE): low; downgraded for indirectness (read through a secondary review), risk_of_bias (primary methods not seen)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Species/Tilapia|Tilapia]]
