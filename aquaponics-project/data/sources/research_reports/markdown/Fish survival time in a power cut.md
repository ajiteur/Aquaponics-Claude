# Fish survival time in a power cut

Research report, power cut thread, 2026-12-06. Candidates for Approval Batch 050. Scenario estimate, not validated. Not fish safety.

## Question

In a power cut, how many minutes do the fish have until dissolved oxygen (DO) is too low, by fish size, density and water temperature? What backup keeps the air on, and at what cost? (Persona Question Review 2026-12-06, question 1.)

## Sources read

| Source id | Source | Tier | How read | Used for |
|---|---|---|---|---|
| `srac_452` | Masser, Rakocy, Losordo (1999). SRAC 452, Management of recirculating systems. | tier_1 | web-fetch tool (PDF) | PWR_0001: worked example (16 min and under 6 min to 3 ppm), alarms, transfer switch, oxygen solenoid |
| `bergheim_2022_fishfarmingexpert_ras_oxygen` | Bergheim (2022). Buying time if things go wrong in a RAS. Fish Farming Expert. | tier_3 | web-fetch tool | PWR_0002: about 40 min to below 5 mg/L at 40 kg/m3, 12 C; 15 min under stress |
| `fernandes_rantin_1989_via_conphys_cot029` | Fernandes and Rantin (1989), table row in Conservation Physiology 1(1), doi:10.1093/conphys/cot029. | tier_1 | web-fetch tool (PMC table page) | PWR_0003: tilapia [O2]crit 11 % saturation at 25 C, 19 % at 35 C |
| `eifac_t54_svobodova_1993` | Svobodova et al. (1993). EIFAC T54, Water quality and fish health, chapter 3. FAO. | tier_1 | web-fetch tool | PWR_0004: cyprinids suffocate at 1.5-2.0 mg/L |
| `ebeling_hightower_2010_gaa_backup` | Ebeling and Hightower (2010). Backup oxygen, power systems essential insurance. Global Aquaculture Advocate. | tier_3 | web-fetch tool | PWR_0005: backup measures and US 2010 prices |
| (context) Seibel and Deutsch (2020), J Exp Biol 223 jeb210492 | | tier_1 | web-fetch tool | tilapia Pcrit values "inconsistent and highly variable" between studies |
| (context) Bergstedt et al. (2021), CBP A 257: 110956 | | tier_1 | already in canon (FMORT_0013) | tilapia survive 10 % saturation for 2-24 h by lowering metabolism |
| (context) Duke, WAS abstract, catfish pond after a power outage | | tier_3 | web-fetch tool | ponds may give more time than thought; no numbers used |

Not found: a measured tilapia time-to-death curve after aeration stops; surface re-aeration of a still tank; carp O2 use by size. These stay gaps.

## Method

- With the pump and aerator off, each fish tank stands alone.
- DO drop (mg/L/h) = fish O2 use (mg/kg/h) x density (kg/m3) / 1000.
- Fish O2 use = the FST_0009 size-by-temperature table (approved for scenario use, Batch 036/046).
- Case `rest`: the table rate. It is within 7 % of fed fish (FST_0017), so it is a daily mean of fed fish. Fasted fish use about half (FST_0016, FST_0017), so a cut long after the last meal can last longer (not modelled).
- Case `after_meal`: the table rate x 2.02, the 1-meal peak ratio of FST_0016.
- Minutes to a flag = (start DO - flag) / drop x 60. Flags: 5.0, 3.5, 2.0 and 0.8 mg/L (motor model `do_flags_mg_L`).
- Start DO: saturation (best case) or 5.0 mg/L (a farm on DO control).

## Calibration check

SRAC 452 gives 16 min (227 g, 30 kg/m3, 28.9 C) and under 6 min (454 g, 120 kg/m3) from saturation to 3 mg/L. The model gives 19.1 and 5.6 min in the `after_meal` case, and 38.5 and 11.2 min in the `rest` case. So the SRAC example matches fed or stressed fish. The `rest` case is about twice as long.

## Results (scenario estimate, not validated)

Tilapia, 500 g at 20 kg/m3 (the starter unit's harvest tank), minutes to 3.5 mg/L and to 0.8 mg/L:

| Water | Start | Rest | After a meal |
|---|---|---|---|
| 25 C | saturation (8.3) | 123 / 193 | 61 / 96 |
| 28 C | saturation (7.8) | 69 / 112 | 34 / 56 |
| 30 C | saturation (7.6) | 52 / 86 | 26 / 43 |
| 28 C | DO control (5.0) | 24 / 67 | 12 / 33 |

- Double the density halves the time. At 40 kg/m3 and 28 C, rest, 3.5 mg/L comes in 35 min.
- Small fish use more O2 per kg: 50 g fish at the same density have about half the time of 500 g fish.
- Full grid: run file `runs/power_cut.json` (`run.bat power_cut`).

## Backup (catalog parts, prices incl. VAT/GST)

- Minimum air: fish at the harvest load (94 kg, 500 g) use 17.7 g O2/h at rest. Holding 3.5 mg/L needs about 91 W of rated aerator power (low-efficiency transfer case).
- Netherlands: one Hailea ACO-500 (175 W) on one 12.8 V 100 Ah LiFePO4 battery and a Victron 12/800 inverter runs about 6.3 h. Price EUR 804-1,176. 8 h needs 2 batteries, EUR 1,313-2,058. A petrol generator costs EUR 649-706 and covers any length, but someone must start it. The APC UPS is only a bridge.
- India: the catalog blower (1.5 kW) is too big for the 756 W Luminous inverter. A small air pump of about 91 W would run up to about 20 h on one Luminous 150 Ah combo (Rs 23,569-38,400). That is an upper bound, because inverter efficiency and usable battery depth are not sourced. No small Indian air pump is in the catalog (gap). Diesel genset: Rs 200,000 (one listing, low confidence).
- Cheap measures (PWR_0005, US 2010, context only): phone alarm USD 100-500; oxygen cylinder with a solenoid about USD 250, plus USD 30 for the pressure switch.

## Gaps

- Surface re-aeration (left out: times are shorter than reality).
- Biofilm and sludge O2 use in the fish tank (left out: times are longer than reality).
- Lower fish O2 use below the critical DO (time to 0.8 mg/L is a lower bound).
- Carp: no O2 table by size, so no minutes.
- Small Indian air pump price; Indian inverter efficiency and usable battery depth; local price of an oxygen cylinder system.
- Power-cut frequency (deferred, Decisions Log 2026-12-02).
