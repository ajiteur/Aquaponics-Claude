# Labour Hours per Task

How many hours a week the unit needs, and which tasks take the most time. **Scenario estimate, not validated.** Candidate, [[Project/Approvals/Approval Batch 052|Approval Batch 052]]. **Hours only, not costed:** cost per kg still leaves out own labour, transport, land and packaging until the logistics layer.

Run it: `run.bat labour_hours` (file `runs/labour_hours.json`). Code: `src/labour_hours.py`, `scripts/labour_hours.py`. Rules: `data/knowledge/models/labour_task_models.json`. Research report: `data/sources/research_reports/markdown/Labour hours per farm task.md`. In the configurator, set `"labour_regime": "task_model_owner_uncosted"` to see owner hours from the task model.

## How it works

Each task has a driver, so the same rules work for any unit size, crop or place:

- **Fixed care:** minutes per day, or minutes each time at a set interval (feeding, checks, solids purge, tests, filter rinse, pump service).
- **Crop work:** hours per seedling, per plant transplanted and per kg harvested and packed. Plant counts come from the [[Learnings/Planting Schedule|Planting Schedule]].
- **Fish work:** hours per tank stocked.

A task without a source is a gap. It is listed, not counted.

## Result: starter unit (11.25 m² raft, 4 staggered tilapia tanks)

| Crop | h/week (low-high) | Mid min/day | h/year (low-high) | h/m²/yr mid |
|---|---:|---:|---:|---:|
| Basil | 3.2-6.6 | 42 | 168-345 | 22.8 |
| Lettuce | 4.1-8.9 | 56 | 214-464 | 30.1 |
| Coriander | 4.1-7.7 | 51 | 214-401 | 27.3 |

Mid hours per week by group (basil / lettuce): daily care 2.6 / 2.6, weekly care 1.2 / 1.2, monthly care 0.3 / 0.3, crop work 0.7 / 2.3, fish stocking 0.1 / 0.1.

- **Fixed care is most of the work in a small unit.** It is about 4.1 h a week mid: 84 % of the basil hours and 64 % of the lettuce hours. Feeding and watching the fish (1.1 h/week) is the largest single task for basil.
- **Lettuce harvest and packing is the largest crop task** (1.7 h/week mid), because lettuce gives about twice the kg of basil on the same raft.
- **Per m², the starter unit needs more hours than large farms.** UVI 14.6, Zappernick pilot 12.7, Hawaii 2.0 h/m²/yr. Fixed care does not shrink with the unit, so hours per m² fall as the unit grows.
- **Configurator, 100 m² basil:** the task model gives 547 h/yr (Karnataka) and 401 h/yr (Netherlands) mid, against 831 h/yr for the old owner range. Cost per kg does not change.

## Sources and confidence

| Task group | Main source | Tier | Confidence |
|---|---|---|---|
| Routine care minutes | Central Baltic compendium ([[Truths/Costs and Economics/LAB_0003 Central Baltic aquaponics compendium D3.5.1 (2023), Appendix 1 'Est.|LAB_0003]]) | Tier 2 | low (one source) |
| Feeding | Hawaii farm (LAB_0001) and Central Baltic (LAB_0003) | Tier 1-2 | medium |
| Seeding | Hawaii (LAB_0001) and ZipGrow (LAB_0006) agree | Tier 1-3 | medium |
| Transplant | Hawaii (LAB_0001) | Tier 1 | low |
| Harvest and pack | Hawaii, Zappernick, ZipGrow (LAB_0001, 0002, 0006) | Tier 1-3 | low (sources differ up to 3 times) |

## Gaps

- Raft wash after harvest, fish harvest, monthly fish weighing, nursery care: no minutes found.
- Basil and coriander hours per kg: basil from a vendor article, coriander moved from basil.
- Start-up weeks (daily tests) are not counted.
- Feeding is counted per unit, not per tank.

## Farm-visit questions

1. How many minutes does one feeding round take for all tanks?
2. How long does it take to harvest and pack 1 kg of basil?
3. How long does it take to lift, clear and wash one raft?
4. How long does one fish harvest take, from netting to sale?

## Related Notes

- [[Learnings/Location Factors|Location Factors]]
- [[Learnings/Setup and Maintenance Guide|Setup and Maintenance Guide]]
- [[Project/Persona Question Review 2026-12-06|Persona Question Review 2026-12-06]]
