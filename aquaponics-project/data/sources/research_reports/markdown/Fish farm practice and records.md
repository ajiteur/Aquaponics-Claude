# Fish farm practice and records

Research report, 2026-12-05. Thread "Copy what real fish farms measure and do". Approval Batch 040.

**Question (Ajit, 2026-12-05):** what do real fish farms suggest or do in grow-out, so that we can copy it? Sources may come from general aquaculture, not only aquaponics.

**Scope:** what farms measure and record, how often, their routines, rules of thumb, stocking, sampling, grading and harvest decisions, and typical problems. Feeding amounts and meal times belong to the feeding thread (Batch 039, FEED ids) and are only pointed to here.

**Method:** web reads of extension manuals, FAO documents, a certification standard, farm surveys and a commercial case study. Each source has a tier per the Trusted Source Map. Numbers are quoted from the source. Nothing is estimated.

## Sources read

| Source id | Source | Tier | What it gave |
|---|---|---|---|
| `fao_x6709e_ch16` | FAO training manual, Management for freshwater fish culture, ch. 16 | 1 | Daily and weekly farm tours, stock sampling (1-2 % of fish, every 2-4 weeks), three record forms, how records drive decisions |
| `fao_tp589_somerville_2014` | FAO TP 589, ch. 8 (FarmHub mirror) | 1 | Daily, weekly and monthly aquaponics checklists; three staggered cohorts |
| `srac_282_tank_culture_tilapia_2009` | SRAC 282 Tank Culture of Tilapia | 1 | Daily water tests and targets, sampling at transfers, cull runts, purge before harvest, crowding DO |
| `ncrac_114` (already in canon) | NCRAC 114 Feeding Tilapia in RAS | 1 | Ration revision weekly (5-30 g) or every 2 weeks (above 30 g). Feeding thread owns the rules |
| `pomeroy_ctsg_03_15` | Connecticut Sea Grant, Aquaculture Record Keeping | 1 | Business records: daily inputs, labour, per-harvest sales, inventory |
| `asc_tilapia_standard_v1_2` | ASC Tilapia Standard v1.2 | 2 | Audit floors: survival at least 65 % after 100 g, daily dead-fish disposal records, treatment records, P per tonne |
| `saoud_davis_roy_2003_gaa` | Saoud, Davis, Roy 2003, Global Aquaculture Advocate | 2 | Grading fry does not make small fish catch up; cull the smallest third |
| `uvi_commercial_scale_aquaponic_system_rakocy_bailey_shultz_danaher` | UVI commercial-scale aquaponic system | 2 | 4 tanks, 24-week cycle, a harvest every 6 weeks; pH checked daily |
| `heidemann_2015_lily_pad_farms_case` | Lily Pad Farms case study (Univ. Kentucky AEC 2015-03) | 3 | 1,450 fingerlings every 37 days; about 1,000 fish a month; figures from owners' memory |
| `ufifas_fa213_tilv` | UF/IFAS FA213, Tilapia Lake Virus | 1 | 30-day quarantine at 25 °C, daily signs to watch, TiLV at 15-30 °C |
| `ali_2020_aquaculture_527_via_gsa` | Ali et al. 2020 (Egypt, 113 farms), GSA summary | 2 | Summer mortality risk factors: untreated water, untested wild mullet, no quarantine, shared equipment |
| `ramakrishna_shipton_hasan_2013_fao_i3146e` | FAO 2013, Indian major carps in Andhra Pradesh (106 farmers) | 1 | Fed once a day by bag, mash FCR 2.3-4.1, basic records per cycle, power cuts cause oxygen crashes |
| `jamaica_moa_healthy_tilapia` | Jamaica Fisheries Division brochure | 2 | 24 h without feed before transport; acclimate 15-20 min per 10 °C |

## Findings

1. **Sampling cycle.** Farms weigh a sample every 2 to 4 weeks. FAO: monthly when inputs are cheap, every 2 weeks when feed is costly; sample at least 1-2 % of the fish; check 10-15 fish for disease. FAO TP 589: monthly weigh and disease check. NCRAC 114: revise the ration weekly for 5-30 g fish, every 2 weeks above 30 g. SRAC 282: sample at every tank transfer to check count, average weight, growth and FCR. (FFP_0001)
2. **Daily tour.** All sources start the day with a check of pumps, flow, water level, temperature and fish behaviour at feeding, plus dead-fish removal. FAO pond farms tour each early morning, with a second late-afternoon tour in critical periods. (FFP_0002)
3. **Water test frequency is a context split.** Commercial tanks test daily (SRAC 282: DO, temperature, pH, ammonia, nitrite, alkalinity, chloride, hardness). UVI checks pH daily. Small aquaponics units test pH and nitrogen weekly (FAO TP 589). FAO ponds: every 7-15 days. (FFP_0002, FFP_0003)
4. **What is recorded.** Stock record per tank (stocking date, number, weight, harvest, survival, daily growth), feed record (type, rate, ration, total, FCR), water record (temperature, DO, pH, alkalinity, remarks), and business records (inputs, labour, sales). Certified farms also keep daily dead-fish disposal and treatment records. (FFP_0004, FFP_0005)
5. **Survival.** ASC sets a floor of 65 % after 100 g for certification. Reported results are higher: UVI 98 % (FISH_0006), NFDB RAS plan 90 % (FST_0008). No source gave a typical daily mortality rate for tanks. (FFP_0005)
6. **Grading.** Grade at transfers (SRAC 282, FST_0001). Grading does not make small fish catch up; hatchery advice is to cull the smallest third of 30-day fry (FFP_0006). The sources give no size-spread trigger for grading in grow-out.
7. **Harvest.** Purge 3-5 days without feed, cool to about 22 °C, keep DO at 4 mg/L or more while crowding (FFP_0007). Commercial aquaponics staggers cohorts and harvests every 6 weeks (UVI) or monthly (Lily Pad) (FFP_0008).
8. **Biosecurity and mortality.** Quarantine new stock 30 days with daily checks (FFP_0009). Egyptian summer die-offs link to untreated water, untested wild fish, no quarantine and shared equipment, not to stocking density (FFP_0010).
9. **Indian carp practice.** Once-a-day mash feeding by bag, high FCR, basic records per cycle but monthly data often missing, power cuts cause oxygen crashes (FFP_0011).

## Conflicts and context splits

- Water test frequency: daily (commercial tanks) against weekly (small aquaponics) against 7-15 days (ponds). Recorded as a context split by scale, not a contradiction.
- Fasting before a move or sale: 3-5 days (SRAC 282, off-flavour purge) against 24 h (Jamaica, transport). Split by purpose.
- FAO TP 589 mirror: the summary says 6-8 weeks from 50 to 500 g, the body says 6-8 months. FST_0005 already uses 6-8 months.

## Gaps

- No source read gives a typical daily or monthly mortality rate for tilapia or carp in tanks. The model has no mortality (`farm_day_snapshot.py`: "mortality not modelled").
- No size-spread (coefficient of variation) trigger for grading grow-out fish.
- No sample-size rule written for tanks; the 1-2 % rule is for ponds.
- Carp tank practice: only Indian pond practice was read. The NFDB Package of Practices PDF and the Vikaspedia carp page did not load (robots error; page body empty). Try the browser pane next time.
- Labour minutes per fish task: no source gave them.
- BAP Farm Standard 3.1: the animal-health and traceability sections did not load in the text read.
