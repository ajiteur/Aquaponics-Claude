---
fact_id: "FST_0003"
domain: "market"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "srac_282_tank_culture_tilapia_2009"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - market
  - accepted
  - topic/fish-growth-feed
  - topic/costs-economics
  - concept/fish-life-stages
  - concept/market-prices
  - species/tilapia
---

# FST_0003

> SRAC 282: "The generally accepted size for the live tilapia market is approximately 1.5 pounds (680 g)", while fish of 0.75 pound (340 g) to 2.0 pounds (908 g) find acceptance in some areas.

## Context

- system: United States live tilapia market

## Source

- Source ID: `srac_282_tank_culture_tilapia_2009`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Regional extension fact sheet, quoted.)
- Confidence: medium. Reason: One market (US live sales); FAO TP 589 and NFDB plan harvests at 500 g and GLOBEFISH quotes frozen bands of 200-500 g and over 800 g, so market size is a channel input, not one number.
- Corroboration: corroborated; `srac_282_tank_culture_tilapia_2009`, `fao_tp589_somerville_2014`, `nfdb_ras_recent_trends`
- Certainty (GRADE): moderate; downgraded for indirectness (one country's live market)
- Rank: not recorded
- Qualifiers: species tilapia, location United States

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 036 A3: accept FST_0003
- Record: Approval Batches 036, 037 and 038, approved as recommended (project chat 2026-12-05 01:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
