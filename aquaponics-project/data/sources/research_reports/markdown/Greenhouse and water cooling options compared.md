# Greenhouse and water cooling options compared

Research report, 2026-12-04. Thread: "Track water use per kg against other methods". Ajit approved Batch 031 and asked for this research before fan-pad cooling water is modelled: cost, alternatives and cheap tricks, cross-checked between papers, extension guides and grower forums.

Candidate truths: WAT_0022 to WAT_0025 (`data/knowledge/atomic_facts/water_use_facts.json`) and HEAT_0011 to HEAT_0019 (`data/knowledge/atomic_facts/heating_climate_facts.json`). All are candidates for Approval Batch 032. Nothing here changes the model yet. Every number marked "our arithmetic" or "scenario estimate" is not validated.

## Question

The Karnataka runs count fan-pad cooling. What does fan-pad cooling cost in water, electricity and build cost? What cheaper ways exist to keep the greenhouse air and the fish and plant water cool enough? Which should the model use, for which crop?

## What the repo already had (read first)

- Fan-pad sizing and maintenance rules (UMass, UF/IFAS AE069): 8 cfm per ft² of floor, pad within 3-4 °F of wet bulb, up to 85 % pad efficiency, pad life about 10 years. File: `notes/Equipment inventory/research-notes/structures_heating_cooling.md`.
- Indian build cost norms (MIDH 2025, in the catalog, approved for scenario use): naturally ventilated polyhouse (NVPH) Rs 1,000-1,200/m², fan-pad polyhouse Rs 1,500-1,800/m², bamboo shade net house Rs 450/m².
- HEAT_0009 (accepted): Indian NVPHs usually have no cooling device; growers open side film, sprinkle and use shade nets. Fan-pad is optional in the NABARD model project.
- HEAT_0010 (candidate): fan-pad 15-18 kWh/day for a 120 m² house in Kutch (Tier 3, computed). The configurator uses it as "runs every day", an upper bound.
- Warm-water lettuce plan (OWQ_0040, OWQ_0048, OPG_0007): wet jute on pipes, non-electric pot coolers, a converted split-AC chiller, a cooled decoupled plant loop, and lettuce only in cool months.
- Chiller COP 3.5-4.5 is a good target (Nickerson, trade magazine).
- Basil grows faster as air warms up to about 29 °C and only dips slightly at 35 °C (OWQ_0045). Basil downy mildew needs humidity above 85 % (OWQ_0046).

## Finding 1: the current Karnataka basil run pays for fan-pad electricity it may not need

The configurator run `configure_basil_dwc_karnataka` (mid case) shows "Cooling electricity (fan-pad)" as the third-largest cost: **Rs 23.3 per kg basil, 14.6 % of counted cost** (scenario estimate). It counts:

- fan-pad electricity every day of the year (upper bound),
- on a naturally ventilated structure (no fan-pad build cost),
- with no pad water.

So the run mixes two structures. It pays the running cost of fan-pad but not its build cost or its water.

## Finding 2: Bengaluru is mild; basil does not need fan-pad, lettuce may

Bengaluru normals (HEAT_0019, GKVK 1976-2022; IMD 1991-2020 in the climate table):

- Mean daily maximum: 26-34 °C, highest in March-May.
- Afternoon humidity: 34-35 % in March-April, 52-58 % in June-December. Night humidity: 77-89 %.

A naturally ventilated house runs warmer than outside:

- Vents open: +4 to +6 °C (empty house, Kutch) and +3.1 °C (crop and top shade) (HEAT_0011, Tier 3).
- Goa: monthly daytime means +1 to +5 °C (HEAT_0012).

For Bengaluru this suggests inside peaks of about 37-40 °C in March-May without shading, and about 30-35 °C the rest of the year (our arithmetic, not measured). Basil only dips slightly at 35 °C (OWQ_0045), so basil needs shade in the hot months, not fan-pad. Lettuce roots need 20-24 °C (OWQ_0040). Cooled air alone does not hold the water there, so lettuce needs water cooling or a cool-season calendar.

## Finding 3: fan-pad water is large compared with the unit's own water use

Measured fan-pad water:

| Site | Climate | Cooling water | Share of greenhouse water | Truth |
|---|---|---|---|---|
| Tucson, Arizona | Semi-arid, 38.5 °C, 15 % RH | Peak 11 L/m²/day; 1,450 L/m² over March-October | About 65 % (cooling 1,450 vs irrigation 780 L/m²) | WAT_0022 |
| Tucson, Arizona | Same | 14.8 L/m²/day vs 8.9 for irrigation; 0.145-0.387 g/m²/s rising with air exchange | — | WAT_0023 |
| Riyadh | Desert | Up to 20-35 L/m²/day in summer; 45-89 L/kg tomato | 72-85 % | WAT_0024 |
| Kutch, India | Hot semi-arid | 5-7 mm/day computed for fan-pad; fogging measured at 1/3 to 1/5 of that | — | WAT_0025 (Tier 3) |

**Bengaluru estimate (our arithmetic, scenario estimate).** Method:

- Water evaporated = airflow × humidity gain.
- Airflow: 8 cfm/ft², the extension rule.
- Pad efficiency: 85 % (UF/IFAS).
- Weather: monthly Tmax and afternoon RH from GKVK, at 920 m.
- Check: the same method gives about 1 L/m²/h for Tucson. That is inside Sabeh's measured 0.5-1.4 L/m²/h.

| Month | Tmax °C | Afternoon RH % | Air leaving pad °C | Pad water, L per m² per hour of running |
|---|---:|---:|---:|---:|
| Jan | 27.4 | 45 | 20.0 | 0.47 |
| Mar | 32.6 | 34 | 22.2 | 0.65 |
| Apr | 33.6 | 35 | 23.2 | 0.65 |
| May | 32.9 | 41 | 23.8 | 0.56 |
| Jul | 28.2 | 56 | 22.4 | 0.37 |
| Oct | 27.9 | 57 | 22.3 | 0.36 |
| Dec | 26.3 | 52 | 20.1 | 0.39 |

- For the 234 m² Karnataka basil structure, **each hour of fan-pad running uses about 80-150 L of water.** The rate is at peak afternoon conditions, so it is an upper value for each hour.
- The whole unit now buys about 674 L/day. Six hours of fan-pad running a day would about double that.
- Hours of running per day and days per year are not sourced (gap).
- Air leaving the pads would be about 20-24 °C. Bengaluru's dry season suits evaporative cooling. RH is below 60 % in the afternoons all year (HEAT_0013).

## Finding 4: costs (Karnataka, scenario estimate)

| Option | Build cost | Running cost | Water | Cools | Sources |
|---|---|---|---|---|---|
| NVPH, vents open (base) | Rs 1,000-1,200/m² (MIDH 2025) | 0 | 0 | Runs +3-6 °C above outside | HEAT_0009, HEAT_0011, HEAT_0012 |
| Shade net on the NVPH (35-50 %) | Net Rs 14-40/m² (7 IndiaMART sellers, GST not stated; one at Rs 170, excl. GST); IIHR 2009 used Rs 20/m²; life 5 yr | Labour to fit and remove | 0 | Shading "is required during summer" (ICAR Goa); 30 % shade may not cut temperature by 30 % (SRAC 5008) | catalog shade net life; Sreenivasa Murthy 2009 |
| Whitewash or reflective coating | Not priced (gap) | Re-apply each season | 0 | Whitewash: rise 10.8 → 7.4 °C, light −32 to −41 % (HEAT_0014). NIR coating: max −3.7 to −7.1 °C, light −5 % (HEAT_0015) | HEAT_0014, HEAT_0015 |
| Fogging | NHB lists "drip and fogger" in a model (ambiguous); not priced | Pump power not sourced | 1/3 to 1/5 of fan-pad | Up to 10 °C (HEAT_0013); raises humidity: basil downy mildew risk (OWQ_0046); nozzles clog with hard water (HEAT_0018) | HEAT_0013, WAT_0025 |
| Fan-pad polyhouse | Rs 1,500-1,800/m² (MIDH 2025), about Rs 500-600/m² more than NVPH; about Rs 1.4 lakh more for 234 m²; pads Rs 30-100/ft² and exhaust fan Rs 19,800-20,500 each (one IndiaMART seller, Tier 3) | 15-18 kWh/day per 120 m² (Tier 3) at Rs 4.40/kWh (LT-5) plus Rs 150/HP/month; Rs 23.3/kg basil if run every day | 80-150 L per hour of running for 234 m² | Air to about 20-24 °C in Bengaluru (our arithmetic) | HEAT_0010, WAT_0022-0025 |
| Earth-tube heat exchanger | About US$5,000, close to the rest of the greenhouse (Kutch) | 20-24 kWh/day | 0 | −0.6 °C better than vents open (3.1 → 2.5 °C gain) | Sharan 2007, 2009 |

## Finding 5: cooling the water, not the air

| Trick | Evidence | Reliability |
|---|---|---|
| Shade over fish tanks and sump | Net over a tilapia pond: 29.68 → 28.43 °C (HEAT_0016). 40 % PV shade cooled ponds with no growth loss (HEAT_0017). Growers report it as the first fix (HEAT_0018). | Tier 1 + Tier 3, corroborated |
| Bury or insulate the sump; light-coloured tanks | Grower reports. A buried sump under full shade still reached 90 °F (32 °C) in South Florida (HEAT_0018). | Tier 3 |
| Fans over the water surface | 3-5 °F (1.7-2.8 °C) drop, one report (HEAT_0018). | Tier 3, single report |
| Wet jute on pipes; pot coolers | Up to 5 °C lower; 26-28 °C held at 30-46 °C air (OWQ_0048, OPG_0007). | Tier 1, single study |
| Chiller on a decoupled plant loop | Split-AC conversion cooled 25 L from 27.6 to 17 °C in 18 min (warm-water lettuce report); good COP 3.5-4.5. | Tier 1 + trade |
| Lettuce only in the cool months; basil in the hot months | Follows from OWQ_0040 and OWQ_0045. | Inference |
| Does **not** work (growers) | Ice, water changes and aerators (HEAT_0018). | Tier 3 |

**Tilapia is not the problem.** Tilapia prefers 27-32 °C (OWQ_0037), and the water model assumes 27-29 °C. Tank shade is cheap insurance against peaks above 32 °C.

## Recommendation (for Approval Batch 032)

1. **Basil, Karnataka:** model a naturally ventilated polyhouse with a 35-50 % shade net in March-May, and no fan-pad. Shade the fish tanks. Fan-pad stays as a swap option with all three of its costs:
   - build cost: the MIDH fan-pad structure;
   - electricity;
   - pad water.

   Effect: drops about Rs 23/kg of fan-pad electricity. The shade net adds about Rs 0.3-0.8/kg (234 m² × Rs 14-40 ÷ 5 yr ÷ 2,420 kg; our arithmetic).
2. **Lettuce, Karnataka:** keep the cool-season calendar and the water-cooling options from the warm-water lettuce plan. Fan-pad stays a costed swap. Air cooling alone does not hold roots at 20-24 °C.
3. **Model change:** when fan-pad is on, count its water. Method:
   - Add a sixth term, `cooling_l`, to the water balance.
   - Compute it from monthly Tmax and afternoon RH, airflow and pad efficiency.
   - Make hours of running a stated input range.
   - Price the fan-pad structure, not the NVPH, when fan-pad is on.
4. **Do not model fogging for basil** (downy mildew risk at high humidity) or the earth-tube exchanger (cost).

## Gaps

- No measured inside temperature for a Bengaluru NVPH, shaded or unshaded.
- No measured fan-pad water or kWh in South India. Duty hours are unknown.
- No price for whitewash or reflective coating in India.
- No price for fogging. No fogger pump power.
- No Bengaluru water-temperature record for an aquaponic tank.
- Afternoon RH reading hour is not labelled in the GKVK table.
- The Jimenez whitewash and Lee 2025 shading results are from abstracts only.

## Sources read (2026-12-04)

- Sabeh NC, Giacomelli GA, Kubota C 2011, Trans. ASABE 54(3):1069. Tier 1.
- Sabeh NC, Giacomelli GA, Kubota C 2006, Acta Hort 719:409, DOI 10.17660/ActaHortic.2006.719.46. Tier 1.
- Tsafaras I et al. 2021, Agricultural Water Management 250:106807, DOI 10.1016/j.agwat.2021.106807. Tier 1.
- Sharan G 2007, IIMA WP 2007-09-04; Sharan G, Madhavan T 2009, IIMA WP 2009-11-04. Tier 3.
- Gupta MJ, Thangam M, Arunachalam V 2020, Acta Hort 1271:227. Tier 1.
- NSW DPI, Evaporative cooling (web page). Tier 2.
- Pickens JM, Danaher J 2016, SRAC 5008. Tier 2.
- Jimenez S et al., Indian J. Agric. Res. 44(2):131 (abstract). Tier 2.
- Chen W-L et al. 2022, Acta Hort 1353:279, DOI 10.17660/ActaHortic.2022.1353.35 (abstract). Tier 1.
- HortScience Jan 2022, NIR reflective coating, asparagus, Taiwan (abstract). Tier 1.
- Dayrit GB et al. 2023, Fishes 8(6):322, DOI 10.3390/fishes8060322. Tier 1.
- Lee Y-C et al. 2025, Fishes 10(10):490, DOI 10.3390/fishes10100490 (abstract). Tier 1.
- Jimenez EBT, Bartolome ZP 2023, Philippine Journal of Fisheries 30(2):155. Tier 2.
- Singh RK et al. 2022, Indian Horticulture Jan-Feb 2022:36 (ICAR). Tier 2.
- ICAR Goa Extension Folder 62 (coloured capsicum in NVPH). Tier 2.
- Sreenivasa Murthy D et al. 2009, J. Hortl. Sci. 4(2) (IIHR Bangalore). Tier 1.
- UAS Bangalore, GKVK monthly weather normals 1972-2022. Tier 1.
- IndiaMART category and product pages for shade nets and cooling pads, read 2026-12-04. Tier 3 prices.
- Grower forums and blogs: Youngblood (Las Vegas), r/aquaponics (South Florida), Physics Forums (South Africa), MonsterFishKeepers, Thaivisa, Go Green Aquaponics. Tier 3.

Could not read:

- the ISSCA/ICRISAT protected cultivation PDF (redirect);
- the IMD Bengaluru climate PDF (wrong page);
- Kale et al. 2006, J. Agrometeorology (no abstract);
- the Pantnagar polyhouse study (abstract has rankings only).
