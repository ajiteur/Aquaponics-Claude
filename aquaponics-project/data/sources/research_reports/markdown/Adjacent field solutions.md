# Adjacent field solutions for the aquaponics base unit

Research report, 2026-12-10. Thread "Borrow solutions from adjacent fields" (Ajit chose option C, all nine fields, on 2026-12-10). Candidate truths ADJ_0001 to ADJ_0017 in `data/knowledge/atomic_facts/adjacent_field_facts.json`, Approval Batch 062. Lever run: `scripts/adjacent_fields.py runs/adjacent_fields.json`.

Every cost figure is a **scenario estimate, not validated**. Cost per kg excludes transport, own labour, land and packaging. Nothing here is a claim of profit, payback or viability.

## 1. Question and method

Question (Ajit, 2026-12-09): which solutions from fields that use the same devices or a similar environment could work in our unit?

Method:

1. Re-run the configurator for the base unit (100 m² tilapia + basil DWC raft) in Karnataka and the Netherlands, mid case, to get the cost shares.
2. For each of nine adjacent fields, find the practice that acts on a large cost line, and read one or more primary sources.
3. Record each finding as a candidate truth with tier, confidence, gate and corroboration.
4. Apply each lever to the live build, with each number traced to a truth, a chemistry constant or "our arithmetic".

Read method: web fetch of the full page or PDF unless the truth says "abstract only". Web-fetch summaries were re-asked for quotes before a number was used (Lessons for Agents, 2026-12-07).

## 2. Where the money goes (base unit, mid case, configurator on 2026-12-10)

Karnataka, INR 147.14 per kg of basil: fish feed 37.7 %, aeration electricity 17.7 %, pH base priced as KOH 14.5 %, pump electricity 8.8 %, polyhouse 6.6 %, make-up water 5.5 %, fingerlings 4.4 %. Electricity 19,675 kWh/yr at INR 4.80 (LT-5 mid).

Netherlands, EUR 36.01 per kg of basil: heating gas 56.0 %, fish feed 21.3 %, aeration electricity 9.3 %, fingerlings 8.7 %.

## 3. Findings by field

### 3.1 Wastewater treatment
- Aeration is often more than half of a treatment plant's energy. Plants hold DO at 1-2 mg/L with automatic control; DOE's worked example saves about 16 % (ADJ_0001, Tier 1).
- Fine-bubble diffusers transfer about 3 times more oxygen per hp than coarse-bubble or mechanical aerators, but need cleaning every 2-5 years (ADJ_0002, Tier 1). Deep basins; the ratio, not the value, carries over to shallow tanks.
- Geotextile bags with flocculant capture 96 % of solids from RAS effluent; the filtrate needs more treatment before reuse (ADJ_0012, Tier 2).
- Anaerobic sludge reactors at pH below 6 release about 25 % more P, K and Ca (ADJ_0013, Tier 1, abstract only).
- Fit: **high** for DO control and diffuser choice; **medium** for sludge dewatering (water and nutrient return; small cost line).

### 3.2 Recirculating aquaculture (RAS)
- Variable frequency drives cut pump energy by about 60 % and blower energy by 25 % at a Florida facility (ADJ_0004, Tier 1).
- Observed RAS alkalinity demand is about half of the nitrification theory, because denitrification returns alkalinity; denitrification can save 5-10 % of feed cost in lime or water (ADJ_0007, Tier 2). It removes nitrate that plants need, so it fits only a decoupled fish loop.
- Fit: **medium** for VFDs (our flow is set by a turnover rule; slowing may not be allowed); **low** for denitrification in a coupled unit.

### 3.3 Pond aquaculture
- DO-switched aerators save "considerable" energy (ADJ_0003, Tier 2, no figure).
- Indian carp ponds use farm-made mash (de-oiled rice bran, groundnut cake), but FAO assumes FCR 3:1 for mash (ADJ_0011, Tier 1). Mash fouls tank water and solids load rises. Fit: **reject** for a tank unit.
- Duckweed as 30 % of the ration (CUT_0002, CUT_0003, already in the repo). Fit: **medium**, grow area and labour not costed.

### 3.4 Insect farming for feed
- BSF meal sells at INR 195/kg (60 % protein, one listing, ADJ_0009, Tier 3), against INR 46/kg for whole fish feed. A meta-analysis finds high fishmeal substitution without harm (ADJ_0010, Tier 1).
- Fit: **low** as a bought ingredient (it replaces fishmeal inside a feed, and costs 4 times the whole feed). Own BSF on waste stays a lead (labour and waste supply not known).

### 3.5 Water treatment chemicals (lime dosing)
- Hydrated lime sells at about INR 5-20/kg in Bengaluru (ADJ_0006, Tier 3), against INR 70-99/kg for KOH. Per equivalent, lime needs 0.66 kg for each kg of KOH (chemistry constant).
- UVI dosed Ca(OH)2 and KOH in about equal amounts (PHB_0002); guidance never uses sodium bicarbonate (PHB_0005).
- Fit: **high**. Limit: KOH also supplies K to the plants, so an all-lime dose can leave basil short of K; Ca adds hardness.

### 3.6 Pool and spa equipment
- Half pump speed uses one-eighth of the energy; certified variable-speed pool pumps use about 70 % less energy (ADJ_0005, Tier 1).
- Pool covers cut heating 50-70 %, make-up water 30-50 % and chemicals 35-60 % (ADJ_0014, Tier 1). In our units the fish tanks sit inside a heated or shaded house, so the gain is smaller; no tank-cover term exists in the model.
- Fit: **medium** (pump), **medium** for NL tank covers (needs a water-heat term), **low** for Karnataka.

### 3.7 Rooftop solar and solar pumping
- KERC order of 25 Aug 2026: non-domestic rooftop PV capital cost INR 27,090-36,015 per kW incl. GST, levelised tariff INR 2.34-3.11 per kWh, CUF 19 %, life 25 years, net metering 1-1,000 kW (ADJ_0008, Tier 1).
- Our unit needs 19,675 kWh/yr. Sized to the year (11.8 kW), PV costs INR 3.2-4.3 lakh, about the whole build cost (INR 3.95 lakh). Sized to the average load (2.25 kW), all output is used on site.
- PM-KUSUM stand-alone solar pumps run in daylight only; aeration must run 24 h, so a stand-alone pump does not fit without a battery. A grid-tied PV system also stops in a power cut (no backup).
- Fit: **high** for grid-tied PV with net metering; the net-metering settlement rule (2026 Regulations) is not read.

### 3.8 Greenhouse horticulture
- A double, highly insulating screen used 44 % less heating energy than a single screen (Jan-May, Dutch cucumber trial, ADJ_0015, Tier 2). The NL build already models a single night screen.
- Heat pumps and grow lights are already levers in the Cost Levers note (2026-12-02).
- Fit: **high** for the NL test market (heating is 56 % of cost).

### 3.9 Poultry and dairy housing (cooling and ventilation)
- Pads are the most effective evaporative cooling for broiler houses; fogging is cheaper and in between; bleed 5-10 % of pad water (ADJ_0016, Tier 1).
- The Karnataka build has no fan-pad (naturally ventilated polyhouse), so cooling adds no counted cost today. Cooling acts on summer yield and fish temperature, already in the Cooling Options Compared note.
- Fit: **low** for cost per kg; a fogging option could enter the cooling comparison later.

### 3.10 Food processing and cold chain
- Zero-energy cool chambers (brick and wet sand) run 3-9 °C below ambient with 10-18 % more RH (ADJ_0017, Tier 2, vegetables, no herbs).
- Basil is chilling-sensitive (UC Davis Q&A, no threshold quoted; not recorded as a truth).
- Fit: **not now**. Post-harvest belongs to the logistics layer, which is deferred.

### 3.11 Hydroponics and vertical farms
- Already covered: no-fish baseline (PR #80), decoupled loop (PR #85), growing methods (GM truths), automatic pH dosing in hydroponics. No new cost lever found beyond what the repo holds.

### 3.12 Aquarium and koi hobby
- Airlifts below about 30 cm lift (CUT_0004) and bead or vortex filters are already in the repo. No new priced evidence found.

## 4. Ranked levers (mid case, per kg of basil; run on 2026-12-10)

| Rank | Lever (field) | Market | Change, low to high | Share of cost per kg | Fit |
|---|---|---|---|---|---|
| 1 | Rooftop PV sized to the year, net metering (solar) | KA | INR 13.7 to 32.4 | 9-22 % | High, if net metering credits at the energy charge; extra build INR 3.2-4.3 lakh |
| 2 | Double energy screen (greenhouse) | NL | EUR 0 to 8.9 | 0-25 % | High for NL |
| 3 | Hydrated lime for half to all of the KOH (water treatment, RAS) | KA | INR 9.0 to 20.6 | 6-14 % | High; K supply to basil limits the all-lime end |
| 4 | Duckweed for 30 % of ration (pond aquaculture) | KA | INR 0 to 18.3 | 0-12 % | Medium; area and labour not costed (already in Cost Levers) |
| 5 | DO-controlled blower (wastewater, ponds) | KA | INR 4.2 to 9.1 | 3-6 % | High; the high end is the build's own oxygen balance (already in Cost Levers) |
| 6 | Variable-speed pump (pool, RAS) | KA | INR 0 to 7.8 | 0-5 % | Medium; flow may not drop |
| 7 | Rooftop PV sized to the average load (solar) | KA | INR 2.6 to 6.2 | 2-4 % | High; no export needed |
| 8 | Sludge water return (wastewater) | KA | INR 0 to 4.1 | 0-3 % | Medium; bounds only |

Do not add rows that act on the same electricity: PV and DO control both cut the same kWh.

Low end of PV: power priced at KERC's levelised tariff (INR 3.11, which includes a return on capital). High end: straight-line build cost with no interest, as the configurator counts every other part. The INR 150 per HP per month fixed charge stays in both.

## 5. Gaps

- KERC 2026 net-metering settlement rule for LT-5 consumers (not read).
- VFD, DO controller and fine-bubble diffuser prices for the small unit (not found).
- Hydrated lime grade and GST; basil K need against K from feed.
- Duckweed area and labour (open since 2026-12-06).
- NL double-screen price; tank-cover term in the heat model.

## 6. Sources

See the `source_id` and `reviewed_from` fields of ADJ_0001 to ADJ_0017. Main sources: US DOE Wastewater Tipsheets 1 and 3 (2021); Boyd (2014); Neff et al., UF/IFAS EDIS FA247; ENERGY STAR pool pumps; Brune (2018); KERC DSPV tariff order (25 Aug 2026); Gougbedji et al. (2022); FAO TP 578 (2013); Losordo and Guerdat (2014); Goddek et al. (2018); DOE Energy Saver pool covers; Janse, van Weel and de Zwart (2015); University of Kentucky poultry guide ch. 9; Sundaram (2014).
