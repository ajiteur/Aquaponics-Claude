---
fact_id: "PRC_0009"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "medium"
status: "accepted"
source_id: "fao_globefish_epr_2026_05"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/price_driver_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - market_prices
  - accepted
  - topic/costs-economics
  - concept/market-prices
  - species/tilapia
  - market/netherlands
---

# PRC_0009

> The FAO GLOBEFISH European Fish Price Report for May 2026 lists frozen Nile tilapia from China (CFR Spain, 20% glaze) at EUR 3.10 per kg gutted and scale-less (200-500 g fish), EUR 3.45 per kg for fish over 800 g, and EUR 4.35-4.75 per kg for skinless fillets (70-200 g).

## Context

- location: EU import (Spain, CFR)
- year: 2026 (May)
- channel: import, cost and freight
- product form: frozen, gutted or fillet

## Source

- Source ID: `fao_globefish_epr_2026_05`
- Section: `unknown`
- Source type: `international_agency_report`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO price report (Tier 1), read from a third-party copy; the tilapia rows came from a page summary of the second half of the PDF.)
- Confidence: medium. Reason: Official series, but the rows were not read verbatim and the >800 g product form is inferred. Order of magnitude agrees with CBI's 2017 EU import price of EUR 2.66/kg for frozen fillets (PRC_0010).
- Corroboration: corroborated; `fao_globefish_epr_2026_05`, `cbi_2018_tilapia_europe`
- Certainty (GRADE): moderate; downgraded for indirectness (Spain CFR, frozen import, not fresh Dutch fish)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, location EU (Spain import)

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 034 A9: accept PRC_0009
- Record: Approval Batches 032 and 034, approved as recommended (project chat 2026-12-04 17:35 Europe/Amsterdam)

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
- [[Markets/Netherlands|Netherlands]]
