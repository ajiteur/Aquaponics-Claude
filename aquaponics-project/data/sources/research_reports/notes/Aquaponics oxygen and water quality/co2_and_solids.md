# Dissolved CO2 and suspended solids in tilapia aquaponics and RAS (basil and lettuce)

Scope context: aquaponics in a Netherlands greenhouse (water at 20-26 C) and in South India (water at 25-32 C).

Provenance rule: every number below comes from a cited source. Values marked "derived" are arithmetic on cited values and are not source values. Source types are peer-reviewed, official/extension, textbook/course, grey/commercial, or anecdote. None of these notes is canon. Every item is a candidate pending review.

Sources used (keys referenced below):
- **[WATTEN-CO2]**: Watten, B.J., Timmons, M.B., Vinci, B.J., Summerfelt, S.T. & Piedrahita, R. "Carbon Dioxide Stripping: Fundamentals and Computer Design Model". Slides from the Recirculating Aquaculture Systems Short Course (ISTA7 workshop, 2006). The model is Vinci, Timmons, Summerfelt & Watten (1998) v2.1. Source type: textbook/course material (grey academic). URL: https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf
- **[HAMAD-2024]**: Hamad, M.I., Damsgaard, C., Munubi, R.N. & Skov, P.V. (2024). "Acid-base disturbances and effects on oxygen uptake rates in Nile tilapia (Oreochromis niloticus) following acute and prolonged CO2 exposure." Aquaculture 590, 741038. DOI: 10.1016/j.aquaculture.2024.741038. Source type: peer-reviewed. URL: https://pure.au.dk/ws/files/451434507/1-s2.0-S004484862400499X-main.pdf
- **[SRAC-453]**: Malone, R. (rev. Oct 2013). "Recirculating Aquaculture Tank Production Systems: A Review of Current Design Practice." SRAC Publication No. 453. Source type: official/extension. URL: https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf
- **[SRAC-464]**: Wurts, W.A. & Durborow, R.M. (1992). "Interactions of pH, Carbon Dioxide, Alkalinity and Hardness in Fish Ponds." SRAC Publication No. 464. Source type: official/extension. URL: https://srac-aquaponics.tamu.edu/fact-sheets/serve/4
- **[EBELING-SOLIDS]**: Ebeling, J.M. & Vinci, B.J. "Solids Capture". Recirculating Aquaculture Systems Short Course (ISTA7 workshop, 2006). Source type: textbook/course material. It compiles values from Chen et al. 1993, Twarowska et al. 1997, Summerfelt 1999, Henderson & Bromage 1988, Mudrak 1981 and others. URL: https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf
- **[DAVIDSON-SUMMERFELT-2005]**: Davidson, J. & Summerfelt, S.T. (June 2005). "Settler evaluation: radial-flow vs. tangential-flow". Global Aquaculture Advocate. It summarises Davidson & Summerfelt (2005), Aquacultural Engineering 33:47-61 (DOI not verified in this session). Source type: trade summary of a peer-reviewed paper. URL: https://www.globalseafood.org/advocate/settler-evaluation-radial-flow-vs-tangential-flow/
- **[RAKOCY-UVI]**: Rakocy, J.E., Bailey, D.S., Shultz, R.C. & Danaher, J.J. "A Commercial-Scale Aquaponic System Developed at the University of the Virgin Islands." ISTA9 proceedings, about 2011 (year not printed on the PDF). Source type: official/research-station proceedings. URL: https://cales.arizona.edu/azaqua/ista/ISTA9/PDF's/RakocyAquaponicSystem.pdf
- **[SRAC-454]**: Rakocy, J.E., Masser, M.P. & Losordo, T.M. (and Beem, M. on the OSU reprint). "Recirculating Aquaculture Tank Production Systems: Aquaponics—Integrating Fish and Plant Culture." SRAC 454, about 2006. The OSU page shows no number or year; it cites July 2003 prices. Source type: official/extension. URL: https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html
- **[DANAHER-2013]**: Danaher, J.J., Shultz, R.C., Rakocy, J.E. & Bailey, D.S. (2013). "Alternative solids removal for warm water recirculating raft aquaponic systems." J. World Aquaculture Society 44(3):374-383. DOI: 10.1111/jwas.12040. Source type: peer-reviewed (only the abstract was read). URL: https://agris.fao.org/search/en/records/65df11250f3e94b9e5d4b272
- **[MONSEES-2017]**: Monsees, H., Keitel, J., Paul, M., Kloas, W. & Wuertz, S. (2017). "Potential of aquacultural sludge treatment for aquaponics: evaluation of nutrient mobilization under aerobic and anaerobic conditions." Aquaculture Environment Interactions 9:9-18. DOI: 10.3354/aei00205. Source type: peer-reviewed (only the abstract was read). URL: https://int-res.com/abstracts/aei/v9/p9-18

---

## Q1. Dissolved CO2: limits for tilapia, production rate, build-up and stripping, pH and alkalinity interaction, and effects on plants

### Takeaway
The only tilapia "limit" in these sources is an operational level of 60 mg/L CO2, and it rests on unpublished data (Timmons, cited in WATTEN-CO2). A 2024 peer-reviewed study at 26 C found that 10 mg/L CO2 already lowered standard metabolic rate in Nile tilapia, and tolerance was not tested above 60 mg/L. So no validated growth-limiting or safe threshold for tilapia was found. CO2 production is 1.38 g CO2 per g O2 consumed. Packed-column stripping at a G:L of about 10 removes about 60-66% per pass. Pure-oxygen systems strip nothing, so they need a separate stripper.

### Cited Findings

**Fish tolerance and limits**
- **Tilapia operational level.** Tilapia: 60 mg/L dissolved CO2, "operational level", attributed to Timmons (unpublished data). Striped bass: 60 mg/L (Piedrahita, unpublished). Trout: 9-30 mg/L (Heinen et al. 1996). The 60 mg/L figure is course material resting on unpublished data. Source type: course. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
- **Nile tilapia, 26 C, alkalinity about 4 mEq/L (about 200 mg/L as CaCO3, derived).**
  - Fish were exposed to 10, 30 and 60 mg/L CO2, equal to pCO2 of 5.4, 16.2 and 32.4 mmHg, against a control below 1 mg/L.
  - After 1 h, standard metabolic rate (SMR) fell by 11%, 22% and 29%. Maximum metabolic rate fell by about 30% at 30 and 60 mg/L only.
  - After 24 h, SMR was still 10%, 16% and 28% lower.
  - Red blood cell pHi fell by 0.21, 0.41 and 0.55 units. Only the 10 mg/L group recovered acid-base balance within 24 h.
  - In the ramp trial, MO2 fell from 87.02 to 61.65 mg O2/kg/h at 60 mg/L, a 30% fall.
  - No NOEC, no LC50, and no growth or feed data are given. The authors call tilapia "sensitive to hypercapnia" despite its general reputation for tolerance.
  - Source type: peer-reviewed. — [HAMAD-2024](https://pure.au.dk/ws/files/451434507/1-s2.0-S004484862400499X-main.pdf)
- **Values cited inside HAMAD-2024 (secondary).**
  - O. mossambicus showed haematological changes at about 14 mg/L CO2 (Kaya et al. 2016).
  - Pond CO2 is 10-15 mg/L in early morning (Hargreaves & Brunson 1996) and above 20 mg/L in ponds with high feed loading (Boyd 2008).
  - Atlantic salmon MO2 was unchanged up to about 25 mg/L (Khan et al. 2018).
  - Hamad et al. 2023 studied feeding and feed utilisation under CO2, but those results are not reported in this paper. — [HAMAD-2024](https://pure.au.dk/ws/files/451434507/1-s2.0-S004484862400499X-main.pdf)
- **Catfish (pond context).** Catfish tolerate 20-30 mg/L CO2 if it accumulates slowly and DO stays above 5 mg/L. CO2 in natural ponds rarely exceeds 5-10 mg/L. CO2 is negligible above pH 8.4. Source type: extension. — [SRAC-464](https://srac-aquaponics.tamu.edu/fact-sheets/serve/4)
- **Poorly designed RAS.** CO2 can reach 50-100 ppm, which lowers pH and "stops nitrifying bacteria". Surface water holds about 0.5 ppm CO2. Source type: extension. — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
- **Conflict or tension.** The 60 mg/L "operational level" (WATTEN-CO2) is not contradicted as a survival level. HAMAD-2024, however, shows measurable physiological cost from 10 mg/L. The context is the same species at a similar temperature. Treat these as different endpoints (operational tolerance versus metabolic or acid-base effect), not as a direct contradiction.

**CO2 production rate**
- **Respiratory quotient.** 1 mol CO2 is produced per mol O2 consumed, which is 1.38 g CO2 per g O2 on a mass basis. Source type: course. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf). The requested value of about 1.375 g/g is consistent with this (44/32 = 1.375).
- **O2 demand of fish.** Fish consume 0.25-0.5 kg O2 per kg feed. The worked example uses 0.4. Example: 100 kg feed/day × 0.4 × 1.38 = 55.2 kg CO2/day. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
  - Derived from these figures: 0.25-0.5 kg O2/kg feed × 1.38 gives about 0.35-0.69 kg CO2 per kg feed from fish respiration only. This range excludes nitrifier and heterotroph CO2. It is arithmetic, not a source value.

**Build-up, stripping and degassing**
- **Packed stripping tower design ranges.** Hydraulic loading is 10-30 kg/m²·s. Packing height is 0.5-2 m. The volumetric gas:liquid ratio (G:L) is 1-20. Air volume is typically 5-10 times the water volume. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
- **Worked example.**
  - Tank CO2 is 40 mg/L, alkalinity 100 mg/L. The column is 1 m tall with 5.1 cm NORPAC packing, a G:L of 10, and 20 kg/m²·s loading. The inlet gas holds 1,000 ppm CO2.
  - Result: 66% removal, with effluent at 13.6 mg/L.
  - The gains flatten above about 1 m of packing.
  - If the stripping gas holds 5,000 ppm CO2 instead of 1,000 ppm, removal falls from about 60% to about 20% (influent about 14 mg/L, alkalinity about 200). This matters for closed greenhouses that recirculate air with high CO2. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
- **Diffused aeration versus stripping.**
  - The course slides give only oxygen-transfer SAE for diffused aeration (0.5-2.0 kg O2/kWh) and surface aeration (1.0-3.0 kg O2/kWh). They give no direct CO2 removal efficiency for diffusers.
  - In a cost model (25,000 gal tank, 200 lb feed/day, US northeast), in-tank surface aeration was cheapest when building air held 1,600 ppm CO2.
  - At a 350 ppm air limit, costs rose sharply for every option except NaOH addition. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
- **Aeration rules of thumb.**
  - Pure-oxygen systems do not strip CO2 and need a similarly sized stripper (Summerfelt et al. 2004).
  - Unpressurised packed columns use 0.67-1.33 cfm of air per gpm of water.
  - The blown-air rule is 3 cfm per lb of daily feed (187 L/min per kg/day). Airlifts use 4 cfm per lb/day (249 L/min per kg/day). — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
- **UVI aquaponics.** CO2 is removed by "continuous degassing" through diffused air: 22 air stones per rearing tank, 24 per hydroponic tank, and a 1.12 kW blower for fish plus degassing. No CO2 concentration is reported. Source type: research-station. — [RAKOCY-UVI](https://cales.arizona.edu/azaqua/ista/ISTA9/PDF's/RakocyAquaponicSystem.pdf)

**pH and alkalinity interaction**
- **Equilibrium at 100 mg/L CaCO3 alkalinity (read from a graph).** CO2 is about 70 mg/L at pH 6.5, about 20 mg/L at pH 7.0, and about 3 mg/L at pH 8.0.
- **Worked example at the same alkalinity.**
  - Tank: 40 mg/L CO2 at pH 6.8.
  - Stripper effluent: 13.6 mg/L at pH 7.2.
  - Makeup water: 5 mg/L at pH 7.7. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
- **Solubility at 15 C.** Pure CO2 saturates at 1,993 mg/L. At atmospheric partial pressure (mole fraction 0.00035) it saturates at 0.69 mg/L. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
- **Pond example and lime.** At pH 7.2, 25 C and alkalinity 103 mg/L, CO2 is about 12.8 mg/L (factor 0.124). Ca(OH)2 removes about 1 mg/L CO2 per 1 mg/L applied. Desirable alkalinity is 75-200 mg/L CaCO3. — [SRAC-464](https://srac-aquaponics.tamu.edu/fact-sheets/serve/4)
- **Aquaponics practice.**
  - Aquaponics runs at about pH 7.0 as a compromise. The biofilter optimum is 7.0-9.0 with alkalinity of at least 100 mg/L. Hydroponic plants prefer pH 5.8-6.2.
  - UVI adds KOH and Ca(OH)2 to hold pH at 7.0. — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html); [RAKOCY-UVI](https://cales.arizona.edu/azaqua/ista/ISTA9/PDF's/RakocyAquaponicSystem.pdf)

**Effects on plants and roots**
- **SRAC-454 statements.**
  - Low DO "promotes root pathogens by raising CO2" and reduces root respiration and nutrient uptake. No CO2 concentration is given.
  - CO2 released from culture water makes tightly enclosed greenhouses well suited to aquaponics. Doubling atmospheric CO2 raises yields by about 30% on average. This is a general crop statement, not specific to basil or lettuce.
  - Source type: extension. — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html)

### Inferences
- Equilibrium chemistry is the main lever in aquaponics. At pH 7.0 and 100 mg/L alkalinity, equilibrium CO2 is about 20 mg/L (WATTEN-CO2 graph). Pushing pH lower for plants (toward 6.5) raises equilibrium CO2 sharply, to about 70 mg/L at the same alkalinity. That is above the 60 mg/L tilapia operational level. The plant-pH compromise and the fish-CO2 limit therefore interact directly.
- Off-gassing of CO2 from water into greenhouse air may benefit plants. Building up greenhouse air CO2, for example in a closed Dutch greenhouse that enriches CO2, cuts stripping efficiency, as the 1,000 versus 5,000 ppm example shows. This is a design trade-off to model, not a quantified result for aquaponics.
- CO2 solubility falls as temperature rises. The only solubility values found are for 15 C, so the 20-32 C regimes of interest need a temperature-corrected calculation from standard Henry's constants, which this session did not source.

### Gaps
- No peer-reviewed growth-limiting CO2 threshold for Nile tilapia was found. The 60 mg/L figure rests on unpublished data. The Hamad et al. 2023 feeding study under CO2 was not retrieved.
- No CO2 limit or root-zone effect data for basil or lettuce in solution was found.
- No measured CO2 concentrations from a tilapia aquaponics system, UVI included, were found.
- CO2 removal by diffused aeration (as opposed to packed columns) was not quantified. Moran's degassing papers were not retrieved, and neither was Lund's cascade-column paper (lup.lub.lu.se record 1981410, which appeared in search but was not read).
- No CO2 solubility or equilibrium tables for 20-32 C were retrieved.
- The contribution of nitrifiers and heterotrophs to CO2 per kg feed was not found.

---

## Q2. Suspended solids: production per kg feed, TSS limits for fish and plant roots, removal efficiency by device, and mineralisation

### Takeaway
The rule of thumb is TSS of about 25% of feed fed on a dry-matter basis (EBELING-SOLIDS). General RAS guidance for fish limits TSS to below 15, 20-40 or 25 mg/L, while tilapia grew well above 100 mg/L in one anecdotal course report. No numeric TSS limit for plant roots was found, only qualitative warnings that solids on roots create anaerobic zones and that NFT needs solids removed. Device efficiencies vary widely: radial-flow settler about 78%, swirl separator 37-80%, microscreen 30-94% depending on influent TSS, and UVI clarifier about 50%. Aerobic sludge treatment raised soluble P 3.2-fold.

### Cited Findings

**Production per feed**
- **Rule of thumb.**
  - TSS is about 25% of feed fed, on a dry-matter basis.
  - 80-90% of eaten feed is eventually excreted.
  - Source type: course, compiling Chen et al. and others. — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
- **SRAC 453 figure.** About half of the feed consumed is excreted as solids. No per-kg dry-mass figure is given. — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
- **Partial conflict.** The bases differ: TSS dry mass as a share of feed fed (25%) versus "excreted as solids" as a share of feed consumed (about half). Keep these as a context split, not one number. SRAC-454 gives no solids-to-feed ratio.

**TSS limits for fish**
- **General RAS guidance (secondary, compiled in EBELING-SOLIDS).**
  - Alabaster & Lloyd 1982: up to 25 mg/L with no harm to inland fish.
  - FIFAC 1980: below 15 mg/L in recirculating systems.
  - Muir 1982: 20-40 mg/L.
  - — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
- **Tilapia report.** The authors grew tilapia above 100 mg/L TSS "with good productivity", with "virtually no other stressors". No controlled study is cited, so treat this as an anecdote or expert observation. — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
- **Measured TSS in operating systems.**
  - UVI hydroponic tanks: TSS of 12.6 mg/L in and 12.8 mg/L out. — [RAKOCY-UVI](https://cales.arizona.edu/azaqua/ista/ISTA9/PDF's/RakocyAquaponicSystem.pdf)
  - Freshwater Institute trout RAS: about 3-5 mg/L at feed rates up to 123 kg/day. — [DAVIDSON-SUMMERFELT-2005](https://www.globalseafood.org/advocate/settler-evaluation-radial-flow-vs-tangential-flow/)

**Plant roots**
- **SRAC-454 statements.**
  - Solids that reach the hydroponic unit settle on roots and create anaerobic zones that block oxygen-dependent nutrient uptake.
  - Full solids loading clogs perlite.
  - NFT troughs "need solids removed or roots die".
  - Gravel clogs and loses flow.
  - Biofilter BOD should stay below 20 mg/L.
  - Source type: extension. — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html)
- **No root threshold.** No numeric TSS threshold for roots in DWC or NFT, for basil or lettuce, was found.

**Removal efficiency by device**
- **Clarifiers and settlers**
  - **UVI cylindro-conical clarifier (aquaponics, tilapia).** Removes about 50% of total particulate solids, mostly large settleable solids. Orchard-netting filter tanks remove the remaining about 50%. — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html)
    - The clarifiers are 3.8 m³ each with a 20-min HRT and are drained 3 times a day. Filter tanks are 0.7 m³, cleaned 1-2 times a week. — [RAKOCY-UVI](https://cales.arizona.edu/azaqua/ista/ISTA9/PDF's/RakocyAquaponicSystem.pdf)
  - **Radial-flow settler versus swirl separator (trout and Arctic char RAS, 150 m³ dual-drain tank).**
    - TSS removal: 77.9 ± 1.6% for the radial-flow settler versus 37.1 ± 3.3% for the swirl separator.
    - Share of daily TSS mass removed: about 48% versus about 23%.
    - The drum filter removed 40-45% of daily TSS.
    - Surface loading was 0.0031 m³/s per m² of settling area. About 7-8% of flow went to the settler.
    - Source type: trade summary of a peer-reviewed paper. — [DAVIDSON-SUMMERFELT-2005](https://www.globalseafood.org/advocate/settler-evaluation-radial-flow-vs-tangential-flow/)
  - **Swirl separator, Twarowska et al. 1997.** Removed 80 ± 16% of solids while treating 5% of the centre-drain flow (16 L/min). — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
    - This conflicts with the 37% swirl removal in DAVIDSON-SUMMERFELT-2005. The context differs (flow fraction, fish, and how removal was measured), so keep it as a context split.
  - **Settling basins.**
    - Up to 97% removal without resuspension (Henderson & Bromage 1988). Not effective when the inlet is below 10 mg/L or the effluent target is below 6 mg/L.
    - Settleable solids removal of at least 90% (typically above 95%) at about 60 m³/m²·d. TSS removal is about 10% lower (Mudrak 1981).
    - Design overflow is 40-80 m³/m²·d. — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
    - SRAC-453 gives a settling basin HRT of 15-30 min, a depth above 1.2 m, and an L:W of 4:1 to 8:1. It calls basins "very ineffective" for fine solids. — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
  - **Clarifier versus swirl separator in a UVI-type raft aquaponic system.** No significant difference in TSS or water spinach yield (P ≥ 0.05). Only the abstract was read, so no values were extracted. — [DANAHER-2013](https://agris.fao.org/search/en/records/65df11250f3e94b9e5d4b272)
- **Screens, cyclones and bead filters**
  - **Microscreens.** 30-80% TSS removal at 40-100 µm openings. Backwash uses 0.2-2% of flow.
    - At 60-100 µm, with low influent TSS (below 5 mg/L) versus high influent TSS (above 40-50 mg/L):
      - Drum: 31-67% versus 68-94%.
      - Disc: 25-68% versus 74-92%.
      - Belt: 0-62% versus above 89%. — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
    - Typical mesh is 20-60 µm. — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
  - **Hydrocyclone.** Removes more than 87% of particles above 77 µm and is ineffective below about 50 µm.
  - **Bead filters.** 30-40% of captured solids decay between 24-hour backwashes (Chen et al. 1993). — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
    - Floating bead filters are "highly efficient" down to about 30 µm in a single pass. — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
- **Overall capture and particle size**
  - **Overall capture by system type.** Serial-reuse raceways capture 25-50%. Partial-reuse systems capture up to 80%. Fully recirculating systems capture above 97%.
  - **Particle sizes.**
    - Most RAS particles by weight are below 100 µm. In intensive systems most are 30 µm or smaller.
    - Settleable solids are typically above 100 µm.
    - Microscreens do not capture particles below 20 µm. — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
  - **SRAC-453 size classes.** Settleable solids are above 100 µm, TSS is 1-100 µm, and colloids are 0.1-1 µm. — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)
  - **Dual-drain tanks.** The bottom drain carries 15% of flow but 78% of TSS produced, at 26.2 mg/L versus 2.5 mg/L at the sidewall (Freshwater Institute, trout). The centre drain is typically at least 10 times the TSS of the main drain. — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)

**Mineralisation benefit**
- **UVI statements.** Decomposing solids release plant nutrients, which reduces supplementation, and decomposers suppress root pathogens. "Slow removal of solids increases mineralization", but no rate is given. Slower solids removal allows a lower feed-to-plant-area ratio. — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html); [RAKOCY-UVI](https://cales.arizona.edu/azaqua/ista/ISTA9/PDF's/RakocyAquaponicSystem.pdf)
- **Aerobic versus anaerobic sludge treatment.**
  - Soluble reactive P: 9.4 rose to 29.7 mg/L aerobically (3.2-fold) but stayed at 9.4 to 9.3 mg/L anaerobically.
  - K⁺: 28.1 rose to 36.8 mg/L aerobically and to 32.2 mg/L anaerobically.
  - The authors attribute the P rise to a pH decrease.
  - Source type: peer-reviewed (abstract only). — [MONSEES-2017](https://int-res.com/abstracts/aei/v9/p9-18)
- **Risk of anaerobic solids.** Solids decaying without oxygen produce methane and H2S, which are toxic to fish. Unstabilised solids should not build up. — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html)

**Feed-to-plant ratio (links solids and nutrients to plant area)**
- **UVI raft ratio.** 60-100 g feed per m² of plant area per day, with 80 g/m²/day used in the design example. Raft treatment capacity is about 180 g/m²/day. Gravel and NFT use about 25% of the raft ratio. Lettuce or basil specific ratios are not given. — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html); [RAKOCY-UVI](https://cales.arizona.edu/azaqua/ista/ISTA9/PDF's/RakocyAquaponicSystem.pdf)

### Inferences
- Removal efficiency depends on the device and also on influent concentration and flow split: microscreen efficiency roughly doubles at high influent TSS. Any engine parameter for "removal efficiency" therefore needs influent-TSS and flow-fraction context, not one percentage.
- The aquaponics sources (UVI) operate with relatively incomplete solids removal (clarifier about 50%) on purpose, to keep mineralisation. Clean-RAS guidance (TSS of 3-5 mg/L, removal above 97%) reflects a different design goal, so these should be a context split by coupling mode.
- NFT appears more sensitive to solids than DWC or raft (NFT "needs solids removed", and gravel/NFT ratios are about 25% of raft). Basil and lettuce grown in NFT would need stricter solids control. This is qualitative only.

### Gaps
- No peer-reviewed numeric TSS limit specific to tilapia was found. The above-100 mg/L report is anecdotal course material.
- No numeric TSS threshold for basil or lettuce roots (DWC or NFT) was found.
- No primary Timmons & Ebeling textbook value (for example 0.25-0.3 kg dry solids per kg feed) was read directly. The 25% figure comes from the Ebeling & Vinci course slides.
- The DANAHER-2013 numeric results and the Twarowska 1997 primary data were not read. The Davidson & Summerfelt 2005 DOI was not verified.
- No mineralisation rate (kg nutrient per kg solids per day) or percentage of N/P/K recovered was found. MONSEES-2017 was read as abstract only.
- No data on radial-flow settlers in aquaponics, or on how warm-water temperatures (25-32 C) affect solids decay and removal, was found.

---

## Q3. Turbidity and BOD links to oxygen demand

### Takeaway
The sources link solids to oxygen demand only qualitatively. Volatile suspended solids consume oxygen, and bead filters lose 30-40% of captured solids to decay between daily backwashes. The single numeric guide is BOD below 20 mg/L for biofilters. No BOD per kg solids, no BOD per kg feed, and no turbidity-to-TSS conversion was found.

### Cited Findings
- **Course statements.** Volatile suspended solids (VSS) contribute to oxygen consumption. No BOD value for solids is given. Of captured solids in bead filters, 30-40% decay between 24-hour backwashes (Chen et al. 1993). — [EBELING-SOLIDS](https://cals.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/5%20Solids%20Capture/Solids%20Control.pdf)
- **Aquaponics guidance.**
  - Biofilters should have saturated DO and BOD below 20 mg/L.
  - Decaying organic matter depresses DO.
  - UVI holds DO at about 80% saturation (6-7 mg/L). — [SRAC-454](https://extension.okstate.edu/fact-sheets/recirculating-aquaculture-tank-production-systems-aquaponics-integrating-fish-and-plant-culture.html)
- **Fish O2 demand per feed.** Fish O2 demand is 0.25-0.5 kg O2 per kg feed. This excludes the O2 demand of solids and nitrification. — [WATTEN-CO2](https://ag.arizona.edu/azaqua/ista/ISTA7/RecircWorkshop/Workshop%20PP%20%20&%20Misc%20Papers%20Adobe%202006/8%20Gas%20Transfer/Degassing/CO2%20Control.pdf)
- **Dissolved organics.** SRAC-453 mentions dissolved organics (sugars, starches, fats, proteins) being removed by biofiltration, but gives no quantities. — [SRAC-453](https://www.srac.msstate.edu/pdfs/Fact%20Sheets/453%20Recirculating%20Aquaculture%20Tank%20Production%20Systems-%20A%20Review%20of%20Current%20Design%20Practice.pdf)

### Inferences
- Solids held longer in filters, as at UVI with 1-2 weekly cleanings and 3-7 day netting residence, will add heterotrophic O2 demand and CO2 production in situ. That links the mineralisation benefit to higher oxygen and CO2 load. The size of the link was not quantified in the sources.

### Gaps
- No BOD5 or COD per kg feed or per kg TSS was found for tilapia RAS or aquaponics.
- No turbidity (NTU) limits or NTU-to-TSS correlations were found.
- No heterotrophic O2 demand per kg of solids mineralised was found. This is needed to couple solids retention to the oxygen budget in the engine.
