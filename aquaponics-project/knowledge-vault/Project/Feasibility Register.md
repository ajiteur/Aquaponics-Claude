# Feasibility Register

What the current evidence can support building now, and what is blocked and on what. Kept by the Gatekeeper. Hand-written, not generated.

Last reviewed: 2026-12-01 (against `main` at `29f6742`, save-point-009, plus open PR #50). The farm go/no-go is shelved (Ajit, 2026-11-25); the goal is the strongest simulation for the Netherlands and India.

Status key: **Buildable now** = canon and tests support it. **Buildable with labels** = allowed only as a labelled scenario estimate. **Blocked** = missing evidence or input; don't build it as fact.

## Buildable now

| Item | Why it's supported |
|---|---|
| Daily simulation with direct feed input (Mode A), TAN-N/NH3 context, aeration and dry-solids context (P1.5), feed + electricity cost pressure (P2a) | MVP baseline; tests and the integrity check pass. Context only: not fish safety, aeration adequacy, solids-removal capacity or total operating cost. |
| Basil grown to a 28-day harvest, calibrated to UVI | Accepted UVI facts CROP_0001 to CROP_0004. Output is harvested cut mass, labelled scenario estimate. |
| Component catalog and configurator for the Netherlands and four Indian states | PRs #15, #29, #32, #47: every part role has an NL and an India price (or a written reason), every price carries its market and a VAT/GST tag, and a test shows a new country needs data only. |
| Side-by-side swaps and trade-off report | PR #29 (`compare_swaps.py`, Learnings/Swap Trade-offs). |
| Cost sensitivity report | PR #39 onward: ranks which inputs move cost per kg in NL and Karnataka. |
| Obsidian truths export with Reliability and Approval sections, generated Source Register and open-questions log | PRs #2, #7, and #50 (in review). |

## Buildable with labels (scenario estimate, not validated)

Every model below is a candidate. Done in the Progress Tracker means built, not validated.

| Item | Condition |
|---|---|
| Cost per kg by market, with and without VAT | Karnataka ₹134 / ₹158 / ₹187 per kg after Batch 008 (KERC LT-5 electricity, BWSSB water). NL fingerling and feed prices are weak (single seller, no quote); Karnataka fixed electricity charge not counted; India GST rates not recorded, so India's VAT view uses prices as listed. Ranges only. |
| Basil revenue range | Bangalore price ₹100-250/kg approved (Batch 001). Ranges only; never total revenue or profitability as fact. |
| Biofilm nitrification and nitrate sinks | Candidate models (SRAC 454 raft capacity; calibrated residual nitrate loss). The residual loss is calibrated at UVI's feed ratio only. |
| Heating and climate, fish growth and feed | Candidates (PR #30). In-sample validation: 0 of 10 scored metrics fail, 3 reported unscored (Batch 005 wording). Held out (Subramanian 2025): 3 of 6 within 25%; fish gain is underpredicted at high ration and in cool water (UQ-017, UQ-020). |
| pH and alkalinity buffer | Candidate, opt-in (PR #37). UQ-019 closed 2026-12-04 (Ajit): no alkalinity returns in the base case; all returns credited is the upside. The carbonate constants still need checking against phreeqc.dat. |
| Grow lights and light-loss factor | PRs #43 to #45. Light-loss 0.86 to 0.91 (SLM_0005) approved for scenario use, low confidence, one trial. |

## Blocked

| Item | Blocked on |
|---|---|
| Fish safety, aeration adequacy, oxygen-transfer or solids-removal capacity | Blocked claims (AGENTS.md 1B). |
| `saleable_harvest_mass_kg` | Needs observed output or a reviewed manual value approved by Ajit for that scope. |
| Revenue, margin, payback, break-even, viability as fact | Blocked by AGENTS.md; scenario estimates only (1C). |
| Validated model | Only one held-out farm, and it fails 3 of 6 metrics. Needs more held-out farms, especially basil and an NL or India site. |
| Karnataka basil yield under local light | No Bengaluru radiation data in the repo, so light-limited yield is not modelled for Karnataka. |
| Telangana state rates | The MIDH PDF can't be downloaded from here (needs an Indian network). |
| Firm NL fingerling and feed prices | Need a supplier quote (second-biggest NL lever, about 8%). |
| Feed-protein TAN, standing basil biomass over time, lettuce crop-cycle calibration | Carried from the 2026-11-25 review; not re-checked in this pass. |

## Evidence notes from review

- PR #50 backfills tier, confidence reason and corroboration for the 47 oldest truths (34 corroborated, 13 single source, 9 candidates lowered from high to medium confidence; no status changes). Two accepted truths rest on one source (CORE_0012, WARN_0001); see Approval Batch 009.
- The UVI yield values 2.0, 1.8 and 0.6 kg/m² are in the Basil corroboration report in the repo. The other UVI values (8 plants/m², 28 days, annual yields, 81.4 and 99.6 g/day/m² feed) came from a web read of the primary papers, which are not stored in the repo. Ajit approved them on 2026-11-24 (UTC).
- The basil anchor conditions use one stated assumption: air temperature equals water temperature at the 26.5 °C midpoint. It is calibration only, not a measured value.

## Related Notes

- [[Project/Save Points|Save Points]]
- [[Project/Status and Roadmap|Status and Roadmap]]
