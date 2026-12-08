# Approval Batch 052

Status: approved as recommended by Ajit on 2026-12-08 (16:56 Europe/Amsterdam, "Approve as recommended"), with Batches 051-055 in one reply; see [[Project/Approvals/Approval Batches 051 to 055 (one reply)|Approval Batches 051 to 055 (one reply)]]. Opened 2026-12-07 in the thread "Count work hours per farm task". Ajit picked the persona question on labour hours (2026-12-06) and approved option A, a task model, on 2026-12-07 ("Go"). Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/labour_task_facts.json`. Model: `data/knowledge/models/labour_task_models.json`, `src/labour_hours.py`. Run: `runs/labour_hours.json`. Answer note: [[Learnings/Labour Hours per Task|Labour Hours per Task]]. Hours only, not costed.

## A. Truths (9 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | LAB_0001: Hawaii model farm Table 8, weekly hours by task (44.74 h/week) | Tier 1, medium, corroborated | **Accept** |
| A2 | LAB_0002: Zappernick 2022: 30 lettuce plants/h; 1 h daily care per 2,300 L; 791-797 h/yr | Tier 1, medium, conflicting (harvest rate) | **Keep as candidate**, context split with LAB_0001 |
| A3 | LAB_0003: Central Baltic compendium, minutes per routine task | Tier 2, low, single source | **Keep as candidate**; use in the model for scenario use |
| A4 | LAB_0004: Central Baltic: backyard unit 5-10 min/day; drum filter saves 30-60 min/day | Tier 2, low, single source | **Keep as candidate** |
| A5 | LAB_0005: Courtens harvest manual: basil 60 bunches/h, cilantro 3-4 bins/h | Tier 2, low, single source | **Keep as candidate** (no mass per bunch) |
| A6 | LAB_0006: ZipGrow basil and chives, 18.5 h/week itemised | Tier 3, low, corroborated (seeding) | **Keep as candidate** (Tier 3) |
| A7 | LAB_0007: Kentucky CCD, 1,500 h/yr per 3,000 sq ft hydroponic lettuce | Tier 1, medium, corroborated | **Accept** |
| A8 | LAB_0008: API test kit, 5 min colour wait | Tier 3, medium, corroborated | **Keep as candidate** (Tier 3) |
| A9 | LAB_0009: MFAT case studies, 30 h/week each; 6-9 h/day lettuce harvest and delivery | Tier 2, low, conflicting | **Keep as candidate** |

## B. Model (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Model `labour_tasks_v0`: 20 tasks with drivers, 6 written gaps, low/mid/high hours | **Approve for scenario use** |
| B2 | Configurator regime `task_model_owner_uncosted` (hours reported, not costed) | **Approve as an option**; existing runs keep their regime |

## C. Model choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Basil and coriander harvest rate | basil 0.08-0.17 h/kg (Hawaii lettuce low, ZipGrow high), coriander moved from basil / leave as gaps | **Use the ranges, flagged**, until a farm gives a rate |
| C2 | Configurator default labour regime | keep `owner_operated_uncosted` (2.0-14.6 h/m²/yr) / switch to the task model | **Keep the old default** until Batch 052 A3 has a second source |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Labour Hours per Task|Labour Hours per Task]]
