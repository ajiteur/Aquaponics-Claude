# Adjacent Field Solutions

What other fields do with the same devices or a similar environment, and what each would change in our base unit. Written by hand, 2026-12-10, thread "Borrow solutions from adjacent fields". Asked by Ajit (2026-12-09): "find solutions from adjacent fields that utilize the same devices or similar environment and compare if any of them can be used in ours." Ajit chose option C (all nine fields) on 2026-12-10.

Every cost figure is a **scenario estimate, not validated**. Cost per kg leaves out transport, own labour, land and packaging. Evidence: truths ADJ_0001 to ADJ_0017 (candidates, [[Project/Approvals/Approval Batch 062|Approval Batch 062]]). Report: `data/sources/research_reports/markdown/Adjacent field solutions.md`. Run it with `run.bat adjacent_fields`.

## The short answer

- **Four ideas from other fields act on large cost lines** of the Karnataka base unit (INR 147 per kg of basil, mid case): rooftop solar PV, hydrated lime in place of KOH, DO-controlled aeration and variable-speed pumping.
- **Rooftop PV is the largest.** Sized to the year's 19,675 kWh (11.8 kW), it cuts INR 14-32 per kg (9-22 %). It needs INR 3.2-4.3 lakh more build cost, about the whole build again. The high end needs net metering that credits each kWh at the energy charge; that rule is not read yet.
- **Hydrated lime is the cheapest change.** Lime costs INR 5-20/kg against INR 70-99 for KOH. Half the base as lime cuts INR 9 per kg; all of it cuts INR 21. Limit: KOH also feeds K to the basil.
- **In the Netherlands, heat is the line to cut** (56 % of EUR 36 per kg). A double greenhouse screen used 44 % less heating than a single screen in a Dutch trial; that is up to EUR 8.9 per kg.
- **Set aside:** bought BSF meal (4 times the price of whole feed), carp-pond mash feed (FCR about 3), stand-alone solar pumps (daylight only, aeration runs 24 h), and denitrification (it removes the nitrate the plants need).

## Ranked levers (mid case, per kg of basil)

| Rank | Lever | Field it comes from | Market | Change | Fit and main limit |
|---|---|---|---|---|---|
| 1 | Rooftop PV, sized to the year, net metering | Rooftop solar, solar pumping | Karnataka | INR 13.7 to 32.4 less | High; net-metering credit rule not read; no power-cut backup |
| 2 | Double energy screen | Greenhouse horticulture | Netherlands | EUR 0 to 8.9 less | High; screen price not found |
| 3 | Hydrated lime for half to all of the KOH | Water treatment, RAS | Karnataka | INR 9.0 to 20.6 less | High; K supply to basil; lime grade and GST not known |
| 4 | Duckweed for 30 % of the ration | Pond aquaculture, duck farming | Karnataka | INR 0 to 18.3 less | Medium; area and labour not costed (already in [[Learnings/Cost Levers|Cost Levers]]) |
| 5 | Blower switched by a DO probe | Wastewater, pond aquaculture | Karnataka | INR 4.2 to 9.1 less | High; already in Cost Levers as "aeration from oxygen demand"; now with a field example (16 %) |
| 6 | Variable-speed pump | Pool equipment, RAS | Karnataka | INR 0 to 7.8 less | Medium; the turnover rule may not allow less flow |
| 7 | Rooftop PV sized to the average load | Rooftop solar | Karnataka | INR 2.6 to 6.2 less | High; all output used on site, no export rule needed |
| 8 | Return sludge water after a dewatering bag | Wastewater | Karnataka | INR 0 to 4.1 less | Medium; filtrate needs more treatment; bounds only |

Do not add rows 1, 5 and 7 together: they cut the same kWh.

## By field

| Field | What it does that we can use | Fit |
|---|---|---|
| Wastewater treatment | DO control (ADJ_0001), fine-bubble diffusers 3x the O2 per hp (ADJ_0002), dewatering bags (ADJ_0012), sludge digesters that free P, K, Ca at pH below 6 (ADJ_0013) | High (aeration), medium (sludge) |
| Recirculating aquaculture | Variable-speed drives: pumps -60 %, blowers -25 % (ADJ_0004); denitrification returns alkalinity (ADJ_0007) | Medium (drives); low (denitrification in a coupled unit) |
| Pond aquaculture | DO-switched aerators (ADJ_0003); farm-made mash (ADJ_0011); duckweed (CUT_0002) | Mash rejected; duckweed medium |
| Insect farming | BSF meal INR 195/kg (ADJ_0009); safe at high fishmeal replacement (ADJ_0010) | Low if bought; own BSF stays a lead |
| Pool and spa | Half speed = one-eighth energy (ADJ_0005); covers cut pool heat 50-70 % (ADJ_0014) | Medium; tank cover needs a water-heat term in the model |
| Rooftop solar and solar pumping | KERC 2026 PV cost, tariff, CUF, net metering 1-1,000 kW (ADJ_0008) | High (grid-tied); stand-alone pumps do not fit 24 h aeration |
| Greenhouses | Double energy screens (ADJ_0015); heat pumps and lights already in Cost Levers | High for the Netherlands |
| Poultry and dairy housing | Pads beat fogging; fogging is cheaper (ADJ_0016) | Low for cost; the Karnataka build has no fan-pad |
| Food processing and cold chain | Zero-energy cool chamber, 3-9 °C below ambient (ADJ_0017) | Not now (logistics layer is deferred) |
| Hydroponics, vertical farms, aquarium and koi | No-fish baseline, decoupled loop, airlifts and bead filters are already in the repo | Already answered |

## Countermeasures framing

Each lever is also a countermeasure to a problem:

- **Short term (days):** set the blower on a timer or DO probe; dose half the base as hydrated lime and watch K in the basil.
- **Medium term (weeks):** fit a variable-speed pump; add a dewatering bag on the sludge line.
- **Long term (months):** grid-tied rooftop PV with net metering (needs a BESCOM application); double screens in a Dutch glasshouse.

## Gaps

- KERC 2026 net-metering settlement rule for LT-5 consumers.
- Prices for a DO controller, a VFD and fine-bubble diffusers at this small size.
- Hydrated lime grade and GST; basil K need against K from feed.
- Duckweed area and labour; Dutch double-screen price; tank-cover term in the heat model.

## Related Notes

- [[Learnings/Cost Levers|Cost Levers]]
- [[Project/Glados Review 2026-12-10 Adjacent Fields|Glados Review 2026-12-10 Adjacent Fields]]
- [[Project/Approvals/Approval Batch 062|Approval Batch 062]]
