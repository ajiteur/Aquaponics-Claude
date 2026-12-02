# Approval Batch 011

Status: approved as recommended by Ajit on 2026-12-02 ("Merged and approve batch 011 as recommended", 03:42 Europe/Amsterdam). B1 to B4 are recorded as `scoring_choices_approval_batch_011` in `data/knowledge/validation/published_system_observations.json`; the observations stay candidates.

Opened: 2026-12-02, against `main` after PR #51 (Batch 010 growth model). Covers PR #53 (more held-out farms). Rule used: scoring choices are approved like the Batch 005 ones; observations from papers stay candidates, because they are comparison targets, not inputs.

## A. Pull requests

| # | PR | Recommendation |
|---|---|---|
| A1 | #53: seven new held-out farm records, re-scored on the Batch 010 model, ticket UQ-022 (crowding and low oxygen) | **Merge.** At `2d648f3`: tests OK, integrity PASS, runtime and truths export clean, merges cleanly with main. It also removes conflict markers that #51 left in the Decisions Log on main. |
| A2 | This note | Merge any time. |

## B. Scoring choices

| # | Item | Recommendation |
|---|---|---|
| B1 | Score Hadjeb 2026 (Algeria, tilapia and lettuce) at low density only; report the 3.0 and 4.5 kg/m³ tanks unscored, because the model has no crowding or low-oxygen penalty (UQ-022) | **Approve.** Scoring the dense tanks would test a part the model doesn't have; the miss is logged. |
| B2 | Score Solanki 2023 (ICAR-CIFE Rohtak, India, GIFT tilapia), labelled fish-only, clear-water tank, not aquaponics | **Approve.** It is the only Indian tilapia trial with printed growth found, and the label keeps it honest. |
| B3 | Report Hundley 2018, Espinosa-Moya 2018 and three basil papers (Harika 2023, Fernández-Cabanás 2020, Howell & Askarian 2026) without scoring them | **Approve.** Their printed numbers contradict each other, or light was not measured, which the basil model needs. |
| B4 | Keep Hadjeb and Solanki as held out | **Approve.** Neither shaped the Batch 010 model. If a later model change uses them, they move to tuned against. |

## C. Results (scenario estimate, not validated)

| # | Item | Recommendation |
|---|---|---|
| C1 | Held out: 3 of 4 within 25% on the Batch 010 model. Hadjeb low density: weight −4%, FCR +7%. Solanki: weight −15% (pass), FCR +26% (fail); the old Batch 003 rule gave −37% and +60%. Tuned against: 13 of 16. | Nothing to approve. This is the first out-of-sample support for the Batch 010 model, from only two farms. Basil is still unchecked out of sample. |
| C2 | The seven new observation records (Tier 2, low or medium, several conflicting) | Keep as candidates. They are comparison targets only. |

## Related Notes

- [[Project/Approvals/Approval Batch 010|Approval Batch 010]]
- [[Project/Feasibility Register|Feasibility Register]]
- [[Project/Save Points|Save Points]]
