---
fact_id: "FFP_0004"
domain: "operations"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "high"
status: "accepted"
source_id: "fao_x6709e_ch16"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_farm_practice_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - operations
  - accepted
  - topic/fish-growth-feed
  - concept/farm-routines-records
  - concept/feed-conversion
---

# FFP_0004

> The FAO fish-farm management manual gives three production record forms: a stock record per pond (stocking date, species, number, total and average weight, harvest data, production, cycle length, production rate, average daily growth in g/day and survival in percent), a feed and fertiliser record (feed type, daily feeding rate in percent of biomass, daily ration, feeding days, total feed and FCR as feed divided by fish production), and a water quality record (temperature, Secchi transparency, dissolved oxygen, pH, total alkalinity, plankton and remarks such as weather and actions), checked early morning every 7-15 days; commercial farms also keep daily accounts, a labour register and weekly feed stock records.

## Context

- system: freshwater fish farms

## Source

- Source ID: `fao_x6709e_ch16`
- Section: `unknown`
- Source type: `training_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO training manual; the record forms are printed in it.)
- Confidence: high. Reason: Connecticut Sea Grant (Pomeroy) lists the same daily input, labour and per-harvest sales records, and the ASC Tilapia Standard requires feed, survival, mortality and treatment records; three independent sources agree on what is recorded.
- Corroboration: corroborated; `fao_x6709e_ch16`, `pomeroy_ctsg_03_15`, `asc_tilapia_standard_v1_2`
- Certainty (GRADE): moderate; downgraded for indirectness (written for pond farms; the Secchi and plankton fields do not apply to clear-water tanks)
- Rank: not recorded
- Qualifiers: system type pond culture

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 040 A4: accept FFP_0004
- Record: Approval Batches 039 and 040, approved as recommended (project chat 2026-12-05 04:32 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
