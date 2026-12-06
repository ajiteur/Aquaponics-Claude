---
fact_id: "FEED_0025"
domain: "biology"
topic: "Plants and Light"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/plants-light
  - topic/nitrogen-cycle
  - concept/feed-to-plant-ratio
  - concept/system-sizing
---

# FEED_0025

> FAO TP 589 feed rate ratio (sections 2.4.2 and 8.1.1): 'for leafy green vegetables: 40-50 grams of feed per square metre per day'; 'for fruiting vegetables: 50-80 grams of feed per square metre per day'. The ratios assume 'an industry standard fish feed with 32 percent protein' and 'adequate biofiltration'; the ratio 'is only a guide', and 'fruiting vegetables require about one-third more nutrients than leafy greens'. Planting densities given with it are 20-25 leafy green plants or 4-8 fruiting plants per square metre (pp. 17-18, 123).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; quotes checked word for word.)
- Confidence: medium. Reason: Official FAO manual. Context split, not a contradiction: the UVI commercial raft design band is 60-100 g/m2/day for leafy greens and herbs (species catalog, SRAC 454), above the FAO 40-50 for small units. With the same feed, the FAO band needs 1.2-2.5 times the UVI grow area (our arithmetic: 60/50 to 100/40). Kept as a separate small-unit band; the model is not changed.
- Corroboration: conflicting; `fao_tp589_somerville_2014`, `uvi_aquaponic_system_design`, `srac_454_rakocy_masser_losordo`
- Certainty (GRADE): moderate; downgraded for indirectness (rule of thumb for small units, not a measured nutrient balance)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics (media bed, NFT, DWC)

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Feed-to-Plant Ratio|Feed-to-Plant Ratio]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
