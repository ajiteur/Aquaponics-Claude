# Approval Batch 035

Status: approved as recommended by Ajit on 2026-12-04 ("merged and approve 035", project chat 18:36 Europe/Amsterdam). Opened 2026-12-04 in the thread "Add coriander and common carp". Ajit chose coriander and common carp as the third crop and second fish (2026-12-04). Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates; approve sourced and labelled values for scenario use only. Results are scenario estimates, not validated. Costs leave out transport, own labour, land and packaging.

Evidence: `data/knowledge/atomic_facts/common_carp_facts.json`, `data/knowledge/atomic_facts/coriander_facts.json`. Sizing: `data/catalog/species_sizing_v0.json`. Prices: `data/catalog/components_v0.json` (running inputs with `approval_batch` "Approval Batch 035"). Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-04 entry "Coriander and common carp added through data").

## A. Truths (20 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | CARP_0001: carp best growth 23-30 °C; survive DO 0.3-0.5 mg/L (FAO) | Tier 1, medium, single source | **Keep as candidate** |
| A2 | CARP_0002: Hungarian carp RAS, FCR 1.43 grow-out, 1.48 whole cycle, 3 kg fish | Tier 1, medium, corroborated | **Accept** |
| A3 | CARP_0003: same RAS, 4.2 t/yr, 50 kg/m³ grow-out (43.6 over all tanks) | Tier 1, low, single source | **Keep as candidate** |
| A4 | CARP_0004: same RAS, losses 40 / 20 / 3 % by phase | Tier 1, medium, corroborated | **Accept** |
| A5 | CARP_0005: carp aquaponics (Italy), FCR 1.55-1.86, 3 % mortality, 21 °C | Tier 1, medium, corroborated | **Accept** |
| A6 | CARP_0006: market size 0.6-1.0 kg (tropics, one season); 1.5-2.0 kg (Central Europe) | Tier 1, medium, corroborated | **Accept** |
| A7 | CARP_0007: Hungarian RAS carp ex-farm €5.06/kg, cost €5.47/kg (2024) | Tier 1, medium, single source | **Keep as candidate** |
| A8 | CARP_0008: Hungarian pond carp ex-farm €1.91-2.38/kg (2010-2015); no NL data | Tier 1, medium, single source | **Keep as candidate** |
| A9 | CARP_0009: KVAFSU Hebbal 2020: carp fingerlings Rs 1-4 each; carps bulk Rs 125/kg | Tier 1, medium, corroborated | **Accept** |
| A10 | CARP_0010: Odisha carps farm gate Rs 140/kg (2021) | Tier 1, low, corroborated | **Keep as candidate** |
| A11 | CARP_0011: Haryana common carp wholesale about Rs 123/kg (NFDB, Mar 2025, chart read) | Tier 1, low, corroborated | **Keep as candidate** |
| A12 | CORI_0001: raft coriander, 25.2 g per 15-seed cell in 16 days, 1.22 kg/m² per cycle | Tier 1, medium, corroborated | **Accept** |
| A13 | CORI_0002: baby-leaf coriander up to 1.09 kg/m² at 13 days | Tier 1, medium, corroborated | **Accept** |
| A14 | CORI_0003: pipe hydroponics, 50.3 g per bunch, 28.8 L water per kg, hot greenhouse | Tier 1, low, single source | **Keep as candidate** |
| A15 | CORI_0004: UAE NFT, aquaponic coriander heavier than hydroponic (basis unclear) | Tier 1, low, single source | **Keep as candidate** |
| A16 | CORI_0005: coriander leaf N 3.94-5.48 % sufficiency, 5.92 % control | Tier 1, medium, single source | **Keep as candidate** |
| A17 | CORI_0006: thousand-seed weight 8.7-17 g | Tier 1, medium, corroborated | **Accept** |
| A18 | CORI_0007: Karnataka coriander leaves Rs 13-116/kg in a year (aggregators) | Tier 3, low, corroborated | **Keep as candidate** |
| A19 | CORI_0008: Rungis coriander €4.86 per 10 bunches (Sep 2025), no bunch weight | Tier 1, medium, single source | **Keep as candidate** |
| A20 | CORI_0009: seed Rs 120-260/kg (India), €4.20 per 10 g to €78.80 per 500 g (Germany) | Tier 3, low, corroborated | **Keep as candidate** |
| A21 | GRADE certainty for the 20 as recorded | | **Approve** |

## B. Sizing for the configurator (scenario use)

| # | Item | Value | Recommendation |
|---|---|---|---|
| B1 | Carp FCR | 1.43-1.86 | **Approve for scenario use** |
| B2 | Carp production per m³ tank per year | 43.6-50 kg (one source, 3 kg fish) | **Approve for scenario use, low confidence** |
| B3 | Carp harvest weight | 0.6-3.0 kg (market choice) | **Approve for scenario use** |
| B4 | Carp survival | 0.78-0.97 | **Approve for scenario use** |
| B5 | Coriander yield | 13.1-27.8 kg/m²/yr (hydroponic anchors, two regimes) | **Approve for scenario use, low confidence** |
| B6 | Coriander cells per m² per year, cells per m², crop days | 261-1,104; 48.4; 16-25 days | **Approve for scenario use** |
| B7 | Coriander crop factor Kc 1.05 (FAO small vegetables, assumption, as basil) and 28.8 L/kg water | | **Approve for scenario use, low confidence** |
| B8 | Coriander feeding ratio 60-100 g feed/m²/day (UVI design ratio) | | **Approve for scenario use** |
| B9 | Coriander N in harvest 3.43-6.51 g N/kg fresh (no-fish and decoupled nutrients) | | **Approve for scenario use, low confidence** |

## C. Prices (scenario use)

| # | Item | Value | Recommendation |
|---|---|---|---|
| C1 | India carp sale price, bulk farm gate (base case) | Rs 80-140/kg | **Approve for scenario use, low confidence** |
| C2 | India carp fingerlings | Rs 1-4 each | **Approve for scenario use** |
| C3 | India coriander mandi price | Rs 13-116/kg (the yearly swing) | **Approve for scenario use, low confidence** |
| C4 | Coriander seed per 15-seed cell | Rs 0.016-0.059 (India); €0.024-0.107 excl. VAT (NL) | **Approve for scenario use, low confidence** |
| C5 | Netherlands carp price and fingerlings | none found | **Keep as gaps.** Hungarian €5.06/kg is a reference only. |
| C6 | Netherlands coriander price per kg | none (Rungis is per bunch, weight unknown) | **Keep as a gap.** Next: a bunch weight or a Dutch price per kg. |

## D. Model changes (no new values)

| # | Item | Recommendation |
|---|---|---|
| D1 | Species list for tags and hub notes read from the species catalog | **Approve** |
| D2 | Fingerling price per fish; no fish takes another fish's price | **Approve** |
| D3 | `fish_options` in the break-even view: every crop with every fish | **Approve** |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Species/Coriander|Coriander]]
- [[Species/Common Carp|Common Carp]]
