# Approval Batch 062

Status: waiting for Ajit. Opened 2026-12-10 in the thread "Borrow solutions from adjacent fields" (option C, all nine fields, chosen by Ajit on 2026-12-10).

Evidence: `data/knowledge/atomic_facts/adjacent_field_facts.json`. Run: `runs/adjacent_fields.json`, `scripts/adjacent_fields.py` (`run.bat adjacent_fields`). Report: `data/sources/research_reports/markdown/Adjacent field solutions.md`. Answer note: [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]]. Review: [[Project/Glados Review 2026-12-10 Adjacent Fields|Glados Review 2026-12-10 Adjacent Fields]].

## A. Truths (17 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | ADJ_0001: DOE Tipsheet 3: aeration often over half of plant energy; DO 1-2 mg/L; DO control example about 16 % | Tier 1, medium, corroborated | **Accept** |
| A2 | ADJ_0002: DOE Tipsheet 1: fine bubble 6.5 vs coarse 2.0, mechanical 2.0-3.0 lb O2/hp-hr; cleaning 2-5 years | Tier 1, medium, single source | **Keep as candidate** (single source, deep basins) |
| A3 | ADJ_0003: Boyd 2014: DO-switched pond aerators save "considerable" energy | Tier 2, low, corroborated | **Keep as candidate** (no figure) |
| A4 | ADJ_0004: UF/IFAS FA247: VFD pumps about -60 %, blowers -25 %; 20 % slower, nearly 50 % less power | Tier 1, medium, corroborated | **Accept** |
| A5 | ADJ_0005: ENERGY STAR: half speed, one-eighth energy; certified VSPs 70 % less | Tier 1, medium, corroborated | **Accept** |
| A6 | ADJ_0006: Bengaluru hydrated lime Rs 2-30/kg, GST not stated | Tier 3, low, single source | **Keep as candidate**; approve **for scenario use** (as the KOH price was) |
| A7 | ADJ_0007: Brune 2018: observed RAS alkalinity demand half of theory; denitrification 5-10 % of feed cost | Tier 2, medium, corroborated | **Accept** |
| A8 | ADJ_0008: KERC 25 Aug 2026 PV order: Rs 27,090-36,015/kW, Rs 2.34-3.11/kWh, CUF 19 %, 25 years, net metering 1-1,000 kW | Tier 1, high, corroborated | **Accept** |
| A9 | ADJ_0009: BSF meal Rs 195/kg ex-tax, 60 % protein (one listing) | Tier 3, low, single source | **Keep as candidate** |
| A10 | ADJ_0010: Gougbedji 2022 meta-analysis: high BSF substitution without harm; tilapia effects not significant | Tier 1, medium, single source | **Keep as candidate** (single source) |
| A11 | ADJ_0011: FAO TP 578: mash FCR 3:1 assumed; 2009/10 rice bran Rs 6.6, groundnut cake Rs 17.9/kg | Tier 1, medium, single source | **Keep as candidate** (old prices) |
| A12 | ADJ_0012: Losordo and Guerdat 2014: geotextile bag 96 % TSS, 50 % TN, 37 % TP; filtrate needs more treatment | Tier 2, medium, single source | **Keep as candidate** |
| A13 | ADJ_0013: Goddek et al. 2018: pH below 6 frees about 25 % more P, K, Ca from sludge | Tier 1, low, single source (abstract only) | **Keep as candidate** |
| A14 | ADJ_0014: DOE pool covers: heating -50-70 %, water -30-50 %, chemicals -35-60 % | Tier 1, medium, single source | **Keep as candidate** (pool, not tank) |
| A15 | ADJ_0015: WUR GTB-1361: double screen 44 % less heating than single, Jan-May | Tier 2, medium, single source | **Keep as candidate** |
| A16 | ADJ_0016: UKY poultry ch. 9: pads most effective, fogging cheaper; bleed 5-10 % | Tier 1, medium, corroborated | **Accept** |
| A17 | ADJ_0017: Puducherry ZECC trial: 3-9 °C below ambient, RH +10-18 % | Tier 2, low, single source | **Keep as candidate** |

## B. Run and content (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Lever run `adjacent_fields` (eight levers, ranges per kg of plant, every number traced to a truth, a chemistry constant or our arithmetic); configurator and daily engine unchanged | **Approve for scenario use** |
| B2 | Answer note [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]] and the Glados review | **Approve** |

## C. Choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Next build from this list | (a) K balance, then a lime base option in the configurator / (b) priced rooftop PV part after the net-metering rule is read / (c) DO probe price and blower control / (d) none now | **(a) then (b).** Lime is the cheapest change, but K supply must be checked first; PV is the largest lever but needs the KERC rule |
| C2 | Low end of the PV lever | KERC levelised tariff (includes return on capital) / straight-line, no interest (as every other part) | **Show both** as the range, as now |
| C3 | Set-aside items (bought BSF meal, carp mash feed, stand-alone solar pumps, denitrification in a coupled unit, cold chain now) | set aside / research further | **Set aside**, reasons in the answer note |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]]
