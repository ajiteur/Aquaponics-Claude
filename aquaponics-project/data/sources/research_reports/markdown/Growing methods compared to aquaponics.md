# Growing methods compared to aquaponics

Research report, 2026-12-02. Asked by Ajit: "Is there a newer and more efficient way of growing than aquaponics?" Section 3.9 (the "pH swing" setup) was added the same day at Ajit's request.

Status: evidence review. Numbers here come from the sources named next to them. Where a source gives no number, the cell says so; nothing is filled in by the reviewer. Cost comparisons are **not** given as cost per kg, because no source found prices the methods side by side on one basis. Candidate truths from this report are `GM_0001` to `GM_0014` in `data/knowledge/atomic_facts/growing_methods_facts.json`, all pending Ajit's review.

## 1. Short answer

No method found is clearly "newer and more efficient" than aquaponics on every count. Each one wins on one axis and loses on another:

- **Plain hydroponics (no fish)** is the strongest challenger. Peer-reviewed results put aquaponic yields on average a little below hydroponics unless the aquaponic water is topped up with nutrients (Ayipio et al. 2019). Extension economics say the fish part of aquaponics usually loses money and the plants carry the profit (Engle, SRAC 5006). So the honest baseline for every aquaponics build is the same build without fish, buying fertiliser instead.
- **Decoupled (multi-loop) aquaponics** fixes aquaponics' biggest technical weakness, the one-pH-for-all compromise, at the price of more equipment, space and skill (Kloas et al. 2015; NMSU H-173).
- **Vertical farms / plant factories** use the most purchased energy per kg of lettuce of any option studied (Graamans et al. 2018), and most of the large, well-funded ones failed or went bankrupt in 2023-2025. Not a fit for a cost-first project.
- **Aeroponics** has no consistent yield advantage: it won for arugula and lost for lettuce and strawberry in recent controlled comparisons.
- **Substrate (soilless media with drip)** beat every water-culture system for strawberry by a wide margin. It matters later, when fruiting crops are added.
- **A pH swing inside one loop** (CO2 lowers pH for the plants, a stripper raises it again before the fish) is chemically sound and borrows no net acid, but no aquaponics trial of it was found. It needs about 90% CO2 removal before the fish, which is more than one standard stripper pass, and it slows nitrification in the plant zone. A research candidate, not a design yet (section 3.9).
- **Insect feed (black soldier fly larvae)** is not a growing method but a cost lever on the fish side: small trials replaced 50-75% of feed or fishmeal without measurable growth loss.

**Verdict:** keep aquaponics as the project's direction, but stop treating it as the only configuration. Add two alternative configurations to the model: (1) the same unit with no fish (hydroponic baseline), and (2) decoupled aquaponics. Add BSF feed as a candidate feed swap. Do not model vertical farms or aeroponics now. Details and reasons in section 5.

## 2. Methods compared

| Method | What it is | Maturity |
|---|---|---|
| Coupled aquaponics (current model) | Fish and plants share one water loop; fish waste feeds plants | Commercial, but few profitable farms (31% of surveyed respondents profitable in the prior 12 months, Love et al. 2015) |
| Decoupled / multi-loop aquaponics | Fish loop (RAS) sends water one way to a separate plant loop, each held at its own pH and nutrient level | Research prototypes and a few commercial sites; "none at the commercial scale" compared side by side (NMSU H-173, 2019) |
| Hydroponics (NFT, DWC/raft, substrate) | Plants in water or inert media fed with mineral fertiliser | Mature, worldwide commercial use |
| Aeroponics | Roots hang in air and are misted | Niche commercial; mostly propagation and some leafy greens |
| Vertical farm / plant factory | Stacked hydroponics indoors under LED light, fully climate-controlled | Commercial since about 2015; sector shake-out 2023-2025 |
| Bioponics / organic hydroponics | Hydroponics fed with organic inputs (digestate, compost tea, bokashi) instead of mineral salts | Research and niche; not assessed with numbers here (gap) |
| Soil polyhouse (protected soil cultivation) | Crops in soil under a naturally ventilated polyhouse with drip | Mature in India; the "do nothing new" benchmark |
| Insect-integrated (BSF larvae as fish feed) | Larvae grown on waste, fed to fish | Feed trials; few integrated farms |

## 3. Evidence by method

### 3.1 Aquaponics vs hydroponics: yield

- **Ayipio, Wells, McQuilling & Wilson 2019**, Sustainability 11(22):6511, DOI 10.3390/su11226511. Meta-analysis, 50 effect sizes from 22 studies. Tier 1 (peer-reviewed).
  - "Although crop yield in AP was lower than conventional cHP, the difference was not statistically significant." Overall log response ratio −0.19 (95% CI −0.43 to −0.067). Back-transformed by the reviewer, not the paper: about 17% lower (range about 6% to 35% lower).
  - "Nutrient supplementation, particularly, led to on average higher crop yield in AP relative to cHP." Supplementation explained 29.4% of the heterogeneity. 13 of 22 studies did not supplement.
  - "Lettuce gave a better performance in AP systems than cHP systems compared to the other crops." No basil-specific effect size was found in the part read.
  - Coupled or decoupled made no visible difference, but only one study was decoupled.
  - Caveats: unweighted analysis, heterogeneity I² = 100%. The paper itself says to draw conclusions "with caution". The CI excluding zero sits oddly with "not significant"; recorded as found.
- **Kloas et al. 2015**, Aquaculture Environment Interactions 7:179-192, DOI 10.3354/aei00146 (abstract read). Tier 1. Decoupled tilapia + tomato: "Tilapia productivity was similar to single RAS", and tomato production "indicated the potential for similar efficiency to conventional hydroponics." No numbers in the abstract.

**Read-across to the model:** the basil raft yield in the model is anchored to UVI, an unsupplemented coupled system that was itself tuned over decades. The meta-analysis says a typical aquaponic system without supplementation gives a little less than hydroponics, and that iron/potassium top-ups close the gap. The model already doses base (KOH) for pH; it does not yet model micronutrient supplementation.

### 3.2 Aquaponics vs hydroponics: economics

- **Engle, "Economics of Aquaponics", SRAC 5006** (Southern Regional Aquaculture Center, 2015; already in canon as UE_0010). Tier 1 (extension).
  - "Considering only profitability, the hydroponic production of vegetables and other plants may be more profitable than the aquaponics production of fish."
  - "The fish portion of aquaponic systems tends to be a net loss, with profits primarily from the vegetable portion."
  - Labour: "Tokunaga et al. (2015) estimated that labor costs were 46 percent of total operating costs." Fixed costs 8-13% in the studies cited.
  - "No clear conclusions can yet be reached as to the overall economic feasibility of aquaponics in the U.S." Profitable cases are in places where fresh produce is very expensive (Virgin Islands, Hawaii).
- **Love et al. 2015**, Aquaculture (international survey, 257 respondents). Tier 1 paper, read through The Fish Site summary (Tier 3 secondary); its profit factors are already in canon as UE_0009. "Thirty-one percent of respondents reported that their operation was profitable in the previous 12 months." Selling non-food products and services (training, supplies, tours) doubled the chance of profit; sales of at least $5,000 tripled it.
- **Greenfeld et al. 2019**, Reviews in Aquaculture 11(3):848-862, DOI 10.1111/raq.12269 (abstract read). Tier 1. Found "contradicting views of current profitability"; agreed points: larger systems do better, profit is sensitive to retail price. No head-to-head numbers against hydroponics in the abstract.

**Read-across to the model:** these match the project's own scenario estimates (Location Factors, 2026-12-02): basil carries the cost, the fish side adds feed, aeration and oxygen work. The model cannot yet say how much cheaper the same basil would be without fish, because it has no hydroponic configuration.

### 3.3 Decoupled (multi-loop) aquaponics

- **NMSU Guide H-173, Sallenave & Shultz 2019**, "Decoupled Aquaponics: A Comparison to Single-loop Aquaponics". Tier 1 (extension).
  - Single-loop water is a compromise: holding optimal water quality for fish, bacteria and plants at once "is not possible".
  - Cites Kloas et al. 2015 for "fruit yield was 36% higher in decoupled aquaponics, whereas fish production was comparable". The 36% was not found in the Kloas abstract, so it is recorded as NMSU's citation only.
  - Advantages: separate pH and nutrients, one loop can be shut down or disinfected without the other (helps food-safety audits), cold-water fish can be paired with warm-water crops, failure of one part does not take down both.
  - Disadvantages: "more complex systems that require greater capital investment, space, technical expertise, and management"; nutrient salts add cost. For small scale, "single-loop systems are probably easier to handle and more appropriate and economically feasible." No dollar figures.
- **Monsees, Kloas & Wuertz 2017**, PLoS ONE 12:e0183056 ("Decoupled systems on trial"). Could not be read (bot check on PMC). Gap.

**Read-across:** decoupling directly answers two open project problems: pH give-back (UQ-019) and warm-water lettuce. In a decoupled unit, plants run at their own pH while the fish loop is held at the fish's own range, so base dosing and the pH compromise change. The cost is a second sump, pump, dosing and more labour, none priced yet.

### 3.4 Vertical farms and plant factories

- **Graamans, Baeza, van den Dobbelsteen, Tsafaras et al. 2018**, Agricultural Systems 160:31-43, DOI 10.1016/j.agsy.2017.11.003 (abstract read). Tier 1. Modelled purchased energy per kg **dry** lettuce: plant factory 247 kWhe; greenhouses 70 (Netherlands), 111 (UAE), 182 and 211 (Sweden, with and without lights). Plant factories use water, CO2 and land more efficiently. The TU Delft project page adds that vertical farms in three case studies used water 28-95% more efficiently than greenhouses.
- **Sector outcomes** (Tier 3 news, corroborated across three outlets: AgFunderNews 13 Feb 2025, TechCrunch 24 Mar 2025, Ambrook/Offrange 12 Nov 2023):
  - Bowery Farming ceased operations in November 2024 after raising more than $700 million (AgFunder: $938 million).
  - Plenty filed for bankruptcy on 24 March 2025 after raising nearly $1 billion.
  - Infarm went insolvent in its main European markets in 2023 (about $600 million raised); its assets were bought for just over €40 million.
  - AeroFarms filed for Chapter 11 in June 2023 and emerged in September 2023 with one farm. AppHarvest (large greenhouses, not vertical) filed in 2023.
  - Stated causes: "rising energy prices and interest rates", unsustainable expenses, slow ramp-up, and plant disease ("pathogens, pathogens, pathogens", a former Bowery employee).
  - Survivors in early 2025 (80 Acres, GoodLeaf, GrowUp) tend to have cheap or own power (GrowUp runs on a co-located bioenergy plant) or a niche.

**Read-across:** for a cost-first project, the light bill is the deal-breaker. The project's own Netherlands result already shows lit basil (€17-30/kg counted cost, scenario estimate) still above the €7-9 price band. A plant factory replaces all sunlight with electricity. Not a fit now.

### 3.5 Aeroponics, NFT, DWC, substrate

- **HortScience 60(4):601, 2025**, "Arugula and Lettuce Responses to Greenhouse Hydroponic Systems" (University of Georgia; authors and DOI not captured). Tier 1.
  - "Arugula is optimally grown in aeroponics, and lettuce is optimally grown in DWC or NFT."
  - Lettuce fresh biomass was 30% higher in DWC than in a vertical tower; arugula fresh biomass 48% higher in the recirculating systems than DWC.
  - The DWC energy penalty came from a 200 W air pump running continuously, against 36-48 W pumps for the others.
- **Hutchinson et al. 2025**, Frontiers in Plant Science 16:1469430, DOI 10.3389/fpls.2025.1469430. Tier 1. Strawberry: "the substrate system resulted in a 144% increase in yield compared to the three water culture systems"; aeroponics was not different from NFT or vertical tower.

**Read-across:** aeroponics is crop-specific and adds mist-nozzle and pump-failure risk with no consistent yield gain. The project already models DWC raft and NFT (NFT at 0.83-0.95 of raft yield). Substrate (media bed or drip) becomes relevant when fruiting crops are added.

### 3.6 Soil polyhouse benchmark (India)

- **Meena et al. 2022**, Journal of Applied Horticulture 24(2):190-194, DOI 10.37855/jah.2022.v24i02.35. Tier 2 (ICAR authors, regional journal). Naturally ventilated polyhouse with saline drip irrigation, Karnal (Haryana), capsicum, green chilli and tomato, 2015-2018. Polyhouse with drip ₹4,71,563 for 300 m²; benefit-cost ratio 1.41 at actual production (1.55 best case), 12% discount rate, 10-year life.
- **Khan et al. 2023**, Indian Horticulture (ICAR magazine): an illustrative NFT lettuce budget (capex ₹18.9-20 lakh for 5,000 sq ft, ₹80,000 per monthly cycle, 2,200 kg saleable). It is a worked example with no field data, so it is **not** used as evidence; listed only so it is not mistaken for a measured result later.

**Read-across:** a plain soil polyhouse is the cheapest way into protected cropping in India, and it is where a buyer's price is set. It is a useful sanity benchmark for India builds, not a replacement for a recirculating system (it uses more water and land).

### 3.7 Insect feed (black soldier fly larvae) for tilapia

- **Munguti et al. 2024**, Sustainable Agriculture Research 13(1):40, DOI 10.5539/sar.v13n1p40. Tier 2. Cages in Kenya, 26 weeks: replacing 25%, 50% or 75% of fishmeal protein with BSF larvae meal gave "no significant differences in growth performance" (final weight 72.0 g control, 77.1 / 77.0 / 70.1 g). No cost numbers.
- **Safrana et al. 2025**, Egyptian Journal of Aquatic Biology & Fisheries 29(5):191-206. Tier 2/3 (small trial, 8 tanks, 42 days). BSF meal replaced up to 75% of a commercial feed with no significant growth or FCR difference; 100% replacement cut growth. Calculated feed cost (Sri Lanka): commercial feed LKR 600/kg, BSF meal LKR 400/kg, so 75% substitution saves LKR 150/kg of feed.

**Read-across:** feed is the largest running cost on the fish side. A BSF swap is a feed-price change, not a new growing method, and fits the configurator's swap system. It needs a local BSF meal price per market before it can be costed; none is recorded.

### 3.8 Bioponics / organic hydroponics

Not assessed with numbers in this pass. Searches found trials (bokashi and digestate-fed hydroponics), but none was read in full. Gap.

### 3.9 pH swing inside one loop (Ajit's idea, added 2026-12-02)

**The idea.** One water loop, three zones: water leaves the fish at about pH 7.5; CO2 is dissolved into it (or it passes an acid-releasing bed) to bring it to about 6.5 for the plants; on the way back it passes a CO2 stripper (degasser) and a shell or limestone bed to return to about 7.5 before the fish. Ajit asked whether a growth bed could change the pH; this is the version that could give each organism its own pH without splitting the loop.

**Has it been tried?** No aquaponics trial or design of a full swing was found in this pass. Each piece is established on its own:

- **CO2 sets pH at a given alkalinity, and stripping reverses it without using up alkalinity.** RAS course material: "no alkalinity is lost or gained across a device that only removes CO2"; at 100 mg/L alkalinity, equilibrium CO2 is about 70 mg/L at pH 6.5, 20 at pH 7.0 and 3 at pH 8.0 (Watten, Timmons, Vinci, Summerfelt & Piedrahita, ISTA7 RAS short course; Tier 2; already canon as OWQ_0022). So the acid in the swing is borrowed, not consumed: the same CO2 that lowers the pH leaves again in the stripper.
- **Strippers remove only part of the CO2 per pass.** Degassers "are designed/operated in the range of 40% - 78% efficiency", and gas-to-liquid ratios above 5 add little removal; each gram of CO2 removed at GLR 5 costs about 26.0 kJ of heat, 91% of it as evaporation (Karimi, Eding, Aarnink, Groot Koerkamp & Verreth 2020, Aquacultural Engineering 88:102042, DOI 10.1016/j.aquaeng.2019.102042; Tier 1). The course example removes 66% in a 1 m packed tower at G:L 10. Removal falls from about 60% to about 20% when the stripping air holds 5,000 rather than 1,000 ppm CO2 (OWQ_0022).
- **The pH compromise is real.** Texas A&M extension (Masabni & Sink, EHT-147, 2020; Tier 1): plants "prefer a pH less than 6.5", tilapia grow best at 7-8, nitrifiers have their optimum at about 7.0-8.0 and are inhibited at 6.0, so "a system pH of 7 is a compromise". The same guide keeps dissolved CO2 below 20 ppm for fish and says limestone or crushed coral buffers pH against acidification. It does not mention running different pH in different parts of a system.
- **Root-zone carbon can help plants a little.** Dissolved bicarbonate at 1-5 mM raised hydroponic lettuce biomass by about 10% at pH 6.4, and root-zone CO2 at 1,500 ppm raised aeroponic lettuce shoot dry weight by about 20% (Leibar-Porcel, McAinsh & Dodd 2020, Acta Horticulturae 1273:93-100, DOI 10.17660/ActaHortic.2020.1273.13; Tier 2). pH there was held with HCl and NaOH, not with CO2.
- **Hydroponics does not use CO2 for pH control in the sources read.** NASA's recirculating soybean system used nitric acid (Mackowiak et al. 1990), and the Lancaster study used HCl. No source on CO2 as a pH-control method for nutrient solutions was found.

**What the numbers say (derived with the project's own carbonate model, `src/ph_buffer.py`, 26 °C, 100 mg/L alkalinity; arithmetic, not evidence):**

| Step | Dissolved CO2 | pH |
|---|---|---|
| Fish water | 6.2 mg/L | 7.5 |
| After CO2 dosing for the plants | 61.8 mg/L (add about 56 g CO2 per m³ passed) | 6.5 |
| After one stripper pass at 66% | 21 mg/L | about 7.0 |
| After two passes at 66% | 7.1 mg/L | about 7.4 |

So getting back to 7.5 needs about 90% CO2 removal, which is above the 40-78% that one degasser delivers. One pass leaves about 21 mg/L at the fish, above the 20 ppm extension limit and in the range where a peer-reviewed study saw tilapia metabolism fall (PHB_0012). At Karimi's 26 kJ per g, stripping 56 g per m³ releases about 1.5 MJ (about 0.4 kWh) of heat per m³ of water passed, mostly as evaporation.

**Feasibility, costs and risks:**

- *Chemistry:* sound. The pH change is reversible and uses no net acid or base, unlike dosing acid then base.
- *It does not remove the base demand.* Nitrification still consumes about 7 g alkalinity per g N (PHB_0001), so base or a shell bed is still needed; the swing only lets the plant zone sit lower than the fish zone.
- *Nitrification moves.* The model counts the raft surface as nitrification capacity. At pH 6-6.5 nitrification runs several times slower (NITR_0004, PHB_0006), so a swing system needs its biofilter on the fish side, at high pH. That is a design change, not a tweak.
- *Fish exposure if the stripper fails.* A blower stop would send CO2-rich water to the fish within one pass. It needs a CO2 or pH interlock that cuts the CO2 feed. (Described as a design need, not a safety claim.)
- *Costs not priced:* CO2 gas (bottled, or from a greenhouse burner in the Netherlands), a second packed column or a taller one, blower power, and extra heat loss in a heated greenhouse. In a Dutch greenhouse the stripped CO2 could feed the crop's air enrichment, but enriched air strips worse (60% to 20%), so the stripper would need outside air.
- *Shell or limestone bed:* confirmed as a buffer (TAMU). A bed placed in the CO2-rich low-pH leg should dissolve faster than one at fish pH, which would turn the swing into a passive alkalinity source; no dissolution rate was found in this pass, so this is untested reasoning.
- *Acid-releasing bed instead of CO2:* no source found.

**Against decoupled aquaponics:** decoupling gets the same pH split with a one-way valve and no stripping, but it has to buy fertiliser for the plant loop and discharge or treat that loop's water. The swing keeps one closed loop and no fertiliser, at the price of CO2 handling and an extra stripper.

**Verdict for the swing:** a candidate configuration for research, behind the hydroponic baseline and decoupling. It can be screened cheaply in the model because the carbonate pH model already exists; the first step would be a report-only calculation (CO2 dose, stripper passes and heat per m³ for a site), with the nitrification capacity moved to the fish side.

## 4. Comparison table

Ratings are the reviewer's reading of the sources above, not measurements. "—" means no source found in this pass.

| Method | Yield vs hydroponics | Purchased energy | Water | Capex | Complexity | Fish revenue | Maturity | Key source |
|---|---|---|---|---|---|---|---|---|
| Coupled aquaponics | Lower on average (≈17%, wide CI) unless supplemented; lettuce does relatively well | Pumps + aeration for fish and bacteria | Very low exchange (model: 1.5%/day) | Fish tanks, filters, aeration on top of the grow unit | High: one pH for three organisms | Yes, but usually a net loss | Commercial, few profitable | Ayipio 2019; SRAC 5006; Love 2015 |
| Decoupled aquaponics | Similar to hydroponics (tomato), fish similar to RAS | Above coupled (two loops, extra pumps) | Very low; Kloas recovers transpired water | Highest of the aquaponic options | Highest | Yes | Prototypes | Kloas 2015; NMSU H-173 |
| Hydroponics, greenhouse | Reference (1.0) | Lowest of the controlled options (NL greenhouse 70 kWhe/kg DW lettuce) | Low | Lower than aquaponics (no fish side) | Medium | No | Mature | Graamans 2018; SRAC 5006 |
| Aeroponics | Crop-dependent: best for arugula, not for lettuce or strawberry | Lower pump power than DWC in one trial | Best water use for arugula | — | High (nozzles, no water buffer) | No | Niche | HortScience 2025; Hutchinson 2025 |
| Vertical farm | High per m² of floor | Highest (247 kWhe/kg DW lettuce) | Best (28-95% better than greenhouses) | Very high | Very high | No | Sector failures 2023-25 | Graamans 2018; AgFunder 2025 |
| Substrate (drip) | +144% vs water culture for strawberry | Lowest pump hours | Higher ET per plant | — | Medium | No | Mature | Hutchinson 2025 |
| Soil polyhouse (India) | — | Very low (no heating) | Highest of these | ₹1,572/m² (300 m² incl. drip) | Low | No | Mature | Meena 2022 |
| pH swing (one loop, CO2 down, strip up) | Plant zone at its own pH; small root-zone carbon gain possible | CO2 supply + stripper blower; about 0.4 kWh heat per m³ stripped (derived) | Closed loop, but more evaporation in the stripper | Second stripper, CO2 dosing, interlock | High | Yes | Untested as a whole | Watten (OWQ_0022); Karimi 2020; TAMU EHT-147 |
| BSF feed swap | n/a (fish side) | — | — | Larvae unit if grown on site | Medium | Lowers feed cost | Trials | Munguti 2024; Safrana 2025 |

## 5. Verdict and what it means for the project

1. **No change of direction.** Nothing in the evidence shows a method that beats aquaponics on cost, energy, water and risk together. The best-funded "newer" method, the vertical farm, failed commercially at scale, mainly on energy and capital cost.
2. **Add a hydroponic baseline configuration.** The same unit, same crop, no fish, mineral fertiliser bought instead of fish feed. Every aquaponics result should be shown beside it. This is the single most useful addition: it tells Ajit whether the fish loop pays for itself in a given market, which the published economics say it often does not. It reuses the existing raft/NFT, climate, lighting and labour parts; it needs a fertiliser price per market (missing today).
3. **Add decoupled aquaponics as a second configuration.** It removes the pH compromise (UQ-019) and lets warm-water fish run beside cooler plant water. It needs prices for the extra sump, pump and nutrient dosing (missing today).
4. **Keep the pH swing as a research candidate** behind decoupling: screen it report-only with the existing carbonate model before any design work.
5. **Add BSF meal as a candidate feed swap** in the catalog once a local price per market is found.
6. **Do not model vertical farms or aeroponics now.** Revisit vertical farming only if a market has very cheap or own power. Both stay available as later configurator parts for the game path, where showing why they fail is itself useful.
7. **For the game path:** the alternatives make good player choices because each has a clear trade-off (energy vs water vs capex vs risk), which suits a parts-and-trade-offs configurator.

None of this is a claim of profitability, viability or safety. It is an evidence review for model design.

## 6. Gaps

- No source prices the methods on one cost-per-kg basis; the model has to do that from parts.
- Fertiliser (hydroponic nutrient) price per market: not recorded.
- Decoupled-system extra equipment and labour: no numbers found.
- Monsees et al. 2017 (decoupled trial) and both PMC BSF reviews could not be read (bot check).
- Bioponics / organic hydroponics yields: not assessed.
- BSF meal price in India or the Netherlands: not recorded.
- Basil-specific aquaponics vs hydroponics effect size: not found.
- pH swing: no aquaponics trial; no CO2 price; no dissolution rate for shells at pH 6.5; no source on CO2 as a pH-control method for nutrient solutions.

## 7. Sources

| Source | Tier | What was read |
|---|---|---|
| Ayipio et al. 2019, Sustainability 11(22):6511, https://www.mdpi.com/2071-1050/11/22/6511 | 1 | Full text (first ~40%) |
| Engle, SRAC 5006 Economics of Aquaponics, https://pods.okstate.edu/fact-sheets/SRAC-5006pod.pdf | 1 | Full |
| Love et al. 2015, Aquaculture, via https://clf.jhsph.edu/publications/commercial-aquaponics-production-and-profitability-findings-international-survey and https://thefishsite.com/articles/commercial-aquaponics-production-and-profitability | 1 (via 3) | Abstract + summary |
| Greenfeld et al. 2019, Reviews in Aquaculture, https://cris.bgu.ac.il/en/publications/economically-viable-aquaponics-identifying-the-gap-between-potent/ | 1 | Abstract |
| Kloas et al. 2015, Aquaculture Environment Interactions, https://int-res.com/abstracts/aei/v7/n2/p179-192 | 1 | Abstract |
| Sallenave & Shultz 2019, NMSU H-173, https://pubs.nmsu.edu/_h/H173/ | 1 | Full |
| Graamans et al. 2018, Agricultural Systems, https://repository.tudelft.nl/record/uuid:52d3a62e-2bd6-440e-ac96-fb81645670d1 and https://tudelft.nl/agtech/projects/vertical-farm-efficiency | 1 | Abstract + project page |
| AgFunderNews 2025, https://agfundernews.com/progress-report-where-are-vertical-farmings-biggest-leafy-green-growers-now | 3 | Full |
| TechCrunch 2025, https://techcrunch.com/2025/03/24/vertical-farming-company-plenty-files-for-bankruptcy-after-raising-nearly-1b/ | 3 | Full |
| Ambrook/Offrange 2023, https://ambrook.com/research/supply-chain/vertical-farms-venture-capital-chapter-11 | 3 | Full |
| HortScience 60(4):601 (2025), https://journals.ashs.org/view/journals/hortsci/60/4/article-p601.xml | 1 | Full (figures partly) |
| Hutchinson et al. 2025, Frontiers in Plant Science, https://frontiersin.org/journals/plant-science/articles/10.3389/fpls.2025.1469430/pdf | 1 | Full |
| Meena et al. 2022, J. Applied Horticulture, https://krishi.icar.gov.in/jspui/bitstream/123456789/80940/1/RL%20Meena%20et%20al%202022.pdf | 2 | Full |
| Khan et al. 2023, Indian Horticulture, https://epubs.icar.org.in/index.php/IndHort/article/download/135859/49864/472768 | 3 (illustrative) | Full |
| Munguti et al. 2024, Sustainable Agriculture Research, https://ageconsearch.umn.edu/record/348329/files/655eb3e85fbc3.pdf | 2 | Full |
| Watten et al., CO2 stripping, ISTA7 RAS short course, https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf | 2 | Full |
| Karimi et al. 2020, Aquacultural Engineering 88:102042, https://edepot.wur.nl/512961 | 1 | First ~55% verbatim |
| Masabni & Sink 2020, Texas A&M EHT-147, https://extension.rwfm.tamu.edu/wp-content/uploads/sites/8/2020/10/Water-Quality-In-Aquaponics-Sink-Masabni.pdf | 1 | Full |
| Leibar-Porcel et al. 2020, Acta Horticulturae 1273, https://eprints.lancs.ac.uk/154187/1/Leibar_Porcel_et_al.2020._Acta_Horticulturae.pdf | 2 | Full |
| Mackowiak et al. 1990, NASA CELSS '89, https://ntrs.nasa.gov/citations/19910022467 | 2 | Full |
| Safrana et al. 2025, EJABF, https://ejabf.journals.ekb.eg/article_464615_6090176fc437a8eeb6d79690307d202c.pdf | 2/3 | Full |
