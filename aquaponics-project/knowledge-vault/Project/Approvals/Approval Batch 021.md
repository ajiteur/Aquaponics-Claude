# Approval Batch 021

Status: approved as recommended by Ajit on 2026-12-03 (04:34 Europe/Amsterdam, "approve batch 021 as recommended"). Applied: ammonia appetite factor and its two sensitivity cases approved for scenario use (still a candidate model), no nitrite term, UQ-023 stays open and narrowed, FISH_0023, FISH_0029 and FISH_0031 accepted, the other 7 stay candidates, GRADE certainty approved for all 10. Fish growth in small units, ammonia and nitrite (open question UQ-023), 2026-12-03. Summary: [[Project/Fish Growth in Cool and Crowded Water|Fish Growth in Cool and Crowded Water]]. Report: `data/sources/research_reports/markdown/Tilapia growth vs ammonia and nitrite in small units.md`.

Answer with one line, for example "approve batch 021 as recommended", or name the items you want changed.

## A. Model (scenario use, still a candidate model)

| # | Item | Recommendation |
|---|---|---|
| A1 | Ammonia appetite factor f_NH3, on by default: 1 up to 0.068 mg NH3-N/L, straight line to 0.48 at 0.88 mg/L, held there above. Uses the NH3 the simulation already computes from TAN, pH and temperature | **Approve for scenario use.** Direction and the no-effect level agree across four trials (Tier 2). Steepness conflicts, so confidence is low and it stays a candidate. Shipped scenarios do not change (their NH3-N stays under 0.041 mg/L). |
| A2 | Two sensitivity cases for A1: "steep" (gain falls to 0.42 by 0.15 mg/L, El-Sherif 2008 via a trade review) and "off" (brief daily peaks of 0.91 mg/L did not hurt blue tilapia) | **Approve.** Runs the evidence range instead of one number. |
| A3 | No nitrite term | **Approve.** No chronic tilapia growth data found, and the simulation does not track nitrite. |
| A4 | Keep UQ-023 open, narrowed: ammonia, nitrite, nitrate and DO are ruled out by the trials' own measurements; left are a small-tank or social effect, CO2 at low pH, and uneaten feed or data quality | **Approve.** |

## B. Truths (10 candidates)

| # | Truth | Recommendation |
|---|---|---|
| B1 | FISH_0023 (El-Shafai 2004: no effect to 0.068, effect from 0.144 mg NH3-N/L) | **Accept.** Tier 2 controlled trial, corroborated by El-Sherif via Kubitza. Abstract only. |
| B2 | FISH_0024 (Lu 2023: 0.88 mg/L halves intake, feed efficiency better) | **Keep as candidate.** Full text read, but conflicts on steepness and the N basis is unstated. |
| B3 | FISH_0025 (El-Sherif 2008 via Kubitza), FISH_0026 (Hargreaves and Kucuk 2001, brief peaks) | **Keep as candidates.** Secondary or single-source. |
| B4 | FISH_0027 (Metwaly 2025 ammonia arm: effect at about 0.002 mg NH3-N/L) | **Keep as candidate, marked conflicting.** Hobby test kit below its resolution; not used in the model. |
| B5 | FISH_0028 (Metwaly 2025: growth falls with fish per aquarium in clean water) | **Keep as candidate.** One small trial; it is the main lead for UQ-023. |
| B6 | FISH_0029 (Hadjeb 2026 water quality per density), FISH_0030 (Ani 2022 water quality ranges) | **Accept FISH_0029; keep FISH_0030 as candidate.** Hadjeb's Table 1 was read from the PDF; Ani is abstract ranges only. |
| B7 | FISH_0031 (Atwood 2001: nitrite LC50 81 vs 8 mg/L by fish size; chloride protects), FISH_0032 (Kubitza 2026: nitrite and nitrate guidance) | **Accept FISH_0031; keep FISH_0032 as candidate.** FISH_0032 is a Tier 3 review with uncited figures. |
| B8 | GRADE certainty for the 10 as recorded | **Approve.** |

## C. Notes for Ajit

- Nothing here changes a price or a cost, or any shipped scenario. Growth only changes when a scenario's ammonia climbs above about 0.07 mg NH3-N/L, for example at high pH with a weak biofilter.
- The small-unit growth loss is still open. The trials' own water tests rule out ammonia and nitrite. If you ever run a small test tank, measuring pH, alkalinity and CO2 alongside fish weight at two stocking levels would settle it.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
