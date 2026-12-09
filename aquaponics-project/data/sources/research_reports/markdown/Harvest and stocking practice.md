# Harvest and stocking practice

Research report for the standard operating procedures (SOPs) on fish stocking, fish harvest, plant transplant and plant harvest. Thread "Write harvest and stocking SOPs", asked by Ajit on 2026-12-09: "when fishes/plants are harvested or introduced are there SOP's in place?" and "what is the way in which when we harvest of fishes, the system can keep running instead of having another cycle of restarting from scratch". Ajit chose plan C (SOPs, gap research, purge and empty-tank days, and a partial-harvest option) on 2026-12-09. Candidates in Approval Batch 061.

## Method

1. Searched the repo first. Most SOP steps already had truths: purge (FFP_0007), staggered tanks (FFP_0008), quarantine (FFP_0009), stocking size (FST_0001, FST_0005), start-up checks (PRB_0004), transplant readiness (NUR_0002, NUR_0006), transplant shock (NCD_0002).
2. Read sources only for the gaps: stocking methods and partial harvest, acclimation at stocking, killing at harvest, and how basil and lettuce are cut.
3. Web reads on 2026-12-09 through the web-fetch tool. Each number in a truth was asked for again as a short exact quote (Lessons for Agents, 2026-12-07). Where the tool gave only paraphrase, the truth says so.
4. FAO TP 589 was read on the FarmHub mirror ("reproduced with permission"). The PDF on Ajit's computer could not be reached (device not connected), so those truths are `conditional`.

## Sources read

| Source id | Source | Tier | Read method | Used for |
|---|---|---|---|---|
| `srac_454_rakocy_masser_losordo_aquaponics` | SRAC 454, Rakocy, Masser, Losordo (2006) | 1 | PDF text (Oklahoma State copy); Arizona copy for the lettuce sentence | Stocking methods, UVI harvest and same-day restock (HSOP_0001, HSOP_0002, HSOP_0008) |
| `fao_tp589_somerville_2014` | FAO TP 589, Somerville et al. (2014), ch. 7 and 8 | 1 | FarmHub mirror; short quotes, some paraphrase | Staggered stocking in one tank, acclimation, plant harvest (HSOP_0003, HSOP_0004, HSOP_0008) |
| `woah_aquatic_code_ch_7_3_stunning_killing` | WOAH Aquatic Animal Health Code, ch. 7.3 | 1 | PDF text | Killing methods, stunning, fasting limit (HSOP_0005) |
| `pedrazzani_2020_front_vet_sci_7_606388` | Pedrazzani et al. 2020, Frontiers in Veterinary Science 7: 606388 | 1 | Open-access full text (first 100,000 characters) | Tilapia slaughter on farms (HSOP_0006) |
| `rakocy_2004_uvi_tilapia_basil_acta_hort_648` | Rakocy et al. 2004, Acta Horticulturae 648 | 1 | UVI copy of the paper | Basil cut height and regrowth (HSOP_0007) |
| `jamaica_moa_healthy_tilapia` (already in canon) | Jamaica Fisheries Division brochure | 2 | Web read | Corroborates the acclimation steps |
| `srac_393_jensen_1990` | SRAC 393, Jensen (1990), Transportation of warmwater fish: loading rates and tips by species | 1 | PDF text | Corroborates tempering times (catfish fry about 30 minutes; striped bass fry half an hour per 3 °F) |

| `fao_x6709e_ch12_grading` | FAO training manual x6709e, ch. 12, Grading and sorting fish | 1 | FAO web page | Grading purpose, box grader, handling (HSOP_0009) |

### Part prices (2026-12-09, Ajit chose plan A)

| Item | Source | Tier | Price |
|---|---|---|---|
| NL landing net | `retail_nl_hornbach`, `retail_nl_nootica` | 3 | EUR 23.95 incl. VAT; EUR 13.99 (VAT not stated) |
| India fish sample net | `retail_in_indiamart` | 3 | Rs 500 per piece (GST not stated) |
| NL hanging scale 50 kg | `retail_nl_nootica` | 3 | EUR 12.99 sale, 18.99 normal (VAT not stated) |
| India hanging scale 50 kg | `retail_in_moglix` | 3 | Rs 401 incl. GST (Rs 338 + Rs 63); a price-computing trade scale Rs 15,000 excl. taxes (IndiaMART) |
| Fish priest (UK reference) | `retail_uk_maun` | 3 | GBP 27.50 ex VAT, GBP 33.00 incl. VAT |
| Manual fish grader | Aquamerik (Quebec) | 3 | product range 1,563.29-2,014.94 "$" (currency not stated); not used |
| Floating adjustable grader | Pentair AES | 3 | no price shown |

No listing was found for: a priest in NL or India, an electrical stunner, a crowding screen, or a small fish pump.

## Findings

1. **Three ways to stock tanks (SRAC 454).** Sequential rearing keeps several age groups in one tank and grades out the group at market size. Stock splitting halves a dense population. Multiple rearing units move fish to larger tanks. Same-size tanks that are never moved "do not use space efficiently in the early stages of growth". FAO TP 589 calls the multi-group tank "staggered stocking" (three cohorts).
2. **Sequential rearing has three named problems:** stress at each harvest, stunted fish that avoid capture, and stock records that drift.
3. **UVI does not restart.** One of four tanks is harvested every 6 weeks; the tank is drained, refilled with the same water and restocked at once. So the empty-tank time is zero days in the source.
4. **Acclimation.** Test pH of bag and tank water. More than 0.5 difference: at least 24 hours of slow mixing. Float the closed bag at least 15 minutes, then add tank water over at least 15 minutes. No source read gives a temperature limit in degrees for tilapia.
5. **Killing.** WOAH lists ice chilling in holding water, CO2, salt or ammonia baths, asphyxiation in air and bleeding without stunning as poor welfare. It describes percussive and electrical stunning. Pedrazzani et al. found ice slurry, asphyxia and decapitation on tilapia farms and call them not humane. WOAH also says not to fast fish longer than needed, which caps the 3-5 day purge.
6. **Basil is cut, not pulled.** UVI cut the main stem at 15 cm and left leaves for regrowth: four harvests per planting in the batch trial, two per planting in the staggered trial.
7. **Lettuce is pulled whole.** Remove all roots and leaves (FAO TP 589); replant at once, one group a week (SRAC 454).

## Conflicts and context splits

- Transport fasting (Jamaica, 24 hours) and off-flavour purge (SRAC 282, 3-5 days) have different purposes. Both stay; the SOP uses the purge for harvest.
- FAO TP 589's time to 500 g came back inconsistent from the mirror read (months against weeks). It is not used; the model's own growth gives the cycle.

## Gaps

- Temperature difference allowed at stocking, in °C, for tilapia or carp.
- Feeding on the day of stocking.
- Weight loss in the purge days (the model holds weight).
- Empty days for tank cleaning between batches (UVI: none). The run uses 7 days only as a sensitivity case.
- Stunning equipment for small farms and its cost; chilling and storage of fish after killing (food safety, later logistics layer).
- Grading losses in sequential rearing (stunted fish, stress): no number found. They are problem cards, not model penalties.
- Plant harvest time of day, washing and cooling after harvest (logistics layer).
