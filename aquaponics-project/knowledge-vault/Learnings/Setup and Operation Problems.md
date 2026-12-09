# Setup and Operation Problems

Common problems at setup and during operation, with countermeasures by time frame. It covers three areas: fish stages and feeding, pumps and aerators, and the seedling nursery. Hand-written answer note, built 2026-12-05 in [[Project/Approvals/Approval Batch 039|Approval Batch 039]]. All truths are candidates until Ajit approves them.

The problems are issues plus countermeasures, not model penalties. The same list is game content in `data/game/problem_guide_v0.json`; the farm game shows it at the fish tank, the motors and the nursery. Some rows also link to a live game problem card (`game_rules`).

Time frames: short = today (0-24 h); medium = this week to this month (1-4 weeks); long = next build or season (1-6 months). These time frames are a planning convention, not evidence.

Truths: PRB_0001-0007 (FAO TP 589 troubleshooting, components, start-up and routine; SRAC 282; grower reports), FEED_0001-0012 and NCD_0001-0008. "gap: no sourced step" means that no read source gives a step for that time frame. Do not fill it with a guess.

## Fish stages and feeding

### At setup

| Problem | Signs | Short (0-24 h) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|---|
| **Fish stocked before the biofilter is ready** | Ammonia and nitrite rise in the first weeks; fish stressed. | Feed lightly or skip a meal. Change water if ammonia is above 4 mg/L. (PRB_0004; FEED_0002) | Test ammonia, nitrite and nitrate every 3-5 days until nitrate rises and ammonia and nitrite are near zero. (PRB_0004) | Next build: cycle the unit first, then stock (or stock fewer fish: at most about 1 kg/m³, or one tank of the staggered plan). (PRB_0004; BFS_0010; [[Learnings/Biofilter Start-up\|Biofilter Start-up]]) |
| **Stocking shock and disease from new fish** | Fish hide, do not eat or die in the first days. | Match the temperature and pH and acclimatize the fish slowly. Withhold feed at least one day before moving fish. (PRB_0004; FEED_0012) | Keep a new batch apart from the other fish and check it for disease. (PRB_0006; PRB_0004) | Buy from a hatchery whose fingerlings you can check before you buy. (PRB_0004) |
| **New fish sink or swim weakly after stocking** | Fish stay at the bottom or swim weakly after release. | Float the closed bags at least 15 minutes, then add tank water over at least 15 more minutes. (HSOP_0004) | Test bag and tank pH; if they differ by more than 0.5, hold the fish 24 hours and mix slowly. (HSOP_0004) | Quarantine each new batch 30 days, then move it into the unit. (FFP_0009) |
| **Big and small tilapia in one tank** | Small fish disappear; uneven growth. | Move the small fish into a floating frame or another tank. (PRB_0004) | Grade the fish by size at each move. (FST_0001) | Use phased tanks: nursery first, then grow-out. (FST_0001; FST_0006) |

### During operation

| Problem | Signs | Short (0-24 h) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|---|
| **Small fish pile up in a tank with several age groups** (sequential rearing) | At each grading some fish stay small and escape the net; counts drift from the records. | At each grading, take out the stunted fish too, and record each group. (HSOP_0001; FFP_0004) | Grade with nets and a grader; check the remaining fish for disease in the next days. (HSOP_0001) | Keep one age group per tank and stagger the tanks. (HSOP_0002; FFP_0008) |
| **Too much feed** | Feed left after 30 minutes; ammonia rises; DO falls. | Remove uneaten feed after 30 minutes and cut the next meal. (FEED_0005; FEED_0006) | Update the ration to fish size: weekly from 5 to 30 g, every two weeks above 30 g. (FEED_0003) | Spread the ration over the day (10-12 h) with more meals or a timed feeder. (FEED_0004) |
| **Feeding when oxygen is low** | Fish gasp at the surface or ignore feed; DO below 5 mg/L. | Stop feeding below 3 mg/L DO. Feed less between 3 and 5 mg/L. (FEED_0002) | Feed in daylight, after the morning DO has recovered. (FEED_0007; FEED_0005) | Size the aerator for the peak and keep it on at night. (OWQ_0001; model: src/motor_control.py) |
| **Fish stop eating** | Feed is left over; fish are slow. | Stop feeding and test DO, ammonia, nitrite and pH. (PRB_0002; FEED_0005) | Fix the stressor, then feed the plan ration again. (PRB_0002; FEED_0002) | Keep the water in the fish's growth range. (OWQ_0036; OWQ_0037) |
| **Cold water cuts appetite** | Fish eat less; growth slows. | Feed the plan ration: it follows the water temperature. (OWQ_0036; FEED_0009) | Cover or shade tanks and insulate pipes to hold the water temperature. (PRB_0002) | Heat the water or pick a fish for the climate. (OWQ_0036; FEED_0009) |
| **Feed spoils in storage** | Feed smells, is damp or mouldy. | Throw away spoiled feed. Never feed it. (FEED_0006) | Store feed dark, dry, cool and secure. (FEED_0006) | Buy smaller lots and use them fresh. (FEED_0006) |
| **Off-flavour at harvest** | Fish taste muddy. | Withhold feed for 3-5 days before harvest (purge). (FFP_0007) | Plan harvest dates so the purge days are free of feed. (FFP_0007) | gap: no sourced step |

## Pumps and aerators

### At setup

| Problem | Signs | Short (0-24 h) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|---|
| **Pump gives too little flow** | Slow tank turnover; weak flow to beds. | Remove fittings you do not need: each can lose up to 5 % of the flow. (PRB_0003) | Use wider pipe: 30 mm carries twice the flow of 20 mm. (PRB_0003) | Size the pump for the turnover at the real head, and buy a quality pump. (PRB_0003; model: src/motor_control.py) |
| **Pump runs dry or drains the fish tank** | Pump noise or failure; fish tank level falls. | Never run a submersible pump dry. Lift a fish-tank pump off the bottom. (PRB_0003) | Fit a standpipe that holds a minimum fish-tank level. (PRB_0003; PRB_0002) | Put the pump in a sump of 1/4 to 1/3 of the fish tank volume. (PRB_0003) |
| **One air stone and no backup** | Any air failure leaves the fish with no aeration. | Fit at least two air lines with air stones in the fish tank. (PRB_0003) | Add a venturi or a combined AC/DC air pump as a backup. (PRB_0003) | Add alarms and a generator or battery backup. (PRB_0006) |

### During operation

| Problem | Signs | Short (0-24 h) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|---|
| **Power cut** | Pump and aerator stop; DO falls. A full warm tank (500 g fish, 20 kg/m³, 28 °C) reaches 3.5 mg/L in about 35-70 min and 0.8 mg/L in about 55-110 min (scenario estimate, [[Learnings/Fish Survival in a Power Cut\|Fish Survival in a Power Cut]]). | Pour sump water into the fish tank by hand every 1-2 hours until power returns. Stop feeding. (PRB_0001; FEED_0002) | Install a battery and inverter for one small air pump (one 100 Ah LiFePO4 battery runs a 175 W air pump about 6 h), add a phone alarm, and test the battery. (PRB_0001; PRB_0003; PRB_0007; PWR_0001; PWR_0005) | Add a generator with an automatic transfer switch, or an oxygen cylinder with a solenoid, and a fast response plan. (PRB_0006; PRB_0007; PWR_0001; PWR_0005) |
| **Pump on but no flow** | Power is on, flow is weak or zero. | Clear the pre-filter, intake and pipes. Swap a faulty pump at once. (PRB_0001) | Check and clean pump inlets every day; clean the internal filter every 2-3 weeks. (PRB_0005; PRB_0003) | Remove solids before the pump, and place the pump where you can reach it. (PRB_0003; PRB_0007) |
| **Air stones give uneven bubbles** | Few or large bubbles; DO lower than usual. | Clean the stones with chlorine solution, then mild acid. (PRB_0003) | Replace stones when the bubble flow stays uneven. (PRB_0003) | Place stones so they do not stir up settled solids. (PRB_0003) |
| **Pump or aerator unplugged by mistake** | Motor off with power on; fish dead by morning in grower reports. | Check every day that the water and air pumps run. (PRB_0005; PRB_0007) | gap: no sourced step | Add alarms so a stopped motor is noticed quickly. (PRB_0006; PRB_0007) |
| **Leak** | Pooled water; low water level. | Repair the leak and top up the water. (PRB_0002) | Check for leaks every day. (PRB_0005) | Keep the pump in the sump and a standpipe in the fish tank, so a leak cannot drain the fish tank. (PRB_0003) |
| **Roots block pipes** | Beds overflow or drain slowly. | Clear the roots from the pipe. (PRB_0005) | Check every week that roots do not block pipes or flow. (PRB_0005) | gap: no sourced step |

## Seedling nursery

### At setup

| Problem | Signs | Short (0-24 h) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|---|
| **Germination area too warm or too cool** | Slow or uneven germination; seedlings rot. | Move the tray to a place inside the crop's germination range, or use a heat mat for basil. (NCD_0001; NCD_0002; NUR_0006) | Hold a stable temperature day and night (about 20 C for salads). (NCD_0002) | Build a germination area with temperature control. (NCD_0002; NCD_0003) |
| **Humidity cover handled wrong** | Seeds dry out, or seedlings stretch and rot under the cover. | Cover the tray until the seeds germinate, then remove the cover. (NCD_0001; NCD_0003; NUR_0005) | Keep humidity about 88-95 % for germination only. (NUR_0005; NCD_0002) | gap: no sourced step |
| **Seeds watered with full-strength nutrients** | Poor germination; burnt roots. | Use plain water until the seeds emerge. (NCD_0001) | Then feed a dilute solution, about half of the production feed, until roots mature. (NCD_0001; NCD_0002) | gap: no sourced step |
| **Coriander does not transplant well** | Seedlings wilt or stall after transplant. | Transplant young plugs with the root ball intact. (NCD_0005; NUR_0002) | gap: no sourced step | Sow coriander direct, or in cubes that go into the bed. (NCD_0006; NUR_0001; NCD_0005) |

### During operation

| Problem | Signs | Short (0-24 h) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|---|
| **Damping-off** | Seeds rot before they come up, or seedlings collapse at the stem. | Remove the affected seedlings and stop overhead misting. (NCD_0008) | Use clean media and trays, even moisture, bottom heat of 22-24 C, and space the trays. (NCD_0008) | Clean the equipment with a biocide between cycles and keep stress low. (NCD_0002) |
| **Stretched (leggy) seedlings** | Long thin stems; slow growth after transplant. | Move air over the seedlings for stockier stems. (NCD_0001) | Give at least DLI 12 and 14 h of light; lettuce reaches transplant in about 11 days at DLI 22. (NCD_0001; NUR_0004) | Add nursery lights: basil seedlings raised under more light gave up to 80 % more yield. (NCD_0004) |
| **Seedlings kept too long** | Roots circle the cell; plants yellow. | Transplant at 2-3 true leaves (lettuce) or 4-5 (basil) with an intact root ball. (NUR_0002; NUR_0006) | Sow by the replant calendar so plugs are ready on harvest day. (NUR_0007; model: src/nursery.py) | gap: no sourced step |
| **Transplant shock** | Plants wilt or stall after they go into the beds. | Shade and check the plants for the first days. (NCD_0002) | Raise the seedling feed toward the production feed before transplant. (NCD_0002) | gap: no sourced step |
| **Coriander bolts (flowers) early** | Flower stalks; few leaves. | Harvest early when it starts to bolt. (NCD_0006) | Keep days at 12 h or less where you control the light. (NCD_0007) | Grow bolt-resistant varieties and keep coriander cool. (NCD_0002; NCD_0006) |
| **Algae and fungus gnats on plugs** | Green film on media; small flies. | Check the pH: algae can push it up. (NCD_0001) | Control insects: gnats can carry disease between trays. (NCD_0002) | gap: no sourced step |

## Biofilter start-up

Added 2026-12-07 ([[Project/Approvals/Approval Batch 051|Approval Batch 051]], candidates). Numbers come from the start-up model for the starter unit (scenario estimate, not validated). See [[Learnings/Biofilter Start-up|Biofilter Start-up]].

| Problem | Signs | Short (0-24 h) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|---|
| **Nitrite spike in the first weeks with fish in** (setup) | Nitrite above 1 mg/L in weeks 2-4, after ammonia starts to fall; fish gasp or stop eating. The model gives 7-37 mg/L at 28 °C without action. | Skip the day's meals and change water until nitrite is 1 mg/L. Add salt to keep chloride 6-10 times the nitrite-N. (BFS_0010; OPG_0004; OWQ_0027) | Test daily for the first 15 days, then every 3-5 days until nitrate rises. (BFS_0006; PRB_0004) | Cycle without fish first, or seed with media from a working unit. (BFS_0002; BFS_0005; BFS_0010) |
| **Cycling takes much longer than 4-6 weeks** (setup) | No nitrate after 4 weeks. The model gives about 4 weeks at 28 °C, 6 at 24 °C, 10 at 20 °C. | Keep pH near 7 and raise alkalinity to about 150 mg/L. (BFS_0002; BFS_0003) | Warm the water toward 25-30 °C, not more than 2-3 °C above the fish temperature. Add media from a working unit. (BFS_0002; BFS_0005; BFS_0012) | Start in the warm season or with a heater. Order fingerlings for the ready date. (BFS_0001; BFS_0007; model) |
| **Fishless cycle stalls after too much ammonia** (setup) | Ammonia above 4 mg/L, or nitrite high for weeks. | Stop dosing above 4 mg/L. Change part of the water if nitrite is off the chart. (BFS_0006; BFS_0010) | Dose only to 1-3 mg/L TAN. Keep pH near 7, so less TAN is free ammonia. (BFS_0002; BFS_0010; BFS_0011) | Seed with media from a working unit; bottled bacteria gave mixed results. (BFS_0005; BFS_0012-0014) |
| **Many fish added at once to a running unit** (operation) | Ammonia and nitrite rise again for a few days. | Feed the new fish lightly and test daily. (BFS_0004; BFS_0006) | Add fish one tank at a time. (BFS_0004; BFS_0012; FFP_0008) | Keep the staggered stocking plan. (FFP_0008; FST_0005) |

## Limits

- FAO TP 589 was first read through the FarmHub reproduction. On 2026-12-06 the FAO PDF was checked: every quote in PRB_0001-0005 matches, and three wordings were corrected (piping fish, air lines per tank, the 4 mg/L ammonia limit for bacteria). See [[Project/Approvals/Approval Batch 048|Approval Batch 048]], which waits for Ajit.
- Grower reports (PRB_0007) are anecdotes. They show that a failure happens, not how often.
- No source gives failure rates or repair times for pumps or air pumps.

## Related Notes

- [[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]]
- [[Project/Seedling Nursery Guide|Seedling Nursery Guide]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
