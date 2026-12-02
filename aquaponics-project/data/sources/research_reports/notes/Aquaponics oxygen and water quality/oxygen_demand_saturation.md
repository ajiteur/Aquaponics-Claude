# Oxygen demand in RAS/aquaponics and DO saturation vs temperature and altitude

Scope: Nile tilapia aquaponics in a Netherlands greenhouse (sea level, water about 20-26 C) and South India (Bangalore, about 900-920 m, water about 25-32 C). Values are from sources only. Anything computed from a sourced value or equation is labelled **[derived]**, so it can be told apart from a published number. None of these notes is canon. They are candidate evidence and need review before anything goes into `data/knowledge/**`.

Source-type key: PR = peer-reviewed; EXT = official/extension; TXT = textbook or course material by textbook authors; GREY = grey/commercial.

---

## Q1. Fish respiration: tilapia O2 consumption vs temperature and body weight; kg O2 per kg feed for fish

### Takeaway
The only peer-reviewed tilapia respirometry grid found (Kim & Jo 1999) puts Nile tilapia at about 70-610 mg O2/kg/h. The rate falls steeply with size, rises about 1.5-1.6x for each 5 C step from 20 to 30 C, and is higher in daytime than at night. For feed-based design, Timmons' rule of 0.25 kg O2 per kg feed for the fish fraction agrees with the older literature values he cites (0.20-0.25 kg/kg).

### Cited Findings
- **Kim & Jo (1999), Nile tilapia, mean O2 consumption (mg O2/kg fish/h)**, continuous-flow monitoring, 12L:12D photoperiod. Source type: PR (Korean journal, English abstract). — [Kim, Y.-H. & Jo, J.-Y. 1999, "Oxygen Consumption in Nile Tilapia, Oreochromis niloticus, in Relation to Body Weight and Water Temperature", Journal of Aquaculture (Korea) 12(3):247-254, ISSN 1226-0193; DOI not listed](https://koreascience.kr/article/JAKO199911920164768.page?lang=en)

  | Temp | 4 g | 40 g | 120 g | 400 g |
  |---|---|---|---|---|
  | 20 C | 318.8 | 214.9 | 84.1 | 69.4 |
  | 25 C | 435.2 | 345.9 | 151.5 | 115.9 |
  | 30 C | 611.1 | 538.4 | 320.8 | 236.0 |

  - Weight-specific consumption fell exponentially with body weight at every temperature (P<0.05).
  - The 25 C rate was 1.61 ± 0.18 times the 20 C rate, and the 30 C rate was 1.53 ± 0.27 times the 25 C rate.
  - Daytime consumption was higher than nighttime consumption, and the daily max-min gap widened as temperature rose.
  - The abstract gives no regression equation. These values come from the abstract and table summary on the KoreaScience page, not the full paper. — same source
  - Corroboration: single source for this grid. No second tilapia respirometry grid covering 20-30 C was retrieved (see Gaps).
- **Fish share per kg feed:** "0.25 kg per kg feed consumed by fish". The same presentation says "our general recommendation of 250 g O2 per kg of feed fed for fish oxygen needs". Source type: TXT (Timmons course slides from the ISTA7 RAS workshop, 2006 folder, which follow Timmons & Ebeling, Recirculating Aquaculture). — [Timmons, "Loading & Growth" (ISTA7 Recirculating Workshop, Univ. of Arizona, c. 2006)](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/3%20Engineering%20Design/Loading%20%20Growth.pdf)
- **Literature values that Timmons cites in the same slides** (secondary citations, not retrieved directly; none is tilapia-specific): Westers (1979) "200 to 250 g per kg of feed fed"; Pecor (1978) "110 g per kg of feed fed" for esocids such as tiger muskellunge; Huisman (1975) "230 g" for common carp. — [Timmons slides, as above](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/3%20Engineering%20Design/Loading%20%20Growth.pdf)
  - Corroboration: these agree with the 0.25 value for salmonids and carp. The esocid value conflicts at 0.11, which shows the factor depends on species and diet.
- **Diet affects O2 use:** Nile tilapia fed high digestible-protein:digestible-energy diets had 11.9% higher dietary oxygen demand, and digestible energy intake fell in a linear relationship as dietary oxygen demand rose (R² = 0.81). The abstract gives no absolute O2 values. Source type: PR. — [Saravanan et al. 2012, Br J Nutr, "Control of voluntary feed intake in fish: a role for dietary oxygen demand in Nile tilapia..." (PubMed 22221412)](https://pubmed.ncbi.nlm.nih.gov/22221412/)
- **Tilapia DO operating context:** recommended "Operating levels of between 5.0 and 7.5 mg/L". "Growth and feed conversion will be affected by chronically low DO concentrations below 3.5 mg/L". Survival is possible after <10 min exposure to DO as low as 0.8 mg/L. Optimum growth is at 27-29 C. Maximum daily feed for market-size fish is "usually 1.0 to 1.5 percent of the biomass", and FCR is 1.4-1.8. Source type: EXT. — [DeLong, Losordo & Rakocy 2009, SRAC Pub. 282 "Tank Culture of Tilapia"](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/282%20Tank%20Culture%20of%20Tilapia.pdf)
- In an FAO tilapia study, 8 g fish at 28 ± 2 C ate about 40% less food as DO fell from about 90% air saturation (about 7 mg/L) to about 20% (about 1.5 mg/L). The authors conclude that DO below about 50% air saturation is likely to reduce production. The study reports no O2 consumption rates. Source type: GREY/official working paper. — [Tsadik & Kutty 1987, FAO/ARAC Working Paper ARAC/87/WP/10](https://www.fao.org/4/AC168E/AC168E00.htm)

### Inferences
- **[derived]** Biomass-based and feed-based figures can be cross-checked. A 400 g fish at 30 C (236 mg/kg/h × 24 h ≈ 5.7 g O2/kg/day) fed 1.0-1.5% BW/day (10-15 g feed/kg/day) consumes about 0.38-0.57 kg O2 per kg feed. That is above Timmons' 0.25. The Kim & Jo values may include activity and post-feeding effects, or the fish may have been fed at a different rate. The rules come from different bases, so the model should keep a biomass-based path and a feed-based path separate and not merge them.
- For the Netherlands case (20-26 C) the 20 C and 25 C rows apply. For South India (25-32 C) the 25 C and 30 C rows apply, and 32 C lies outside the tested range.

### Gaps
- No tilapia respirometry grid was found above 30 C, so the 32 C value is unknown. No allometric equation (a·W^b·e^(cT)) for Nile tilapia was retrieved. Candidate sources not retrieved: Ross & Ross; Alsop et al. 1999 (Physiol. Biochem. Zool.); Hokkaido Univ. bulletin 29(2):100-109; ISTA6 paper 379. Their URLs appeared in search but were not fetched.
- The Kim & Jo full text (feeding regime during measurement, fasted or fed) was not read, and it has no DOI.
- No tilapia-specific kg O2 per kg feed value was found. The 0.25 figure is generic warmwater/salmonid design practice.
- The Saravanan et al. 2012 full citation (volume, pages, DOI) was not confirmed because the PDF fetch failed.

---

## Q2. Peak vs average demand after feeding (diurnal peaking factor)

### Takeaway
Published sources describe the post-feeding peak qualitatively: it occurs 1-4 h after feeding, and O2 use falls about 50% when feeding stops. Design guidance uses a peak-feed-ration basis with a safety factor of about 1.5. No measured tilapia peak-to-mean ratio was found.

### Cited Findings
- Fish metabolic activity "peaks from 1 to 4 hours following feedings", and O2 consumption drops by about 50% once feeding stops. Peak demand occurs at maximum biomass and feed rate. Source type: TXT. — [Timmons slides](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/3%20Engineering%20Design/Loading%20%20Growth.pdf)
- Design should be based on "the peak daily feed ration" with "a uniform safety factor (for example 1.5)". Systems should replace "all oxygen in the system every 20 to 30 minutes at peak feeding rates". Power or blower response times need to be "less than 20 minutes". Source type: EXT. — [Malone 2013, SRAC Pub. 453 (revised)](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
- Aeration failure in an intensively loaded system can cause "total loss of the fish crop in 1/2 hour or less". Source type: EXT. — [Losordo, Masser & Rakocy, SRAC Pub. 451](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/451%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20An%20Overview%20of%20Critical%20Considerations.pdf)
- In tilapia, daytime O2 consumption exceeded nighttime consumption, and the daily max-min gap grew with temperature. — [Kim & Jo 1999](https://koreascience.kr/article/JAKO199911920164768.page?lang=en)

### Inferences
- The 1.5 factor is a design safety margin, not a measured peaking ratio. In the model it should be a labelled assumption.

### Gaps
- No measured peak:mean O2 ratio for Nile tilapia was found. SDA (specific dynamic action) magnitude and duration data for tilapia were not retrieved.

---

## Q3. Nitrification O2 demand and TAN produced per kg feed

### Takeaway
Use 4.18 g O2/g TAN-N, which includes nitrifier cell synthesis (Ebeling et al. 2006), or the traditional 4.57 g O2/g N, which leaves synthesis out. TAN production is P_TAN = F × PC × 0.092 (about 3% of feed). In Timmons' budget, nitrifiers take about 0.12 kg O2 per kg feed.

### Cited Findings
- Autotrophic nitrification including biomass synthesis consumes **4.18 g O2/g NH4+-N**, uses 7.05 g alkalinity (as CaCO3)/g N, yields 0.20 g VSS/g N and produces 5.85 g CO2/g N. The traditional value is "4.57 g of O2 and 7.14 g of alkalinity for every g of ammonia–nitrogen converted" (citing Timmons et al. 2002). Source type: PR. — [Ebeling, Timmons & Bisogni 2006, Aquaculture 257:346-358, doi:10.1016/j.aquaculture.2006.03.019](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20%26%20Misc%20Papers%20Adobe%202006/7%20Biofiltration/Microbial%20Floc%20Systems/2006%20Aquaculture%20Stoichiometry%20of%20photo-auto-hetero%20-%20Ebeling.pdf)
  - Corroboration: 4.57 is the classic stoichiometric value, and 4.18 is the same authors' revision that adds cell synthesis. The two values describe different bases (with or without synthesis) and do not conflict.
- Heterotrophic assimilation of NH4+-N with carbohydrate consumes **4.71 g O2/g N** and 15.17 g carbohydrate/g N, and yields 8.07 g VSS/g N. This applies to biofloc-type systems. — [Ebeling et al. 2006](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20%26%20Misc%20Papers%20Adobe%202006/7%20Biofiltration/Microbial%20Floc%20Systems/2006%20Aquaculture%20Stoichiometry%20of%20photo-auto-hetero%20-%20Ebeling.pdf)
- TAN production: **P_TAN = F × PC × 0.092** (F = feed rate, PC = protein fraction). The paper states the constant "assumes that protein is 16% nitrogen". Timmons gives 0.092 as 0.16 × 0.80 × 0.80 × 0.90. For shrimp the equation is P_TAN = F × PC × 0.144, which gives 50.4 g TAN/kg of 35%-protein feed. — [Ebeling et al. 2006](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20%26%20Misc%20Papers%20Adobe%202006/7%20Biofiltration/Microbial%20Floc%20Systems/2006%20Aquaculture%20Stoichiometry%20of%20photo-auto-hetero%20-%20Ebeling.pdf); [Timmons slides](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/3%20Engineering%20Design/Loading%20%20Growth.pdf)
- Rule of thumb: "Approximately 3 percent of the feed becomes ammonia-nitrogen" (worked example: 37.5 lb feed/day gives about 1.1 lb NH3-N/day). Source type: EXT. — [SRAC 451](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/451%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20An%20Overview%20of%20Critical%20Considerations.pdf). Corroborated by Timmons: "TAN production is about 3% of the feeding rate".
- Nitrifier share: "0.12 kg per kg feed consumed by nitrifying bacteria". — [Timmons slides](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/3%20Engineering%20Design/Loading%20%20Growth.pdf)

### Inferences
- **[derived]** A 35% protein feed gives 1 kg × 0.35 × 0.092 = 32.2 g TAN-N/kg feed. At 4.18 g O2/g N that is about 0.135 kg O2/kg feed, and at 4.57 it is about 0.147 kg O2/kg feed. This is consistent with Timmons' 0.12 (roughly 30 g TAN/kg feed × 4.18 ≈ 0.125). Tilapia feed protein content is a user input, so it is not filled in here.
- These figures describe nitrification oxygen demand only. They are not total oxygen demand (project terminology rule).
- In aquaponics, plant uptake of NH4+ removes some TAN before nitrification, which could lower nitrifier O2 demand. No source quantifying this was retrieved.

### Gaps
- No source was retrieved that splits plant NH4+ uptake from nitrification in tilapia aquaponics.

---

## Q4. Heterotrophic/BOD demand and the effect of solids removal

### Takeaway
Timmons budgets 0.13 kg O2/kg feed for heterotrophs when solids removal is good. With poor solids removal he says it can reach 0.5 kg/kg, and he recommends designing for about 1 kg O2/kg feed in that case.

### Cited Findings
- "0.13 heterotrophic bacteria (estimate, can be as high as 0.5)". The heterotrophic load "can be as much as 0.5 kg of oxygen per kg of feed fed if the system has poor solids removal". Source type: TXT. — [Timmons slides](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/3%20Engineering%20Design/Loading%20%20Growth.pdf)
- Ebeling et al. give the heterotrophic stoichiometry per g N with carbohydrate (4.71 g O2/g N, above), which is relevant when carbon is added or where floc accumulates. — [Ebeling et al. 2006](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20%26%20Misc%20Papers%20Adobe%202006/7%20Biofiltration/Microbial%20Floc%20Systems/2006%20Aquaculture%20Stoichiometry%20of%20photo-auto-hetero%20-%20Ebeling.pdf)

### Inferences
- The heterotrophic term is the most uncertain part of the budget, ranging from 0.13 to 0.5 kg/kg. It should be a scenario range tied to solids-removal efficiency, not a single value. Aquaponics systems that keep solids in media beds or mineralization tanks probably sit nearer the high end. This is a hypothesis with no source.

### Gaps
- No measured BOD5 per kg feed for tilapia solids, and no curve relating O2 demand to solids-removal efficiency, was found.

---

## Q5. Total system O2 demand per kg feed (RAS and aquaponics)

### Takeaway
Total demand is about 0.3-0.75 kg O2/kg feed depending on biofilter type (SRAC 451), and 0.50 kg/kg in Timmons' budget (0.25 + 0.12 + 0.13). Design guidance says to use about 1.0 kg/kg when solids removal is poor. No aquaponics-specific total was found.

### Cited Findings
- Non-submerged biofilters: "as little as 0.3 pound of oxygen can be consumed for every pound of feed added". Submerged biofilters: "as much as 0.75 pound". Source type: EXT. — [Losordo, Masser & Rakocy (1998/rev.), SRAC Pub. 451](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/451%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20An%20Overview%20of%20Critical%20Considerations.pdf)
- "0.50 kg (sum of above) per kg feed for system including nitrifying and heterotrophic bacteria". "A safe number for design purposes might be closer to 1 kg of oxygen per 1 kg of feed used" when solids management is poor. Source type: TXT. — [Timmons slides](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/3%20Engineering%20Design/Loading%20%20Growth.pdf)
  - Corroboration: SRAC 451 (0.3-0.75) and Timmons (0.5, with 1.0 for design) agree.
- Air and transfer context: "3 cubic feet per minute of air is required for each pound of daily food ration" for commercial growout (citing Sastry et al. 1999; Malone & Beecher 2000), and 4 cfm/lb for airlift systems. Source type: EXT. — [Malone 2013, SRAC 453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
- Transfer efficiency: air stones absorb "not greater than 40 percent", and pure-O2 devices absorb "more than 90 percent". Source type: EXT. — [SRAC 451](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/451%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20An%20Overview%20of%20Critical%20Considerations.pdf)
- Operating DO: warmwater RAS run at "5 to 6 parts per million". Source type: EXT. — [SRAC 453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
- Density limits: about 30 kg/m3 with aeration only, and 90-120 kg/m3 with supplemental O2. Source type: EXT. — [SRAC 282](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/282%20Tank%20Culture%20of%20Tilapia.pdf)

### Inferences
- For the scenario model, a total demand range of 0.3-1.0 kg O2/kg feed is source-backed, with 0.5 as Timmons' central budget. All of it is scenario context and none of it is an aeration-adequacy claim.

### Gaps
- No published total O2 demand per kg feed was found for a coupled tilapia aquaponics system (UVI or others). The UVI and Oklahoma State pages appeared in search but were not fetched.

---

## Q6. DO saturation in fresh water vs temperature (760 mm Hg)

### Takeaway
At 1 atm the saturation concentration falls from 11.29 mg/L at 10 C to 9.09 at 20 C, 8.26 at 25 C, 7.56 at 30 C and 6.95 at 35 C. USGS uses Benson & Krause (1980, 1984), the same basis as Standard Methods.

### Cited Findings
- **O2 solubility, 0 salinity, 760 mm Hg, water-saturated air (mg/L).** Source type: GREY (instrument manufacturer technical note XA00055; the extracted text does not name the equation basis). — [YSI "Oxygen Solubility Table"](https://www.ysi.com/File%20Library/Documents/Technical%20Notes/DO-Oxygen-Solubility-Table.pdf)

  | T (C) | 10 | 15 | 20 | 22 | 24 | 25 | 26 | 28 | 30 | 32 | 34 | 35 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | mg/L | 11.29 | 10.08 | 9.09 | 8.74 | 8.42 | 8.26 | 8.11 | 7.83 | 7.56 | 7.31 | 7.07 | 6.95 |

- USGS replaced Weiss (1970) with **Benson & Krause (1980, 1984)** for DO solubility, to "eliminate the discrepancies noted between USGS methods and those cited in Standard Methods". Weiss and B&K differ by up to 0.03 mg/L (average 0.01) for fresh water at sea level. The B&K fit error is about 0.001 mg/L. Baseline equation (T in K): DO₀ = exp[−139.34411 + 1.575701×10⁵/T − 6.642308×10⁷/T² + 1.243800×10¹⁰/T³ − 8.621949×10¹¹/T⁴]. Source type: official (USGS). — [USGS OWQ Technical Memorandum 2011.03, "Change to Solubility Equations for Oxygen in Water", 13 Jul 2011](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
  - The fetch tool flagged its extraction of the equation text as garbled and reconstructed. Check the coefficients against the PDF before coding them.
- USGS DOTABLES (v3.0 onward, 2011; current v3.6, 2018) computes solubility from B&K for 0-40 C and 380-836 mm Hg, following TM 2011.03. — [USGS DOTABLES version history](https://water.usgs.gov/water-resources/software/DOTABLES/version_history.html); [DOTABLES tool](https://water.usgs.gov/software/DOTABLES)
- In warm water (>20 C), "saturation concentration of atmospheric oxygen in water rarely exceeds 8.75 mg/l", while pure-O2 saturation is "43 mg/l at standard atmospheric pressure". Source type: EXT. — [SRAC 451](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/451%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20An%20Overview%20of%20Critical%20Considerations.pdf)
- Primary references: [Benson & Krause 1980, Limnol. Oceanogr. 25(4):662-671](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf); Benson & Krause 1984, Limnol. Oceanogr. 29(3):620-632 (cited in the USGS memo, not fetched).

### Inferences
- **[derived]** Coding the B&K equation should reproduce the YSI table within about 0.01 mg/L, if both use B&K. That would confirm the grey-literature table against the official equation. This check has not been run yet.

### Gaps
- No DOTABLES or Standard Methods 4500-O table was fetched directly, because DOTABLES is a JavaScript form with no GET URL. The YSI table is grey literature with an unnamed basis, and no second source was fetched to confirm its numbers. Recommended next step: run DOTABLES for 10-35 C at 760 and about 680 mm Hg, or code B&K and compare.

---

## Q7. Pressure/altitude correction; value at about 900-920 m (Bangalore)

### Takeaway
Saturation scales with barometric pressure: Cs(P) = Cs(760) × (P − u)/(760 − u), where u is the water vapour pressure. At about 880 m (684 mm Hg) the YSI calibration table gives about 90% of sea-level saturation, and about 89% at 972 m (676 mm Hg).

### Cited Findings
- USGS pressure factor (TM 81.11, eq. 5): **F_P = (P − u)/(760 − u)**, with P and u in mm Hg. Vapour pressure: u = 10^(8.10765 − 1750.286/(235 + t)), with t in C. The B&K version adds a non-ideal-gas term: F_P = [(P − u)(1 − θ₀P)] / [(1 − u)(1 − θ₀)] in atm, with θ₀ = 0.000975 − 1.426×10⁻⁵t + 6.436×10⁻⁸t². The two forms differ by ≤0.02% over 0-40 C and 600-800 mm Hg. Source type: official. — [USGS TM 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- The pressure to use is "true atmospheric pressure at the measurement site, not the pressure that has been adjusted to sea level". Weather-service readings must be adjusted back to station altitude. Source type: official. — [USGS 2020, Dissolved Oxygen, Techniques and Methods 9-A6.2, doi:10.3133/tm9A6.2](https://pubs.usgs.gov/tm/09/a6.2/tm9a6.2.pdf)
- Calibration table (percent of sea-level saturation): 692 mm Hg (about 789 m) = 91%; **684 mm Hg (about 880 m) = 90%**; 676 mm Hg (about 972 m) = 89%. Source type: GREY. — [YSI Oxygen Solubility Table](https://www.ysi.com/File%20Library/Documents/Technical%20Notes/DO-Oxygen-Solubility-Table.pdf)

### Inferences
- **[derived]** At about 900-920 m the factor is about 0.89-0.90. Bangalore water at 25 C would saturate at about 8.26 × 0.90 ≈ 7.4 mg/L, at 30 C about 7.56 × 0.90 ≈ 6.8 mg/L, and at 32 C about 7.31 × 0.90 ≈ 6.6 mg/L. The Netherlands (sea level, local P near 760) uses the table values directly, and weather-driven pressure swings shift them by a few percent. These are arithmetic on sourced values, not published numbers. They should be recomputed with DOTABLES at the site's measured pressure.
- At 30-32 C in Bangalore, saturation (about 6.6-6.8 mg/L, derived) sits only about 1-2 mg/L above the SRAC 282 recommended 5.0 mg/L floor. The O2 driving force for aeration is therefore much smaller than in the Netherlands at 20-26 C (about 8.3-9.1 mg/L). This is context only, not an aeration-adequacy claim.

### Gaps
- No official (USGS/APHA) value was retrieved specifically at 900-920 m. Bangalore's actual mean station pressure was not sourced. The YSI altitude-pressure pairs assume a standard atmosphere.
