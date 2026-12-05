# Setup and maintenance parts and practice

Research report, 2026-12-05. Thread "Cost the nursery, tanks and maintenance". Approval Batch 044.

**Question (Ajit, 2026-12-05):** do we have research on the components and costs to set up the nursery, the fish tanks and the grow tanks, on the timing of maintenance, on the parts and consumables needed for maintenance, and on what to avoid, with the reasons why?

**Scope:** only the gaps found by a repo audit on 2026-12-05 (see "Audit" below). Prices for the two test markets (Netherlands, India), with and without VAT/GST. Costs exclude transport, own labour, land and packaging.

**Method:** web reads of FAO TP 589 (FarmHub mirror), SRAC 454, university extension sheets, a US government technical bulletin, maker manuals, a trade magazine, and retail and marketplace listings. Each source has a tier per the Trusted Source Map. Quotes are word for word. The Indian GST state rate chart (comtax.wb.gov.in) could not be read (robots.txt and proxy block), so GST rates rest on the GST Council press release and one Tier 3 rate list.

**Outputs:**

- Truths MNT_0001-0015 (candidates): `data/knowledge/atomic_facts/maintenance_materials_facts.json`.
- Prices (candidates, not wired into cost per kg): `data/catalog/candidates_batch_044_v0.jsonl` (16 priced items, 1 GST rule, 8 gaps).
- Answer note: `knowledge-vault/Learnings/Setup and Maintenance Guide.md`.

## Audit: what the repo already had

| Area | Already in the repo | Gap filled in this pass |
|---|---|---|
| Seedling nursery | Days, readiness, conditions (NUR, NCD), 10 nursery problems, tray area (`src/nursery.py`), seed and plug-cell prices | Tray, plug, heat mat, hood and light prices (NL); tray and cocopeat prices (India) |
| Fish tanks | IBC used/new (NL), PVC tarpaulin, FRP, cement (India); UVI lives | Tank materials to use and avoid (FAO, Aqu@teach, NIH); NL round tank; bulkheads (NL, India) |
| Grow units | DWC liner, rafts, walls, NFT channel, expanded clay | Liner life 12-15 yr (SRAC 454); raft and canal care; media to avoid; India net pots |
| Maintenance timing | FAO routine (FFP_0002), daily pump check (PRB_0005), UV lamp yearly | Per-component intervals: pump, air pump diaphragms, air stones, pH probe, clarifier, filter netting, rafts, media beds |
| Maintenance parts | Test kits, probe care, UV lamp, KOH, nutrient salts | Diaphragm set, air stones, diffusers, pH probes (NL, India) |
| What to avoid | IBC residues, home-made EPS rafts, power loss, no baking soda | Galvanised/zinc, copper and brass, cadmium solder, porous or delaminating materials, unsealed concrete, limestone media, neoprene liners, reused pipes, clear pipes |

## Sources read

| Source id | Source | Tier | What it gave |
|---|---|---|---|
| `fao_tp589_somerville_2014` | FAO TP 589 (FarmHub mirror): essential components, DWC, media bed, routine management | 1 | Tank, pipe and media materials; pump care; raft care; daily, weekly, monthly component tasks |
| `srac_454_rakocy_masser_losordo_aquaponics` | SRAC 454 (Rakocy, Masser, Losordo 2006) | 1 | UVI cleaning intervals; 20-mil PE liner 12-15 yr; neoprene liners not recommended |
| `necafs_cleaning_sanitizing_ponics` | NECAFS / UVM Extension, cleaning and sanitising | 1 | Raft sanitising between crops; sanitiser types; no FSMA frequency |
| `vt_spes_464_dwc_2023` | Virginia Tech SPES-464 (Mullins et al. 2023), DWC | 1 | Insulation boards shed flakes; protect liners from punctures |
| `umd_em_2023_0698_low_cost_aquaponics` | UMD Extension EM-2023-0698 (Franchini, Izursa, Little 2024) | 1 | Low-cost IBC build parts list (US, 2023); 10 % water a week lost |
| `osu_aquaponics_fact_sheet` | Oklahoma State University Extension, Aquaponics fact sheet (Underwood) | 1 | Avoid unlined metals, uncoated concrete, some recycled plastics; PVC/CPVC safe |
| `ufifas_fa13_copper_watson_yanong` | UF/IFAS FA-13, Use of Copper in Freshwater Aquaculture (Watson, Yanong) | 1 | Copper kills fish at low alkalinity |
| `pib_gst_council_56th_2025` | PIB, 56th GST Council recommendations (3 Sep 2025) | 1 | Changed GST rates from 22 Sep 2025 |
| `aquateach_farmhub_fish_tank` | Aqu@teach (Erasmus+ course), The fish tank | 2 | Avoid galvanised (zinc); PE best outdoors; PP porous; PVC brittle below 0 °C |
| `nih_orf_tb_aquatic_facilities_water_2012` | NIH ORF technical bulletin, Aquatic Facilities Part II: Water (2012) | 2 | Zinc, copper/brass, cadmium leach from fittings; avoid porous or delaminating materials |
| `hiblow_hp_series_maintenance_guide` | Hiblow HP-series maintenance guide | 3 | Replace diaphragms and valves every 1-1.5 years |
| `oase_aquamax_eco_twin_manual` | OASE Aquamax Eco Twin manual | 3 | Clean pump at least twice a year; no aggressive cleaners |
| `hill_2020_hatchery_international_air_stones` | Hatchery International (Hill 2020) | 3 | Service and sand air stones yearly; replace cracked stones; keep spares |
| `hanna_ph_electrode_life_kb` | Hanna Instruments knowledge base | 3 | pH electrodes last 1-2 years |
| `bluelab_care_calibration_maintenance` | Bluelab care page | 3 | Calibrate pH monthly; store in KCl, refresh weekly |
| `cleartax_gst_rates_2025` | ClearTax GST rate list (after 22 Sep 2025) | 3 | Unchanged rates: plastics 18 %, compressors 18 %, fish feed 0 % |
| `retail_nl_plukkers`, `retail_de_growmart`, `retail_nl_123led`, `retail_nl_toppy`, `retail_eu_bluelab` | NL and EU retail listings | 3 | Nursery, fitting and spare-part prices (NL) |
| `indiamart_seedling_trays`, `indiamart_cocopeat_blocks`, `indiamart_net_pots`, `indiamart_tank_adapters`, `indiamart_bubble_diffusers`, `indiamart_ph_electrodes` | IndiaMART category pages | 3 | India list prices, several sellers each |

## Key findings

1. **Maintenance intervals are now sourced for the main wear parts.** Diaphragm air pumps: new diaphragms and valves every 1-1.5 years (maker). pH probes: last 1-2 years, calibrate monthly (two makers). Air stones: service yearly, replace when cracked (trade column plus FAO). Submersible pump: clean the inlet filter every 2-3 weeks (FAO), the whole pump at least twice a year (maker). The intervals in `data/knowledge/components/component_library.json` stay unsourced placeholders; this pass does not change them.
2. **Cleaning frequency depends on scale.** FAO small units clear the clarifier daily and clean filters monthly. The UVI commercial unit removes clarifier solids three times a day and cleans filter netting once or twice a week. This is a context split, not a conflict.
3. **What to avoid has a clear reason each time.** Galvanised parts leach zinc; copper, brass and their solder leach copper and cadmium; plain metal rusts; unsealed concrete leaches minerals; limestone media raises KH and pH; used containers keep toxic residues that washing cannot remove; clear pipes grow algae; insulation board sheds flakes; neoprene liners are not recommended.
4. **Food safety and biofilter care pull in two directions for rafts.** FAO says clean rafts but do not let them dry, to keep the bacteria. The food-safety extension says clean and sanitise rafts between crops with a labelled sanitiser. Both can hold if sanitiser never reaches the fish water. No source gives a tested method.
5. **Liner life may be longer than the catalog assumes.** SRAC 454 gives 12-15 years for a 20-mil PE liner. The catalog uses the UVI 10-year depreciation life. This is a candidate for the liner rows, not a change.
6. **India GST changed on 22 September 2025.** Agricultural and horticultural machinery, drip and sprinklers, and fish nets went from 12 % to 5 %. Instruments for chemical analysis (pH meters) went from 18 % to 5 % per the press release; one rate list still shows 18 %. Plastics stay at 18 %. Fish feed is 0 %.

## Prices (candidates)

See `data/catalog/candidates_batch_044_v0.jsonl` for each row's tax tag, reliability and URL. Where a listing does not say whether VAT/GST is in the price, the with and without views give a bound that covers both readings.

| Item | Market | Price as listed | Unit | VAT/GST |
|---|---|---|---|---|
| Hard seed tray, 150 cells, reusable | NL | EUR 9.95 | tray | not stated |
| Stone wool plugs in tray (Grodan SBS 25/150) | NL (DE seller) | EUR 14.90 | 150 plugs | incl. 19 % |
| Heat mat 53 x 25 cm, 21 W | NL | EUR 42.95 | mat | not stated |
| Humidity hood for a large tray | NL | EUR 2.37-3.95 | hood | not stated |
| LED T5 batten 120 cm, 15 W (white, not horticultural) | NL | EUR 17.45 | fixture | incl. 21 % |
| HIPS seedling tray, 50-126 cavities | India | Rs 5.25-17 | tray | not stated (18 % band) |
| Cocopeat block, low EC | India | Rs 35-65 | kg | not stated (rate not resolved) |
| Tank bulkhead 50 mm PVC | NL | EUR 5.95 | fitting | incl. 21 % |
| Flexible round tank 1,500 L | NL | EUR 143.95 | tank | incl. 21 % |
| Tank adapter 1 inch UPVC/CPVC | India | Rs 37-72 | fitting | not stated (18 % band) |
| Net pot about 2 inch | India | Rs 1.30-7 | pot | not stated (18 % band) |
| Diaphragm set, Hiblow HP-60/80 | NL | EUR 65.95 | set | incl. 21 % |
| Air stone disc 20 cm | NL | EUR 47 | stone | incl. 21 % |
| Air diffuser, coarse to fine bubble | India | Rs 60-950 | diffuser | not stated (18 % band) |
| Replacement pH probe (Bluelab) | NL | EUR 102 | probe | incl. VAT |
| Replacement pH electrode, lab or hand-held | India | Rs 800-1,600 | electrode | not stated (rate in conflict) |

## Gaps left open

- India heat mat, humidity dome and seedling light (not read; a warm site may not need a heat mat).
- NL net pots ("price on request"); NL rigid round PE or fibreglass tank.
- Pump wear parts (impeller, seal) with intervals; NFT channel cleaning (VT SPES-463 not read).
- Minutes per maintenance task (no source found, as in the 2026-11-25 inventory).
- Prices of cleaning agents (labelled sanitiser, muriatic acid, KCl solution).
- Life in years of rafts, net pots, HIPS trays and diffusers.
