# Restock Patterns and Parts

Which parts each restock pattern needs, sized from the year run. Written by hand. Candidate model `restock_parts_v0` and prices ([[Project/Approvals/Approval Batch 061|Approval Batch 061]] D). **Scenario estimate, not validated. Not fish safety, not aeration adequacy.** Prices exclude transport, own labour, land and packaging.

Asked by Ajit on 2026-12-09: "are there notes made on depending on how the restock happens, what kind of infrastructural choices we have to make or are dependent?" Ajit chose plan A (table, sizing and price research) on 2026-12-09.

Run: `run.bat harvest_rhythm`. Unit: starter unit, 4,700 L of fish tanks, feeding plan, 28 °C, start DO 5.5 mg/L.

## 1. Parts per pattern

| Part | Same-day restock (one group per tank) | Sequential rearing (several groups per tank) | Why (truth) |
|---|---|---|---|
| Grow tanks | 4 x 1,175 L | 4 x 1,175 L (or 1 x 4,700 L) | year run |
| Holding tank for the drained water | **Yes**, 1,175 L (one tank) | No: the tank is not drained | UVI refills "with the same water" (HSOP_0002) |
| Purge tank | Optional: purge in place costs 3 % of fish | **Yes**, about 650 L (26 fish x 500 g at 20 kg/m³) | FFP_0007; our reading for mixed tanks |
| Quarantine tank | **Yes** | **Yes** | 30 days at about 25 °C (FFP_0009); size is a gap |
| Landing nets | 2 | 2 | HSOP_0001, HSOP_0009 |
| Scale to 50 kg | 1 | 1 | FFP_0001, FFP_0004 |
| Stunning tool | 1 priest (electrical stunner optional) | 1 priest | HSOP_0005 |
| Grader | Optional (at tank moves) | **Yes** | HSOP_0001, HSOP_0009 |
| Crowding screen and fish pump | Optional, instead of draining | Not used | HSOP_0002 |
| Fingerlings on restock day | 47 every 39 days (440 a year) | 26 every 13 days (716 a year) | HSOP_0002; own nursery 84 days ahead or a supplier calendar |
| Grow bed | 10.9 m² | 17.8 m² | UVI feed ratio band |

## 2. Air and power cut

| Case | Largest fish load | Backup air (rated W) | Minutes to 3.5 mg/L in a power cut (rest / after a meal) |
|---|---|---|---|
| Same-day restock | 48 kg | 52 W | 34 / 17 |
| 5 purge days | 50 kg | 53 W | 33 / 16 |
| Sequential, 4 tanks x 3 groups | 70 kg | 78 W | 31 / 15 |
| Sequential, 1 tank x 4 groups | 90 kg | 96 W | 30 / 15 |

- **Sequential rearing needs about 50-85 % more backup air.** The tanks stay near the density limit all the time.
- **The minutes in a power cut hardly change.** The densest tank is near 19 kg/m³ in every pattern. The whole unit is at risk longer, because the tanks are full more of the time.

## 3. Prices (candidates, Batch 061)

| Part | Netherlands | India |
|---|---|---|
| Landing net (each) | EUR 13.99-23.95 (2 shops) | Rs 500 (1 listing, GST not stated) |
| Scale 50 kg | EUR 12.99-18.99 (1 shop) | Rs 401 incl. GST (1 shop); trade scale Rs 15,000 |
| Priest | no listing; UK reference GBP 27.50 ex VAT | no listing (gap) |
| Holding, purge or quarantine tank | IBC 1,000 L used EUR 90.75 each (catalog) | PVC 5,000 L Rs 4,100 (catalog) |
| Grader | gap (commercial manual graders about 1,563-2,015, currency not stated) | gap |
| Electrical stunner, crowding screen, fish pump | gap | gap |

## 4. A 5th tank for the purge

A 5th tank of grow-tank size takes each purge, so the grow tank is restocked the day its fish reach market size. Quarantine can use it between purges.

- It recovers about **6.6 kg fish and 7.2 kg basil a year** against a 5-day purge in place.
- The tank costs EUR 181.50 (2 used IBCs) or Rs 37,000 (2 FRP 750 L tanks).
- Not counted: its aeration, water and pump. Purge and quarantine cannot overlap in one tank.

## 5. What to decide

- **Same-day restock is the base.** It needs a holding tank or a large sump, a quarantine tank, and fingerlings ready on the harvest day.
- **Sequential rearing adds a purge tank, a grader and more backup air.** It needs a bigger bed. Grading losses are not modelled.
- **Buy the small gear for every pattern:** nets, a scale and a stunning tool.

## Gaps

- Sump size that could replace the holding tank.
- Quarantine tank size (no fingerling density limit in canon).
- Prices: priest in NL and India, electrical stunner, small-farm grader, crowding screen, fish pump.
- Aeration, water and pump for the purge and quarantine tanks.

## Related Notes

- [[Project/SOP Fish Harvest|SOP Fish Harvest]]
- [[Project/SOP Fish Stocking|SOP Fish Stocking]]
- [[Learnings/Fish Survival in a Power Cut|Fish Survival in a Power Cut]]
- [[Project/Project|Project]]
