# Approval Batch 045

Status: approved. Approved as recommended by Ajit on 2026-12-06 (21:24 Europe/Amsterdam, "Merged and approve 043 to 047 as recommended"), after he merged PR #129. See [[Project/Approvals/Approval Batches 043 to 047 (one reply)|Approval Batches 043 to 047 (one reply)]]. Opened 2026-12-06 in the thread "Match planting cycles to fish batches". Ajit asked how to plan the planting cycles from the fish numbers and intervals, with nursery lead times and common nursery problems. He approved plan C (feed-ratio area plus nitrogen check) on 2026-12-06. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/nursery_problem_facts.json`. Model: `data/knowledge/models/planting_schedule_models.json`, `src/planting_schedule.py`. Run: `runs/planting_schedule.json`. Answer note: [[Learnings/Planting Schedule|Planting Schedule]].

## A. Truths (5 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | NPRB_0001: Sutton et al. 2006: Pythium root rot severe at root zone 23-27 °C and above; dissolved oxygen is critical; oxygenation, temperature control and microbes help | Tier 1, medium, corroborated | **Accept** |
| A2 | NPRB_0002: e-GRO 2022: lettuce and spinach best in water at 68-72 °F (20-22 °C); aerate toward 8 ppm O2; discard sick plants; disinfect rafts and seeding areas | Tier 2, medium, corroborated | **Accept** |
| A3 | NPRB_0003: FAO TP 589 pests: no chemical pesticides with fish; screens; blue and yellow sticky cards; manual removal; lacewings | Tier 1 (read from a reproduction), medium, corroborated | **Keep as candidate** until read in the FAO PDF (Batch 048), the same rule as Batch 039 for FAO TP 589 reproductions |
| A4 | NPRB_0004: Illinois Extension: store seed sealed, dry, below 15 °C; 10-seed germination test (10 up: sow; 7-9: sow more; 6 or fewer: new seed) | Tier 2, medium, corroborated | **Accept** |
| A5 | NPRB_0005: Colorado State Extension: store seed below 40 °F and below 8 % moisture; at 15 % RH seed dries to about 6 % | Tier 2, medium, corroborated | **Accept** |
| A6 | Seed-life years are left out: Illinois and Colorado State give different lettuce figures | | **Approve** (no number used) |

## B. Planting schedule model (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Model `planting_schedule_v0`: area = mean feed / UVI ratio (method A); weekly planting groups; sowing one nursery period before planting; nitrogen window from the year run (method B) | **Approve for scenario use** |
| B2 | Five nursery and transplant problem cards in the problem guide (seedlings short on planting day, old seed, lettuce seed in heat, Pythium after transplant, pests on seedlings) | **Approve as game and guide content** |

## C. Model choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Planting interval | 7 days (UVI weekly, LET_0006) / other | **7 days**, as a user input |
| C2 | Nitrate floor for method B | 0.9 of the anchor (same as the nitrate_short rule) / other | **0.9** |
| C3 | Lettuce seedling spare | 25 % (Rutgers: 80 % uniform, NCD_0003) / none | **25 %**, low confidence; basil and coriander stay a gap |
| C4 | Water exchange basis in the engine | keep 1.5 % of system volume / count it per m² of grow bed (UVI 7.8 L/m²/day) | **Build per m² in a later PR**: with the 4,700 L tank, the volume rule holds nitrate at 75 % of the anchor and basil yield about 22 % lower |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Planting Schedule|Planting Schedule]]
