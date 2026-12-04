---
fact_id: "FST_0006"
domain: "operations"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "uvi_aes_tilapia_nursery_page"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - concept/fish-life-stages
  - concept/fish-production-density
  - species/tilapia
---

# FST_0006

> The UVI tilapia nursery (12 rearing tanks, filter tanks, a circulating pump and a regenerative blower) produces 100,000 fingerlings of 50 g a year: fry are stocked at 1 g at 1,000 fish/m2 (2,000 fish per tank) and reared to 50 g in 12 weeks, with water exchanged once an hour and one tank harvested and restocked each week; stock splitting stresses fish during transfer, and fish growth slows as peak biomass is reached before splitting.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: recirculating tilapia nursery feeding the UVI aquaponic grow-out

## Source

- Source ID: `uvi_aes_tilapia_nursery_page`
- Section: `unknown`
- Source type: `university_research_station_web_page`

## Reliability

- Source tier: tier_2
- Source gate: conditional (University research-station web summary; no tank volume or water depth given, so density is per area only.)
- Confidence: medium. Reason: Direct numbers from the research station whose aquaponic grow-out is our main anchor (FISH_0006); not a paper, and depth is not stated.
- Corroboration: single_source; `uvi_aes_tilapia_nursery_page`
- Certainty (GRADE): low; downgraded for risk_of_bias (web summary, methods not given), inconsistency (single source)
- Rank: not recorded
- Qualifiers: species tilapia, life stage 1-50 g, system type RAS nursery

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
