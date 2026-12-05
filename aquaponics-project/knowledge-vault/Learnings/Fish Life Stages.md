# Fish Life Stages

How big fish are at each stage, when to move them, how much tank they need, and how much oxygen they use. Hand-written answer note. Built 2026-12-04 in [[Project/Approvals/Approval Batch 036|Approval Batch 036]]. All values are candidates until Ajit approves them. Results are **scenario estimates, not validated**.

Model: `data/knowledge/models/fish_stage_models.json`, code `src/fish_stages.py`. Truths: [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]] (FST_0001-0015).

## Stages and sizes (tilapia)

| Stage | Weight | Basis |
|---|---|---|
| Early fry | 0-1 g | FST_0007 (FAO AFFRIS) |
| Fry | 1-5 g | FST_0007 |
| Fingerling | 5-20 g | FST_0007 |
| Juvenile | 20-100 g | FST_0007 |
| Grower | 100-250 g | FST_0007 |
| Grower to market | from 250 g | FST_0007 |

- **Nursery:** 1 g to 50 g in 12 weeks at 1,000 fry/m² of tank floor (UVI, FST_0006).
- **Smallest size for the grow-out tank:** about 50 g (FAO TP 589, FST_0005). UVI stocked 79 g (FISH_0006). Do not stock fry straight into the grow-out tank (SRAC 282, FST_0001).
- **Market size depends on the sales channel:** 500 g (FAO small-scale, NFDB India plan), 340-908 g with 680 g typical (US live market), 200-500 g or over 800 g (EU frozen import bands, PRC_0009).

## Stages and sizes (common carp)

- Nursed fry 0.2-0.5 g after 3-4 weeks, 40-70 % survival (FST_0012).
- Fingerlings 30-100 g; temperate one-summer fish 20-100 g grow to 250-400 g in year two (FST_0012).
- Market: 0.6-1.0 kg in one tropical season; 1.5-2.0 kg in Central Europe (CARP_0006).
- No daily carp growth model yet, so no move day for carp.

## Tank density limit (when to move)

| System context | Limit, kg/m³ | Basis |
|---|---|---|
| Small-scale aquaponics (default) | 10-20 | FST_0004 (FAO TP 589) |
| Aerated tank, no pure oxygen | 30 | FST_0002 (SRAC 282), FST_0008 (NFDB) |
| UVI commercial raft, observed at harvest | 61.5 | FISH_0006 |
| Pure oxygen added | 60-120 | FST_0002 |

**Move rule:** move or split a batch into more tank when its biomass reaches the limit, or when the fish reach the next phase. Grade the fish by size at each move. Keep size classes apart, because big tilapia eat small ones (FST_0001, FST_0005).

The default context is a choice for Ajit (Batch 036 B2). A scenario can set `system.fish_density_context`.

## Oxygen use by fish size (tilapia)

Fish respiration only, mg O2 per kg fish per hour (Kim & Jo 1999, FST_0009). Small fish use more oxygen per kg. Warm water raises use.

| Weight | 20 °C | 25 °C | 30 °C |
|---|---:|---:|---:|
| 4 g | 319 | 435 | 611 |
| 40 g | 215 | 346 | 538 |
| 120 g | 84 | 152 | 321 |
| 400 g | 69 | 116 | 236 |

The model interpolates between points. Outside 4-400 g or 20-30 °C it holds the table edge and flags the result. Carp has no table: use the per-feed oxygen path (`src/oxygen_aeration.py`) until one is found (FST_0013, FST_0014).

## What the model shows (scenario estimate, not validated)

- **Tilapia 50 g to 500 g at 28 °C takes about 156 days.** FAO says 6-8 months at 25 °C, so the warmer run is shorter.
- **The model reproduces UVI.** 79 g to 814 g takes 171 days against 168 published; harvest density is 62.9 against 61.5 kg/m³. The nursery 1-50 g takes 90 days against 84.
- **100 fish in a 2,000 L tank reach the 20 kg/m³ limit on day 140, at about 404 g.** A 500 g harvest needs about 2,500 L at that limit. Split or harvest before day 140.
- **Respiration is at or below the low end of the per-feed fish oxygen share.** At 28 °C a 50 g fish uses about 10 g O2 per kg fish a day; the feed path gives 10-20 g. At 500 g: 4.5 g against 5.6-11.3 g.

## Gaps

- Carp oxygen use by size and temperature.
- Tilapia oxygen use above 400 g and above 30 °C (no data, edge held).
- Nursery density per m³ (UVI gives only per m² of floor).
- Mortality by stage in the daily model (fish count held).

## Related Notes

- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Learnings/Simulation Findings Log|Simulation Findings Log]]
