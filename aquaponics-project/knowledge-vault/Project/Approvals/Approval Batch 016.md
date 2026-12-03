# Approval Batch 016

Status: approved as recommended by Ajit on 2026-12-03 (00:08 Europe/Amsterdam, "approve batches 016 to 018 as recommended"). Applied: CUT_0001 accepted; tilapia sale price ₹100-250/kg approved for scenario use (fish sales offset only, low confidence, UQ-024 open); fish sales offset and duckweed lever approved (duckweed conditional); aeration from the oxygen balance stays conditional; CUT_0002-0006 stay candidates.  Opened 2026-12-02 for the cost-reduction pass ("get the base unit to break even"). Findings: [[Learnings/Cost Levers|Cost Levers]]. Everything is a scenario estimate, not validated: not profit, viability or commercial proof.

## A. Pull request

| # | Item | Recommendation |
|---|---|---|
| A1 | The cost-levers PR: `scripts/cost_levers.py`, two lever runs, an opt-in fish sales offset and running multipliers in the configurator, 6 candidate truths, 1 candidate price, vault notes | **Merge after the Gatekeeper review.** All tests and the integrity check pass. |

## B. Inputs and model choices

| # | Item | Recommendation |
|---|---|---|
| B1 | Tilapia sale price, India: ₹100-250/kg (`tilapia_sale_price_per_kg`). ₹100 Satara farmer company, wholesale; ₹250 live bulk for Bengaluru restaurants; a ₹320 consumer rate kept out | **Approve for scenario use, labelled low confidence.** Three Tier 3 listings that disagree; a Karnataka buyer quote would replace it. |
| B2 | Fish sales offset in the configurator (`build.fish_credit`), opt-in, shown on its own line as net cost per kg of basil; counted cost never changes | **Approve.** It is the only way the unit's 1,770 kg of fish enters the break-even view. |
| B3 | Duckweed lever: bought feed × 0.67-0.77 (Oliveira 2025), as a conditional lever only | **Approve as a conditional lever.** Two short trials on small fish; duckweed area and labour not costed. |
| B4 | Cost aeration from the oxygen balance by default (re-asked from Batch 013 B4) | **Not yet.** Still no shallow-airstone SAE or measured aeration kWh. It saves ₹9/kg mid in Karnataka but adds ₹74/kg in the high-cost case, so it stays a conditional lever. |

## C. Truths (6 candidates, CUT_0001 to CUT_0006)

| # | Item | Recommendation |
|---|---|---|
| C1 | Accept CUT_0001 (Karnataka lists aquaculture and green houses under LT-5, ₹4.40/kWh; LT-4(c) is for nurseries) | **Accept.** Official KERC schedule, matches the tariff already approved in Batch 008. |
| C2 | Keep CUT_0002 and CUT_0003 (duckweed trials) as candidates | **Keep.** Agree in direction; small, short trials. |
| C3 | Keep CUT_0004 (airlifts beat centrifugal pumps at low head) as a candidate | **Keep.** No kWh figure. |
| C4 | Keep CUT_0005 and CUT_0006 (forum practices) as candidates | **Keep.** Anecdote, Tier 3. |

## D. Questions for Ajit

- Do you know what a Bangalore buyer pays for live tilapia of about 0.5 kg? Answered 2026-12-02: Ajit has no live price. The online range stays a low-confidence candidate, break-even is shown by fish price in [[Learnings/Cost Levers|Cost Levers]], and the farm-gate price is open question UQ-024.
- For the Netherlands, is a buyer quote for whole tilapia worth chasing, given the unit then needs about €10/kg for the fish?

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
- [[Learnings/Cost Levers|Cost Levers]]
