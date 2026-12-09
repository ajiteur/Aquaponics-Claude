# Problem Likelihood

How likely each problem card is. Ajit asked on 2026-12-09: "we also need to know how likely are the problems to occur and what frequencies." He chose plan A: sources and model for every card. Candidates in [[Project/Approvals/Approval Batch 061|Approval Batch 061]] section E.

**Scenario estimate, not validated. Not fish safety.** Run it with `run.bat problem_likelihood`.

## How to read it

- **Survey share** = the share of surveyed farms that named the problem, over the survey period. It is not a yearly chance for one unit.
- **card** = the survey names this problem. **group** = the survey names a wider group (for example "fish pests and diseases"). A group share is only an upper bound for the card.
- **Classes** (a planning convention, not evidence): common = 40 % or more of farms; occasional = 10-40 %; rare = under 10 %; up_to_... = from a group share; every_start = the start-up model shows it at each fish-in start; not_triggered = the linked game rule fired on 0 days in all runs; gap = no source and no model count.
- Sources: PFQ_0001-0003 (Suárez-Cáceres et al. 2022, 53 small units, Spain and Latin America, Tier 1), PFQ_0004 (Kiu et al. 2025, 13 commercial farms, Malaysia, Tier 2), PFQ_0005 (Ahmed et al. 2025, 400 pond farms, Bangladesh, Tier 1). Report: `data/sources/research_reports/markdown/Problem likelihood and frequency.md`.

## Count per class

| Class | Cards |
|---|---|
| gap | 30 |
| up_to_common | 14 |
| every_start | 4 |
| occasional | 3 |
| up_to_rare | 3 |
| not_triggered | 2 |
| common | 2 |
| up_to_occasional | 2 |

## Year run: share of days each game rule fires

| Case | nh3_warning | nh3_critical | fish_density_high | nitrate_short | fish_water_cool |
|---|---|---|---|---|---|
| restock_same_day | 0.0 % | 0.0 % | 0.0 % | 97.2 % | 0.0 % |
| purge_3_days | 0.0 % | 0.0 % | 0.0 % | 100.0 % | 0.0 % |
| purge_5_days | 0.0 % | 0.0 % | 0.0 % | 100.0 % | 0.0 % |
| purge_5_empty_7 | 0.0 % | 0.0 % | 0.0 % | 100.0 % | 0.0 % |
| sequential_4x3 | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % |
| sequential_1x4 | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % |
| restock_same_day_unheated_bengaluru | 0.0 % | 0.0 % | 0.0 % | 98.7 % | 87.2 % |
| restock_same_day_unheated_de_bilt | 0.0 % | 0.0 % | 0.0 % | 100.0 % | 100.0 % |

The nitrate-short rule fires below a nitrate score of 1.0, so it also counts mild shortfall. Whole-tank restock leaves the basil bed short of nitrate on most days; sequential rearing does not.

## Start-up: days over the guide levels with fish in (first 84 days, mid growth rate)

| Start method | Water | Ready day | Nitrite days | Free NH3 days |
|---|---|---|---|---|
| fish_in_fingerlings | 28 °C | 27 | 19 | 0 |
| fish_in_fingerlings | 20 °C | not in 84 d | 44 | 0 |
| fish_in_stagger | 28 °C | 28 | 15 | 0 |
| fish_in_stagger | 20 °C | 74 | 39 | 0 |
| fish_in_light | 28 °C | 28 | 15 | 0 |
| fish_in_light | 20 °C | not in 84 d | 38 | 0 |

## Every card

| Card | Area | Class | Evidence |
|---|---|---|---|
| Fish stocked before the biofilter is ready | fish_feeding | every_start | rule days up to 0.0 % (nh3_warning, nh3_critical); start-up model: nitrite days fish_in_fingerlings 28 °C 19, fish_in_fingerlings 20 °C 44 |
| Nitrite spike in the first weeks with fish in | biofilter_startup | every_start | start-up model: nitrite days fish_in_fingerlings 28 °C 19, fish_in_fingerlings 20 °C 44 |
| Cycling takes much longer than 4-6 weeks | biofilter_startup | every_start | start-up model: nitrite days fish_in_fingerlings 20 °C 44, fish_in_stagger 20 °C 39 |
| Fishless cycle stalls after too much ammonia | biofilter_startup | gap | gap |
| Many fish added at once to a running unit | biofilter_startup | every_start | start-up model: nitrite days fish_in_fingerlings 28 °C 19, fish_in_fingerlings 20 °C 44 |
| Stocking shock and disease from new fish | fish_feeding | gap | gap |
| Big and small tilapia in one tank | fish_feeding | not_triggered | rule days up to 0.0 % (fish_density_high) |
| Too much feed | fish_feeding | not_triggered | rule days up to 0.0 % (nh3_warning); not in the year run: fish_appetite_low |
| Feeding when oxygen is low | fish_feeding | gap | not in the year run: do_low, do_critical |
| Fish stop eating | fish_feeding | gap | not in the year run: fish_appetite_low |
| Cold water cuts appetite | fish_feeding | common | rule days up to 100.0 % (fish_water_cool); not in the year run: fish_appetite_low |
| Feed spoils in storage | fish_feeding | gap | gap |
| Off-flavour at harvest | fish_feeding | gap | gap |
| One fish batch: ammonia peaks before harvest | fish_feeding | up_to_common | nutrient imbalance, pH instability 62 % (group, PFQ_0004); rule days up to 0.0 % (nh3_warning) |
| Too few fish for the plant area | fish_feeding | up_to_common | nutrient imbalance, pH instability 62 % (group, PFQ_0004); rule days up to 100.0 % (nitrate_short) |
| Pump gives too little flow | pumps_aeration | gap | gap |
| Pump runs dry or drains the fish tank | pumps_aeration | gap | gap |
| One air stone and no backup | pumps_aeration | gap | not in the year run: do_low |
| Power cut | pumps_aeration | occasional | unstable electric supply 23 % (card, PFQ_0004); not in the year run: do_critical |
| Pump on but no flow | pumps_aeration | up_to_common | problems with the maintenance of the systems 73.6 % (group, PFQ_0003); technical problems of the aquaponics systems 23 % (group, PFQ_0004) |
| Air stones give uneven bubbles | pumps_aeration | up_to_common | problems with the maintenance of the systems 73.6 % (group, PFQ_0003); technical problems of the aquaponics systems 23 % (group, PFQ_0004); not in the year run: do_low |
| Pump or aerator unplugged by mistake | pumps_aeration | gap | gap |
| Leak | pumps_aeration | gap | gap |
| Roots block pipes | pumps_aeration | up_to_common | problems with the maintenance of the systems 73.6 % (group, PFQ_0003); technical problems of the aquaponics systems 23 % (group, PFQ_0004) |
| Germination area too warm or too cool | nursery | gap | gap |
| Humidity cover handled wrong | nursery | gap | gap |
| Seeds watered with full-strength nutrients | nursery | gap | gap |
| Coriander does not transplant well | nursery | gap | gap |
| Damping-off | nursery | up_to_occasional | fungal diseases that affected the roots 13.2 % (group, PFQ_0002) |
| Stretched (leggy) seedlings | nursery | gap | gap |
| Seedlings kept too long | nursery | gap | gap |
| Transplant shock | nursery | gap | gap |
| Coriander bolts (flowers) early | nursery | gap | gap |
| Algae and fungus gnats on plugs | nursery | gap | gap |
| Too few seedlings ready on planting day | nursery | gap | gap |
| Old or badly stored seed | nursery | up_to_rare | sourcing good quality fish fingerlings and crop seeds 8 % (group, PFQ_0004) |
| Lettuce seed does not germinate in warm weather | nursery | gap | gap |
| Roots turn brown after transplant (Pythium) | nursery | up_to_occasional | fungal diseases that affected the roots 13.2 % (group, PFQ_0002) |
| Aphids, thrips or whitefly on seedlings | nursery | common | aphids 47.2 % (card, PFQ_0001); white flies 32.1 % (card, PFQ_0001) |
| Rafts take up water, flake or break | raft_beds | gap | gap |
| Rafts are too heavy to lift at harvest | raft_beds | gap | gap |
| Trough liner leaks | raft_beds | gap | gap |
| Roots eaten in the raft beds | raft_beds | gap | gap |
| Sludge builds up under the rafts | raft_beds | up_to_common | problems with the maintenance of the systems 73.6 % (group, PFQ_0003); technical problems of the aquaponics systems 23 % (group, PFQ_0004) |
| Rafts are dirty or slimy after harvest | raft_beds | gap | gap |
| Sanitiser gets into the fish water | raft_beds | gap | gap |
| New fingerlings bring a virus (TiLV in tilapia, KHV in carp) | fish_health | up_to_common | fish pests and diseases (13 commercial aquaponics farms, Malaysia) 46 % (group, PFQ_0004); fish disease occurrence in 2 years (400 pond farms, Bangladesh) 69.5 % (group, PFQ_0005) |
| Tilapia spin or swim in circles in warm water (Streptococcus) | fish_health | up_to_common | fish pests and diseases (13 commercial aquaponics farms, Malaysia) 46 % (group, PFQ_0004); fish disease occurrence in 2 years (400 pond farms, Bangladesh) 69.5 % (group, PFQ_0005) |
| Sores, red spots or white patches on fish (Aeromonas, columnaris) | fish_health | up_to_common | fish pests and diseases (13 commercial aquaponics farms, Malaysia) 46 % (group, PFQ_0004); fish disease occurrence in 2 years (400 pond farms, Bangladesh) 69.5 % (group, PFQ_0005) |
| White spots on fish; fish rub on the tank (Ich) | fish_health | up_to_common | fish pests and diseases (13 commercial aquaponics farms, Malaysia) 46 % (group, PFQ_0004); fish disease occurrence in 2 years (400 pond farms, Bangladesh) 69.5 % (group, PFQ_0005) |
| Cotton-like growth on fish after a cold spell (water mould) | fish_health | occasional | fungal diseases of the fish 11.3 % (card, PFQ_0003) |
| Carp die with swollen bellies in cool water (spring viraemia) | fish_health | up_to_common | fish pests and diseases (13 commercial aquaponics farms, Malaysia) 46 % (group, PFQ_0004); fish disease occurrence in 2 years (400 pond farms, Bangladesh) 69.5 % (group, PFQ_0005) |
| Seed brings disease, or the variety has no resistance | plant_health | up_to_rare | bacterial and virus diseases of the crops 5.7 % (group, PFQ_0002) |
| Basil leaves turn yellow between the veins (downy mildew) | plant_health | up_to_common | aerial fungal diseases (powdery mildew, botrytis, mildew) 52.8 % (group, PFQ_0002) |
| Lettuce gets yellow angular spots with white growth below (downy mildew) | plant_health | up_to_common | aerial fungal diseases (powdery mildew, botrytis, mildew) 52.8 % (group, PFQ_0002) |
| Brown, dead edges on the young inner lettuce leaves (tipburn) | plant_health | gap | gap |
| Coriander leaves get angular brown spots (bacterial leaf spot) | plant_health | up_to_rare | bacterial and virus diseases of the crops 5.7 % (group, PFQ_0002) |
| Fine pale dots and webbing on leaves (spider mites) | plant_health | occasional | mites (red spider) 15.1 % (card, PFQ_0001) |
| Pests spread and a spray seems needed | plant_health | up_to_common | plant pests and diseases 92 % (group, PFQ_0004); aphids 47.2 % (group, PFQ_0001) |
| Small fish pile up in a tank with several age groups | fish_feeding | gap | gap |

## Gaps

- No survey gives a yearly rate per unit.
- No survey splits single fish diseases (Streptococcus, TiLV, Ich) in tank aquaponics.
- Pump, air-stone, leak, raft and nursery faults have only the broad "maintenance" share (73.6 % in Spain and Latin America, 23 % "technical problems" in Malaysia).
- DO, appetite and pH rules need the daily engine or the game; the year run cannot count them.
- Lead: Pattillo et al. 2022, Journal of Extension 60(4) art. 13 (challenges of hobbyists, producers, educators). The PDF could not be read from the container.
- Power-cut frequency per year stays deferred (Ajit, 2026-12-02).
- To do later (Ajit, 2026-12-09): insects, pests and breeding problems with countermeasures.

## Related Notes

- [[Learnings/Setup and Operation Problems|Setup and Operation Problems]]
- [[Project/Restock Patterns and Parts|Restock Patterns and Parts]]
- [[Project/Status and Roadmap|Status and Roadmap]]
