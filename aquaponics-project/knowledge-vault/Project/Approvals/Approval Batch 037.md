# Approval Batch 037

Status: approved as recommended by Ajit on 2026-12-05 ("Merged 119. Approve batches", project chat 01:56 Europe/Amsterdam), after he merged PR #119. See [[Project/Approvals/Approval Batches 036, 037 and 038 (one reply)|the one-reply note]]. Opened 2026-12-04 in the thread "Add pump and aerator on-off control". Ajit approved step B (motors) on 2026-12-04, to run in parallel with fish stages (Batch 036) and the nursery (Batch 038). Rule used: approve a candidate model for scenario use only when every number in it comes from canon, an OWQ truth, the component catalog or the scenario. Results are scenario estimates, not validated.

This batch has no new truth and no new price. It asks for one candidate model and two default settings.

Model: `data/knowledge/models/motor_control_models.json`. Code: `src/motor_control.py`. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-04 entry "Pumps and aerators on and off").

## B. Model

| # | Item | Basis | Recommendation |
|---|---|---|---|
| B1 | Pump count = ceil(fish tank volume / 1 h turnover / rated flow) | Draft turnover target (Pumps and Aeration report); catalog rated flow | **Approve for scenario use**, low confidence |
| B2 | Aerator count from the peak O2 rate: feed x high O2 demand x 1.5 / 24, at the low-efficiency transfer | Batch 013 oxygen model; peak factor 1.5 from OWQ_0018 (SRAC 453) | **Approve for scenario use**, low confidence |
| B3 | Hourly DO balance: aerator transfer minus an even, feed-based O2 use; fish tank only while the pump is off | Batch 013 oxygen model terms | **Approve for scenario use**, low confidence. No surface re-aeration, so DO falls faster than in a real open tank |
| B4 | Motor electricity = catalog rated watts x on-hours (replaces the fixed 80 W + 60 W fixture where a scenario runs the model) | Batch 013 B4 kept rated part power | **Approve for scenario use** |

## C. Defaults

| # | Item | Basis | Recommendation |
|---|---|---|---|
| C1 | Default: pump and aerator on 24 h | Common practice; the model shows night-off risk | **Approve** |
| C2 | DO band for "DO control": on below 5.0, off above 5.5 mg/L | OWQ_0001 (SRAC 282 floor), OWQ_0002 (incipient 5.5 mg/L, fish over 200 g) | **Approve for scenario use**. The band is an operating choice |

## Gaps (not asked)

- Catalog pumps have no pump curve. Rated flow is at zero head, so the pump count can be too low at a real head.
- No sourced wire-to-water efficiency for small circulation pumps. The model reports the implied value when a head is given.
- Fish O2 use by size and temperature (OWQ_0011) is not used yet. The fish-stages thread can supply it.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
