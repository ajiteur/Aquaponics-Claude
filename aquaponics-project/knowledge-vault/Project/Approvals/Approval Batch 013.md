# Approval Batch 013

Status: approved as recommended by Ajit on 2026-12-02 (16:53 Europe/Amsterdam, "Approve batch 013 as recommended"). Applied: 11 truths accepted (C1), 22 stay candidates (C2), GRADE certainty approved for all 33 (C3); the oxygen model is approved for scenario use (B1-B3, B5) and stays report-only for cost (B4). Opened 2026-12-02 against `main` after PR #61, for the oxygen and water quality research step (PR #63). Everything stays a scenario estimate, not validated: it is not fish safety, aeration adequacy, oxygen-transfer capacity or total oxygen demand.

Evidence: [[Sources/Source Register|Source Register]] and the research report `data/sources/research_reports/markdown/Aquaponics oxygen and water quality.md` (6 research notes beside it). Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]], entry 2026-12-02 "Oxygen balance and aeration energy".

## A. Pull request

| # | Item | Recommendation |
|---|---|---|
| A1 | The oxygen and water quality PR (research files, 33 candidate truths, oxygen model, configurator site model, vault notes) | **Merge after the Gatekeeper review.** All tests pass; the integrity check passes once committed. |

## B. Oxygen model (for scenario use; the model stays a candidate)

| # | Item | Recommendation |
|---|---|---|
| B1 | DO saturation from the USGS Benson & Krause equations, with pressure from elevation by the standard atmosphere | **Approve.** Official method (Tier 1); coded values match the YSI table to 0.001 mg/L. |
| B2 | Oxygen demand 0.50-1.12 kg O2 per kg feed (fish 0.25-0.5, nitrifiers 0.12 or stoichiometric, heterotrophs 0.13-0.5) | **Approve as a range.** Timmons and SRAC 451 agree; no coupled aquaponics system has a measured total, and plant roots are not counted. |
| B3 | Aerator field transfer: SAE 0.6-1.8 kg O2/kWh × alpha (0.66-1.07) × 1.024^(T-20) × (beta × saturation − DO target) ÷ 9.09 | **Approve for reporting only.** Each part is sourced and the result matches Boyd's 40-60% field rule, but the SAE comes from ponds and 0.9-1.2 m diffusers, and the full equation was assembled from verified definitions, not read printed. |
| B4 | Use the oxygen balance for aeration electricity in cost per kg (`apply_to_aeration_energy: true`) | **Not yet.** Keep the aeration parts' rated power as the cost basis until shallow-airstone SAE or a measured aeration kWh is found. Mid cost per kg would fall about 6% in both markets. |
| B5 | Site inputs: Netherlands 0 m; Bengaluru 920 m (Wikipedia, Tier 3, uncited; the same page gives 839-962 m for North Bangalore); water held at the tilapia optimum 27-29 °C (SRAC 282) in both runs | **Approve for scenario use, labelled.** An official Bengaluru station elevation or pressure would replace 920 m. Unheated Karnataka water may run warmer; the findings log shows 20-32 °C. |

## C. Truths (33 candidates, OWQ_0001 to OWQ_0033)

| # | Item | Recommendation |
|---|---|---|
| C1 | Accept 11 well-corroborated truths: OWQ_0001 (tilapia DO 5.0-7.5, chronic limit 3.5), OWQ_0002 (incipient DO about 5.5), OWQ_0009 (O2 budget per kg feed), OWQ_0010 (nitrification stoichiometry), OWQ_0012 (DO saturation), OWQ_0013 (altitude), OWQ_0014 (diffused-air SAE), OWQ_0019 (UVI raft DO and blowers), OWQ_0028 (nitrite working limits), OWQ_0031 (alkalinity and hardness), OWQ_0032 (tilapia temperature limits) | **Accept.** Each has two or more agreeing sources, mostly Tier 1. |
| C2 | Keep the other 22 as candidates | **Keep.** Single source, read from abstracts or summaries, grey literature, or sources that disagree (lettuce DO, CO2 limits, solids, nitrate toxicity, chloride ratios, SOTE per metre). They are still usable as labelled ranges. |
| C3 | GRADE certainty for the 33 (set per truth with named downgrades, not by the Batch 012 keyword rule) | **Approve as recorded.** |

## D. Questions for Ajit (answered 2026-12-02)

Ajit has no site elevation or local water-temperature limit yet; he asked instead for the best growth and survival temperature ranges for fish and plants, how to reach them and how to measure them (follow-up research in the same PR).


- Do you know the elevation or air pressure at the planned Indian site? It changes oxygen headroom more than anything else in the model.
- Do you have a lettuce or basil water-temperature limit from local growers in Karnataka? No peer-reviewed root-zone optimum was found, and that is the biggest gap for South India.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
