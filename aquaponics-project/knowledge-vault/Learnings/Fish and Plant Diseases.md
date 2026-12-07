# Fish and Plant Diseases

How to spot the common diseases and pests of tilapia, common carp, basil, lettuce and coriander, and which fixes are safe for the fish. Hand-written answer note, built 2026-12-07 in [[Project/Approvals/Approval Batch 053|Approval Batch 053]]. New values are candidates until Ajit approves them. This is guidance, not fish safety. Disease is an issue with countermeasures, not a model penalty.

Cards: `data/game/problem_guide_v0.json` (areas `fish_health` and `plant_health`, 13 cards). Truths: DIS_0001-0018 in `data/knowledge/atomic_facts/disease_facts.json`. Tests: `tests/test_disease_guide.py`. Research report: `data/sources/research_reports/markdown/Fish and plant diseases.md`. Open question: UQ-026 (neem and pyrethrum). Related: [[Learnings/Setup and Operation Problems|Setup and Operation Problems]], [[Learnings/Fish Deaths|Fish Deaths]], [[Concepts/Fish Diseases and Parasites|Fish Diseases and Parasites]], [[Concepts/Plant Pests and Diseases|Plant Pests and Diseases]].

## Rules for every disease

- Never put antibiotics, fish medicines or plant sprays into the unit. They harm the biofilter and the plants (DIS_0001, DIS_0018).
- Treat sick fish in a separate hospital tank. Do not return salt water to the unit (DIS_0001).
- Quarantine new fish for 30-60 days at about 25 °C (DIS_0007, DIS_0008, FFP_0009).
- Remove dead fish at once (DIS_0002, DIS_0003).

## Fish cards

| Card | Spot it | Trigger | Short fix |
|---|---|---|---|
| Virus from new fingerlings (TiLV, KHV) | young fish stop eating and die weeks after stocking | infected hatchery; TiLV 15-30 °C, KHV 16-25 °C | remove dead fish, stop fish moves, disinfect |
| Streptococcus (tilapia) | spinning, circling, popeye | warm water, high density, handling | remove dead fish, cut feed, check water |
| Aeromonas, columnaris | ulcers, red spots, pale "saddleback" band | stress; columnaris 25-32 °C | fix DO, ammonia, nitrite |
| White spot (Ich) | white spots, rubbing on tank | new fish; 3-6 day cycle at 24-26 °C | all fish out to a treatment tank |
| Water mould | cottony patches | below 15 °C, injury | hospital tank, salt bath |
| Spring viraemia (carp) | swollen belly, popeye | 17 °C or below | remove dead fish, stop moves |

## Plant cards

| Card | Spot it | Trigger | Short fix |
|---|---|---|---|
| Seed brings disease | basil wilt with brown stem streaks; coriander brown spots | seedborne Fusarium, bacteria | tested seed; hot-water treat coriander seed |
| Basil downy mildew | yellow bands between veins, dark spores below | leaves wet 4 h+, night humidity above 85-95 % | check leaf undersides, run fans |
| Lettuce downy mildew | yellow angular spots, white growth below | cool, damp nights, wet leaves | ventilate, dry the leaves |
| Lettuce tipburn | brown edges on young inner leaves | low calcium supply, humid head | more airflow; vertical fans |
| Coriander leaf spot | angular tan or brown spots | seedborne bacteria, splash | pull plants, keep leaves dry |
| Spider mites | pale dots, webbing | above 27 °C, dry air | water jet; predatory mites |
| Pests need a spray | pests spread past screens and traps | most sprays harm fish | Bt on leaves only; beneficial insects |

Seedling problems (damping-off, Pythium, aphids, thrips, whitefly, fungus gnats) are in the nursery cards: [[Project/Seedling Nursery Guide|Seedling Nursery Guide]].

## Questions for farm visits

Ask these on a farm visit. Each answer fills a gap above.

1. Where do you buy fingerlings? Does the hatchery test for TiLV or KHV? How long do you quarantine new fish?
2. In which months do you lose most fish, and at what water temperature? Do you vaccinate?
3. What share of fish do you lose per cycle to disease, and what share to other causes?
4. Have you had white spot or fish lice (Argulus)? How did you treat them without harm to the plants?
5. Which vet or lab diagnoses your fish? How fast, and at what cost?
6. Which basil and lettuce varieties do you grow, and why? How much do you lose to downy mildew?
7. Do you see tipburn? Which fans do you run, and how many hours a day?
8. Which pests do you see? Which beneficial insects do you buy, and what do they cost per month?
9. Which sprays do you use? Have you seen any effect on the fish or the biofilter?

## Gaps

- No sourced disease-loss rate for tank or aquaponic fish. The model keeps disease out of the death rate.
- No prices for the fixes in either test market.
- No source on Fusarium in raft water, water calcium and tipburn in aquaponics, or a resistant coriander variety.
- DIS_0001 was read from a reproduction of FAO TP 589; check it against the FAO PDF.
