# Tilapia growth in cool, low-oxygen and crowded water

Research pass of 2026-12-02 for open questions UQ-021 (how far tilapia appetite falls in cool water, 20-26 °C) and UQ-022 (growth under crowding and low dissolved oxygen). Written by Claude for Ajit. Evidence review, not a validated result. Every value below is a candidate until Ajit approves it (Approval Batch 016).

## How the sources were read

Many full texts were blocked from the cloud container (Wiley, ScienceDirect, PMC bot checks, SciELO robots rules). Where that happened the abstract was read from the Europe PMC record or the publisher page, and the truth says "abstract only". Full texts read: Tsadik and Kutty 1987 (FAO), Likongwe 1996, Khattab (ISTA 6), the CIWF tilapia welfare review, Wambua 2021 (partly). Reliability tiers follow the Trusted Source Map: peer-reviewed journals Tier 2, FAO and SRAC Tier 1 or 2, trade articles and reviews without primary data Tier 3.

## 1. Cool water (UQ-021)

The question was whether the model's appetite cap (SRAC 282 high band x f_T, where f_T is 0.674 at 22 °C) is too tight, because one aquaponic trial (Subramanian 2025, 22 °C) printed more feed eaten than the cap allows.

What the evidence says about appetite at the optimum (does the cap's size fit?):

| Source | Fish | Result | Tier, read |
|---|---|---|---|
| Tran-Duy et al. (cited in Schrama 2012) | Nile tilapia, 28 °C | Satiation 16.0 g/kg^0.8/day, about 2.5% body weight a day at 100 g | Tier 2, already in canon |
| Lei and Li 2000 | Red tilapia hybrid 25 g, salinity 14 | Maximum food consumption 2.59% body weight a day at 28 °C, lower at 22 and 34 °C | Tier 2, abstract |
| SRAC 282 | Tank tilapia | High band 3-5% (18-75 g), 3% (over 75 g) | Tier 1, canon |

So the cap at the optimum is at or above what fish are measured to eat. It is not too tight.

What the evidence says about cool water:

| Source | Temperatures | Result | Reading for the model |
|---|---|---|---|
| Santos 2013 (canon) | 22 vs 28-30 °C | Growth rate 0.67 of optimum at 22 °C | Current f_T at 22 °C |
| Qiang 2014 | 22 / 28 / 34 °C, GIFT 11 g, 45 d | 27.1 / 59.1 / 43.2 g; ate more at 28 °C | Growth rate 0.53 at 22 °C (lower case) |
| Xie 2011 | 25-37 °C, 12 g, 21 d | Feeding rate and growth equal from 25 to 34 °C | Appetite full by 25 °C (higher case) |
| Azaza 2008 | 22 / 26 / 30 / 34 °C | 26 = 30 °C, best; fish at 22 °C "fed slowly" | Supports full appetite near 26 °C |
| Abdel-Tawwab 2014 | 20 / 24 / 28 / 32 °C | Best growth and intake at 28 °C | Direction only (abstract) |
| Mirea 2013 | 20 / 24 / 28 / 30 °C | Growth not significantly lower at 20 and 24 °C | Conflicts (abstract only) |
| Likongwe 1996 | 24 / 28 / 32 °C, fixed 3% ration | Growth 2.03 / 2.60 / 2.62 %/day; feed efficiency 14 / 19 / 25% | Conversion worse in cool water: conflicts with the model (UQ-017) |

Why Subramanian looked like it broke the cap: the paper prints total feed per fish but no trial length. Total feed / daily feed gives about 140 days, which means fish at 22 °C ate as much as satiated fish at 28 °C and grew 4.8 g a day (as fast as UVI at 24-29 °C). The paper also describes three 3-month phases. Spread over about 274 days, the same feed is mostly within the cap, and the unchanged model is within 25% on all three rations (+17%, +6%, -11%). The conflict is the trial length, not the cap.

**Answer:** keep the appetite cap and f_T as they are. The evidence brackets the 22 °C value at 0.53-0.67, with full appetite reached somewhere between 25 and 27 °C. Both ends become sensitivity cases. Whether cool water also worsens conversion stays open in UQ-017 (Likongwe says yes; Mirea and Hamed say no).

## 2. Low dissolved oxygen (UQ-022, part 1)

| Source | Fish | Result | Tier, read |
|---|---|---|---|
| Tran-Duy et al. 2012, Aquaculture Research 43:730 | Male Nile tilapia, under 100 g and over 200 g, satiation | Intake of small fish levels off at about 3 mg/L; big fish keep eating more from 2.6 to 6.0 mg/L, incipient DO about 5.5 mg/L | Tier 2, abstract |
| Tran-Duy et al. 2008, Aquaculture 275:152 | 21 g and 147 g, 3.0 vs 5.6 mg/L | Intake and growth significantly higher at 5.6 mg/L; bigger fish eat relatively less (gill area) | Tier 2, abstract |
| Tsadik and Kutty 1987, FAO ARAC/87/WP/10 | 8 g, 28 °C, 35 d | From about 7 to 1.5 mg/L: food eaten -40%, assimilated -60%, FCR 1.45 to 6.75; growth 0.033 / 0.014 / 0.005 g/g/day at high / 3.4 / about 1.2 mg/L | Tier 2, full text |
| Obirikorang et al. 2020, Comp Biochem Physiol A 248 | Nile tilapia, 9 weeks | Constant moderate hypoxia cut intake and worsened FCR; 6 h of night hypoxia with normal days gave the best growth (they eat more later); surface breathing near 2.1 kPa pO2 | Tier 2, abstract |
| Boyd and Hanson 2010, Global Aquaculture Advocate | Warmwater fish (catfish data) | Growth declines below about 50% saturation (about 4 mg/L at 26 °C) | Tier 3, trade article |
| Riche and Garling 2003; DeLong 2009 (via Abd El-Hack 2022 review) | Tilapia | Keep DO above 5 mg/L; feed less at 3-5, stop at 3 or lower; below 3.5 mg/L growth and FCR suffer | Tier 3 via review |

**Model change (candidate):** low DO lowers intake capacity. f_DO = 1 at or above the incipient DO (3 mg/L up to 100 g, 5.5 mg/L from 200 g, straight line between); below it a straight line to 0.6 at 1.5 mg/L (Tsadik and Kutty), then to 0 at 0.8 mg/L (assumed: the surface-breathing point, about 2.1 kPa at 28 °C). DO is the scenario's own input, so the rule is the same for every location.

What it does (scenario estimate, not validated; one fish 79 g to end, 28 °C, high table ration, 168 days): end weight -11% at 5 mg/L, -32% at 4 mg/L, -50% at 3 mg/L compared with 6 mg/L; FCR on feed offered 1.58 at 6 mg/L, 1.86 at 4 mg/L, 2.12 at 3 mg/L, because the extra feed is not eaten. The shipped scenarios run at 5.5 mg/L, so they do not change.

Known limits: the factor only lowers intake. Tsadik and Kutty show conversion also gets worse below about 2 mg/L, so the model is optimistic there. Tsadik and Kutty's small fish lost more growth at 3.4 mg/L than Tran-Duy's small fish would predict (older static aquaria vs newer flow-through satiation trials; recorded as a context split). Because night-only hypoxia is partly made up by day, the input should be a daily-mean DO, not the dawn minimum.

## 3. Crowding (UQ-022, part 2)

| Source | Density | Result |
|---|---|---|
| UVI (canon) | About 77 fish/m3, about 60 kg/m3 at harvest | 4.4 g/day, FCR 1.7, heavy aeration |
| El-Cafsi et al. 2013, Animal 7:1865 (abstract) | 3 to 12 kg/m3 at start, 23.5 to 69 kg/m3 at the end, flow-through | Final 119.3 g vs 88.9 g; FCR 1.38 / 1.54 / 1.62 / 1.91; no extra deaths; about 14% lower growth rate (our arithmetic) |
| Abdel Fattah et al. 2020 (part read) | About 5 to 15 kg/m3 in aquaria | Final weight fell with density (about 47 to 41 g, from a fetch summary, not checked against the table); more surfacing and aggression; authors cannot separate density from water quality |
| Khattab (ISTA 6, full text) | 150 vs 300 fry/m3 | Slightly lower growth and worse FCR at the higher density; intake unchanged |
| CIWF review (Tier 3) | Welfare | Stress and lower growth from about 50 fish/m3; very low density raises territorial aggression |
| Wambua 2021 (Kenya RAS, part read) | 2.3 to 10 kg/m3 | FCR 1.48 to 1.69 as density rose, DO after the biofilter fell to 1.2-1.9 mg/L at 10 kg/m3 (water quality, not crowding); internal numbers do not add up, not used |
| Hadjeb 2026 (held-out, aquaponics) | 1.5 / 3.0 / 4.5 kg/m3 | 57.2 / 36.1 / 29.0 g, FCR 1.54 / 2.40 / 5.20, DO 5.6 / 4.7 / 3.95 mg/L |
| Ani et al. 2022 (aquaponics, abstract) | 150 / 300 / 450 fish/m3 | 42.6 / 32.0 / 25.2 g; water quality fell with density; DO 3.83-5.35 mg/L |

**Answer:** no crowding term. In tanks, crowding costs growth only at tens of kg/m3, and even then modestly. The aquaponic trials that lose a third to half of growth at 1.5-4.5 kg/m3 are not explained by crowding or by their printed DO (above the incipient DO for fish under 100 g). Something else in those small units goes wrong as fish are added, most likely ammonia, nitrite or solids per fish, or feed that was not eaten (FCR 5.2). That is a new open question, UQ-023, and the next evidence needed is a sourced tilapia growth response to un-ionised ammonia and to nitrite.

## Practical reading for a farm (issues and counter-measures)

| Issue | When it bites | Counter-measure | Time frame |
|---|---|---|---|
| Water below about 25 °C | Cool season, unheated tanks | Accept slower growth and feed less (the model already stops counting feed above appetite); insulate or cover tanks; heat only if the numbers pay | Short: feed to appetite. Medium: covers, insulation. Long: heating sized by the site's water temperature |
| DO below about 5.5 mg/L for big fish, 3 mg/L for small | Warm afternoons, high feed, weak aeration | Aerate to keep the daily mean above the incipient DO for the fish size; feed less when DO is low | Short: cut feed on low-DO days. Medium: more air stones or blower capacity (oxygen model, PR #63) |
| More fish in a small unit, growth collapses | 3-5 kg/m3 in small aquaponic systems | Check ammonia, nitrite and leftover feed first; size the filter and plants to the feed (feed-to-plant ratio) before adding fish | Short: water tests. Medium: bigger filter or fewer fish |

## Sources

- Tran-Duy A, van Dam AA, Schrama JW 2012. Aquaculture Research 43(5):730-744. doi 10.1111/j.1365-2109.2011.02882.x
- Tran-Duy A, Schrama JW, van Dam AA, Verreth JAJ 2008. Aquaculture 275:152-162. doi 10.1016/j.aquaculture.2007.12.024
- Tsadik GG, Kutty MN 1987. FAO ARAC/87/WP/10. https://www.fao.org/4/AC168E/AC168E00.htm
- Obirikorang KA et al. 2020. Comp Biochem Physiol A 248:110768. doi 10.1016/j.cbpa.2020.110768
- Boyd CE, Hanson T 2010. Global Aquaculture Advocate. https://www.globalseafood.org/advocate/dissolved-oxygen-concentrations-pond-aquaculture/
- Abd El-Hack ME et al. 2022. Int J Biometeorol 66:2183-2194 (review). PMC9640449
- El-Cafsi M et al. 2013. Animal 7(11):1865-1874. doi 10.1017/S1751731113001493
- Ani JS, Manyala JO, Masese FO, Fitzsimmons K 2022. Aquaculture and Fisheries 7(3):328-335. doi 10.1016/j.aaf.2021.03.002
- Abdel Fattah AF et al. 2020. Egyptian J Aquatic Biology and Fisheries 24(5):539-560
- Khattab YAE, Abdel-Tawwab M, Ahmad MH. ISTA 6. https://cales.arizona.edu/azaqua/ista/ista6/ista6web/pdf/264.pdf
- Compassion in World Farming. The science driving change: Nile tilapia (review)
- Wambua DM et al. 2021. Aquaculture and Fisheries 6(6):593-600. doi 10.1016/j.aaf.2020.07.019
- Xie S et al. 2011. Aquaculture Nutrition 17. doi 10.1111/j.1365-2095.2010.00827.x
- Qiang J et al. 2014. J Thermal Biology 40:25-31. doi 10.1016/j.jtherbio.2013.12.003
- Abdel-Tawwab M, Wafeek M 2014. J Thermal Biology 45:157-162. doi 10.1016/j.jtherbio.2014.09.002
- Lei S, Li D 2000. Ying Yong Sheng Tai Xue Bao 11:618-620
- Azaza MS, Dhraief MN, Kraiem MM 2008. J Thermal Biology 33(2):98-105. doi 10.1016/j.jtherbio.2007.05.007
- Likongwe JS et al. 1996. Aquaculture 146:37-46
- FAO W5268E Annex 3 (bioenergetic model; assumes DO and ammonia do not limit growth). https://www.fao.org/4/w5268e/W5268E09.htm
