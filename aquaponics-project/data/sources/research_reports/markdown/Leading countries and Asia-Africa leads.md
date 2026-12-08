# Leading countries and Asia-Africa leads

Research report, 2026-12-08. Thread "Find what leading fish and farm countries add". Approval Batch 055.

Asked by Ajit (2026-12-08):
1. Check Asian and African countries for anything new or different in hydroponics, aquaponics or aquaculture, in local languages. Scope C (leads list) chosen first.
2. Then: "Do deep research and take a call whether these leads are really worth it and also double check which countries are famous for aquaculture, aquaponics and hydroponics ... why are they famous for it. Either in terms of production or research." Plan option A approved (verdicts, country profiles, candidate truths, one PR).

All truths from this report are candidates (`GLB_0001`-`GLB_0018` in `data/knowledge/atomic_facts/global_leads_facts.json`). Nothing here is a claim of fish safety, system safety, profit or viability. Prices found are context only, not model inputs.

## Method

- **Leads scan:** searches in Chinese, Japanese, Korean, Thai, Vietnamese, Indonesian, Bengali, Hindi, Tamil, Arabic, French, Swahili, Amharic and English. Amharic and Swahili gave few native-language results.
- **Lead verdicts:** full text read where possible (WebFetch; curl to tci-thaijo.org and jst.tnu.edu.vn was blocked by the proxy, WebFetch worked). 1-2 corroborating sources searched per lead.
- **Country profiles:** FAO SOFIA 2024 and 2026 newsroom pages for production ranks (the SOFIA openknowledge HTML failed to load). Peer-reviewed bibliometric reviews do not give per-country counts in their abstracts, so research activity uses an agent OpenAlex query, labelled as such.
- One Vietnamese news result had a script injection in its URL. It was not opened.

## Corrections to the first leads list

The quick scan read abstracts only. The full-text reads changed these points:

- **A1 (Thai water spinach):** published 2024, not 2022. No treatment difference was significant. No yield given.
- **A2 (Nigerian catfish):** the paper's stated density (0.25 g/L) and SGR (7.55 %/day) do not match its own data (about 2.5 g/L and 3.8 %/day, derived). The "29% / 75% more efficient" headline is not explained. Pumpkin yield is only in a figure that could not be read.
- **A3 (Vietnam four fish):** the species ran in separate runs and seasons, not side by side.
- **B1 (aquabioponics):** the crop was bok choy. No N balance. Plain aquaponics had the highest biomass, not aquabioponics.
- **B4 (wetlands):** "Tilley et al. 2014" is only a figure credit. The 99/95/84% removal claim has no traceable source.
- **B5:** the Arabic EKB paper is about the tilapia market, not water use.
- **C4 (Ethiopia):** the water was 24.6-25.7 °C, so it does not help UQ-021 (cool water).
- **C5 (Japan):** the "7x yield, 80% water" claim is a company claim and is not in the ministry report.

## Verdicts on the 19 leads

| # | Lead | Verdict | Why | Tier, confidence | Truths |
|---|---|---|---|---|---|
| A1 | Water spinach + tilapia (Thailand) | Maybe | Shows the crop grows in a 29-30 °C tilapia loop; no yield, no significant result | tier_1 weak, low | GLB_0008 |
| A2 | African catfish + fluted pumpkin (Nigeria) | **Worth it** | Best same-site test of Clarias in aquaponics vs RAS vs static; supports Clarias as a third fish | tier_1, medium | GLB_0001, 0002 |
| A3 | Four fish, flood-and-drain (Vietnam) | Maybe | Clarias, snakehead and tilapia growth plus vine-crop yields; confounded by season | tier_1 local, low | GLB_0003, 0007 |
| A4 | Bucket aquaponics, budikdamber (Indonesia) | Maybe, game only | Good starter-unit idea; measured DO 0.2-0.3 mg/L without aeration contradicts "no aerator needed" | tier_1 weak / tier_3, low | GLB_0015 |
| A5 | Azolla/Lemna-fed tilapia (Ghana) | Drop source, keep idea | News feature, company claims; FAO TP 531 carries the feed idea | tier_3, low | GLB_0016 (FAO) |
| A6 | Guppy + lettuce IoT (Korea) | Drop | n = 1 per system; adds nothing to the known pH penalty | tier_1 very weak, low | none |
| B1 | Aquabioponics (Indonesia) | **Worth it** | Three-way loop comparison with P and K partition; possible third loop type | tier_1, medium | GLB_0009, 0010 |
| B2 | Rice-fish (China) | Maybe, game and land-based only | Strong PNAS evidence; not a tank unit | tier_1, high | GLB_0013 |
| B3 | In-pond raceway, IPRS (China, USA, Egypt) | Maybe | Yield, FCR and N/P per kg exist; no energy per kg, no solids capture share | tier_1, medium | GLB_0014 |
| B4 | Constructed wetlands as filter (Africa) | Maybe, as a component swap | Real tier_1 data exists (Zachritz 2008); the news numbers are not traceable | tier_1, medium | GLB_0012 |
| B5 | Egypt integrated farms, water per kg | **Worth it** | 2.7-3.1 m³/kg fish benchmark for the water-use note | tier_2, medium | GLB_0011 |
| B6 | Artemia-tilapia salt-farm rotation (Bangladesh) | Drop for model, game idea | Brackish rotation, project income claims only | tier_2, low | none |
| B7 | Bangladesh IAA farm types (Nature Food 2023) | Maybe, market layer later | 721 farms, income by combination (US$1,249-4,379/ha/yr); context only | tier_1, medium | none now |
| C1 | Lapere 2010 techno-economics (South Africa) | Maybe | Outside check on the fish-loop finding; cost shares not extracted | tier_2, low | GLB_0018 |
| C2 | Three tilapia species in biofloc (South Africa) | Maybe, low | O. niloticus ADG 0.693 g/d vs 0.405 and 0.185 for two other species | tier_2, medium | none now |
| C3 | Tanzania mobile training units | Drop | No numbers | tier_3, low | none |
| C4 | Ethiopian theses | Maybe, low | High-pH case (9.3-9.5) with FCR 1.2; not cool water | tier_2, low | none now |
| C5 | Japan company (Akupon/AQUAMO) | Drop | No numbers; channel idea only | tier_3, low | none |
| C6 | Tamil Nadu TNAU / policy | Drop for now | Page not readable; subsidies are deferred | tier_2, - | none |

### Two species to consider adding

- **African catfish (*Clarias gariepinus*) as a third fish: recommended.** It breathes air: FAO AC182E says the adult takes "50% of its oxygen requirement from air". Three aquaponic trials agree on fast growth and FCR about 1.1 at 27-31 °C. Optimum 26-28 °C; avoid below 22 °C. This answers the power-cut DO problem better than tilapia. Gaps: no measured survival time in a power cut; legal or invasive status per market not checked; FAO AC182E author and year to verify.
- **Water spinach (*Ipomoea aquatica*) as the warm-water leaf crop: recommended.** PROSEA says growth is too slow to pay below 23 °C average, and the crop yields best in stable heat, which is the reverse of lettuce. Aquaponic yields: 3.56 kg/m² (Endut 2016) and about 2.6 kg/m² at 24 days (Tran 2023, derived). Gap: no N uptake per m² or per plant was found. Endut 2010 gives a feed-to-plant-area ratio of 15-42 g/m²/day for Clarias with water spinach (abstract only, not taken as a truth).

## Countries known for aquaculture, aquaponics and hydroponics

Production ranks: FAO SOFIA 2024 (data 2022): top 10 aquaculture producers were China, Indonesia, India, Viet Nam, Bangladesh, Philippines, Rep. Korea, Norway, Egypt and Chile, with 89.8% together. SOFIA 2026 (data 2024): world aquaculture 141 Mt including algae; China, Indonesia, India, Viet Nam and Bangladesh give 84%; India is second. Egypt has 62% of African aquaculture and Nigeria about 10% (FAO Africa, data 2022).

Research activity (agent OpenAlex query, 2026-12-08, "aquaponic|aquaponics" in title or abstract, 5,777 works; not a peer-reviewed count, inflated by national journals): Indonesia 887, USA 513, India 381, Malaysia 212, China 202, Germany 163, Brazil 161, Italy 133, Mexico 123, UK 116, Egypt 108, Netherlands 90. Faisal et al. 2025 (Aquaculture International 33:418, Scopus 2009-2024) say "USA and China lead".

| Country | Known for | Why | What it adds to our model | Value now |
|---|---|---|---|---|
| China | No. 1 aquaculture; co-leader in aquaponics research | Pond carp for centuries; rice-fish heritage site (Qingtian); state pond programmes (IPRS) | Rice-fish N partition (GLB_0013); crop-dependent N recovery in aquaponics (Hu et al. 2015, Bioresource Technology: tomato 41.3% vs pak choy 34.4%, 1.5-1.9% of N as N2O, to read) | Medium |
| Indonesia | No. 2 aquaculture; most aquaponics papers (OpenAlex) | Tilapia and catfish ponds; budikdamber and yumina-bumina home programmes | Low-cost unit designs (GLB_0015); aquabioponics (GLB_0009-0010) | Medium |
| India | No. 2 aquaculture (2024) | Carp polyculture; PMMSY scheme; ICAR-CIFA and CIFE | Test market; ICAR aquaponics trial data not yet found | Gap |
| Viet Nam | No. 4 | Pangasius and shrimp in the Mekong delta | Little for tank aquaponics | Low |
| Bangladesh | No. 5; WorldFish programmes | Pond, dike-crop and homestead systems | Farm-combination income (B7) for a later market layer | Low now |
| Norway | No. 8 (2022); salmon 1,552,887 t sold in 2024 | Cold fjords, licence system, Nofima, SINTEF | Method for O2/CO2 limits in intensive tanks (Thorarensen & Farrell 2011); salmon values do not transfer | Low |
| Egypt | No. 9 world; 62% of Africa; large tilapia producer | Nile Delta ponds, WorldFish Abbassa centre, hot climate | Water per kg (GLB_0011); hot-climate tilapia benchmarks (WorldFish, to read) | High |
| Chile | No. 10; marine salmon | Coastal net pens | Out of scope | Drop |
| Nigeria | About 10% of Africa | African catfish in tanks | Clarias aquaponics data (GLB_0001-0002) | Medium |
| Denmark | RAS practice and research | Strict nutrient discharge rules; DTU Aqua | Water and N/P discharge per tonne at 95% recirculation (GLB_0017) | High |
| Czechia, Hungary | Carp research | Pond carp tradition; FROV and MATE institutes | More common carp O2 and growth data (our weakest fish) | Medium, to search |
| USA | Aquaponics research leader; 81% of the Love 2015 commercial survey | UVI (Rakocy), SRAC extension, Johns Hopkins CLF | Already the backbone of our canon | Covered |
| Germany | Research (IGB Berlin) | Decoupled ASTAF-PRO (Kloas 2015) | Already in canon (Monsees, Kloas) | Covered |
| Netherlands | Greenhouse CEA: 10,152 ha glass (2023), 0.9 GJ/m² | Wageningen; Westland clusters | Test market; Energiemonitor and KWIN already in canon | Covered |
| Belgium | EU aquaponics research hub | COST Action FA1305; Inagro; ULiege | Goddek et al. 2019 open-access book as cross-check | Medium |
| Israel | Water reuse (about 90% of treated wastewater) and zero-discharge RAS | Water scarcity; Volcani, Hebrew University | Denitrification and sludge digestion terms (van Rijn 2013, Aquacultural Engineering 53:49-56) for an N-loss module | Medium |
| Australia | Commercial design practice | Lennard (Murray cod) | DWC vs NFT vs media bed lettuce comparison (Lennard & Leonard 2006) for component swaps | Medium |
| Japan | Plant factories: 191 artificial-light, 197 sunlight-type (Feb 2025, MAFF/JGHA) | Little farmland, Kozai group (Chiba) | Lighting energy per kg lettuce for an indoor option | Low-medium |
| Singapore | Food policy; "30 by 30" target revised down (2026) | High-cost CEA fell short | Caution case for go/no-go, no values | Low |
| UAE, Saudi Arabia | Desert CEA and brine aquaculture | ICBA integrated aqua-agriculture (tilapia in RO brine) | Saline reuse for hot dry sites | Low |
| Malaysia, Brazil | Research volume (212, 161) | Tropical tilapia trials | Endut 2016 (GLB_0005); more trials to find | Medium |
| Spain, Canada, Iceland | Marine or salmonid production | - | Little for tilapia/carp DWC | Drop |

## Recommended next steps (ranked)

1. **Add African catfish and water spinach** to the species catalog as a later "populate many species" step, using GLB_0001-0008. Needs Ajit's choice (Batch 055 C1, C2).
2. **Denmark DTU Aqua** values as a check on our water and N balance (GLB_0017).
3. **Egypt** water per kg (GLB_0011) into the Water Use Compared note as a pond-tank benchmark.
4. **Czech and Hungarian carp research** search for common carp O2 and growth.
5. **Israel (van Rijn 2013)** for a denitrification and sludge N-loss term.
6. **Australia (Lennard & Leonard 2006)** for DWC vs NFT component data.
7. **Aquabioponics** as a possible third loop type (game first).
8. **Constructed wetland** as a component swap, after the full Zachritz 2008 paper is read.

## Gaps

- Full texts not read: Zachritz 2008, Brown 2012, Lapere 2010 (proxy 403; Ajit could download it), Endut 2010, the WorldFish Egypt tilapia benchmark, Thorarensen & Farrell 2011, the TNAU page.
- Abdul-Rahman et al. 2011 (Egypt water productivity, 8.46 kg per m³) is cited second-hand only.
- No peer-reviewed per-country aquaponics publication count was readable.
- No measured Clarias survival time in a power cut. No water spinach N uptake per m².
- FAO AC182E author and year not confirmed.

## Sources

Lead sources (full citations are in each GLB truth):
- Oladimeji et al. 2020, Food Sci Nutr 8(5):2307-2315, doi:10.1002/fsn3.1512
- Tran Thi Bich Nhu et al. 2023, TNU J. Sci. Tech. 228(05):97-104, doi:10.34238/tnu-jst.7160
- Khwansakul 2024, J. Agric. Res. Ext. (Maejo) 41(1):52-64, doi:10.14456/jare-mju.2024.5
- Endut et al. 2016, Malaysian J. Applied Sciences 1(1):1-12
- Albani et al. 2023, Jurnal Akuakultur Indonesia 22(1):66-79, doi:10.19027/jai.22.1.66-79
- van der Heijden, Nasr-Alla, Kenawy 2012, Global Aquaculture Advocate; Sadek et al. 2023, WorldFish Program Report 2023-38
- Zachritz et al. 2008, Aquacultural Engineering 39(1):16-23; Li et al. 2022, Front. Mar. Sci. 9:1000703
- Xie et al. 2011, PNAS 108(50):E1381-E1387; Hu et al. 2016, Sci Rep 6:28728
- Brown, Boyd, Chappell 2012, JWAS; Fantini-Hoag et al. 2022, Aquaculture Reports 23:101065; Khalil & Nasr-Allah 2025, Aquaculture International 33:258
- Florentia et al. 2025, Jurnal Maiyah 4(1):9-21; Khodijah et al. 2022, Jurnal Kultivasi 21(1):105-112; Ngefak et al. 2025, Jurnal Akuatik 8(2):11-16
- Hasan & Chakrabarti 2009, FAO Fisheries and Aquaculture Technical Paper 531
- FAO AC182E, African catfish hatchery manual, ch. 3
- PROSEA 8 Vegetables (1993); FAO Ecocrop
- Lapere 2010, Stellenbosch MSc; Adeleke 2020, UKZN PhD
- Ignowski et al. 2023, Nature Food, doi:10.1038/s43016-023-00840-8
- Kim & Han 2021, J. Korea Contents Assoc. 21(4):424-434

Country sources:
- FAO SOFIA 2026 newsroom (2026-06-16); FAO SOFIA 2024 newsroom; FAO Africa newsroom 2024; Down To Earth (2026-06-19)
- Fiskeridirektoratet, Key figures from Norwegian aquaculture 2024
- Jokumsen & Svendsen 2010, DTU Aqua Report 219-2010
- Wageningen Economic Research, Energiemonitor glastuinbouw 2023 (report 2024-140); CBS 2024
- Love et al. 2015, Aquaculture (commercial aquaponics survey)
- Kloas et al. 2015, Aquaculture Environment Interactions 7:179-192
- Goddek et al. (eds.) 2019, Aquaponics Food Production Systems, Springer, doi:10.1007/978-3-030-15943-6
- van Rijn 2013, Aquacultural Engineering 53:49-56; US EPA 2023, EPA-822-S-23-001
- Lennard & Leonard 2006, Aquaculture International 14
- MAFF plant factory survey (Feb 2025); Singapore MSE oral reply (2026-01-13); ICBA IAAS project brief
- Faisal et al. 2025, Aquaculture International 33:418; Basumatary et al. 2023, Aquaculture International 31:1115-1141
- OpenAlex query (agent, 2026-12-08), not a peer-reviewed source

## Appendix: first leads list (scope C, abstract-level, 2026-12-08)

Kept for its links. The verdicts above replace its framing where they differ.

### A. New species (not in the repo)

| # | Lead | Country, language | What is new vs repo | Source | Tier | Lead value, reason |
|---|---|---|---|---|---|---|
| A1 | Water spinach (*Ipomoea aquatica*) with Nile tilapia, 1-4 plants per cup, 120 L tank | Thailand, Thai | Fast leafy crop for warm water, where lettuce fails. Repo has no water spinach truth. Abstract: 2 plants/cup best plant growth, 4/cup best fish gain, FCR 1.25 | [MJU journal 2022](https://li01.tci-thaijo.org/index.php/MJUJN/article/view/254688) | tier_1 (Thai journal, small trial) | High. Warm-water crop that fits the lettuce-in-heat problem |
| A2 | African catfish (*Clarias gariepinus*) with fluted pumpkin (*Telfairia occidentalis*) | Nigeria, English | Air-breathing fish, tolerant of low DO; local leafy crop. Abstract: fish output 29% better than RAS, 75% better than static; crop yield ~5x irrigated soil | [Oladimeji et al. 2020, Food Sci Nutr 8(5)](https://datad.aau.org/items/327f128d-7791-4f44-90a6-0d3cc07313a2) | tier_1 | High. Catfish is a strong second fish for power-cut risk |
| A3 | Four fish compared in flood-and-drain: *Clarias* 218 g, *Channa striata* (snakehead) 85 g, tilapia 73 g, *M. armatus* 30 g; survival >87% | Vietnam, Vietnamese | Snakehead and catfish growth side by side with tilapia; vine crops (gourd, cucumber) | [Bac Lieu Univ., TNU J. Sci. Tech. 2023](https://jst.tnu.edu.vn/jst/article/view/7160) | tier_1 (local journal) | Medium. Same-system comparison; trial length not read yet |
| A4 | Bucket aquaponics (budikdamber): 80 L bucket, 60-70 catfish (lele), kangkung on top | Indonesia, Indonesian | Smallest low-cost unit type; very high fish density with an air-breathing fish | [detik.com 2020](https://finance.detik.com/berita-ekonomi-bisnis/d-5135046/budi-daya-ikan-dalam-ember-cara-unik-urban-farming); [UPN Jatim report](https://repository.upnjatim.ac.id/43110/1/Aplikasi%20Akuaponik%20dan%20Budikdamber%20dalam%20Penerapan%20Teknologi_.pdf); [Unpad journal](https://journals.unpad.ac.id/kultivasi/article/download/37436/17569) | tier_3 (news) + tier_2 | Medium. Good game unit and starter-unit floor; no-aeration claim needs checking |
| A5 | Akosombo strain Nile tilapia fed on Azolla, Lemna and algae; algae water sold as fertiliser (~US$0.10/L) | Ghana, French | Feed from plants grown on site; a by-product channel. Repo has duckweed only in growth notes | [The Fish Site FR, 2021](https://thefishsite.com/fr/articles/au-ghana-une-aquaponie-qui-nourrit-les-poissons-et-fertilise-les-cultures) | tier_3 | Medium. Feed-cost lever; price is one company's claim |
| A6 | Guppy + lettuce home unit with IoT sensors; lettuce 77% of hydroponic growth, pH 7.9 vs 7.2 | South Korea, Korean | Ornamental fish; repeats our known pH penalty | [Kim & Han 2021, J. Korea Contents Assoc. 21(4)](https://koreascience.kr/article/JAKO202116047314092.pdf) | tier_1 (weak design) | Low. Confirms GM_0001 direction; no new value |

### B. New methods or system types

| # | Lead | Country, language | What is new vs repo | Source | Tier | Lead value, reason |
|---|---|---|---|---|---|---|
| B1 | Aquabioponics: aquaponics + biofloc at half the carbon dose, tilapia, 500 L, 60 days, with mineral balance | Indonesia, Indonesian | A third loop type between coupled and biofloc. Repo has biofloc only in fish facts | [Albani et al. 2023, Jurnal Akuakultur Indonesia 22(1)](https://journal.ipb.ac.id/jai/article/view/45273) | tier_1 | High. Mineral balance data fits our N/P model; results need full text |
| B2 | Rice-fish (稻渔综合种养): high-density fish ponds that irrigate ~100 mu rice; carp species | China, Chinese | Pond-to-field loop; fish water as rice fertiliser. Repo has no rice-fish | [Sci-Tech Daily 2025](https://www.stdaily.com/web/gdxw/2025-10/24/content_420864.html) (tier_3); [review, Modern Agric. Research 2025](https://search.napstic.cn/literature/periodical/010ncsykjxx202502003) (tier_1, no numbers seen); [China policy PDF 2025](https://www.gov.cn/zhengce/zhengceku/202507/P020250721401256847682.pdf) | tier_1-3 | Medium. Outside the tank unit; useful for game and land-based markets |
| B3 | In-pond raceway (IPRS, 池塘工程化循环水): fish in a raceway inside a pond, no water exchange; plus floating plant beds (浮床) for pond waste water | China, Chinese | Cheap RAS alternative for ponds; floating beds = aquaponics on a pond | [USSEC page](https://ussec.org/?p=8461) (tier_3); [CN110741998A patent](https://patents.google.com/patent/CN110741998A/en); [Ocean Univ. China 2023](https://html.rhhz.net/ZGHYDXXBZRKXB/html/33aa20bf-200b-49a6-bad3-f8a6b40c92a8.htm) | tier_1-3 | Medium. Needs yield and energy numbers from the journal paper |
| B4 | Constructed wetlands (tidal-flow "ReCip") instead of RAS filters: BOD -99%, TN -95%, TP -84% in a tilapia pilot | Africa (Nigeria focus), French | Low-energy filter option. Repo has wetlands only in the equipment list | [The Fish Site FR, 2021](https://thefishsite.com/fr/articles/afrique-les-ecotechnologies-peuvent-elles-remplacer-les-ras-a-moindre-cout); cites Tilley et al. 2014 | tier_3 (cites tier_1) | Medium. Component swap candidate; read Tilley 2014 first |
| B5 | Integrated aquaculture-agriculture (IAA) in desert: tilapia effluent irrigates crops and trees; 2.7-3.1 m3 water per kg fish | Egypt, English (+ Arabic papers on [EKB](https://journals.ekb.eg/article_111718_e84152eed5f5e2fa6cf989ca52610754.pdf)) | Water reuse per kg, a direct comparison for our water-use metric | [van der Heijden et al. 2012, Global Aquaculture Advocate](https://www.globalseafood.org/advocate/water-use-at-integrated-aquaculture-agriculture-farms/); [CGIAR report](https://cgspace.cgiar.org/server/api/core/bitstreams/66759bec-5816-4df6-af95-1c4252f2490b/content) | tier_2 | High. Gives a pond benchmark for Water Use per kg |
| B6 | Salt-farm rotation: Artemia in dry season, GIFT tilapia in rainy season, vegetables on dikes; income +45-83% | Bangladesh, English | Seasonal species rotation on one site | [FAO sustainable aquaculture case study](https://www.fao.org/guidelines-sustainable-aquaculture/case-studies/bangladesh/en) | tier_2 | Low for the tank unit; idea for seasons in the game |
| B7 | IAA farm types: 721 farms; best combination US$4,379/ha/yr, fish + paddy US$1,249 | Bangladesh, English | Farm-level income range by combination | [Nature Food 2023 (news summary)](https://www.tbsnews.net/node/698270) | tier_1 paper, tier_3 summary | Low now. Market-layer reference later |

### C. Economics and practice evidence

| # | Lead | Country | What is new vs repo | Source | Tier | Lead value, reason |
|---|---|---|---|---|---|---|
| C1 | Techno-economic study of small aquaponics farms: most case farms not viable; well-run system could be | South Africa | A second outside check on our fish-loop finding (UE_0010) | [Lapere 2010, Stellenbosch MSc](https://scholar.sun.ac.za/items/1457c124-08b4-4025-bb06-93fc80521ceb); also [UKZN thesis](https://researchspace.ukzn.ac.za/bitstreams/5b656e90-5a60-4c6e-8830-efaf33134eba/download) | tier_2 | Medium. Full PDF may have cost shares; 2010 prices |
| C2 | Tilapia strains compared in biofloc (South Africa) | South Africa | Strain choice as an input | [Stellenbosch thesis](https://scholar.sun.ac.za:443/handle/10019.1/98040) | tier_2 | Low-medium |
| C3 | Mobile aquaponics training units, tilapia and catfish, fish 250-500 g in ~6 months | Tanzania, English/Swahili | Extension practice; no numbers on cost | [Daily News TZ, 2026-09-02](https://dailynews.co.tz/aquaponics-tech-boosts-food-security-family-income-nutrition-through-fish-and-vegetable-farming/) | tier_3 | Low |
| C4 | Ethiopian theses on tilapia aquaponics (Hawassa, Addis Ababa Univ.) | Ethiopia, English (no Amharic hits) | Cool highland water data, may help UQ-021 | [Hawassa ETD](https://etd.hu.edu.et/handle/123456789/748); [AAU ETD](https://etd.aau.edu.et/bitstreams/f6b84d98-c70d-4249-84dd-777dbd07251f/download) | tier_2 | Medium. Not read yet |
| C5 | Japanese commercial aquaponics (Akupon/AQUAMO): academy, own farm, salad shop channel | Japan, Japanese | Direct-to-consumer channel; no numbers | [Env. Ministry report](https://www.env.go.jp/policy/keizai_portal/B_industry/frontrunner/reports/r3engine09_aquaponics.pdf); [mynavi 2025](https://agri.mynavi.jp/prtimes/2025_12_23_434061/) | tier_3 | Low. "7x yield, 80% water" is a company claim |
| C6 | Tamil Nadu integrated fish farming guides (TNAU Agritech, Tamil) and state fisheries policy notes | India, Tamil | Local practice and subsidy context | [TNAU Agritech](https://agritech.tnau.ac.in/ta/fisheries/fish_ifs_ta.html); [TN fisheries policy note](https://financedept.tn.gov.in/en/my-documents/2020/07/7_fisheries_e_pn_2023_24.pdf) | tier_2 | Low now. Subsidies are deferred |

