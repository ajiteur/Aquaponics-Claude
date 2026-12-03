# Approval Batch 024

Status: approved as recommended by Ajit on 2026-12-03 (17:05 Europe/Amsterdam, "approve batches 023 and 024 as recommended"). Applied: `diel_co2_ph_swing` approved for scenario use, report-only, still a candidate model, with its inputs A2-A5; PHB_0015 and PHB_0016 accepted, PHB_0013 and PHB_0014 stay candidates; GRADE certainty approved. Daily pH swing per loop, 2026-12-03. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-03 entry). Model: `diel_co2_ph_swing` in `data/knowledge/models/water_chemistry_models.json`, code `src/ph_swing.py`.

Answer with one line, for example "approve batch 024 as recommended", or name the items you want changed.

## A. Model (candidate, scenario use)

| # | Item | Recommendation |
|---|---|---|
| A1 | The `diel_co2_ph_swing` model: hourly CO2 from a feeding profile and first-order stripping, rate back-calculated from the daily-mean CO2, pH from the carbonate buffer, one loop at a time | **Approve for scenario use, report-only.** It does not change the daily balance. Not wired into the daily simulation until the decoupled-loop work merges. |
| A2 | Feeding peak over baseline run as cases 1.0, 1.55 and 1.9 (default 1.55) | **Approve for scenario use, low confidence.** 1.9 is a single-meal tilapia peak (PHB_0013), an upper bound; 1.55 is a preprint modelling choice (PHB_0014). Always shown as a range. |
| A3 | Air-equilibrium CO2 from log KH = -1.47 and 419.31 ppm (about 0.62 mg/L at 25 °C) | **Approve for scenario use.** Tier 1, corroborated; matches the 0.63 already in the pH buffer model. |
| A4 | Algal daylight CO2 uptake default 0 (no sourced rate); a site can give a value | **Approve as a gap.** Direction only (PHB_0015). |
| A5 | CO2 per O2 1.375 g/g and nitrification CO2 5.85 g/g N | **Approve for scenario use.** Already in the research reports; standard stoichiometry. |

## B. Truths (4 candidates)

| # | Truth | Recommendation |
|---|---|---|
| B1 | PHB_0013 (tilapia meal raises O2 uptake about 1.9 times, peak at 12.1 h, 63.8 h total, 26 °C) | **Keep as candidate.** Tier 1 measured respirometry, but single source, so the batch rule (accept only corroborated) keeps it a candidate. It is still usable as a labelled candidate for the 1.9 upper case (A2). (Changed by the Gatekeeper from Accept.) |
| B2 | PHB_0014 (salmon RAS: CO2 peaks toward the end of feeding, lowest pH at the CO2 peak) | **Keep as candidate.** Tier 3 preprint. |
| B3 | PHB_0015 (ponds: day CO2 down and pH up, night the reverse; alkalinity 75-200 desirable) | **Accept.** Tier 2, corroborated in direction. |
| B4 | PHB_0016 (Henry constant and atmospheric CO2 give about 0.62 mg/L at 25 °C) | **Accept.** Tier 1, corroborated. |
| B5 | GRADE certainty for the 4, mapped from confidence by the Batch 012 rule (PHB_0016 high, PHB_0013 and PHB_0015 moderate, PHB_0014 low; downgrades named) | **Approve.** Added by the Gatekeeper. |

## C. Notes for Ajit

- The model's weak point is the shape of the feeding profile. One week of hourly pH readings from a real loop, with the feeding times written down, would calibrate it. A cheap pH logger is enough.
- If you have measured pH at two times of day (for example 08:00 and 20:00), send them. They show the swing size directly.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
