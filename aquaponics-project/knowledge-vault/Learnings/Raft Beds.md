# Raft Beds

How big the floating raft beds are, what the plants grow on, how the raft carries the plant weight over time, and how and when to clean rafts and troughs. **Scenario estimate, not validated.** Candidate model `raft_bed_v0` and truths RAFT_0001-0011 ([[Project/Approvals/Approval Batch 049|Approval Batch 049]]). Asked by Ajit on 2026-12-06: "what would be the size of the float bed that we need for the plants and how will it sustain that weight over a period of time and how do I clean it?"

Run it: `run.bat raft_bed` (file `runs/raft_bed.json`). Code: `src/raft_bed.py`, `scripts/raft_bed.py`. Rules: `data/knowledge/models/raft_bed_models.json`. Research report: `data/sources/research_reports/markdown/Raft beds material weight and cleaning.md`. Costs exclude transport, own labour, land and packaging.

## 1. Bed size

The [[Learnings/Planting Schedule|Planting Schedule]] gives the bed area from the fish feed. For the starter unit the middle area is 10.84 m² (range 8.7-14.5 m²). The raft bed model turns the area into troughs and rafts.

| Item | Value | Basis |
|---|---|---|
| Raft size | 2 x 4 ft (0.61 x 1.22 m, 0.744 m²) | Usual size (RAFT_0003); USDA-NIFA and seller rafts too |
| Rafts for 10.84 m² | 15 | Model |
| Trough | 1.22 m (4 ft) wide, 2 rafts across, about 9.8 m long | UVI width (RAFT_0001), model |
| Water depth | 0.30-0.32 m | FAO 30 cm (RAFT_0004); UVI 12 in (RAFT_0001) |
| Water in the troughs | about 3.8 m³ | Model |

Holes per 2 x 4 ft raft (plant density from the catalog):

| Crop | Plants per m² | Holes per raft | Spacing | Plants in 15 rafts |
|---|---|---|---|---|
| Basil | 8 | 6 | 35 cm | 90 |
| Lettuce | 30 | 22 | 18 cm | 330 |
| Coriander (multi-seed plug) | 48.4 | 36 | 14 cm | 540 plugs |

SRAC 454 uses 16 per m² for green leaf lettuce and 29.3 for Bibb (RAFT_0001). VT uses 8 in (20 cm) for lettuce (RAFT_0003).

## 2. What the plant grows on

1. **Plug.** Sow in a stone wool, foam or peat/coir cube (RAFT_0003). See the [[Project/Seedling Nursery Guide|Seedling Nursery Guide]].
2. **Net pot.** Put the plug in a 2 in (5 cm) net pot for leafy greens and herbs; 3 in for larger crops. The pot lip holds it in the raft hole. The pot just touches the water (RAFT_0001). Fill the space in the pot with media, such as stone wool or expanded clay (RAFT_0004).
3. **Raft.** A floating board with one hole per plant. The roots hang in the water.

| Raft choice | Density | Water uptake | Notes |
|---|---|---|---|
| EPS insulation board, home-cut | 18-20 kg/m³ | WL(T)5; +300 % weight in one cycle (USDA-NIFA) | Cheapest; weak when wet; cut edges flake; flame retardant |
| XPS insulation board | 33 kg/m³ | WL(T)1.5 | Takes up less water; USDA-NIFA rejects it for fire retardants |
| Coated EPS raft (food-safe, NSF 61) | about 97 kg/m³ (with coat) | not stated | Pressure-washable; USD 75-149 per raft (US); life not stated |
| LLDPE raft | not read | none | Heavier and more costly (USDA-NIFA) |

## 3. How the raft carries the weight

A sunk 40 mm board lifts 40 kg per m². The plants are much lighter.

| Crop | Harvest load (kg/m²) | Raft + water + load, wet case (kg/m²) | Raft sinks | Mass of one 2 x 4 ft raft at harvest |
|---|---|---|---|---|
| Basil | 1.8-1.9 | 5.1 | 5 mm of 40 | 3.8 kg |
| Lettuce | 4.5-5.1 | 8.3 | 8 mm of 40 | 6.2 kg |
| Coriander | 1.2-2.4 | 5.6 | 6 mm of 40 | 4.2 kg |

40 mm EPS, wet case = home-cut EPS that took up 3 times its own weight in water (USDA-NIFA, RAFT_0005).

- **Floating is not the problem.** Even a waterlogged raft floats high.
- **Strength and water uptake are the problem.** Home-cut EPS broke at 5.9 kg after one simulated cycle (RAFT_0005). A lettuce raft weighs about 6 kg at harvest. Lift it flat, with support.
- **Large rafts are hard to handle.** A 4 x 8 ft lettuce raft weighs about 24 kg at harvest (VT: "heavy and awkward to move", RAFT_0003).
- **Life in years is a gap.** UVI accounts use 10 years for rafts. That is a depreciation life, not a test. Check rafts at each harvest and replace cracked or heavy ones.

## 4. Cleaning and maintenance

Two cleaning routes. Choose one per farm. This is a context split, not a conflict.

| Route | Steps | Keeps the biofilter | Spare rafts |
|---|---|---|---|
| Rinse wet (FAO) | Remove plants, roots and dead leaves. Wash with water. Put back the same day. Do not let it dry. | Yes | None |
| Sanitise and dry (food safety) | Clean first. Then sanitise with a labelled product, away from the fish water. Rinse to no chlorine, or dry 48 h. | No, on that raft | One planting group (5 rafts for lettuce) |

**Warning:** chlorine harms fish at very low levels. The EPA limit for freshwater life is 0.011-0.019 mg/L (RAFT_0009). The hydroponic rinse target of 1 ppm (RAFT_0008) is about 50 times too high for fish water. Never sanitise in the troughs.

| When | Task | Truths |
|---|---|---|
| Every week | Check roots for snails, tadpoles, small crustaceans and fish fry. Check water movement and air stones. | RAFT_0002, RAFT_0004 |
| Each harvest (lettuce every 21-31 d, coriander 16-25 d, basil at replanting every 112 d) | Lift the rafts. Remove whole plants, roots and dead leaves. Wash the rafts. | MNT_0012, RAFT_0004, RAFT_0010 |
| Each harvest | Check edges and holes for flaking, cracks and heavy, low-floating rafts. Replace them. | MNT_0013, RAFT_0005 |
| Each harvest, if the food-safety plan asks | Clean, then sanitise away from the fish water. Rinse or dry 48 h. | MNT_0013, RAFT_0005, RAFT_0008 |
| When a trough is empty | Check the liner for holes. | RAFT_0003, MNT_0011 |
| Gap | Remove sludge from the trough floor. No source gives an interval for units with solids removal. | RAFT_0002, RAFT_0004, RAFT_0011 |

**Dependencies:**

- The bed area depends on the fish feed ([[Learnings/Planting Schedule|Planting Schedule]]).
- Raft washing follows the harvest rotation: one planting group each week.
- Spare rafts depend on the cleaning route.
- Net pots and plugs per year: lettuce about 5,700, coriander about 12,300, basil about 290 (model, one per hole per planting).
- Clean beds need solids removal upstream: clarifier and netting on schedule (MNT_0010).

## 5. Problems and countermeasures

Seven raft bed cards are in `data/game/problem_guide_v0.json` (area `raft_beds`, station `beds`). The farm game shows them at the raft beds.

| Problem | Short (today) | Medium (1-4 weeks) | Long (1-6 months) |
|---|---|---|---|
| Rafts take up water, flake or break | Replace broken rafts; remove flakes | Thicker, denser or moulded board | Purpose-made food-safe rafts |
| Rafts too heavy to lift | Slide to one harvest point; two people | Use 2 x 4 ft rafts | Harvest end with supports |
| Trough liner leaks | Find and patch | Board or sand under the liner | 20-mil PE liner (12-15 yr) |
| Roots eaten | Remove pests; inlet screen | More water movement | Small predatory fish; no tilapia or carp in beds |
| Sludge under rafts | Check DO; aerate; remove sludge | Better solids removal | gap: no sourced step |
| Rafts dirty after harvest | Wash with water; do not dry | Clean, then sanitise away from fish | Spare raft set |
| Sanitiser in fish water | Remove rafts; rinse again; aerate | Separate wash area | gap: no sourced step |

## Prices (candidates, not wired into cost per kg)

| Item | Netherlands | India |
|---|---|---|
| EPS board 40 mm per m² (catalog) | EUR 5.10 | Rs 104 |
| Net pot 5 cm | EUR 0.49 ex VAT, 0.60 incl. VAT (small pack) | Rs 1.30-7 (Batch 044) |
| Chlorine | Sodium hypochlorite 12.5 %, 20 L: EUR 24.75 ex VAT, 29.95 incl. VAT (pool product, not labelled for food contact) | Calcium hypochlorite 65-70 %: Rs 55-220/kg, GST not stated (rate gap) |
| Coated food-safe raft | gap | gap (US cross-check USD 74.50-149 per raft) |

## Gaps

- Raft life in years and breakage rate.
- Trough sludge clean-out interval for units with solids removal.
- A tilapia chlorine limit (only the general EPA criterion).
- Pot, plug and root mass in the load.
- Coated raft prices in NL and India; India XPS; labelled sanitiser prices; India GST rate for calcium hypochlorite.

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Learnings/Planting Schedule|Planting Schedule]]
- [[Learnings/Setup and Maintenance Guide|Setup and Maintenance Guide]]
