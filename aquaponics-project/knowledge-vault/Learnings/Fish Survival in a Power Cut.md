# Fish Survival in a Power Cut

How many minutes the fish have when the power goes off, by fish size, density and water temperature, and which backup keeps the air on. Hand-written answer note, built 2026-12-06 in [[Project/Approvals/Approval Batch 050|Approval Batch 050]]. New values are candidates until Ajit approves them. Results are **scenario estimates, not validated**. Not fish safety, not aeration adequacy.

Code: `src/power_cut.py`, the motor hook in `src/motor_control.py` (`motor_control.power_cut`) and the farm game (`power_cut`, `backup_power` actions). Model: `data/knowledge/models/power_cut_models.json`. Truths: PWR_0001-0005 in `data/knowledge/atomic_facts/power_cut_facts.json`. Run: `runs/power_cut.json` (`run.bat power_cut`). Tests: `tests/test_power_cut.py`. Research report: `data/sources/research_reports/markdown/Fish survival time in a power cut.md`. Related: [[Learnings/Fish Oxygen Use by Size and Meal|Fish Oxygen Use by Size and Meal]], [[Learnings/Setup and Operation Problems|Setup and Operation Problems]], [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]].

## How the model works

- The pump and the aerator stop. Each fish tank stands alone.
- DO falls at a constant rate: drop (mg/L/h) = fish O2 use (mg/kg/h) x density (kg/m³) / 1000.
- Fish O2 use comes from the size and temperature table (FST_0009). The "after a meal" case is 2.0 times higher (FST_0016).
- Limits: 5.0 (fish operating floor), 3.5 (growth limit), 2.0 (biofilter minimum), 0.8 mg/L (fish survive minutes).
- **Check against SRAC 452 (PWR_0001):** SRAC gives 16 min and under 6 min to 3 mg/L. The model gives 19 and 6 min after a meal, and 39 and 11 min at rest.

## Results (scenario estimate, not validated)

Tilapia, 500 g at 20 kg/m³ (the starter unit's harvest tank). Minutes to 3.5 mg/L / to 0.8 mg/L:

| Water | DO at the start | At rest | After a meal |
|---|---|---|---|
| 25 °C | saturation (8.3) | 123 / 193 | 61 / 96 |
| 28 °C | saturation (7.8) | 69 / 112 | 34 / 56 |
| 30 °C | saturation (7.6) | 52 / 86 | 26 / 43 |
| 28 °C | DO control (5.0) | 24 / 67 | 12 / 33 |

- **Density sets the time.** Double the density, half the time.
- **Warm water is faster.** From 25 to 30 °C, the time falls by more than half.
- **DO control saves power but cuts the margin.** A tank held near 5.0 mg/L has about a third of the time to 3.5 mg/L.
- **Small fish use more per kg.** 50 g fish at the same density have about half the time of 500 g fish.

## Backup (prices incl. VAT or GST, catalog listings 2026-11-25)

- **Only a small air pump must run.** The harvest load (94 kg, 500 g) needs about 91 W of rated aerator power to hold 3.5 mg/L. The sized aerators are 1,050 W (Netherlands) and 1,500 W (India).
- **Netherlands:** one 175 W air pump on one 100 Ah LiFePO4 battery and a Victron 12/800 inverter runs about 6.3 h, EUR 804-1,176. 8 h needs two batteries, EUR 1,313-2,058. A petrol generator (EUR 649-706) covers any length, but someone must start it. The UPS is only a bridge (about 3 min at full load).
- **India:** the 1.5 kW blower is too big for the 756 W Luminous inverter. A small air pump (about 91 W) runs up to about 20 h on one Luminous 150 Ah combo (Rs 23,569-38,400): an upper bound. No small Indian air pump is in the catalog (gap). Diesel genset: Rs 200,000 (one listing, low confidence).
- **Cheap measures:** phone alarm, an oxygen cylinder with a solenoid, stop feeding, pour water by hand (PWR_0005, PRB_0001; US 2010 prices only).

## In the game

- At the pump and aerator, set "Power cut tonight" (1-8 h) and "Backup power" (none, battery, generator).
- At midnight a countdown shows DO falling in the fullest tank and the minutes to the next limit.
- A long cut with no backup fires the "do_critical" card and fish deaths.
- The cut starts at the night start. The pump stays off on backup.

## Gaps

- Surface re-aeration (left out: real times can be longer).
- Biofilm and sludge O2 use in the tank (left out: real times can be shorter).
- Fasted fish use about half the table rate, so a cut long after the last meal can last longer.
- Carp: no O2 table by size, so no minutes (cyprinids suffocate at 1.5-2.0 mg/L, PWR_0004).
- A small Indian air pump, Indian inverter efficiency and battery depth, a local oxygen cylinder price.
- Power-cut frequency (deferred, Decisions Log 2026-12-02).

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Project/Approvals/Approval Batch 050|Approval Batch 050]]
