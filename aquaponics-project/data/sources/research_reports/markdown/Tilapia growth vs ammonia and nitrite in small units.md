# Tilapia growth vs ammonia and nitrite in small units

Research pass for open question UQ-023, 2026-12-03, by Claude. Why do small aquaponic units lose a quarter to half of their fish growth when stocking rises within a few kg/m3? The 2026-12-02 pass (`Tilapia growth in cool, low-oxygen and crowded water.md`) ruled out low DO and tank-scale crowding and pointed at ammonia, nitrite or uneaten feed. This pass checks that.

Evidence, not a validated result. All values are candidates in Approval Batch 021. Access: Europe PMC REST (records and full-text XML) through the user's built-in browser; publisher abstracts and open-access PDFs through web-fetch.

## 1. What un-ionised ammonia does to tilapia growth

| Source | Tier, read | Fish, set-up | Finding |
|---|---|---|---|
| El-Shafai et al. 2004, Aquaculture 232:117-127 | Tier 2, abstract | 20 g Nile tilapia, 75 d, duckweed diet | No effect on growth up to 0.068 mg NH3-N/L; effect from 0.144. FCR 1.6x, 2.7x, 4.3x at 0.144, 0.262, 0.434. Authors: keep below 0.1 mg N/L. |
| El-Sherif and El-Feky 2008, via Kubitza 2026 (Global Seafood Alliance) | Tier 3 secondary | 19 g Nile tilapia, continuous | Weight gain 97, 93, 72, 42% of control at 0.01, 0.05, 0.1, 0.15 mg NH3/L. Kubitza's limit for tilapia: 0.05 mg NH3/L. |
| Lu et al. 2023, Aquaculture Nutrition (PMC10243955) | Tier 2, full text | GIFT, 4 g, 8 weeks, 28 C, pH 7.0, DO > 5, satiation | 0.88 mg/L un-ionised ammonia: final 42.0 g vs 68.5 g; feed efficiency 0.98 vs 0.81 (better); survival 93 vs 96%. Our arithmetic: intake 38 g vs 79 g, ratio 0.48. Loss came through appetite. N basis of 0.88 not stated. |
| Hargreaves and Kucuk 2001, Aquaculture | Tier 2, abstract | Blue tilapia, brief daily exposure | 0.91 mg NH3-N/L for part of each day: no change in growth or FCR. |
| Metwaly et al. 2025, Fish Physiol Biochem 51:48 (PMC11821662) | Tier 2, full text | 25 g, 74 d, 96 L aquaria, pH 7.5, 26 C | Growth loss at 0.1 and 0.2 mg/L total ammonia N (final 36.9 and 24.0 g vs 45.0 g), 47% mortality at 0.2. That is about 0.002-0.004 mg NH3-N/L (our conversion), 35 times below El-Shafai's no-effect level; set with a hobby test kit. **Not used: conflicting.** |

**Cross-check.** All agree that un-ionised ammonia lowers growth and that there is no effect at or below about 0.05-0.07 mg/L. They disagree on steepness: gain is 0.42 of control at 0.15 mg/L in one study, while intake is 0.48 at 0.88 mg/L in another. Strain (GIFT vs unnamed), diet (duckweed vs pellets) and NH3 vs NH3-N basis all differ. Tilapia 96-h LC50 is about 1.4-2.6 mg NH3-N/L (Kubitza 2026, Table 2).

**Model change (candidate, low confidence).** f_NH3 on intake capacity: 1 up to 0.068 mg NH3-N/L, straight line to 0.48 at 0.88 mg/L, held there above. Sensitivity cases: "steep" (El-Sherif points used as intake factors: 1.0 at 0.05, 0.72 at 0.1, 0.42 from 0.15) and "off" (Hargreaves and Kucuk: brief peaks may not matter). The simulation already computes NH3-N daily from TAN, pH and temperature, so the rule is location-agnostic.

## 2. Nitrite and nitrate

- No controlled Nile tilapia growth or intake trial under chronic nitrite was found (Europe PMC searches; the results were acute tests or feed-additive trials).
- Atwood et al. 2001 (N Am J Aquac 63:49-51, abstract): 96-h LC50 81 mg nitrite-N/L for 4.4 g fish, 8 mg/L for 91 g fish; chloride protects. Via Kubitza: 338 mg/L at 375 mg Cl/L for small fish.
- Kubitza 2026 (Tier 3): 0.3-0.5 mg/L nitrite can reduce growth of fish in general with chronic exposure (basis not stated); keep Cl:NO2 at 6-10:1. Nitrate: tilapia gained 29% less at 1,000 mg N/L; keep below 500 mg N/L (no citation in the text; the same article says below 100 mg N/L for RAS).
- **No nitrite term** in the model; the simulation does not track nitrite.

## 3. Do these explain the small-unit losses? No.

| Trial | Density | Fish end weight | TAN mg/L | NH3-N mg/L (our conversion) | Nitrite mg/L | Nitrate mg/L | pH | DO mg/L |
|---|---|---|---|---|---|---|---|---|
| Hadjeb 2026 (Table 1), 800 L tanks, 28-30 C | 1.5 kg/m3 | 57.2 g | 0.034 | 0.0015 | 0.011 | 1.15 | 7.80 | 5.6 |
| | 3.0 kg/m3 | 36.1 g | 0.036 | 0.0006 | 0.038 | 1.18 | 7.35 | 4.7 |
| | 4.5 kg/m3 | 29.0 g | 0.037 | 0.0002 | 0.075 | 1.35 | 6.75 | 3.95 |
| Ani 2022 (abstract ranges), Kenya | 150-450 fish/m3 | 42.6 to 25.2 g | 0.014-0.032 | about 0.001 | 0.01-0.08 | 1.11-1.34 | 7.44-7.6 | 3.83-5.35 |

Measured ammonia is 45 to 400 times below the no-effect level, and falls (not rises) with density in Hadjeb because pH fell. Nitrite peaks at 0.075-0.08 mg/L, below the general 0.3-0.5 mg/L chronic level. Nitrate is tiny. **Ammonia, nitrite and nitrate do not explain the losses.**

## 4. What is left (UQ-023 stays open, narrowed)

1. **A small-tank or social effect.** Metwaly 2025 kept water clean (50% daily exchange, DO 6-7 mg/L, fixed 3% ration) and still saw SGR fall from 0.97 to 0.64%/day as fish per 96 L aquarium rose from 10 to 25 (about 2.6 to 6.5 kg/m3 at the start). This agrees with Hadjeb and Ani and conflicts with El-Cafsi 2013 and UVI, where crowding shows only at tens of kg/m3 in bigger tanks. A context split by tank size is likely, but no source tests it.
2. **Dissolved CO2.** Hadjeb's fish-tank pH fell from 7.80 to 6.75 with density on air-stone aeration, which suggests more CO2. CO2 and alkalinity were not measured.
3. **Feed offered but not eaten, and data quality.** Hadjeb's FCR 5.2 at 4.5 kg/m3 means most feed offered did not become fish; the paper's fish count (1,350 vs 1,080 implied) and nitrate (1.2-1.4 mg/L in a fed system) carry doubt.

Evidence still needed: a small-tank density trial with measured CO2 and alkalinity, or the same density in tanks of different volume; a tilapia growth response to CO2.

## 5. Problems and counter-measures

| Problem | Counter-measure | Time frame |
|---|---|---|
| Un-ionised ammonia above about 0.05-0.07 mg NH3-N/L (high pH, warm water, new biofilter, overfeeding) | Test TAN and pH; cut feed until NH3 falls; keep pH near 7 in fish water; let the biofilter mature before full stocking | Short: feed and test. Medium: biofilter sized to feed. |
| Nitrite above about 0.3 mg/L (new or overloaded biofilter) | Add chloride (salt) to 6-10 Cl per nitrite; cut feed | Short |
| Growth falls when more fish go into a small tank, though water tests are fine | Stock small units lightly (Hadjeb's 1.5 kg/m3 grew as expected); feed to appetite and remove leftover feed; add aeration that also strips CO2; measure pH swings | Short: feeding. Medium: aeration, tank size. |

## Sources

- El-Shafai et al. 2004, doi 10.1016/s0044-8486(03)00516-7
- Lu et al. 2023, Aquaculture Nutrition, PMC10243955
- Kubitza 2026, https://www.globalseafood.org/advocate/water-quality-impacts-on-health-and-performance-of-fish-and-shrimp-part-3-the-nitrogenous-compounds-ammonia-nitrite-and-nitrate/
- Hargreaves and Kucuk 2001, doi 10.1016/s0044-8486(00)00543-3
- Metwaly et al. 2025, Fish Physiology and Biochemistry 51:48, PMC11821662
- Atwood et al. 2001, https://academic.oup.com/naja/article/63/1/49/7849245
- Hadjeb et al. 2026, doi 10.56093/aaz.v65i3.173406
- Ani et al. 2022, doi 10.1016/j.aaf.2021.03.002
