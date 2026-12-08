# Labour hours per farm task

**Question (persona review, picked by Ajit 2026-12-06):** how many hours a day does the unit need, and which tasks take the most time (feeding, testing, harvest, nursery, cleaning rafts, maintenance)?

**Scope:** hours per task for the base unit, per day, week and year. Location-agnostic: tasks scale with plants, kg, fish batches and days, not with a place. **Hours only, not costed.** Cost per kg still leaves out own labour, transport, land and packaging until the logistics layer. Read 2026-12-07 in the thread "Count work hours per farm task". Candidates for Approval Batch 052.

## Sources

| Source id | Source | Tier | How read | What it gives |
|---|---|---|---|---|
| tokunaga_2015_hawaii_aquaponics_economics | Tokunaga et al., Economics of Commercial Aquaponics in Hawaii (CTSA) | Tier 1 | web-fetch PDF | Table 8 weekly hours by task for a 1,142 m² lettuce + tilapia farm (LAB_0001) |
| zappernick_2022_tilapia_lettuce_tea | Zappernick et al. 2022, J. Cleaner Production 365 | Tier 1 | web-fetch PDF (OCR text) | 30 lettuce plants/h harvest; 1 h daily care per 2,300 L; 791-797 h/yr on 62-63 m² (LAB_0002) |
| central_baltic_2023_aquaponics_compendium | Interreg Central Baltic D3.5.1 compendium (2023) | Tier 2 | web-fetch PDF | Minutes per routine task, Appendix 1 (LAB_0003); 5-10 min/day backyard (LAB_0004) |
| courtens_2022_organic_harvest_manual | Courtens, Organic Grower Harvest Manual (SARE, 2022) | Tier 2 | web-fetch PDF | Basil 60 bunches/h, cilantro 3-4 bins/h, no masses (LAB_0005) |
| zipgrow_basil_chives_labour | ZipGrow vendor article | Tier 3 | web-fetch HTML | 18.5 h/week itemised for basil and chives towers (LAB_0006) |
| uky_ccd_hydroponic_lettuce_2024 | University of Kentucky CCD, Hydroponic Lettuce (2024) | Tier 1 | web-fetch PDF | 1,500 h/yr per 3,000 sq ft, eight turns (LAB_0007) |
| api_freshwater_master_test_kit | API Freshwater Master Test Kit instructions | Tier 3 | web-fetch PDF | 5 min colour wait per test (LAB_0008) |
| mfat_2013_pacific_aquaponics_report | NZ MFAT Pacific aquaponics report (2013) | Tier 2 | web-fetch PDF (labour section 8.1.7 not reached) | Case studies: 30 h/week each; 6-9 h/day lettuce harvest and delivery (LAB_0009) |

Also read, with no time per task: FAO TP 589 routine lists (FarmHub reproduction: daily, weekly, monthly tasks), Rakocy UVI ISTA 9 paper (task frequencies: feed 3 times daily, solids 3 times daily, filter tanks 1-2 times a week, pH daily, iron every 3 weeks), Purdue "Aquaponics in Indiana" (two people two hours daily for the trial system; whole-farm hours only), Rutgers FS1279 (basil harvest is labour-intensive, no rate). Not read: a greenhouse basil energy study on ResearchGate (the proxy refused the long URL).

## Findings

1. **No source gives a full task split for a small aquaponic unit.** The model joins the Central Baltic minutes for routine care (Tier 2, one source) with Tokunaga and ZipGrow rates for crop work.
2. **Harvest rates conflict.** Tokunaga implies about 300 lettuce heads per hour; Zappernick gives 30 plants per hour; the MFAT case gives 6-9 h a day for 700 heads a week including delivery. This is a context split (commercial crew vs pilot staff vs direct sales). The model keeps the spread as a range.
3. **Seeding rates agree.** Tokunaga about 368 per hour (our arithmetic) and ZipGrow 240 per hour.
4. **Per m², small units need more hours than large farms.** UVI 14.6, Zappernick 12.7, Kentucky 5.4 (no fish), Hawaii 2.0 h/m²/yr. Fixed daily care does not shrink with the unit.
5. **Basil and coriander have no sourced hours per kg.** Courtens gives bunches and bins per hour with no mass. The ZipGrow basil rate (0.168 h/kg) is our arithmetic on a vendor article.

## Gaps

- Minutes to lift, clear and wash a raft after harvest.
- Hours per fish harvest (net, weigh, kill or sell).
- Minutes for monthly fish sample weighing and for daily nursery care.
- Hours during biofilter start-up (daily tests).
- Feeding time per tank for many tanks (the model counts feeding per unit, not per tank).
- A second source for routine care minutes.

## Cross-checks

| Source | h/m²/yr | Context |
|---|---:|---|
| Hawaii model farm (UE_0001) | 2.0 | 1,142 m², commercial crew |
| Kentucky hydroponic lettuce (LAB_0007) | 5.4 | 279 m², no fish |
| Zappernick pilot (LAB_0002) | 12.7 | 62-63 m², 5,300 L |
| UVI (UE_0003) | 14.6 | 214 m², whole system |
| Model, starter unit (11.25 m²) | 15-41 | this report |
