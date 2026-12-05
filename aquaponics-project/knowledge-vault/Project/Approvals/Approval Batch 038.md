# Approval Batch 038

Status: approved as recommended by Ajit on 2026-12-05 ("Merged 119. Approve batches", project chat 01:56 Europe/Amsterdam), after he merged PR #119. See [[Project/Approvals/Approval Batches 036, 037 and 038 (one reply)|the one-reply note]]. Opened 2026-12-04 in the thread "Add seedling nursery stage". Ajit asked for the time from sowing to transplant and for a way to measure when a seedling is ready (project chat, 2026-12-04 23:33 Europe/Amsterdam). Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates; approve sourced and labelled values for scenario use only. Results are scenario estimates, not validated.

Evidence: `data/knowledge/atomic_facts/nursery_facts.json`. Sizing: `data/catalog/species_sizing_v0.json` (keys `sow_to_transplant_days`, `nursery_cell_density_per_m2`, `transplant_readiness`). Model: `src/nursery.py`. Guide: [[Project/Seedling Nursery Guide|Seedling Nursery Guide]]. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-04 entry "Seedling nursery stage").

## A. Truths (9 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | NUR_0001: Ball plug chart: basil and lettuce 4-5 weeks, cilantro 5-6 weeks as retail plugs | Tier 3, medium, conflicting (context split) | **Keep as candidate** |
| A2 | NUR_0002: Alabama ANR-2954: lettuce at 2 weeks, 2-3 true leaves; intact root ball; nursery for 50 % of transplants | Tier 2, medium, corroborated | **Accept** |
| A3 | NUR_0003: Alabama ANR-2903: 2 weeks, 2-3 true leaves; 288 seedlings per 11 x 22 in flat (1,845/m²) | Tier 2, medium, corroborated | **Accept** |
| A4 | NUR_0004: Cornell: lettuce transplant at 3-4 true leaves at about day 11; about 22 days at half light | Tier 2, medium, corroborated | **Accept** |
| A5 | NUR_0005: Kentucky: 3-4 true leaves with visible roots, 14-21 days after seeding | Tier 2, medium, corroborated | **Accept** |
| A6 | NUR_0006: FAO aquaponics: lettuce at 3 weeks with 2-3 true leaves; basil at 4-5 true leaves | Tier 1, medium, corroborated (read from a mirror) | **Keep as candidate** until read in the FAO PDF |
| A7 | NUR_0007: Doty 2020: basil plugs at 14, 21, 28 days; later transplant and smaller cells lower yield | Tier 1, medium, corroborated | **Accept** |
| A8 | NUR_0008: Ciriello 2023: basil to raft at 2-3 true leaves | Tier 1, medium, conflicting with FAO (context split) | **Keep as candidate** |
| A9 | NUR_0009: Johnny's: basil plugs transplanted after 2-3 weeks | Tier 3, low, corroborated | **Keep as candidate** |
| A10 | GRADE certainty for the 9 as recorded | | **Approve** |

## B. Nursery sizing (scenario use)

| # | Item | Basil | Lettuce | Coriander | Recommendation |
|---|---|---|---|---|---|
| B1 | Days from sowing to transplant | 14-21 (medium) | 11-21 (medium) | 11-19 (medium) | **Approve for scenario use** |
| B2 | Nursery tray cells per m² | 248-1,255 (low) | 890-1,845 (medium) | 890 (low) | **Approve for scenario use, low confidence for basil and coriander** |
| B3 | Readiness checks | plug age; 2-5 true leaves; roots visible | plug age; 2-4 true leaves; roots visible | plug age; roots visible | **Approve.** Height and coriander leaf count stay gaps. |

## C. Model choice (no new value)

| # | Item | Recommendation |
|---|---|---|
| C1 | The nursery overlaps the bed cycle: the bed is replanted on harvest day, so bed cycles and yield per year do not change. The nursery adds days from sowing to first harvest and needs tray area. | **Approve** |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
