# Fish Deaths

Answer note, 2026-12-05. Thread "Add fish deaths to the model". [[Project/Approvals/Approval Batch 043|Approval Batch 043]] (candidates). Research report: `data/sources/research_reports/markdown/Fish deaths and survival.md`. Concept: [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]].

**Question (Ajit):** fish counts never fall in the model. How many fish die each day, per stage, and what kills fish suddenly?

## How the model counts deaths

1. **Background deaths.** Each day a small share of the fish die. The share comes from a sourced survival over a phase: daily rate = 1 - S^(1/days).
2. **Event deaths.** When a reading passes a lethal limit, an extra 15.9 % of the fish die that day. This share comes from the 96-hour LC50 definition: half the fish die in 4 days.
3. **Whole fish.** The model removes whole fish and carries the fraction to the next day. Dead fish leave at the average weight.
4. **Three cases.** Low, mid and high deaths. Run all three as a range.

Code: `src/fish_mortality.py`, model `data/knowledge/models/fish_mortality_models.json`. The daily engine uses it when the scenario has a `fish_mortality` block. The year run (`src/nitrogen_balance.py`) and the farm game use the mid case by default. Staggered tanks count deaths per tank and restock each tank to its stocking count.

## Values (candidates)

| Fish, phase | Survival (source) | Daily rate, low-mid-high |
|---|---|---|
| Tilapia nursery, below 50 g | 92 % and 86.5 % in 42 d (FMORT_0004, one small trial) | 0.20-0.27-0.34 % |
| Tilapia grow-out, from 50 g | 98.3 % in 168 d (FISH_0006, FMORT_0001) to 90 % in 180 d (FST_0008) | 0.010-0.034-0.059 % |
| Carp nursery, below 120 g | 80 % in 90 d (CARP_0004, FMORT_0006) | 0.25 % |
| Carp grow-out, from 120 g | 97 % in 215 d (FMORT_0006) and 133 d (CARP_0005) | 0.014-0.019-0.023 % |

| Lethal limit | Tilapia | Common carp |
|---|---|---|
| Free ammonia, mg/L NH3-N (96 h LC50) | 0.86-2.88 (FMORT_0009, FMORT_0008; conflict) | 0.96 (FMORT_0011) |
| Dissolved oxygen, mg/L (below) | 0.8 (OWQ_0001, FMORT_0013) | 0.3 (CARP_0001) |
| Cold, °C (below) | 10-12 (OWQ_0034, FMORT_0014) | 8.4-10.2 (FMORT_0012, warm-acclimated only) |
| Heat, °C (above) | 42 (FMORT_0003) | 39.7-42.9 (FMORT_0012) |

## What the results say (scenario estimate, not validated)

- **UVI holds.** At the mid case, UVI grow-out keeps 94.4 % of fish against 98.3 % published. Tank yield is 59.2 against 61.5 kg/m³ (-3.8 %). The 28-day UVI basil run moves fish biomass -0.9 % and nitrate -0.3 %.
- **Slow growth costs fish as well as time.** With the old 1 % feed, a 436-day cycle loses about 14 % of the fish. The feeding plan's 156-day cycle loses about 5 %.
- **Feed per kg of fish rises,** because dead fish ate feed: from 1.85 to 1.99 (1 % feed) and from 1.63 to 1.68 (plan), mid case.
- **The starter unit sees no lethal event** at its held pH, DO and temperature. Events matter in the game, where DO and temperature change.
- **Sensitivity:** grow-out deaths across their range move feed + fingerlings per kg fish by 5.6 % (second after the ration) and cost per kg plant by less than 5 % ([[Learnings/Sensitivity Ranking|Sensitivity Ranking]]).
- **Game:** deaths are on in every start (mid case). The fish tank card shows deaths today and in total. A "Fish are dying" card opens when a reading passes a lethal limit. With the pump and aerator off at night, DO falls to 0 and about 16 % of the fish die each night.

## Gaps

- Deaths in the first days after stocking or handling (no rate; SRAC 282 says farms add an allowance to the stocking number, FMORT_0015).
- A commercial tilapia nursery tank survival.
- The share that die per day below the oxygen and temperature limits (Batch 043 C1 asks Ajit).
- Disease outbreaks.

## Related Notes

- [[Learnings/Fish Farm Practice|Fish Farm Practice]]
- [[Learnings/Fish Life Stages|Fish Life Stages]]
- [[Learnings/Nitrogen Balance|Nitrogen Balance]]
