# Approval Batches 028 and 029 (one reply)

Approved as recommended by Ajit on 2026-12-04 (00:00 Europe/Amsterdam, "approve batches 028 and 029 as recommended"), after he merged PR #99. Full tables with sources and reasons stay in each batch note. Rule: accept only corroborated Tier 1 or 2 items with medium or high confidence. Model results are scenario estimates, not validated.

## [[Project/Approvals/Approval Batch 028|Batch 028]]: base-dose rule

| # | Item | Recommendation |
|---|---|---|
| A1 | Remove the unsourced 30 mg/L/day dose cap | Approve. |
| A2 | Replace the day's net alkalinity loss in full | Approve for scenario use. |
| A3 | Close a start-of-day pH gap over several days | Approve the rule. |
| A4 | `base_gap_spread_days` default 3; sensitivity 2 and 5 | Approve as a labelled scenario default (a gap). |
| A5 | Optional operator dose limit, off by default | Approve. |
| A6 | `ph_rise_from_dose` | Approve, report-only. Not a fish-safety check. |
| B1 | Catalog base high end 168 → 210 g per kg feed | Approve. Model result, low confidence; UQ-019 stays open. |
| B2 | Run file cases | Approve as design choices. |

## [[Project/Approvals/Approval Batch 029|Batch 029]]: water use per kg

| # | Item | Recommendation |
|---|---|---|
| A1, A7-A10, A14 | WAT_0001, WAT_0007, WAT_0008, WAT_0009, WAT_0010, WAT_0014 | Accept. |
| A2-A6, A11-A13 | WAT_0002 to WAT_0006, WAT_0011 to WAT_0013 | Keep as candidates (low confidence, single source or Tier 3). |
| A15 | GRADE certainty for the 14 as recorded | Approve. |
| A16 | Concept Water Use per kg and prefix WAT | Approve. |
| B1 | Next: build the water balance, one PR | Approve. |
| B2 | Water per kg plant, per kg fish and per kg of both, side by side; never added | Approve. |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
