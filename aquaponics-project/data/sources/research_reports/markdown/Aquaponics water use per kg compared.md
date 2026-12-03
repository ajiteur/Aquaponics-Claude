# Aquaponics water use per kg compared

Research report, 2026-12-03. Thread: "Track water use per kg against other methods". Step 1 of the water use plan (research only). Ajit chose "Research first, then decide".

Candidate truths: WAT_0001 to WAT_0014 in `data/knowledge/atomic_facts/water_use_facts.json`, concept `water-use` (Water Use per kg). All are candidates for Approval Batch 029. Nothing here changes the model yet.

## Question

How many litres of water does an aquaponic unit use per day and per kg of crop and fish? What causes the loss (transpiration, evaporation, sludge, exchange)? How does that compare with hydroponics, RAS, ponds and field growing?

## Short answer

- **Aquaponics, lettuce, measured:** about 10-38 L/kg lettuce. Zhu 2024 measured 30 L/kg (coupled) and 38 L/kg (decoupled) (WAT_0001). Calone 2019 gives about 10-21 L/kg (WAT_0008), and Gisbert 2024 about 10 L/kg (WAT_0012).
- **Daily make-up:** 1-3% of system volume a day in most sources (UVI 1-1.5%, Zhu 1.1-2.8%, KSU 1-3%). This agrees with the model's 1.5% rule. KSU says the rate depends on climate, season and crop (WAT_0006).
- **What causes the loss:** this depends on the design.
  - When sludge is drained, sludge water is the largest loss: 40-48% (Zhu, WAT_0002).
  - When nothing is drained, plant transpiration is 77-87% of the loss (Zhu CAP-AD; Howell 2026, WAT_0004). Evaporation from open water is the rest.
- **Hydroponics:** about 15-21 L/kg lettuce. Barbosa models 20 L/kg (WAT_0009), Calone measures 10-21 L/kg, and Pennisi gives about 15.5 L/kg in a chamber (WAT_0011). The water per plant is the same as in aquaponics. Per kg, aquaponics uses about 20% more, because its yield is about 20% lower (WAT_0008).
- **Field:** 250 L/kg lettuce with flood-furrow irrigation in Arizona (WAT_0009). The global average for vegetables is about 300 L/kg (WAT_0010), but that figure includes rain and grey water.
- **Fish:**

| Production system | L/kg fish | Source |
|---|---|---|
| Aquaponics | about 220-322 | WAT_0003 |
| Tilapia RAS | about 240 | cited in WAT_0007 |
| Intensive RAS | 500-1,000 | WAT_0007 |
| Danish trout farms, partial recirculation | up to 3,600 | WAT_0013 |
| Extensive ponds | up to 45,000 | WAT_0007 |

## Comparison table (litres of water bought per kg fresh product)

| Method | Lettuce | Basil | Fish | Main truths | Notes |
|---|---|---|---|---|---|
| Field, flood-furrow (Arizona, modelled) | 250 ± 25 | not found | — | WAT_0009 | Irrigation water only |
| Global vegetable average | about 300 | not found | — | WAT_0010 | Includes rain and grey water; not like for like |
| Hydroponic greenhouse (modelled) | 20 ± 3.8 | not found | — | WAT_0009 | No cooling-pad water |
| Hydroponic, measured side by side | about 10-21 | not found | — | WAT_0008 | Same water per plant as aquaponics |
| Indoor chamber or vertical farm (LED) | about 15.5 | about 27.6 | — | WAT_0011 | Derived; data not shown in the paper |
| Coupled aquaponics | 10-30 | 1,600-2,800 (bench, 250 L) | 220-267 | WAT_0001, 0003, 0004, 0008, 0012 | The bench basil value looks like a low-yield outlier |
| Decoupled aquaponics | 38 | not found | 322 | WAT_0001, 0003 | Transpired water can be recovered (WAT_0014) |
| Aquaponics + sludge digester | 14 | not found | 220 | WAT_0001 | Sludge water is returned |
| UVI aquaponics (fact sheet) | about 63 | not found | — | WAT_0005 | Tier 3; the sheet's own arithmetic |
| RAS, fish only | — | — | 240-1,000 | WAT_0007 | |
| Extensive pond | — | — | up to 45,000 | WAT_0007 | Cited (Verdegem 2006) |

**Allocation warning:** one volume of water grows both fish and plants. A per-kg-fish figure gives all of that water to the fish, and a per-kg-plant figure gives all of it to the plants. Show both figures and the combined figure. Do not add them.

## What this means for the model (read-across, not applied)

1. **The 1.5% rule gives about the right total, but for the wrong reason.** Real loss follows the crop (transpiration), the open water surface and climate (evaporation), and the solids filter (sludge). It does not follow tank volume. This explains the flaw found in the first report: the no-fish unit looks better only because it holds less water.
2. **Our current scenario figures seem high per kg.** The model gives 59-104 L/kg basil for Karnataka and 115-200 L/kg for NL (scenario estimate, not validated). Published aquaponic lettuce is 10-38 L/kg. Basil yields less per m², so it should be higher than lettuce, but no measured basil L/kg at commercial scale was found (gap).
3. **A water balance has four terms:**
   - transpiration: about 82-87% of the loss when nothing is drained;
   - evaporation from open water: about 0.15-0.19 cm/day indoors;
   - sludge water: 3-4.5% of the RAS volume per day in one pilot;
   - deliberate exchange: 0 to 21%.
   Each term has at least one measured anchor now. Most anchors come from one pilot, so they stay low or medium confidence.
4. **The fair comparison is blue water bought per kg,** with the field figures labelled "irrigation only" or "includes rain".

## Gaps

- No measured basil L/kg at commercial scale in aquaponics or hydroponics.
- No measured water split at the UVI scale or in a warm, dry climate such as Karnataka.
- No crop transpiration coefficient (L per kg fresh) from a primary source. Barbosa uses 400 mL per g dry mass, but its source was not read.
- No cooling-pad (evaporative cooler) water figure. This matters for India and for summer greenhouses.
- Mekonnen & Hoekstra per-crop rows (lettuce, tomato) were not read. Only the vegetable average was read.
- Kloas 2015 full text was not read, so there is no number for water recovered from transpiration.

## Sources read (2026-12-03)

- Zhu, Yogev, Keesman & Gross 2024, Resources, Conservation & Recycling 208:107716, DOI 10.1016/j.resconrec.2024.107716 (repository PDF). Tier 1.
- Howell & Askarian 2026, Frontiers in Aquaculture 5:1914289, DOI 10.3389/faquc.2026.1914289. Tier 1.
- Calone et al. 2019, Science of the Total Environment, DOI 10.1016/j.scitotenv.2019.06.167 (author manuscript). Tier 1.
- Barbosa et al. 2015, IJERPH 12(6):6879, DOI 10.3390/ijerph120606879. Tier 1.
- Mekonnen & Hoekstra 2011, HESS 15:1577, DOI 10.5194/hess-15-1577-2011 (abstract). Tier 1.
- Pennisi et al. 2020, Scientia Horticulturae 272:109508, DOI 10.1016/j.scienta.2020.109508. Tier 1.
- Gisbert et al. 2024, Fishes 9(6):189, DOI 10.3390/fishes9060189. Tier 1.
- Kloas et al. 2015, Aquaculture Environment Interactions 7:179, DOI 10.3354/aei00146 (abstract). Tier 1.
- EUMOFA 2020, Recirculating aquaculture systems, DOI 10.2771/66025 (mirror; summary read). Tier 2.
- Hager, Bright, Dusci & Tidwell 2021, Aquaponics Production Manual, Kentucky State University (summary read). Tier 2.
- Food & Water Watch 2009, Water Usage in Recirculating Aquaculture/Aquaponic Systems (fact sheet). Tier 3.

Could not read:

- the ZHAW aquaponics water paper (robots.txt);
- the ASU and Semantic Scholar copies of Barbosa (the MDPI copy was used instead);
- PMC pages (bot check).
