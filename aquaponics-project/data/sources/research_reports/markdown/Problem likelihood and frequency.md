# Problem likelihood and frequency

Research report for the likelihood of each problem card in the farm game (`data/game/problem_guide_v0.json`, 60 cards). Thread "Write harvest and stocking SOPs". Ajit asked on 2026-12-09: "we also need to know how likely are the problems to occur and what frequencies." He chose plan A: sources and model, for every card. Candidates in Approval Batch 061 E.

## Method

1. Searched for farm surveys that give the share of farms with each problem. Searched aquaponics surveys first, then fish-farm surveys.
2. Read each number again as a short exact quote through the web-fetch tool (Lessons for Agents, 2026-12-07).
3. Linked each card to a survey item. Scope "card" = the survey names this problem. Scope "group" = the survey names a wider group (for example "fish pests and diseases"). A group share is only an upper bound for the card.
4. Counted model days for the game rules that the year run can test (`scripts/problem_likelihood.py`): free NH3 warning and critical, density above the limit, nitrate score below 1, water below the fish band. Cases: the six harvest cases of `runs/harvest_rhythm.json` at 28 °C, and the approved case with unheated water from Bengaluru and De Bilt climate normals.
5. Counted start-up days with nitrite or free ammonia over the guide levels (`src/biofilter_startup.py`, mid bacteria growth rate, 28 °C and 20 °C).

## Sources read

| Source id | Source | Tier | n and scope | Used for |
|---|---|---|---|---|
| `suarez_caceres_2022_aquacult_int_30_517` | Suárez-Cáceres et al. 2022, Aquaculture International 30: 517-532 | 1 | 53 small-scale producers and facilities, Spain and Latin America | Pests, plant diseases, fish problems, maintenance (PFQ_0001-0003) |
| `kiu_teoh_ooi_2025_asmsj_20_2` | Kiu, Teoh, Ooi 2025, ASM Science Journal 20(2) | 2 | 13 commercial aquaponics farms, Malaysia | Challenges ranked: pests, nutrients and pH, fish disease, power supply (PFQ_0004) |
| `ahmed_luyten_paeshuyse_2025_aquacult_int_33_184` | Ahmed, Luyten, Paeshuyse 2025, Aquaculture International 33: 184 | 1 | 400 pond finfish farmers, Bangladesh, 2020-2022 | Fish disease occurrence and mortality level (PFQ_0005) |
| `ali_2020_aquaculture_527_via_gsa` (already in canon, FFP_0010) | Ali et al. 2020, via GSA summary | 2 | 113 Egyptian tilapia farms | Corroborates PFQ_0005 (summer mortality on 37 % of farms) |

Read but no problem shares: Love et al. 2014 (PLOS ONE, hobby and commercial survey); Pattillo et al. 2022 (PLOS ONE 17: e0266475, system design survey). The Journal of Extension paper by Pattillo et al. 2022 ("Challenges Experienced by Aquaponic Hobbyists, Producers, and Educators", 60(4) art. 13) lists ten challenge groups, but the PDF could not be read from the container (site refused). It is a lead for the next pass.

## Results (scenario estimate, not validated)

Survey shares are shares of surveyed farms over each survey's period. They are not a yearly chance for one unit.

| Class | Cards |
|---|---|
| common (survey names it, 40 % or more) | pests on seedlings (aphids 47.2 %) |
| occasional (10-40 %) | power cut (23 %), spider mites (15.1 %), cotton fungus (11.3 %) |
| up to common (group share) | fish diseases (46 % aquaponics, 69.5 % ponds), leaf diseases (52.8 %), maintenance (73.6 % vs 23 %), nutrient and pH imbalance (62 %), pest spray need (92 %) |
| up to occasional | root rot, damping-off (root diseases 13.2 %) |
| up to rare | seed disease, coriander leaf spot (bacterial and virus 5.7 %), old seed (seed and fingerling sourcing 8 %) |
| every start | fish in before cycling, nitrite spike, slow cycling in cool water, big stock at once |
| model only | cold water appetite: water below the tilapia band on 87 % (Bengaluru) and 100 % (De Bilt) of days unheated, 0 % at 28 °C |
| not triggered | density too high, overfeeding (NH3 warning): 0 days in all 8 runs |
| gap | 30 cards (most nursery, raft, pump-fault and feed-store cards) |

Model findings:
- The nitrate-short rule fires on 97-100 % of days with whole-tank restock, and on 0 % with sequential rearing. The rule fires below a nitrate score of 1.0, so it also counts mild shortfall.
- Start-up with fingerlings in all 4 tanks: nitrite over the guide level on 19 days at 28 °C and 44 days at 20 °C. Staggered or light start: 15 days at 28 °C, 38-39 days at 20 °C.

## Gaps

- No survey gives a yearly rate per unit. All survey shares are "ever reported" or over the survey period.
- No survey separates single diseases (Streptococcus, TiLV, Ich) in tank aquaponics.
- No rates for pump, air-stone, leak, raft or nursery faults beyond the broad "maintenance" item.
- The year run has no DO, appetite or pH rule days; these rules need the daily engine or the game.
- Power-cut frequency per year stays deferred (Ajit, 2026-12-02).
- Pests and breeding problems with countermeasures: on the to-do list (Ajit, 2026-12-09).
