---
fact_id: "FEED_0024"
domain: "biology"
topic: "Fish Growth and Feed"
type: "rule"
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
  - topic/fish-growth-feed
  - concept/farm-routines-records
  - concept/feed-conversion
---

# FEED_0024

> FAO TP 589 Box 3 'Simple steps for weighing fish': fill a 10 litre bucket with system water, weigh it (tare), 'Scoop 5 average size fish with a landing-net', weigh again, subtract the tare and divide by 5; 'Try to measure 10-20 percent of the fish (preferably no duplicates) for an accurate average'. 'As with all fish handling, weighing is easier in darkness to avoid stressing the fish.' FCR is 'Total feed / Total growth' over a period, with total growth as the average growth rate times the number of fish stocked (pp. 107-108). The monthly routine says 'Weigh a sample of fish and check thoroughly for any disease' (p. 136).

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
- Confidence: medium. Reason: Official FAO manual. Context split with the FAO fish-farm manual (FFP_0001): it samples 'at least 1 to 2 percent' of the fish on farms with many fish; FAO TP 589 asks 10-20 percent in a small tank of about 40 fish (4-8 fish). Both weigh a sample every month.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `fao_x6709e_ch16`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics, scale about 1 000 litre fish tank

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
