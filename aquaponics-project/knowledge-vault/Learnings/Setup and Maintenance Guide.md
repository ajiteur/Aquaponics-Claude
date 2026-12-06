# Setup and Maintenance Guide

What to buy to set up the seedling nursery, the fish tanks and the grow units, when to maintain each part, which spares and consumables maintenance needs, and what to avoid, with the reason each time. Hand-written answer note. Built 2026-12-05 in [[Project/Approvals/Approval Batch 044|Approval Batch 044]]. All values are candidates until Ajit approves them.

Truths: [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]] (MNT_0001-0015). Prices: `data/catalog/candidates_batch_044_v0.jsonl`. Research report: `data/sources/research_reports/markdown/Setup and maintenance parts and practice.md`.

**Limits:**

- Prices are scenario inputs, not quotes. They exclude transport, own labour, land and packaging.
- These prices are not in the cost per kg yet. Ajit decided to add them only after Batch 044 is approved.
- A listing that does not say if VAT/GST is in the price gets a with-and-without bound that covers both readings.

## 1. Set-up parts and costs

Parts already in the catalog (IBC tanks, FRP and tarpaulin tanks, liners, rafts, walls, NFT channels, expanded clay, pumps, air pumps, test kits) are in [[Components/Components|Components]]. This table adds the parts that were missing.

| Area | Part | Netherlands | India | Notes |
|---|---|---|---|---|
| Nursery | Seed or plug tray | Hard tray, 150 cells, reusable: EUR 9.95 | HIPS tray, 50-126 cavities: Rs 5.25-17 | HIPS trays are thin; reuse count not stated |
| Nursery | Plug media | Stone wool plugs: EUR 14.90 per 150 (about EUR 0.10 each, incl. 19 % DE VAT) | Cocopeat, low EC: Rs 35-65 per kg | Use low-EC cocopeat for seedlings |
| Nursery | Humidity hood | EUR 2.37-3.95 | gap | Remove at germination, about day 2 (Seedling Nursery Guide) |
| Nursery | Heat mat | 53 x 25 cm, 21 W: EUR 42.95 | gap | Keeps the media at 22-24 °C against damping-off (NCD_0008) |
| Nursery | Seedling light | White LED T5, 120 cm, 15 W: EUR 17.45 | gap | Cheap trick; light output for plants not stated, so DLI is not checked |
| Fish tank | Round tank | Flexible 1,500 L bowl: EUR 143.95 | FRP and tarpaulin tanks already in catalog | Bowl material and life not stated: use for quarantine or nursery fish |
| Fish tank | Bulkhead (tank fitting) | 50 mm PVC: EUR 5.95 | 1 inch UPVC or CPVC: Rs 37-72 | One per drain or overflow |
| Grow unit | Net pots | gap | About 2 inch: Rs 1.30-7 | One per raft hole |

**Worked example (scenario estimate, not validated).** A 100 m² Karnataka raft unit growing lettuce needs about 0.9-2.2 m² of trays (Seedling Nursery Guide). One 31 x 53 cm tray is 0.16 m², so 6-14 trays. In India that is about Rs 30-240 of trays. In the Netherlands one tray position with tray, hood, heat mat and one set of plugs costs about EUR 72 as listed; the plugs (about EUR 0.10 per seedling) are the part that recurs.

## 2. Maintenance schedule

| When | Part | Task | Basis |
|---|---|---|---|
| Every day | Water and air pumps | Check that they run. Clear their inlets. | MNT_0009 (FAO) |
| Every day (small unit) or 3 times a day (UVI) | Clarifier | Remove the solids. Rinse the filters. | MNT_0009, MNT_0010 |
| Every week | Fish tank bottom, biofilter | Clear fish waste. | MNT_0009 |
| Every week | Pipes | Check that roots do not block pipes or flow. | MNT_0009 |
| Every week | Timer-flooded media beds | Flush once by lifting the standpipe. | MNT_0014 |
| Once or twice a week (UVI) | Filter netting | Clean. More cleaning gives less denitrification. | MNT_0010 |
| Every 2-3 weeks | Submersible pump inlet filter | Clean. | MNT_0005 (FAO) |
| Every month | Biofilter, clarifier, all filters, tank bottom | Clean out. | MNT_0009 |
| Every month | pH probe | Calibrate. Store in KCl; refresh the KCl each week. | MNT_0008 |
| After each harvest | Rafts | Clean off dirt and roots. Do not let them dry. If you sanitise, use a labelled sanitiser and keep it out of the fish water. | MNT_0012, MNT_0013; full raft and trough schedule in [[Learnings/Raft Beds|Raft Beds]] |
| Between crops | Gravel media beds | Stir up the media. | MNT_0010 |
| At least twice a year | Submersible pump | Clean the housing, impeller and seal with a brush. No aggressive cleaners. | MNT_0005 (OASE) |
| Every year | Air stones | Service: brush, sand lightly, light acid wash. | MNT_0007 |
| Every year | UV-C lamp | Replace (about 9,000 h). | Inventory, catalog |
| Every 1-1.5 years | Diaphragm air pump | Replace the diaphragms and valves. | MNT_0006 |
| Every 1-2 years | pH probe | Replace. | MNT_0008 |
| When cracked or bubbles uneven | Air stones | Replace at once. | MNT_0007 |
| About 12-15 years | 20-mil PE liner | Expected life (the catalog uses 10 years as depreciation life). | MNT_0011 |

**Limit:** the minutes each task takes are not sourced. Labour stays a whole-system rate.

## 3. Spares and consumables for maintenance

| Item | Netherlands | India | Replace every | Cost per year (scenario estimate) |
|---|---|---|---|---|
| Diaphragm set (Hiblow HP-60/80) | EUR 65.95 | gap | 1-1.5 years | EUR 44-66 per pump |
| Air stone or diffuser | EUR 47 (20 cm disc) | Rs 60-950 (coarse to fine bubble) | when cracked; keep spares | not computed (no life in years) |
| pH probe | EUR 102 | Rs 800-1,600 | 1-2 years | EUR 51-102; Rs 400-1,600 |
| KCl storage and calibration solutions | in catalog (probe care) | gap | weekly KCl refresh, monthly calibration | not computed |
| Plug media | EUR 0.10 per plug | Rs 35-65 per kg cocopeat | every transplant | depends on plants per year |
| UV-C lamp | in catalog (EUR 49.95) | gap | yearly | EUR 49.95 |

Already in the repo: test kits, KOH and nutrient salts. Gaps: pump wear parts, cleaning agents, NL net pots.

## 4. What to avoid, and why

| Avoid | Why | Basis |
|---|---|---|
| Galvanised (zinc-coated) tanks, pipes or fittings | Zinc leaches and is toxic to fish | MNT_0002, MNT_0003 |
| Copper pipes, brass fittings, copper solder | Copper and cadmium leach; copper kills fish at low alkalinity | MNT_0003 |
| Bare metal tanks | Metal rusts; steel walls rust | MNT_0001, MNT_0011 |
| Containers or pipes that held chemicals | Residues soak into plastic and cannot be washed out | MNT_0001, MNT_0004 |
| Non-food-grade plastics | They can leach chemicals into the water | MNT_0001, MNT_0004 |
| Plastics without UV protection in sunlight | Sunlight destroys plastic | MNT_0001 |
| Clear or light-passing pipes | Algae grow inside | MNT_0004 |
| Unsealed concrete | Minerals leach into the water; seal it with a non-toxic sealer | MNT_0012 |
| Limestone as grow media | Raises KH and pH; heavy; less surface area | MNT_0014 |
| Unwashed media (volcanic gravel) | Dust clogs the system and can harm fish gills | MNT_0014 |
| Porous, organic or flaking materials | They grow biofilm or break down in water | MNT_0003 |
| Insulation board rafts with raw cut edges | They shed flakes; home-made EPS took up water and broke in a USDA test | MNT_0013, inventory report |
| Nylon-reinforced neoprene liners | Not recommended by the UVI team | MNT_0011 |
| Square tanks and odd shapes, if you can choose | Dead zones; more solids to remove by hand | MNT_0001, MNT_0002 |
| Uncovered fish tanks | Fish jump out, algae grow, debris and predators get in | MNT_0001 |
| Running a pump dry, or a pump on the tank floor | The pump breaks; the tank can be pumped empty | MNT_0005, PRB_0003 |
| Sodium bicarbonate for pH | Adds sodium the plants do not want | OPG_0002 |
| Cracked air stones | Uneven bubbles; never reuse them | MNT_0007 |
| Letting rafts dry out after harvest | Kills the nitrifying bacteria on them | MNT_0012 |

Problems with short, medium and long fixes (pumps, nursery, feeding) are in [[Learnings/Setup and Operation Problems|Setup and Operation Problems]].

## Related Notes

- [[Project/Seedling Nursery Guide|Seedling Nursery Guide]]
- [[Learnings/Fish Farm Practice|Fish Farm Practice]]
- [[Project/Approvals/Approval Batch 044|Approval Batch 044]]
