# Approval Batch 061

Status: Approved as recommended by Ajit on 2026-12-09 (18:22 Europe/Amsterdam, "All recommended"); see [[Project/Approvals/Approval Batches 054 to 061 (one reply)|Approval Batches 054 to 061 (one reply)]]. Opened 2026-12-09 in the thread "Write harvest and stocking SOPs". Ajit chose plan C on 2026-12-09: SOPs from existing truths, research for the gaps, purge and empty days in the year run, and a partial-harvest option (sequential rearing). Notes: [[Project/SOP Fish Stocking|SOP Fish Stocking]], [[Project/SOP Fish Harvest|SOP Fish Harvest]], [[Project/SOP Plant Transplant|SOP Plant Transplant]], [[Project/SOP Plant Harvest|SOP Plant Harvest]]. Report: `data/sources/research_reports/markdown/Harvest and stocking practice.md`.

Model results are scenario estimates, not validated. Not fish safety.

## A. Truths (candidates)

| # | Truth | Source, tier, confidence | Recommendation |
|---|---|---|---|
| A1 | HSOP_0001 Three stocking methods; sequential rearing and its three problems; same-size tanks use space poorly early | SRAC 454, Tier 1, high, corroborated (FAO TP 589) | **Accept** |
| A2 | HSOP_0002 UVI harvests one of four tanks every 6 weeks, refills with the same water and restocks at once; or crowd and pump | SRAC 454, Tier 1, high, corroborated (UVI system paper) | **Accept** |
| A3 | HSOP_0003 FAO staggered stocking: three age groups in one tank, biomass 10-25 kg, progressive harvest under 20 kg/m³, harvest females first | FAO TP 589 (mirror), Tier 1, medium, corroborated | **Keep as candidate** until the FAO PDF check (read on a mirror, partly paraphrased) |
| A4 | HSOP_0004 Acclimation: pH test, 24 h if pH differs by more than 0.5, float 15 min, mix 15 min | FAO TP 589 (mirror), Tier 1, medium, corroborated (Jamaica, SRAC 393) | **Accept** |
| A5 | HSOP_0005 WOAH: poor-welfare killing methods; percussive and electrical stunning; no longer fasting than needed | WOAH Aquatic Code ch. 7.3, Tier 1, high, corroborated | **Accept** |
| A6 | HSOP_0006 Tilapia farms: ice slurry, asphyxia and decapitation are not humane; decapitation 257-302 s to loss of consciousness | Pedrazzani et al. 2020, Tier 1, medium, corroborated | **Accept** |
| A7 | HSOP_0007 Basil cut at 15 cm, regrows; 4 cuts batch, 2 cuts staggered | Rakocy et al. 2004, Tier 1, high, corroborated | **Accept** |
| A8 | HSOP_0008 Lettuce: take the whole plant and all roots; weekly staggered harvest, replant at once | FAO TP 589 + SRAC 454, Tier 1, medium, corroborated | **Accept** |

## B. Models, notes and cards

| # | Item | Basis | Recommendation |
|---|---|---|---|
| B1 | Year-run harvest options (`nitrogen_balance_models.json` `harvest_options`): purge days (3-5 as cases, default 0), empty days (default 0), age groups per tank (default 1) | FFP_0007, HSOP_0001-0003 | **Approve for scenario use**; defaults keep the approved Batch 041 run |
| B2 | Run `harvest_rhythm` (6 cases) and its findings | Model | **Approve** as scenario estimates |
| B3 | New card "Small fish pile up in a tank with several age groups"; acclimation steps added to the short fix of the existing card "Stocking shock and disease from new fish" | HSOP_0001, HSOP_0002, HSOP_0004, FFP_0004, FFP_0008, FFP_0009 | **Approve** as guide content |
| B4 | Four SOP notes | Truths named per step | **Approve** as the current SOPs |

## C. Choices

| # | Choice | Recommendation |
|---|---|---|
| C1 | Base case: no purge in the year run, or a 3-day purge | **Keep no purge** as the base for now; show 3 and 5 days as cases (cost 1-3 % of basil) |
| C2 | Sequential rearing stays an option, not the base case, until grading losses and oxygen are checked | **Approve** |
| C3 | Purge in a separate tank when the water is cooled or exchanged (our reading for coupled units) | **Approve** as an SOP note; no source for aquaponics |
| C4 | Open gaps: temperature limit at stocking, feeding on the stocking day, purge weight loss, empty days, stunning equipment and cost, chilling after killing, grading losses | **Approve** as the open list |
| C5 | Next: SOP steps as game actions (harvest, purge, acclimate) in a later PR | **Approve** for the backlog |

## D. Parts per restock pattern (Ajit chose plan A, 2026-12-09)

| # | Item | Basis | Recommendation |
|---|---|---|---|
| D1 | HSOP_0009 FAO grading: why grade, box grader 60 x 40 x 40 cm, handle fish little, smooth nets | FAO training manual x6709e ch. 12, Tier 1, high, corroborated (SRAC 454) | **Accept** |
| D2 | Model `restock_parts_v0`: parts per pattern, when needed, how sized | HSOP_0001-0002, HSOP_0005, HSOP_0009, FFP_0001, FFP_0004, FFP_0007, FFP_0009 | **Approve for scenario use** |
| D3 | Five gear prices (`candidates_batch_061_v0.jsonl`): NL landing net EUR 13.99-23.95; India net Rs 500; NL scale EUR 12.99-18.99; India scale Rs 401 incl. GST; UK priest GBP 27.50 ex VAT (reference only) | Retail, Tier 3, low-medium | **Approve for scenario use**; not in cost per kg |
| D4 | Backup air and power-cut minutes sized to the largest fish load per pattern | Batch 050 models | **Approve** |
| D5 | A 5th tank for the purge: +6.6 kg fish, +7.2 kg basil a year; EUR 181.50 or Rs 37,000 | Model, catalog tanks | **Approve** as an option, not the base |
| D6 | Open gaps: sump size, quarantine tank size, priest NL/India, electrical stunner, small grader, crowding screen, fish pump, purge-tank aeration | — | **Approve** as the open list |

## E. Problem likelihood per card (Ajit chose plan A, 2026-12-09)

Shares are of surveyed farms over each survey period, not a yearly chance for one unit. See [[Project/Problem Likelihood|Problem Likelihood]].

| # | Item | Basis | Recommendation |
|---|---|---|---|
| E1 | PFQ_0001: crop pests, aphids 47.2 %, white flies 32.1 %, mites 15.1 %, caterpillars 11.3 % of 53 small units | Suárez-Cáceres 2022, Tier 1, medium, corroborated (Kiu 2025) | **Accept** |
| E2 | PFQ_0002: crop diseases, aerial fungal 52.8 %, roots 13.2 %, bacterial and virus 5.7 % | Same survey, Tier 1, medium, corroborated | **Accept** |
| E3 | PFQ_0003: fish problems (fungal 11.3 %, poor water quality 17.0 %, algae 3.8 %); maintenance 73.6 % | Same survey, Tier 1, medium, corroborated | **Accept** |
| E4 | PFQ_0004: 13 Malaysian commercial farms; plant pests and diseases 92 %, nutrient and pH 62 %, fish pests and diseases 46 %, unstable power 23 % | Kiu 2025, Tier 2, low, 13 farms | **Keep as candidate** (small sample; power and nutrient shares have no second survey) |
| E5 | PFQ_0005: 69.5 % of 400 Bangladesh pond farms had fish disease in 2 years; 64 % low mortality | Ahmed 2025, Tier 1, medium, corroborated (Kiu 2025, Ali 2020) | **Accept** (ponds, not tanks) |
| E6 | Model `problem_likelihood_v0`: one entry per card; class bands (common 40 %+, occasional 10-40 %, rare under 10 %); group shares = upper bound only | Convention, not evidence | **Approve for game and guide use** |
| E7 | Year-run rule days and start-up nitrite days (`run.bat problem_likelihood`) | Model, scenario estimate | **Approve** |
| E8 | Open gaps: 30 cards without a source; no yearly rate per unit; no single-disease shares for tanks; DO, appetite and pH rules not in the year run; read Pattillo 2022 (Journal of Extension) next | — | **Approve** as the open list |
| E9 | To-do: insects, pests and breeding problems with countermeasures (Ajit, 2026-12-09) | — | **Later**, as Ajit asked |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/SOP Fish Harvest|SOP Fish Harvest]]
- [[Project/Problem Likelihood|Problem Likelihood]]
