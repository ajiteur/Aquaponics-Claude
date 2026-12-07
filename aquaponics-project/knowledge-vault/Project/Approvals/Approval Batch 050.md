# Approval Batch 050

Status: approved as recommended by Ajit on 2026-12-07 (06:21 Europe/Amsterdam, "All recommended"), with Batches 048-050 in one reply; see [[Project/Approvals/Approval Batches 048 to 050 (one reply)|Approval Batches 048 to 050 (one reply)]]. Opened 2026-12-06 in the thread "Find fish survival time in a power cut". Ajit chose option C on 2026-12-06: minutes to low DO, backup size and cost, and a game power-cut timer. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep Tier 3, low-confidence or single-source truths as candidates.

Evidence: `data/knowledge/atomic_facts/power_cut_facts.json`. Model: `data/knowledge/models/power_cut_models.json`, `src/power_cut.py`. Run: `runs/power_cut.json` (`run.bat power_cut`). Answer note: [[Learnings/Fish Survival in a Power Cut|Fish Survival in a Power Cut]].

## A. Truths (5 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | PWR_0001: SRAC 452 worked example: 16 min and under 6 min to 3 ppm at 84 F; alarms, transfer switch, oxygen solenoid; digestion raises respiration | Tier 1, medium, corroborated | **Accept** |
| A2 | PWR_0002: Bergheim 2022: about 40 min to below 5 mg/L at 40 kg/m³, 12 C; 15 min under stress | Tier 3, low, corroborated | **Keep as candidate** (vendor article, salmon) |
| A3 | PWR_0003: tilapia [O2]crit 11 % saturation at 25 C (301 g), 19 % at 35 C | Tier 1, medium, corroborated | **Accept** |
| A4 | PWR_0004: EIFAC T54: cyprinids suffocate at 1.5-2.0 mg/L; 10 to 20 C at least doubles O2 demand | Tier 1, medium, single source | **Keep as candidate** (single source) |
| A5 | PWR_0005: Ebeling and Hightower 2010: backup measures and US 2010 prices | Tier 3, low, corroborated | **Keep as candidate** (old US prices, context only) |

## B. Model and content (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Model `time_to_do_limit`: minutes to each DO flag, two cases (rest, after a meal) | **Approve for scenario use** |
| B2 | Model `backup_air_supply`: run the fewest air pumps that hold 3.5 mg/L on backup; battery hours and price from catalog parts (Batch 002) | **Approve for scenario use** |
| B3 | Game: "Power cut tonight" and "Backup power" actions, the countdown, and a backup fix on the do_critical card | **Approve as game content** |
| B4 | Problem guide "Power cut" row: minutes added, battery and oxygen cylinder fixes | **Approve as guide content** |

## C. Model choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Fish O2 case for a night cut | rest (table rate) / after a meal (2.0 x) / fasted (about 0.5 x, not built) | **Rest**, with after a meal shown next to it; SRAC 452 matches the after-meal case |
| C2 | DO to hold on backup | 3.5 mg/L growth limit / 5.0 mg/L operating floor | **3.5 mg/L**: the backup keeps fish alive and above the growth limit at the least battery size |
| C3 | Indian battery hours | nameplate Wh (upper bound) / leave blank until efficiency and depth are sourced | **Nameplate, labelled upper bound** |
| C4 | Game cut start | night start (20:00) / player choice | **Night start**; player choice later |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Fish Survival in a Power Cut|Fish Survival in a Power Cut]]
