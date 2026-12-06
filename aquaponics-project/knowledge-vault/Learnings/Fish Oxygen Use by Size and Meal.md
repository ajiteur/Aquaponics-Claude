# Fish Oxygen Use by Size and Meal

How much oxygen the fish use as they grow, after a meal, and by day and night, and how the pump and aerator model uses it. Hand-written answer note. Built 2026-12-06 in [[Project/Approvals/Approval Batch 046|Approval Batch 046]]. New values are candidates until Ajit approves them. Results are **scenario estimates, not validated**. Not aeration adequacy, total oxygen demand or fish safety.

Code: `src/motor_control.py` (`fish_o2_kg_day`, `design_point`, `meal_peak`). Model record: `fish_o2_by_size` in `data/knowledge/models/motor_control_models.json`. Tests: `tests/test_motor_fish_o2.py`. Related: [[Learnings/Fish Life Stages|Fish Life Stages]], [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]].

## What changed

- **Fish oxygen now follows fish size and water temperature** (tilapia). The fish part of oxygen use comes from the FST_0009 table (Kim & Jo 1999), summed over the tank cohorts. Before, it was 0.25-0.5 kg O2 per kg feed.
- **The biofilter and other bacteria stay per kg feed** (oxygen model, Batch 013).
- **Carp keeps the per-feed path**, because carp has no size table (Batch 036 B4).
- **The aerator is sized for the harvest load**, not for day 1. Harvest load = all fish at market size (500 g, FST_0005), capped at the tank density limit. Feed at harvest = SRAC 282 band midpoint. You can set `design_weight_g`, `market_channel`, `design_feed_kg_day` or `design_water_temp_c` in the `motor_control` block.
- **A meal-peak check is reported each day.** It compares the oxygen use at the meal peak with the aerator capacity at the DO target. It does not change the hourly DO.

## Evidence on meals and day/night

| Truth | What it says | Tier, confidence |
|---|---|---|
| FST_0016 | 400 g tilapia, farm RAS tank: 1 meal a day peaks at 161.2 vs a mean of 79.9 mg O2/kg/h (2.0x); 2 meals 1.5x; 5 meals 1.3x; 9 meals 1.1x. Peak 30-50 min after the meal. Fasted 39.3. | Tier 1, low, corroborated |
| FST_0017 | 104 g tilapia at 28 C: fed 262.2, unfed 130.3 mg O2/kg/h (12L:12D). Light phase higher than dark. | Tier 1, medium, corroborated |
| FST_0018 | 20 g tilapia at 26 C, one 2 % meal in a lab: the rise peaks after 12 h at about 1.9x rest and lasts 64 h. | Tier 1, low, single source |

- **Cross-check of the size table:** FST_0009 gives 280 mg O2/kg/h at 104 g and 28 C. Fed fish in FST_0017 used 262 (7 % lower). So the table is close to **fed** fish.
- **Fed vs unfed:** unfed fish use about half (FST_0016, FST_0017; Boyd 1.8x for catfish, FST_0011).
- **Lab vs farm peak:** a farm tank peaks 30-50 min after a meal (feeding activity); a single lab meal peaks after 12 h (digestion). This is a context split, not a conflict.

## Gaps

- **Day vs night values:** two sources say daytime use is higher. No source read gives the light and dark numbers. The full text of Biswas & Takeuchi 2002 has them; the host blocks automated reads.
- **Hourly meal curve:** only the peak and the mean are known. So the meal peak is a check, not part of the hourly DO.
- **No-feed days:** the model does not halve fish oxygen when the fish are not fed.
- **Table edges:** the table stops at 400 g and 30 C. Market fish (500 g) hold the 400 g value.
- **Staggered tanks:** the harvest load puts all fish at market size, so the aerator count can be high.

## Results

See [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-06).
