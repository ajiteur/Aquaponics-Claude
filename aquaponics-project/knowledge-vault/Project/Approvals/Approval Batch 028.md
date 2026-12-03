# Approval Batch 028

Status: approved as recommended by Ajit on 2026-12-04 (00:00 Europe/Amsterdam, "approve batches 028 and 029 as recommended"), after he merged PR #99. Applied: the dose rule (A1-A6) is approved for scenario use in `water_chemistry_models.json` (canon and runtime mirror); `base_gap_spread_days` 3 stays a labelled scenario default and a gap; the catalog high end for base is 210 g per kg feed (B1), still a scenario range pending UQ-019; the run file cases are design choices (B2). Base-dose rule for the carbonate alkalinity buffer: the unsourced 30 mg/L/day cap is replaced. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-03 entry "Base dose rule replaces the 30 mg/L/day cap"). Code: `src/ph_buffer.py`. Model record: `carbonate_alkalinity_buffer` in `data/knowledge/models/water_chemistry_models.json`. Not counted in any cost: transport, own labour, land, packaging.

Everything here is a candidate and a scenario estimate, not validated. Nothing here is a fish-safety result.

Answer with one line, for example "approve batch 028 as recommended", or name the items you want changed.

## A. Dose rule (candidate)

| # | Item | Source, tier, confidence | Recommendation |
|---|---|---|---|
| A1 | Remove the fixed 30 mg/L/day dose cap. It had no source. At real feed rates it let pH fall to 6.3-6.4 and TAN rise to 12-232 mg/L. | The cap was a model safeguard (no source). | **Approve.** |
| A2 | Replace today's net alkalinity loss in full each day. | UVI daily pH checks and base doses to hold pH 7.0-7.5 (Rakocy et al. ISTA6; SRAC 454). SRAC 452 (Masser, Rakocy & Losordo 1999): sodium bicarbonate every day at 17-20 % of the daily feed. Tier 1/2. Confidence medium: practice in two operating systems, and the dose scales with the acid load. | **Approve for scenario use.** |
| A3 | Close a pH gap that is already there at the start of a day over several days, not at once (`base_gap_spread_days`). | NMSU CR-680 (Sallenave): "add base very slowly over several days". Texas A&M EHT-147 (Masabni & Sink 2020): the same, and "Do not add a large amount of base at one time". Oklahoma State fact sheet and FAO 589 agree (add slowly). Tier 2, corroborated. | **Approve the rule.** |
| A4 | `base_gap_spread_days` default 3; sensitivity 2 and 5. | No source gives a number. 3 is our reading of "several". Confidence low. | **Approve as a labelled scenario default.** It is a gap: an operator protocol with a number would firm it up. |
| A5 | A scenario can still give `max_base_dose_mg_L_as_CaCO3_per_day` as an operator limit (for example dosing-pump size). Off by default. | Design input. | **Approve.** |
| A6 | Report the day's pH rise from dosing (`ph_rise_from_dose`) as context. | Both extension sources give NH3 shift as the reason to dose slowly. | **Approve, report-only.** Not a fish-safety check. |

## B. Catalog range (candidate)

| # | Item | Recommendation |
|---|---|---|
| B1 | `ph_base_g_per_kg_feed` high end: 168 → **210** g per kg feed. The 168 came from the UVI base check while the 30 mg/L/day cap bound (pH ended at 6.7, not the 7.25 target). With the new rule the check holds pH 7.25 and needs 207-210 g/kg. The low end (UVI recorded use, 11-12.5 g/kg) does not change. UQ-019 stays open. | **Approve.** Model result, not a measurement; confidence stays low. |
| B2 | Run file `runs/decoupled_daily_basil.json`: the "cap lifted" case becomes the default; new cases "old cap 30" (to show what the cap did) and "gap spread 2" and "5". | **Approve as design choices.** |

## C. Cost change (scenario estimate, not validated)

Karnataka, INR per kg plant, low / mid / high cost. The low end does not move.

| Run | Before | After |
|---|---|---|
| Basil DWC | 133.54 / 157.69 / 187.48 | 133.54 / 159.83 / 192.66 |
| Lettuce DWC | 46.85 / 80.45 / 185.78 | 46.85 / 81.55 / 190.92 |
| Decoupled basil | 96.44 / 138.54 / 187.93 | 96.44 / 140.31 / 192.78 |

Netherlands: no change, because the KOH price for the Netherlands is still a gap.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Approvals/Approval Batch 027|Approval Batch 027]]
- [[Project/Decisions Log|Decisions Log]]
