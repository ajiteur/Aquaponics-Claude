# Location Factors

Why the site matters, what extra equipment each local condition forces, and how that reaches cost per kg. Written by hand (2026-12-02). Numbers from the cost tool are **scenario estimates, not validated**. The truths linked here are the evidence; this note only joins them up.

How to read it: each factor has one row in the table, then a short section with its truths, the model that uses it and its gaps. "Wired" means `scripts/configure_system.py` already turns the factor into cost for a location; "stored" means the evidence is in the repo but no model uses it yet.

## The factors at a glance

| Factor | Why it matters | Equipment it forces | How it reaches cost per kg | State |
|---|---|---|---|---|
| [[#Altitude]] | Thinner air holds less oxygen in water | Bigger blower or more diffusers | Aeration kWh × power price | Wired, report-only |
| [[#Air temperature]] | Sets heating in cold sites and cooling in hot ones | Boiler or heat pump, screens; fan-pad, shade net | Gas or kWh per m² ÷ kg per m² | Wired (NL heat, KA fan-pad) |
| [[#Water temperature]] | Fish growth, appetite, oxygen and NH3 all move with it | Water heater or chiller, insulation | Not costed: water is assumed held at 27-29 °C | Stored, not modelled |
| [[#Sunlight and daylength]] | Plant yield follows the light reaching the crop | Grow lights (and their heat) | Fewer kg per m², so every cost is spread thinner | Wired for NL; KA missing radiation |
| [[#Humidity]] | Leaf disease (downy mildew, botrytis) | Ventilation, HAF fans, dehumidifier, rain cover | Not costed | Stored as draft rules only |
| [[#Source-water chemistry]] | Tap or borewell alkalinity sets the pH balance | Base (KOH, lime) or acid dosing, possibly RO | kg of base per kg feed × price | Wired (base); acid for hard water missing |
| [[#Power price and reliability]] | Pumps and air run 24 h; a cut stops aeration | Generator, inverter, battery or UPS | kWh × tariff (wired); backup kit not costed | Price wired; reliability missing |
| [[#Water price]] | Make-up water replaces evaporation and losses | Rainwater tank, borewell (alternatives) | m³ per year × tariff | Wired |
| [[#Land]] | Grow area needs about 2.3 times its size in land | None, but sets rent or purchase | Not costed | Ratio stored; no land price |
| [[#Labour]] | Most published farms spend half their cost on labour | Automation (feeders, dosing) to save hours | Hours × wage (owner hours reported, not costed) | Wages stored; hours per task are a candidate model ([[Learnings/Labour Hours per Task|Labour Hours per Task]], Batch 052) |
| [[#Subsidies and tax]] | Capital grants and VAT/GST change what is paid | None | VAT views wired; subsidy not applied | VAT wired; subsidy candidates only |

## Altitude

- **Why:** water at altitude holds less oxygen. At about 880 m saturation is about 90% of the sea-level value ([[Truths/Oxygen and Water Quality/OWQ_0013 Dissolved oxygen saturation at altitude is about 90 percent of the|OWQ_0013]], [[Truths/Oxygen and Water Quality/OWQ_0012 Fresh-water dissolved oxygen saturation follows the Benson & Krause|OWQ_0012]]). Holding the same 5 mg/L leaves less driving force, so each kWh of air moves less oxygen ([[Truths/Components and Design/OWQ_0014 Diffused-air aerators deliver about 1-3 lb O2 per hp-h (about 0.6-1.8|OWQ_0014]], [[Truths/Components and Design/OWQ_0015 Aquaculture aerators transfer only about 40-60 percent of their|OWQ_0015]]).
- **Equipment:** more air capacity (blower size or diffuser count).
- **Model:** `src/oxygen_aeration.py`, `site_models.oxygen_balance.elevation_m`. Bengaluru 920 m and Netherlands 0 m are approved for scenario use (Batch 013). See [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]].
- **Cost effect (scenario estimate):** in the Karnataka build, with aeration costed from the oxygen balance, 920 m instead of sea level raises aeration from ₹11.7 to ₹17.0 per kg of basil. Mid cost per kg goes from ₹143.3 to ₹148.6 (+3.7%). In the high-cost case it goes from ₹223 to ₹261 (+17%), because the worst-case aerator efficiency stacks with the thin air. Today the shipped runs cost aeration from the blower's rated power, so altitude does not yet change their totals.
- **Gaps:** an official station elevation for Bengaluru (920 m is Tier 3), the SAE of shallow airstones, and one measured aeration kWh from a working system.

## Air temperature

- **Why:** a cold site pays to heat the greenhouse; a hot site pays to cool it, or loses yield above the crop's comfort range.
- **Truths:** De Bilt normals [[Truths/Energy and Climate/HEAT_0001 De Bilt (KNMI station 260) 1991-2020 normals mean temperature 10.5 C|HEAT_0001]]; Bengaluru normals [[Truths/Energy and Climate/HEAT_0002 Bengaluru city (IMD 43295) 1991-2020 normals mean daily maximum 26.9|HEAT_0002]] and record lows [[Truths/Energy and Climate/HEAT_0003 Bengaluru record lows since 1901 fall below 10 C in January (7.8),|HEAT_0003]]; cover heat loss [[Truths/Energy and Climate/HEAT_0004 Greenhouse cover heat-loss coefficients (W per m2 K) single glass|HEAT_0004]]; KEMA heat demand [[Truths/Energy and Climate/HEAT_0007 KEMA (2012) modelled heat demand for a 2 ha Venlo greenhouse radish|HEAT_0007]]; no Dutch basil heat figure [[Truths/Energy and Climate/HEAT_0008 No published Dutch heat demand for basil or herbs was found (KWIN,|HEAT_0008]]; Indian polyhouses unheated [[Truths/Energy and Climate/HEAT_0009 Naturally ventilated polyhouses in India typically have no heating or|HEAT_0009]]; fan-pad electricity [[Truths/Energy and Climate/HEAT_0010 A fan-pad cooled 120 m2 polyhouse in semi-arid North-West India would|HEAT_0010]]; gas to heat [[Truths/Energy and Climate/CD_0012 Burning 1 m3 of Dutch natural gas in a greenhouse boiler delivers|CD_0012]]; heat pump COP [[Truths/Energy and Climate/CD_0011 Air-water heat pumps in Dutch greenhouse case studies reach a|CD_0011]].
- **Equipment:** Netherlands: boiler or heat pump, pipe rail, night screen. Karnataka: fan-pad (fans, pads, pump), shade net, and possibly cold-night protection for basil.
- **Model:** `src/heat_demand.py`; `site_models.heat_demand` and `site_models.cooling`. See [[Concepts/Greenhouse Heat Demand|Greenhouse Heat Demand]], [[Concepts/Greenhouse Cooling|Greenhouse Cooling]], [[Concepts/Site Climate Data|Site Climate Data]].
- **Cost effect (scenario estimate):** Netherlands unlit basil, heating gas is €20.16 of €36.09 per kg mid (56%). Karnataka fan-pad electricity, run every day (an upper bound), is ₹23.3 of ₹157.7 per kg mid (15%).
- **Gaps:** boiler and heating installation price (NL), fan-pad hardware price and days of use per year (KA), and the basil heat setpoints extrapolate the heat model beyond its 8-15 °C calibration.

## Water temperature

- **Why:** tilapia grow best at 27-29 °C and stop feeding below about 17 °C ([[Truths/Fish Growth and Feed/FISH_0005 Optimum tilapia growth temperature is reported as 27 to 29 C (SRAC|FISH_0005]], [[Truths/Fish Growth and Feed/FISH_0003 Tilapia stop feeding below about 17 C (63 F)|FISH_0003]], [[Truths/Fish Growth and Feed/OWQ_0032 Nile tilapia have lethal temperature limits of about 11-12 C and 42|OWQ_0032]]). Warm water holds less oxygen and carries more toxic NH3 ([[Truths/Nitrogen Cycle/WARN_0003 Warmer water has more toxic NH3 at a given pH than cooler water|WARN_0003]]). Plants and nitrifiers have their own ranges ([[Truths/Oxygen and Water Quality/OWQ_0033 Aquaponics guides give water temperature ranges of 22-32 C for|OWQ_0033]]).
- **Equipment:** water heater (NL), chiller or shading and insulation (hot sites), tank insulation.
- **Model:** none for cost. Both shipped runs assume the water is held at 27-29 °C; neither prices holding it there. The fish growth model does slow fish in cool water. See [[Concepts/Water Temperature Limits|Water Temperature Limits]], [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]].
- **Since then:** the temperature bands per species, and how to heat, cool and measure the water, are in [[Project/Water Temperature Targets|Water Temperature Targets]], [[Project/Warm Water Lettuce Plan|Warm Water Lettuce Plan]] and the concept [[Concepts/Water Temperature Control and Measurement|Water Temperature Control and Measurement]] (Batches 014 and 015).
- **Gaps:** a water heat balance (tank losses against air temperature) that would cost the heating or chilling, and Karnataka water temperatures through the year.

## Sunlight and daylength

- **Why:** basil yield falls steeply below a daily light integral of about 13 mol/m²/day ([[Truths/Plants and Light/BYR_0003 Basil fresh mass is far lower at a DLI of about 5.5 than at about 13|BYR_0003]]). Sun reaching the crop = radiation × PAR conversion × cover transmission ([[Truths/Plants and Light/SLM_0001 Daily global solar radiation converts to a PAR daily light integral|SLM_0001]], [[Truths/Plants and Light/SLM_0002 Greenhouse covers pass roughly 35 to 70 percent of outside light to|SLM_0002]]). Daylength enters only through monthly radiation; photoperiod effects are not modelled.
- **Truths for lamps:** [[Truths/Plants and Light/SLM_0004 In a Venlo glasshouse at Knoxville, Tennessee (36 N), 'Genovese'|SLM_0004]], [[Truths/Plants and Light/SLM_0005 In a Wageningen trial greenhouse (Katzin et al. 2020), supplemental|SLM_0005]]. Bengaluru sunshine hours only: [[Truths/Plants and Light/SLM_0003 At GKVK (UAS Bangalore) mean bright sunshine runs about 8.8 to 9.6|SLM_0003]].
- **Equipment:** grow lights; their heat partly replaces heating gas.
- **Model:** `site_models.light_limited_yield` and `site_models.supplemental_lighting`, `scripts/lighting_sweep.py`. See [[Concepts/Daylight and DLI|Daylight and DLI]], [[Concepts/Supplemental Lighting|Supplemental Lighting]].
- **Cost effect (scenario estimate):** unlit Dutch basil gets 38-65% of the anchor yield (1,252 instead of 2,420 kg a year on 100 m²), which roughly doubles every per-kg cost. Lit to 80% of plateau it is €22.89 per kg mid (€17.36 to €29.50) instead of €36.09.
- **Gaps:** Bengaluru global radiation and the Indian polyhouse's light transmission, so Karnataka yield stays at the UVI anchor (probably optimistic in the monsoon months).

## Humidity

- **Why:** wet leaves and high humidity trigger basil downy mildew and botrytis; the monsoon raises this risk under a shade net with no rain cover.
- **Evidence:** draft rules only, in `data/knowledge/models/greenhouse_climate_models.json` (downy mildew and botrytis triggers, morning drying, HAF fans, dehumidification, VPD). No truth carries a site's humidity yet.
- **Equipment:** ventilation, horizontal air-flow fans, dehumidification or heating to dry leaves (NL), rain cover instead of a shade net (KA monsoon).
- **Cost effect:** not costed. The swap list notes the shade-net trade-off in words only.
- **Gaps:** monthly humidity normals for both sites, a disease-loss rate, and a priced ventilation or dehumidifying part.

## Source-water chemistry

- **Why:** nitrification makes acid; source water with alkalinity offsets part of it. Dutch tap water carries about 95-155 mg/L alkalinity as CaCO3 ([[Truths/pH and Alkalinity/PHB_0009 Dutch tap water typically carries 116 to 190 mg per L bicarbonate|PHB_0009]]). South Indian borewell water is often far harder: 88-530 mg/L in Bengaluru wells ([[Truths/pH and Alkalinity/PHB_0011 South Indian borewell water is often highly alkaline and hard|PHB_0011]], [[Truths/pH and Alkalinity/PHB_0010 India's drinking-water standard IS 105002012 sets total alkalinity at|PHB_0010]]). Target: at least 100 mg/L in aquaponics ([[Truths/pH and Alkalinity/OWQ_0031 Extension guidance keeps alkalinity at 50-100 mg per L as CaCO3 or|OWQ_0031]]).
- **Equipment:** base dosing (KOH, calcium hydroxide) for soft water; acid dosing or RO for very hard water; a pH meter and test kit either way.
- **Model:** `src/ph_buffer.py`; `site_models.ph_base_dosing` (rule `ph_base_g_per_kg_feed`, UQ-019 open). See [[Concepts/Source Water Alkalinity|Source Water Alkalinity]], [[Concepts/Alkalinity and Base Dosing|Alkalinity and Base Dosing]].
- **Cost effect (scenario estimate):** Karnataka pH base ₹9.1 per kg mid (6%), ₹0.9-20.8 across the cases. Netherlands has no KOH price, so it shows as a gap.
- **Gaps:** acid for hard borewell water, Ajit's own tap-water alkalinity, and a Dutch KOH price.

## Power price and reliability

- **Why:** pumps and air run around the clock, so the tariff sets a large share of cost in a warm, cheap-labour market. A long power cut stops the pumps and the air, which puts the fish at risk (backup practice is a draft rule, not a sourced survival time).
- **Evidence:** Karnataka LT-5 tariff ₹4.40-5.20/kWh and NL €0.24-0.26/kWh (location inputs, Batch 008); Dutch greenhouse energy use [[Truths/Energy and Climate/UE_0011 Average energy use of Dutch greenhouse horticulture was 0.99 GJ per|UE_0011]]; a measured raft system [[Truths/Energy and Climate/OWQ_0020 A small raft aquaponics system in Baltimore used 19,526 kWh of|OWQ_0020]]. Backup practice is a draft rule in `pump_aeration_models.json`.
- **Equipment:** generator, inverter with battery, or UPS for the air pump. NL generators and an India inverter are in the catalog, but most have no lifetime, so their yearly cost shows as a gap.
- **Cost effect (scenario estimate):** Karnataka electricity (aeration, water pump and fan-pad) is ₹62.3 of ₹157.7 per kg mid (40%). Netherlands electricity is about 10% unlit, and about 18% once lights are on.
- **Gaps:** outage frequency and duration per site, backup sizing rule, backup part lifetimes, and the LT-5 fixed charge (₹150 per HP per month).

## Water price

- **Why:** make-up water (about 251 m³ a year in the 100 m² build) is bought at the local tariff.
- **Evidence:** Bengaluru BWSSB non-domestic ₹60-99/kL in a Karnataka-only slot; Vitens supply area for NL. See [[Components/Catalog/Running Inputs|Running Inputs]].
- **Equipment:** a rainwater tank or borewell could replace mains water (then source-water chemistry changes).
- **Cost effect (scenario estimate):** Karnataka ₹8.2 per kg mid (5%); Netherlands €0.32 (1%).
- **Gaps:** borewell or rainwater as a priced alternative; other Indian state tariffs are proxies.

## Land

- **Why:** the UVI system needs about 2.3 m² of land per m² of grow area ([[Truths/Components and Design/CD_0004 The UVI aquaponic system occupies about 0.05 ha (500 m2) of land for|CD_0004]]); the 100 m² build plans 234 m².
- **Cost effect:** not costed. Land, rent and permits are outside the configurator's scope note.
- **Gaps:** land rent or purchase price per m² for any site.

## Labour

- **Why:** labour was 48% of operating cost in the Hawaii farm and 62-67% in Purdue's farms ([[Truths/Costs and Economics/UE_0002 In the Hawaii model aquaponics farm, labour was 48% of year-1|UE_0002]], [[Truths/Costs and Economics/UE_0004 In Purdue's representative Indiana basil-and-tilapia aquaponics|UE_0004]], [[Truths/Costs and Economics/UE_0005 A 2022 techno-economic analysis of a tilapia-lettuce aquaponics|UE_0005]]). At the comparison exchange rate, the Dutch wage is more than 20 times the Karnataka one.
- **Evidence:** NL €16-19/h, Karnataka ₹76.82/h (location inputs, low confidence). See [[Concepts/Labour|Labour]].
- **Cost effect (scenario estimate):** the builds are owner-operated, so labour is reported, not costed: about 831 h a year mid. Priced at the local wage that would be about €6.1-7.2 per kg for lit Dutch basil (2,186 kg) and about ₹26 per kg in Karnataka (2,420 kg).
- **Gaps:** hours per task now have a candidate model ([[Learnings/Labour Hours per Task|Labour Hours per Task]], Batch 052: about 3-9 h a week for the starter unit, not costed); raft wash, fish harvest and basil hours per kg stay weak. Current state wage rates (only Telangana has one).

## Subsidies and tax

- **Why:** Indian protected-cultivation schemes refund part of the polyhouse cost; VAT/GST changes what a registered farm pays.
- **Evidence:** MIDH and NHB polyhouse cost norms [[Truths/Components and Design/CD_0010 Indian government horticulture cost norms put a naturally ventilated|CD_0010]]; state subsidy rates (Telangana 75-95%, Karnataka about 75%, Andhra Pradesh ₹422/m²) are candidates in `data/catalog/candidates_batch_002_v0.jsonl`, mostly Tier 3 or old. VAT/GST rules live in the catalog's `tax_rules`.
- **Cost effect (scenario estimate):** VAT views are wired: NL mid €36.09 with VAT, €31.91 without. A subsidy has a small effect on cost per kg, because all build costs together are only about ₹15.9 of ₹157.7 per kg in Karnataka. Even a 75% grant on every part would cut at most about ₹11.9 per kg (8%); on the polyhouse alone about ₹7.3 (5%). A subsidy matters more for the cash needed up front than for cost per kg.
- **Gaps:** current Karnataka, Telangana and Andhra Pradesh state tables, GST basis on Indian prices, and any Dutch support scheme.

## Does the unit cost clear the price? (scenario estimate, not validated)

Counted cost per kg of basil from `run.bat configure_basil_dwc_nl` and `configure_basil_dwc_karnataka` (100 m² tilapia + basil raft), against the approved basil price bands. Counted cost leaves out owner labour, land, packaging, logistics, cooling hardware, heating installation and unsold produce, so the real gap is wider than shown.

| Site | Counted cost per kg (low / mid / high) | Basil price band | Reading |
|---|---|---|---|
| Karnataka polyhouse | ₹134 / 158 / 187 | ₹100-250 (Ajit, approved) | At ₹100 the price is below counted cost in every case; at ₹250 it is above it in every case. It depends on reaching the upper part of the band. |
| Netherlands, unlit | €22.84 / 36.09 / 59.84 | €7-9 (CBI 2020, approved) | Price below counted cost in every case. |
| Netherlands, lit to 80% of plateau | €17.36 / 22.89 / 29.50 | €7-9 | Still below counted cost in every case. |

What moves it most by site: Netherlands, heating and light; Karnataka, electricity (cooling and aeration), then pH base and water. Altitude is a real but small effect in Karnataka at mid values (+3.7%) and a large one in the worst case (+17%).

## What is wired, and next steps

Already wired per location in the configurator: heat demand, fan-pad cooling, light-limited yield, grow lights, pH base, oxygen balance with elevation (report-only), power and water prices, wages (reported), and VAT views. No new wiring was added in this pass, because the other factors have no model or no data yet.

Next steps, in the order they would change cost per kg:

1. Bengaluru global radiation and polyhouse light transmission, so Karnataka yield gets the same light limit as the Netherlands.
2. A water heat balance (heating or chilling the fish water), once the water-temperature research lands.
3. Decide whether aeration is costed from the oxygen balance (`apply_to_aeration_energy`) so altitude counts in the totals.
4. Acid dosing for hard borewell water, and Ajit's tap-water alkalinity test.
5. Backup power: outage data per site, a sizing rule and part lifetimes.
6. Land rent per m² and labour hours per task, then cost owner labour as a sensitivity case.
7. State subsidy tables, applied as their own tag against build cost.
8. Humidity normals and a disease-loss rate.
9. Later, a single "site profile" per location (elevation, climate, source water, tariffs, land, wage, subsidy) so a new market is one file, not edits in several places.

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Markets/Netherlands|Netherlands]]
- [[Markets/India|India]]
- [[Learnings/Simulation Findings Log|Simulation Findings Log]]
- [[Learnings/Swap Trade-offs|Swap Trade-offs]]
- [[Learnings/Cost Levers|Cost Levers]]
