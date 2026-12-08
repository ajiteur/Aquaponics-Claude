# Biofilter Start-up

What happens in the first weeks of a new unit, before the nitrifying bacteria have grown, and how many fish can go in on day 1. **Scenario estimate, not validated. Not fish safety.** Candidate model `biofilter_startup_v0` and truths BFS_0001-0014 ([[Project/Approvals/Approval Batch 051|Approval Batch 051]]). Question 15 of the [[Project/Persona Question Review 2026-12-06|Persona Question Review 2026-12-06]]: "What happens in the first weeks, when the biofilter is not ready? How many fish can I put in on day 1?" Ajit approved plan B on 2026-12-07.

Run it: `run.bat biofilter_startup` (file `runs/biofilter_startup.json`). Code: `src/biofilter_startup.py`, `scripts/biofilter_startup.py`. Rules: `data/knowledge/models/biofilter_startup_models.json`. Research report: `data/sources/research_reports/markdown/Biofilter start-up weeks.md`. The daily engine does not change: `biofilter_maturity` stays 1.0 there.

## 1. How the start-up works

- Two groups of bacteria do the work. Ammonia oxidisers turn TAN into nitrite. Nitrite oxidisers turn nitrite into nitrate (CORE_0009).
- Each group grows only on what it oxidises. So the nitrite group starts to grow only when nitrite appears, 1-2 weeks after the first ammonia (BFS_0001, BFS_0004).
- The ammonia peak comes first. The nitrite peak comes 1-2 weeks later and is higher, because all the TAN of the first weeks becomes nitrite.
- Cycling takes about 3-6 weeks in warm water (BFS_0001, BFS_0003, BFS_0004, BFS_0006). Seeding with media from a working unit about halves it (BFS_0005).
- Cool water slows both groups: about 9 % slower per °C (BFS_0007). FAO says "up to two months in cool water" (BFS_0001); a marine system at 15 °C took 10 weeks (BFS_0012).
- The bacteria grow to the load they are fed. A lightly fed unit grows a small filter, and a big new load outruns it for a few days.

The model fits the growth rates to these cycling times (fast 21, mid 28, slow 42 days for a fishless start at 28 °C). Plants are not counted as a nitrogen sink, so TAN and nitrite are on the high side.

## 2. Results for the starter unit

Starter unit: 4,700 L fish tank in 4 staggered tanks, 8,700 L water, 11.25 m² basil raft, pH 6.9, DO 5.5 mg/L, feeding plan. Mid case; the range is the fast to slow case. "Ready" = TAN 1 mg/L or less, nitrite 0.5 mg/L or less, nitrate rising.

| Start method | Ready at 28 °C (days) | Ready at 20 °C (days) | Peak nitrite with fish, 28 °C (mg N/L) | Days nitrite > 1 mg/L with fish, 28 °C |
|---|---|---|---|---|
| Fishless (ammonia dosed to 3 mg/L) | 29 (21-43) | 73 (56 to over 84) | 0.6 | 0 |
| Seeded fishless | 13 (10-19) | 41 (27-64) | 0.6 | 0 |
| All 4 tanks of 50 g fingerlings on day 1 | 27 (21-40) | over 84 | 27 (21-38) | 19 (15-29) |
| Same, with test-and-act | 35 (20-45) | 84 | 1.8 (1.8-2.5) | 13 (10-24) |
| One tank on day 1 (staggered plan, 0.5 kg/m³) | 28 (23-39) | 74 | 7.5 (6.5-9.7) | 15 (12-22) |
| One tank, with test-and-act | 33 (27-46) | 83 | 1.8 (1.7-2.4) | 11 (9-17) |

Test-and-act = test each morning; if TAN is above 4 mg/L or nitrite above 1 mg/L, skip the meals and change water down to that level (PRB_0004, BFS_0010).

- **A fish-in start always gives a nitrite peak.** Even one tank of fingerlings (2.35 kg) peaks near 7.5 mg N/L at 28 °C. The filter can safely take only about 0-23 g feed a day in weeks 2-3, against about 100 g eaten.
- **Nitrite, not ammonia, is the main hazard at pH 6.9.** Free ammonia stays under the growth level (0.068 mg N/L) in all pH 6.9 cases. At pH 7.6, fish-in starts pass it for 7-9 days.
- **Nitrite harm depends on fish size.** The tilapia 96 h LC50 is 81 mg/L at 4.4 g and 8 mg/L at 91 g (OWQ_0026). Chloride protects (OWQ_0027, OPG_0004). The model reports exposure only, not deaths.
- **Test-and-act holds nitrite near 2 mg/L, but costs water and time.** It used about 12,000 L (one tank) to 21,000 L (four tanks) of water at 28 °C, and skipped 2-7 kg of feed. It slows the bacteria, so the unit is ready about one week later.
- **Fishless keeps fish out of the spike.** It needs about 335 g of ammonia-N in the mid case (about 1.3 kg of ammonium chloride). The dose rule feeds the bacteria about the full stock's load (21 g N a day), so the full stock goes in with no second spike.
- **Water temperature decides the calendar.** At 20 °C a fish-in start does not settle in 12 weeks; a fishless start takes about 10 weeks.

## 3. What to do: countermeasures

The problem guide has four start-up cards. See [[Learnings/Setup and Operation Problems|Setup and Operation Problems]].

| Time frame | Action | Basis |
|---|---|---|
| Short (0-24 h) | Test ammonia and nitrite. Above 4 mg/L TAN or 1 mg/L nitrite: skip the meals and change water. Add salt to keep chloride 6-10 times the nitrite-N. | PRB_0004, BFS_0010, OPG_0004 |
| Medium (1-4 weeks) | Test daily for 15 days. Stock one tank at a time (at most about 1 kg/m³). Keep pH near 7-7.5 and alkalinity near 150 mg/L. Warm the water toward 25-30 °C. | BFS_0006, BFS_0010, BFS_0002 |
| Long (next build) | Cycle without fish first, or seed with media from a working unit. Order fingerlings for the ready date at your water temperature. | BFS_0002, BFS_0005, model |

## 4. Gaps and limits

- Growth rates are fitted to guide cycling times, not measured in an aquaponic raft. Run the fast and slow cases.
- FAO quotes (BFS_0001, BFS_0010) were read through a grower guide. Check them in the FAO PDF (p126-127).
- No plant uptake, no sloughing, no free-ammonia slow-down of the nitrite group (flag only), no fish deaths.
- The FAO 1 mg/L ammonia water-change level conflicts with the mature model (about 1.5 mg/L TAN at full feed). The TAN saturation value (4 mg/L) is low confidence.
- Bottled bacteria: conflicting evidence (BFS_0013, BFS_0014). No product effect is modelled.

## Related Notes

- [[Learnings/Nitrification Model Findings|Nitrification Model Findings]]
- [[Learnings/Nitrogen Balance|Nitrogen Balance]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
