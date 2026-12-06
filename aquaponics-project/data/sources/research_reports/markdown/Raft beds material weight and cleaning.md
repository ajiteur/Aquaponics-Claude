# Raft beds: material, weight and cleaning

Research report, 2026-12-06. Thread "Design and maintain the floating raft beds". Approval Batch 049.

**Question (Ajit, 2026-12-06):** what size of floating raft bed do the plants need, how does the raft carry the plant weight over time, and how do I clean it? What do the plants grow on, how do I maintain it, when, and what does it depend on?

**Scope:** only the gaps found by a repo audit on 2026-12-06 (see "Audit"). Location-agnostic. Prices for the two test markets with and without VAT/GST where a rate is known. Costs exclude transport, own labour, land and packaging.

**Method:** web reads (web-fetch tool) of SRAC 454, Rakocy's ISTA 9 UVI paper, FAO TP 589 (FarmHub reproduction; the FAO PDF is blocked in the cloud), Virginia Tech SPES-464, NECAFS (UVM Extension), the USDA NIFA project page for Hawaii Fish Company rafts, two insulation board data sheets, the Singapore Food Agency algae and biofilm note, the US EPA chlorine criteria, a trade article by an Iowa State researcher, one commercial grower blog and retail listings. Quotes are word for word.

**Outputs:**

- Truths RAFT_0001-0011 (candidates): `data/knowledge/atomic_facts/raft_bed_facts.json`.
- Model: `data/knowledge/models/raft_bed_models.json`, `src/raft_bed.py`, run `runs/raft_bed.json` (`run.bat raft_bed`).
- Prices (candidates, not wired into cost per kg): `data/catalog/candidates_batch_049_v0.jsonl`.
- Problem cards (7, area `raft_beds`, station `beds`): `data/game/problem_guide_v0.json`.
- Answer note: `knowledge-vault/Learnings/Raft Beds.md`.

## Audit: what the repo already had

| Topic | Already in the repo | Gap filled in this pass |
|---|---|---|
| Bed area | 8.7-14.5 m² for the starter unit (Batch 045); existing raft 11.25 m² | Troughs, rafts and holes per crop (model) |
| Bed depth, width | `raft_water_depth_m` 0.317 (UVI); `raft_trough_width_m` 1.22-2.44 | UVI tank 100 x 4 ft, 12 in water; FAO 30 cm, width = one sheet |
| Plant spacing | Basil 8, lettuce 30, coriander 48.4 per m² (catalog) | 2 x 4 ft and 4 x 8 ft raft sizes; holes per raft |
| Raft material | EPS 40 mm (NL, India), XPS 30 mm (NL), 10-yr life conflicting | Data-sheet density and water uptake; USDA-NIFA water uptake and strength test; coated food-safe raft |
| Plug and pot | Net pots India; stone wool plugs NL; plug media in nursery truths | 2 in net pots for leafy greens, 3 in for larger crops; media in the net cup; NL net pot price |
| Cleaning | Clean after harvest, do not dry (MNT_0012); labelled sanitiser (MNT_0013) | Sanitiser doses and rinse (SFA); fish chlorine limit (EPA); clean-then-sanitise at each harvest (Currey); 48-h drying works (USDA-NIFA) |
| Pests and solids | Root rot, roots in pipes | Root-eating zooplankton, snails, tadpoles, fry; sludge in canals |

## Sources read

| Source id | Source | Tier | Method | What it gave |
|---|---|---|---|---|
| srac_454_rakocy_masser_losordo | SRAC 454 (2006) | Tier 1 | web-fetch PDF | Raft and tank sizes, net pots, spacing, pests, liners |
| rakocy_ista9_uvi_system | Rakocy, ISTA 9 UVI paper | Tier 1 | web-fetch PDF | 24 air stones per hydroponic tank, tetras and red ear sunfish against pests |
| vt_spes_464_dwc | Virginia Tech SPES-464 (2023) | Tier 1 | web-fetch HTML | 2 x 4 ft rafts, 8 in lettuce spacing, pond depth 4-12 in, liner protection, plug media |
| fao_tp589_dwc_reproduction | FAO TP 589 section 4.3 (FarmHub reproduction) | Tier 1 (conditional) | web-fetch HTML | Canal depth 30 cm, retention 1-4 h, air stones every 2-4 m², solids lower DO, clean rafts with water, media in net cups, no herbivorous fish in canals |
| usda_nifa_1012572_rafts | USDA NIFA CRIS 1012572 | Tier 2 | web-fetch HTML | Home-made EPS +300 % weight in one cycle, broke at 5.9 kg; XPS lower uptake but fire retardants; LLDPE no uptake; chlorine rinse + 48 h drying |
| usda_nifa_1031076 | USDA NIFA CRIS 1031076 (Phase II) | Tier 2 | web-fetch HTML | Plans only, no results (not used) |
| isover_eps_100_datasheet | Isover EPS 100 data sheet (2026) | Tier 3 | web-fetch PDF | 18-20 kg/m³, WL(T)5, flame retardant, no long sun storage |
| dow_styrofoam_lbh_x_datasheet | Dow STYROFOAM LBH-X-P (2015) | Tier 3 | web-fetch PDF | XPS 33 kg/m³, WL(T)1.5 |
| bootstrap_farmer_dwg_raft | Bootstrap Farmer coated raft page | Tier 3 | web-fetch HTML | Coated EPS raft, NSF 61, 18 holes, 4.02 lb, USD 74.50-149 |
| necafs_cleaning_sanitizing_2024 | NECAFS (UVM Extension) | Tier 1 | web-fetch PDF | Clean before sanitise; no set frequency; records (already MNT_0013) |
| necafs_olivias_garden | NECAFS farm visit, Olivia's Garden | Tier 2 | web-fetch HTML | Water replaced every three months; cleaning solutions kept from water (not made a truth: no raft method) |
| sfa_algae_biofilm_newsletter_2025 | Singapore Food Agency (2025) | Tier 1 | web-fetch PDF | Calcium hypochlorite doses, times, rinse to < 1 ppm, lettuce harm at 10-40 mg/L |
| epa_440_5_84_030_chlorine | US EPA chlorine criteria (1985) | Tier 1 | web-fetch PDF | 11 µg/L 4-day, 19 µg/L 1-hour |
| currey_2021_produce_grower_water_culture | Currey, Produce Grower (2021) | Tier 2 | web-fetch HTML | Clean, then sanitise, each harvest; peracids; root debris |
| friendly_aquaponics_2015_cleaning | Friendly Aquaponics blog (2015) | Tier 3 | web-fetch HTML | Trough mud left 4-6 years (conflict, context split) |
| retail and marketplace | Sybotanica, archimedetrading.eu, Toppy, IndiaMART | Tier 3 | web-fetch HTML | Prices (candidates file) |

## Findings

1. **Size.** The planting schedule gives the bed area (method A middle 10.84 m² for the starter unit). With 2 x 4 ft rafts (0.744 m²) that is 15 rafts; in a 1.22 m (4 ft) trough they sit 2 across in a 9.8 m trough. Holes per 2 x 4 ft raft: basil 6, lettuce 22, coriander 36.
2. **Lift is not the limit.** A 40 mm board lifts 40 kg/m² when sunk. Lettuce at harvest is about 4.5-5.1 kg/m² (catalog yield per head x 30 plants). Even with the 300 % water uptake seen in home-cut EPS, the raft sinks only about 8 mm of its 40 mm (model).
3. **Strength and water uptake are the limits.** Home-cut EPS took up over 300 % of its weight in one cycle and broke at 5.9 kg. A 2 x 4 ft lettuce raft weighs about 6 kg at harvest (model); a 4 x 8 ft raft about 24 kg. Data sheets agree that XPS takes up less water (WL(T)1.5 against 5), but USDA-NIFA rejects XPS for its fire retardants.
4. **What the plant grows on.** Seedling plug (stone wool, foam or peat/coir cube) in a 2 in (5 cm) net pot for leafy greens and herbs, 3 in for larger crops; the pot lip holds it in the raft hole, and the pot just touches the water. Coriander goes as a multi-seed plug.
5. **Cleaning: two routes, a context split.** Biofilter route (FAO): wash rafts with water at each harvest, do not let them dry. Food-safety route (NECAFS, USDA-NIFA, SFA, Currey): clean, then sanitise with a labelled product away from the fish water, then rinse to no chlorine or dry 48 h. The fish limit (EPA 11-19 µg/L) is about 50 times lower than the plant rinse target (1 ppm).
6. **Spares.** The rinse route needs no spare rafts. The sanitise-and-dry route needs one spare set per planting group (one group per week, 48 h drying).
7. **Troughs.** Keep solids out of the beds; decomposing solids lower DO (FAO) and make anaerobic zones on roots (SRAC). One grower without a solids filter leaves trough mud for 4-6 years (Tier 3, conflict, not used). No source gives a clean-out interval for solids-filtered units: gap.
8. **Pests.** Ostracods, snails, tadpoles and tilapia or carp fry eat roots. Fixes: inlet screen, more water movement, small predatory fish (never tilapia or carp in the beds).

## Gaps

- Raft life in years and breakage rate (no durability test gives years).
- Trough sludge clean-out interval for solids-filtered units.
- A tilapia chlorine LC50 (only the general EPA criterion was read).
- Pot, plug and root mass in the load.
- NL and India prices for coated or food-grade rafts; India XPS; labelled food-contact sanitiser prices; India GST rate for calcium hypochlorite.
- FAO TP 589 Appendix 8 (hole drilling) and the FAO PDF itself (blocked; Batch 048 thread).
