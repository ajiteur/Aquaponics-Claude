# Approval Batch 032

Status: approved as recommended by Ajit on 2026-12-04 (17:35 Europe/Amsterdam, "merged and approve Batches 032 and 034"), after he merged PR #109. Applied: WAT_0022-0024, HEAT_0013, 0015, 0016 and 0019 accepted; the other 6 stay candidates; certainty approved for all 13 (A14); shade net Rs 14-40/m2 approved for scenario use (B1); fan-pad part prices recorded only (B2); C1-C4 and the C5 fan-pad rules approved for scenario use. C1-C4 built on 2026-12-04 after Ajit chose "Build C1-C4 as one PR" (D1, decision card, 2026-12-04 01:03 Europe/Amsterdam); the C values stay candidates until A and B are answered. Opened 2026-12-04 with the cooling options research (thread "Track water use per kg against other methods"). Ajit approved Batch 031 and asked for research on cost, alternatives and cheap tricks before fan-pad water is modelled ("Merged. Approve", project chat, 2026-12-04 00:50 Europe/Amsterdam). Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; approve sourced and labelled values for scenario use.

Evidence: `data/sources/research_reports/markdown/Greenhouse and water cooling options compared.md`. Summary: [[Learnings/Cooling Options Compared|Cooling Options Compared]].

## A. Truths (13 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | WAT_0022: pad-and-fan used about 65 % of greenhouse water in Tucson (peak 11 L/m²/day) | Tier 1, medium, corroborated | **Accept** |
| A2 | WAT_0023: pad-and-fan water rises with air exchange, 14.8 L/m²/day vs 8.9 irrigation | Tier 1, medium, corroborated | **Accept** |
| A3 | WAT_0024: evaporative cooling 72-85 % of greenhouse water in Riyadh, up to 20-35 L/m²/day | Tier 1, medium, corroborated | **Accept** |
| A4 | WAT_0025: fan-pad 5-7 mm/day computed for Kutch; fogging 1/3-1/5 of that | Tier 3, low | **Keep as candidate** |
| A5 | HEAT_0011: naturally ventilated house +4-6 °C over outside with vents open (Kutch) | Tier 3, low | **Keep as candidate** |
| A6 | HEAT_0012: Goa naturally ventilated greenhouse +1-5 °C on monthly means | Tier 1, low, one house | **Keep as candidate** |
| A7 | HEAT_0013: evaporative cooling works best below 60 % RH; fog up to 10 °C | Tier 2, medium, corroborated | **Accept** |
| A8 | HEAT_0014: whitewash cut the temperature rise 10.8 → 7.4 °C and light 32-41 % | Tier 2, low, abstract only | **Keep as candidate** |
| A9 | HEAT_0015: NIR-reflective coating cut peaks 3.7-7.1 °C with 5 % light loss | Tier 1, medium, corroborated | **Accept** |
| A10 | HEAT_0016: net shade cooled a tilapia pond 29.7 → 28.4 °C with no stress change | Tier 1, medium, corroborated | **Accept** |
| A11 | HEAT_0017: 40 % pond shading cooled ponds without growth loss (sea bass) | Tier 1, low, abstract only | **Keep as candidate** |
| A12 | HEAT_0018: grower reports on tank cooling (shade, bury, fans; ice and aerators fail) | Tier 3, low (anecdote) | **Keep as candidate** |
| A13 | HEAT_0019: Bengaluru GKVK normals: Tmax 26-34 °C, afternoon RH 34-58 % | Tier 1, medium, corroborated | **Accept** |
| A14 | GRADE certainty for all 13 as recorded | — | **Approve** |

## B. Values (scenario use)

| # | Value | Source, confidence | Recommendation |
|---|---|---|---|
| B1 | Shade net cloth Rs 14-40/m², excl. or unknown GST, life 5 years | 7 IndiaMART sellers (Tier 3) plus IIHR 2009 Rs 20/m² (Tier 1); low | **Approve for scenario use** |
| B2 | Cooling pad Rs 30-100/ft², exhaust fan Rs 19,800-20,500 | One IndiaMART seller (Tier 3); low | **Record only; do not use** |

## C. Model changes (build only after approval)

| # | Change | Effect (scenario estimate) | Recommendation |
|---|---|---|---|
| C1 | Karnataka basil: naturally ventilated polyhouse plus a 35-50 % shade net, no fan-pad by default; shade the fish tanks | Fan-pad electricity, about Rs 23/kg basil, leaves the default; shade net adds about Rs 0.3-0.8/kg | **Approve** |
| C2 | When fan-pad is on, count its water as a sixth water term (`cooling_l`) from monthly Tmax, afternoon RH, airflow and pad efficiency; hours of running as an input range | About 80-150 L per hour of running for 234 m² in Bengaluru | **Approve** |
| C3 | When fan-pad is on, price the fan-pad structure (MIDH Rs 1,500-1,800/m²) instead of the naturally ventilated one | About Rs 1.4 lakh more to build for 234 m² | **Approve** |
| C4 | Add GKVK afternoon RH to the Bengaluru climate record (needed by C2) | Data only | **Approve** |
| C5 | Catalog rules for C2, candidates: `fan_pad_airflow_m3_per_s_per_m2_floor` 0.0406 (UMass 8 cfm/ft², Tier 2, medium), `fan_pad_pad_efficiency` 0.85 (UF/IFAS, Tier 2, medium, upper value), `fan_pad_run_hours_per_day` 7.1-8.6 (Sharan kWh/day ÷ 2.1 kW fans, Tier 3, low, our arithmetic) | Same running hours as the fan-pad electricity already counted | **Approve for scenario use** |

## D. Question for Ajit

- **D1. Build C1-C4 now, as one PR?** Recommended: yes. Alternative: build C1 only (basil without fan-pad) and leave fan-pad water until a measured South Indian figure is found.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
