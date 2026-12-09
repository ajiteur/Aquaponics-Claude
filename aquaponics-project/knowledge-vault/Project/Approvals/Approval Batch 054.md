# Approval Batch 054

Status: A1-A6, B1 and C1-C6 approved as recommended by Ajit on 2026-12-08 (16:56 Europe/Amsterdam, "Approve as recommended"); see [[Project/Approvals/Approval Batches 051 to 055 (one reply)|Approval Batches 051 to 055 (one reply)]]. A7-A9, B2 and the revised C5 were added after that list and approved as recommended by Ajit on 2026-12-09 (18:22 Europe/Amsterdam, "All recommended"); see [[Project/Approvals/Approval Batches 054 to 061 (one reply)|Approval Batches 054 to 061 (one reply)]]. Opened 2026-12-08 in the thread "Build the full aquaponics cycle timeline". Ajit asked for one view of the whole cycle, with sequencing, and approved plan B (timeline plus build-time research) on 2026-12-08. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence that were read in the source itself; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/cycle_timeline_facts.json`. Model: `data/knowledge/models/cycle_timeline_models.json`, `src/cycle_timeline.py`. Run: `runs/cycle_timeline.json`. Answer note: [[Learnings/Full Cycle Timeline|Full Cycle Timeline]].

## A. Truths (9 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | CYT_0001: Traders Hill Farms: build about 3 months (1 at best); nursery 1.5 months into the build; produce at 3-4 months; fish at month 7 | Tier 2, medium, corroborated | **Accept** (context: commercial greenhouse) |
| A2 | CYT_0002: Lily Pad Farm: owner build January to May 2010; first fish within 7 months of stocking; contracted builds 6-7 months | Tier 2, medium, corroborated | **Accept** (context: commercial greenhouse) |
| A3 | CYT_0003: Oklahoma State HLA-6729: dechlorinate 2-3 days; plants with the fish after a fishless cycle | Tier 1, medium, corroborated | **Accept** |
| A4 | CYT_0004: Stellenbosch: test run one week; seedlings after the fish; biofilter 1-3 months | Tier 2, low, corroborated | **Keep as candidate** (popular article, no method) |
| A5 | CYT_0005: UMD EM-2023-0698: 24 h circulation removes chlorine; up to four people to place the tank; no build time | Tier 1, medium, conflicting (24 h vs 2-3 days) | **Keep as candidate** |
| A6 | CYT_0006: FAO TP 589 section 5 via FarmHub: plants and fish after the cycle; plants a little earlier; stock slowly | Tier 1 through a reproduction, medium, corroborated | **Keep as candidate** until read in the FAO PDF (Batch 048 rule) |

| A7 | CYT_0007: SRAC biosecurity (via The Fish Site): borrowed media can carry pathogens; grow your own seed media or use a reputable product | Tier 1 through a reproduction, medium, single source | **Keep as candidate** |
| A8 | CYT_0008: USDA-ARS: stocker size 100-150 g; 12.9 g to 81-155 g in 78 days in biofloc | Tier 2, medium, corroborated | **Accept** (context: biofloc stocker production) |
| A9 | CYT_0009: FAO TP 589 section 8 via FarmHub: plant when nitrate is detected; chelated iron 1-2 mg/L for the first 3 months | Tier 1 through a reproduction, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
## B. Model (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Model `cycle_timeline_v0`: steps with "must finish before" links, critical path, daily feed and planting timeline from day 0 to full rhythm; separate run, no other model changes | **Approve for scenario use** |

| B2 | Lead-time options as an input (`supply_options`: 6 fish options, 3 plant options; `lead_time_levers`: 8 levers with days saved). Price and availability per option are inputs, gaps until a supplier gives them | **Approve for scenario use** |
## C. Model choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Day 0 | end of the build (small-unit build time is a gap) / use the commercial 1-5 months | **End of the build.** The commercial times include greenhouse work |
| C2 | Fill and test days | 3 (FAO, Oklahoma State) / 1 (UMD) / 7 (Stellenbosch) | **3 days**, 7 as a sensitivity |
| C3 | Plant pace | follow the feed (60 g/m²/day) / all groups weekly from the first fish | **Follow the feed.** Weekly planting leaves the plants at 8-25 g/m²/day for about 2 months |
| C4 | First transplant | on the first stocking day / during cycling | **On the first stocking day.** No source gives the days for an earlier start |
| C5 | Default supply | buy 50 g fingerlings and sow seeds / buy stockers / buy plugs | **50 g fingerlings and seeds.** The other options stay cases until a supplier gives price and availability |
| C6 | Farm game start-up (timeline as game days) | later PR / not at all | **Later PR**, after this batch (plan option 3) |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Full Cycle Timeline|Full Cycle Timeline]]
