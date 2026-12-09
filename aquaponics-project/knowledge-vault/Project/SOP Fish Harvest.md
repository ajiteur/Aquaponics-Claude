# SOP Fish Harvest

How to harvest one fish tank and keep the unit running. Written by hand. Candidate steps and model options ([[Project/Approvals/Approval Batch 061|Approval Batch 061]]). Each step names its truth; "gap" means no source was found. Results are **scenario estimates, not validated**. Not fish safety.

Asked by Ajit on 2026-12-09: "what is the way in which when we harvest of fishes, the system can keep running instead of having another cycle of restarting from scratch."

## How the unit keeps running

- **Stagger the tanks.** Four tanks are stocked a quarter cycle apart. You harvest one tank, and the other three keep feeding the biofilter and the plants. (FFP_0008; HSOP_0002)
- **Restock the same day.** UVI drains the tank, refills it with the same water and restocks it at once. (HSOP_0002)
- **Plant weekly.** One plant group is harvested and replanted each week, so the beds never empty. (HSOP_0008; [[Learnings/Planting Schedule|Planting Schedule]])
- Only the first start needs the slow start-up. After that, no tank and no bed starts from zero. ([[Learnings/Full Cycle Timeline|Full Cycle Timeline]])

## Steps

1. **Plan the date.** Harvest when the fish reach market size (about 500 g, FST_0005). In the starter unit at 28 °C this is one tank about every 39-40 days (model). UVI harvests one tank every 6 weeks. (HSOP_0002)
2. **Purge the fish.** Stop feed for that tank 3-5 days before harvest. Do not fast them longer than needed. (FFP_0007; HSOP_0005)
3. **Purge in a separate tank if you change or cool the water.** In a coupled unit the tanks share water. (our reading of FFP_0007, no source for aquaponics)
4. **Keep dissolved oxygen at 4 mg/L or more** while you drain the tank and crowd the fish. (FFP_0007)
5. **Take out the fish.** Drain the tank and remove all fish, or crowd them with screens and move them with a fish pump. (HSOP_0002)
6. **Stun each fish at once, then kill it.** Use a sharp blow to the head (percussive) or an electrical stunner. (HSOP_0005)
7. **Do not kill fish in ice slurry, in CO2, in salt baths, or by leaving them in air.** These cause poor welfare. (HSOP_0005; HSOP_0006)
8. **Weigh and count.** Write the harvest record: date, number, total weight, survival and days in the tank. (FFP_0004)
9. **Refill and restock the same day.** Follow [[Project/SOP Fish Stocking|SOP Fish Stocking]]. (HSOP_0002)

## What the model shows (scenario estimate, not validated)

Run: `run.bat harvest_rhythm`. Starter unit: 4,700 L of fish tanks, 4 tanks, feeding plan, 28 °C, basil bed 10.9 m², 4 weekly groups.

| Case | Fish harvest every | Fish kg/year | Basil kg/year | Feed g/m²/day | Max TAN mg/L |
|---|---|---|---|---|---|
| Restock same day (approved run) | 39.0 d | 212 | 268 | 63-100 | 2.5 |
| 3 purge days | 39.8 d | 208 (-2 %) | 266 (-1 %) | 53-99 | 2.4 |
| 5 purge days | 40.2 d | 206 (-3 %) | 261 (-3 %) | 52-99 | 2.4 |
| 5 purge days + 7 empty days (sensitivity, not sourced) | 42.0 d | 197 (-7 %) | 251 (-6 %) | 51-96 | 2.4 |

- **The purge costs little.** One tank of four stops feed for 3-5 days. The plants lose 1-3 % a year. The nitrate score stays above 0.92.
- **Empty days cost more.** Each empty day loses fish and plant output. Restock on the harvest day.

## Option: partial harvest (sequential rearing)

Several age groups share one tank. At each harvest you grade out the group at market size and restock the same number of fingerlings into the same tank. (HSOP_0001; HSOP_0003)

| Case | Fish harvest every | Fish kg/year | Feed g/m²/day | Max TAN mg/L | Bed this feed needs |
|---|---|---|---|---|---|
| 4 tanks x 3 groups, 3 purge days | 13.2 d | 347 (+64 %) | 117-143 | 3.5 | 17.8 m² |
| 1 tank x 4 groups, 3 purge days | 39.8 d | 380 (+79 %) | 96-181 | 7.1 | 19.5 m² |

- **Why more fish:** a one-group tank is full only just before harvest. A mixed tank stays near its density limit all the time. SRAC 454 says the same: same-size tanks "do not use space efficiently in the early stages of growth". (HSOP_0001)
- **It needs a bigger bed.** The feed passes the UVI band (60-100 g/m²/day) on the 10.9 m² bed. Size the bed for the new feed.
- **It is not modelled for its costs:** grading stress, stunted fish that escape the net, and stock records that drift (HSOP_0001). Oxygen for the higher biomass is not checked here. See the card "Small fish pile up in a tank with several age groups".
- **Do not use one big tank with 4 groups** without a check: its feed swings to 181 g/m²/day, past the raft capacity of 180.

## Gaps

- Weight loss during the purge (the model holds weight).
- Empty days for cleaning (UVI uses none).
- Stunning equipment for a small farm, and its cost.
- Chilling and storage of fish after killing (later logistics layer).
- Grading losses in sequential rearing.

## Related Notes

- [[Project/Restock Patterns and Parts|Restock Patterns and Parts]]: the parts each pattern needs, with sizes and prices
- [[Project/SOP Fish Stocking|SOP Fish Stocking]]
- [[Learnings/Nitrogen Balance|Nitrogen Balance]]
- [[Learnings/Fish Farm Practice|Fish Farm Practice]]
- [[Project/Project|Project]]
