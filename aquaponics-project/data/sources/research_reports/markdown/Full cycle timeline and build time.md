# Full cycle timeline and build time

Research for the full-cycle timeline thread (2026-12-08, Approval Batch 054). Question: how long does each step take from an empty site to steady harvests, and what must finish before what? The model is `src/cycle_timeline.py`; the truths are CYT_0001-0006 in `data/knowledge/atomic_facts/cycle_timeline_facts.json`.

## Method

- Web search for build time, start-up order and commercial start-up timelines (extension guides, university case studies, FAO).
- Each source read through the web-fetch tool. The FAO host (`openknowledge.fao.org`) was refused by the container proxy, and Ajit's computer was offline, so FAO TP 589 section 5 was read through the FarmHub reproduction.
- Existing canon checked first: PRB_0004 (FAO fill and chlorine, 2-3 days), BFS_0001-0014 (cycling), FST_0005 and FST_0006 (fish phases), FFP_0008 (staggered cohorts), NUR_0002 (nursery).

## Sources read

| Source | Tier | Read by | What it gives |
|---|---|---|---|
| Heidemann 2015, Traders Hill Farms case study (UKY AEC 2015-04) | 2 | web-fetch, PDF text | Build about 3 months (1 month at best); nursery starts 1.5 months into the build; produce 3-4 months after breaking ground; fish month 7 |
| Heidemann 2015, Lily Pad Farm case study (UKY AEC 2015-03) | 2 | web-fetch, PDF text | Owner build January to May 2010; first fish within 7 months of stocking; 440 plants a week by October; contracted builds 6-7 months with acclimation |
| Oklahoma State HLA-6729 (Deer et al. 2021) | 1 | web-fetch, PDF text | Dechlorinate 2-3 days with aeration; plants with the fish after a fishless cycle; at least 4 weeks of nitrification |
| Stellenbosch, Stander (no date) | 2 | web-fetch, PDF text | Test run a week before fish; seedlings after the fish; biofilter 1-3 months |
| UMD Extension EM-2023-0698 | 1 | web-fetch, stored copy | 24 h of circulation removes chlorine; up to four people to place the tank; no build time |
| FAO TP 589 section 5 via FarmHub | 1 (reproduction) | web-fetch | Plants and fish after the cycle, plants a little earlier with a deficiency risk; stock slowly |

## Findings

1. **No source gives the build time of a small unit.** The UMD guide and the Stellenbosch article give steps, not hours. The only build times are commercial: about 1-3 months (Traders Hill) and 5 months owner-built (Lily Pad). They include greenhouse work and acclimation. The model keeps the small-unit build as a gap and counts from "build done".
2. **Fill and chlorine: 2-3 days** (FAO, Oklahoma State). UMD says 24 h; Stellenbosch says a one-week test run. The model uses 3 days, with 7 days as a sensitivity.
3. **Order: cycle first, then fish and plants together** (FAO, Oklahoma State, Stellenbosch). FAO allows plants a little earlier. Traders Hill starts its nursery during the build, so the seedlings are ready when the system is.
4. **Commercial check:** both case studies report about 7 months from stocking (or from breaking ground) to the first fish harvest. The model gives 156 days from stocking at 28 °C for 50 g to 500 g.

## Gaps

- Build hours for a small unit (farm-visit question).
- Fingerling purchase lead time (ask the hatchery).
- How many days before the fish the first plants can go in.
- FAO section 5 to be checked in `i4021e.pdf` on Ajit's computer.
