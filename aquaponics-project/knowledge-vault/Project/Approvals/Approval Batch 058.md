# Approval Batch 058

Status: Approved as recommended by Ajit on 2026-12-09 (18:22 Europe/Amsterdam, "All recommended"); see [[Project/Approvals/Approval Batches 054 to 061 (one reply)|Approval Batches 054 to 061 (one reply)]]. Opened 2026-12-09 in the thread "Add many crops and fish to the catalogue". Scope: legal status and price card fields for the shortlist (Option A, 10 crops and 5 fish). The run fields wait for the gap audit template (Batch 057).

Evidence: `data/knowledge/atomic_facts/species_legal_facts.json` (LEG_0012-0017), `data/knowledge/atomic_facts/species_price_facts.json` (SPP_0001-0010). Register rows: `data/knowledge/regulatory/species_legal_status_v0.json`. Price lines: `data/catalog/candidates_batch_058_v0.jsonl`. Report: `data/sources/research_reports/markdown/Many species legal and price first pass.md`. Answer note: [[Learnings/Species Legal Status|Species Legal Status]] section 6.

## A. Truths (16 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | LEG_0012: EU 708/2007 Annex IV lists rainbow trout; pangasius, barramundi, rohu are alien | Tier 1, high, corroborated | **Accept** |
| A2 | LEG_0013: EU invasive list: none of the new crops or fish is listed | Tier 1, high, single source (closed official list) | **Accept** |
| A3 | LEG_0014: NVWA 2017: 7 trout firms; no barramundi, pangasius or rohu firm | Tier 1, medium, single source | **Accept** as a 2017 snapshot |
| A4 | LEG_0015: DoF Annual Report 2025 names pangasius, rohu, trout, sea bass as culture species | Tier 1, medium, corroborated | **Keep as candidate** (not a legal list) |
| A5 | LEG_0016: PIB 2026: trout about 5,000 MT a year with PMMSY support | Tier 1, high, corroborated | **Accept** |
| A6 | LEG_0017: water spinach grown in Kerala and Tamil Nadu; no ban found | Tier 1 indirect, low, single source | **Keep as candidate** |
| A7 | SPP_0001: NFDB trout RAS model: Rs 500/kg, seed Rs 10, 250 g, FCR 1.5, 5-18 °C | Tier 1 planning, medium, single source | **Keep as candidate** |
| A8 | SPP_0002: EU trout ex-farm EUR 4.24-5.90/kg (2023) | Tier 1, medium, single source | **Accept** as an EU proxy for NL |
| A9 | SPP_0003: rohu fingerling Rs 4 each (ICAR-CIFA 2023) | Tier 1, medium, single source | **Accept** |
| A10 | SPP_0004: rohu wholesale Rs 181-300/kg (Tridge 2025) | Tier 3, low, single source | **Keep as candidate** |
| A11 | SPP_0005: pangasius Rs 38/kg farm-gate, Andhra Pradesh 2011-12 | Tier 1, low, single source | **Keep as candidate** (historic) |
| A12 | SPP_0006: pangasius import fillet EUR 2.12-3.95/kg (2024) | Tier 1, medium, corroborated | **Accept** as an import benchmark |
| A13 | SPP_0007: barramundi India US$ 6.95-9.15/kg, seed US$ 0.37-0.49 | Tier 1, medium, single source | **Keep as candidate** |
| A14 | SPP_0008: barramundi seed Rs 5-10.5 each (ICAR-CIBA) | Tier 1, medium, corroborated | **Accept** |
| A15 | SPP_0009: Bengaluru tomato, capsicum, cucumber, amaranth prices, one day | Tier 3, low, single source | **Keep as candidate** |
| A16 | SPP_0010: Belgian auction cucumber, pepper, tomato, two weeks | Tier 2, low, single source | **Keep as candidate** |

## B. Register rows and price lines

| # | Item | Recommendation |
|---|---|---|
| B1 | 10 new register rows (trout, pangasius, rohu, barramundi in India and the EU; water spinach in India; 9 crops in the EU) | **Approve for scenario use** |
| B2 | 16 price lines in `candidates_batch_058_v0.jsonl`, not wired | **Approve for scenario use**; wire them when each species gets its run fields |

## C. Choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Use proxy markets for NL (EU ex-farm for trout, Belgian auction for vegetables) | Use as a labelled context split / leave NL blank | **Use, labelled** until a Dutch price is found |
| C2 | DoF Annual Report 2025 says only GIFT tilapia is permitted; the 2020 guideline says Nile tilapia or improved strains | Keep the 2020 row / tighten to GIFT only | **Keep the 2020 row**, flag the wording; check at the first real farm |

## Gaps

African catfish NL price; current India pangasius price; NL prices for rohu, pangasius, barramundi; prices for pak choi, chard, kale, watercress, mint, water spinach; seed prices for all new crops; India crop culture rows for 9 crops; seed import rules.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Species Legal Status|Species Legal Status]]
