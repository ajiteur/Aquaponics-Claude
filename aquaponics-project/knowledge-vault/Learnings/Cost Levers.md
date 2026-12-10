# Cost Levers

What would bring the base unit (100 m² tilapia + basil raft) to break-even, ranked by how much each change lowers cost per kg of basil. Written by hand on 2026-12-02 from `run.bat levers_basil_karnataka` and `levers_basil_nl` (`scripts/cost_levers.py`). Every number here is a **scenario estimate, not validated**. Counted cost leaves out the gaps each run lists and these costs, which are **not counted yet**:

- **Transport** (to the buyer or market, and fish to a buyer; comes later in the logistics layer)
- **Owner labour** (about 831 h a year)
- **Land** (rent or purchase)
- **Packaging**
- Marketing, permits, insurance and financing

So "break-even" here means the farm covers its counted production cost at the farm gate, before any of these.

How to read it: each lever is run alone against the base build, then the levers are stacked in rank order. **Ready** levers rest on approved models or prices and are stacked first. **Conditional** levers need a site test, a choice of yours, or a part the catalog cannot price yet; they are stacked on top. A lever that raises cost once the earlier ones are in is skipped. Where the fish are sold, the figure is the **net cost per kg of basil after the fish sales**, which is the basil price at which the unit covers its counted cost.

## The short answer

- **Karnataka: selling the fish is what gets the unit to break-even.** The unit makes about 1,770 kg of tilapia a year beside 2,420 kg of basil, and the cost tool never credited it. With basil at ₹100/kg (the bottom of your band), the counted cost is covered in the mid case if tilapia sells for **₹79/kg or more** (₹43 in the low-cost case, ₹126 in the high-cost case). Listings found today run ₹100-250/kg (candidate, low confidence). With every conditional lever on as well, basil at ₹100 covers the counted cost on its own in the mid case.
- **Netherlands: still short, but closer.** Grow lights and a heat pump bring mid cost from €36.09 to €14.38/kg of basil, against a €7-9 price. The unit would then need tilapia to sell for about **€10/kg** to break even with basil at €7. No Dutch farm-gate tilapia price has been found, so this stays open until a buyer quotes.

## Break-even by fish price

Ajit has no live Bangalore tilapia price (2026-12-02), so break-even is shown for a spread of fish prices instead of one number. Both prices are farm-gate: transport, owner labour, land and packaging are not counted yet, so the real break-even prices are higher than these tables. Each cell is the basil price at which the unit covers its counted cost (low-cost / mid / high-cost case). A negative figure means the fish alone pay for it. The farm-gate fish price is open question UQ-024.

Karnataka, ₹ per kg (basil band ₹100-250):

| Fish sells for | Base build | All levers stacked |
|---|---|---|
| ₹0 (not sold) | 134 / 158 / 187 | 67 / 86 / 181 |
| ₹50 | 95 / 121 / 153 | 28 / 50 / 146 |
| ₹79 | 72 / 100 / 133 | 5 / 28 / 126 |
| ₹100 | 56 / 85 / 118 | −11 / 13 / 111 |
| ₹150 | 17 / 48 / 83 | −50 / −24 / 77 |
| ₹200 | −22 / 11 / 49 | −89 / −60 / 42 |
| ₹250 | −61 / −25 / 14 | −128 / −97 / 7 |

Netherlands, € per kg (basil band €7-9):

| Fish sells for | Base build (unlit, gas) | Lights + heat pump | All levers stacked |
|---|---|---|---|
| €0 | 22.84 / 36.09 / 59.84 | 10.89 / 14.38 / 18.50 | 7.62 / 10.50 / 16.17 |
| €4 | 18.06 / 30.44 / 52.62 | 7.78 / 11.45 / 15.72 | 4.50 / 7.58 / 13.39 |
| €8 | 13.27 / 24.78 / 45.40 | 4.66 / 8.53 / 12.95 | 1.39 / 4.65 / 10.62 |
| €12 | 8.49 / 19.13 / 38.17 | 1.55 / 5.60 / 10.18 | −1.73 / 1.73 / 7.85 |

How to read it: in Karnataka, if the fish fetch even ₹79/kg, basil at the bottom of your band (₹100) covers the mid case. In the Netherlands, with lights and a heat pump, the fish need about €8-10/kg before basil at €7-9 covers the mid case.

## Karnataka (₹ per kg of basil, mid case)

Base: ₹134 / 158 / 187 (low / mid / high).

| Rank | Lever | Group | Change alone (mid) | Confidence | Main caveat |
|---|---|---|---|---|---|
| 1 | Sell the tilapia (₹100-250/kg) | ready* | −128.0 | low | Price from three listings; selling 1.8 t of fish a year needs a buyer |
| 2 | No fan-pad: run the polyhouse naturally ventilated | conditional | −23.3 | low | Summer yield loss not modelled |
| 3 | Feed at 60 g per m² per day instead of 80 | conditional | −18.6 | low | Fewer fish to sell; skipped in the stack because it then raises net cost |
| 4 | Duckweed for 30% of the ration | conditional | −15.5 | low | Two short trials on small fish; duckweed area and labour not costed |
| 5 | Aeration electricity from oxygen demand | conditional | −9.1 (high case +73.9) | medium | Batch 013 B4 kept this report-only; needs a turn-down blower |
| 6 | Rainwater or own borewell | conditional | −8.2 | low | Upper bound: tank or borewell not priced |
| 7 | pH base at the low end (hard water) | conditional | −8.0 | low | Needs your water test |
| 8 | Breed own fingerlings | conditional | −6.5 | low | Upper bound: broodstock and labour not priced |
| 9 | Shade net house instead of polyhouse | conditional | −1.0 | low | Monsoon disease not modelled |

*"Ready" once you approve the price (Batch 016 B1).

Stacked (net of fish sales, low / mid / high): fish sold ₹−61 / 30 / 118; + no fan-pad ₹−80 / 6 / 90; + duckweed ₹−97 / −9 / 76; + oxygen-based aeration ₹−116 / −18 / 150; + rainwater, pH, own fingerlings and shade net ₹−128 / −42 / 111. A negative figure means the fish alone pay for the counted cost. The aeration step makes the high case worse, because the worst-case aerator efficiency needs more power than the rated blower draws.

## Netherlands (€ per kg of basil, mid case)

Base, unlit glasshouse: €22.84 / 36.09 / 59.84.

| Rank | Lever | Group | Change alone (mid) | Confidence | Main caveat |
|---|---|---|---|---|---|
| 1 | Grow lights to the plateau DLI, lamp heat credited | ready | −16.2 | medium | Lamp photons treated like sunlight |
| 2 | Heat pump instead of gas boiler | ready | −13.5 | medium | Heat pump hardware not priced |
| 3 | Breed own fingerlings | conditional | −3.1 | low | Upper bound |
| 4 | Aeration electricity from oxygen demand | conditional | −2.2 | medium | Report-only per Batch 013 B4 |
| 5 | Duckweed for 30% of the ration | conditional | −2.2 | low | As above |

Stacked: lights €15.70 / 19.87 / 24.56; + heat pump €10.89 / 14.38 / 18.50; + all conditional levers €7.62 / 10.51 / 16.16. Not run: selling the fish (no Dutch farm-gate price), an existing building (the light and heat models would drop out and overstate the saving), and a summer-only season (no part-year model yet; heating is over half the Dutch cost, so this is worth building).

## Ideas checked and set aside

- **Cheaper Karnataka tariff (LT-4(c), ₹3.45/kWh):** does not apply. KERC's 2026-27 schedule names aquaculture and green houses under LT-5 (₹4.40/kWh), which the base already uses ([[Truths/Costs and Economics/CUT_0001 Karnataka's 2026-27 electricity tariff schedule lists aquaculture,|CUT_0001]]).
- **Airlift instead of the water pump:** researchers say airlifts use less energy than centrifugal pumps when the lift is under about 30 cm, and they aerate as they lift, but nobody gives a kWh figure ([[Truths/Components and Design/CUT_0004 Airlift pumps are more energy-efficient than centrifugal pumps in|CUT_0004]]). The water pump is ₹13/kg in Karnataka, the most this could save.
- **Solar panels:** no priced system in the catalog. Electricity is ₹62 of ₹158 per kg in Karnataka, so a PV price is worth finding next.

## What growers on forums do (anecdote, Tier 3)

From Reddit r/aquaponics (2024), permies.com (2012-2016), the Open Source Ecology forum (2012) and Walden Effect (2013). Graded as anecdote; only where a study agrees is a number used.

- **Low head, small pumps, airlifts.** Hobby systems run on 5-30 W pumps or airlifts, some from solar with batteries. Claims such as 1,200 L/h from 5 W are disputed in the same thread ([[Truths/Components and Design/CUT_0005 Hobby aquaponics growers on forums report small, low-head systems run|CUT_0005]]).
- **Grow part of the feed.** Duckweed, worms, black soldier fly larvae and garden scraps; no measured share ([[Truths/Fish Growth and Feed/CUT_0006 Aquaponics growers on forums describe cutting bought fish feed with|CUT_0006]]). Two trials put numbers on duckweed: 33% less bought feed with fresh duckweed at 30% of the ration ([[Truths/Fish Growth and Feed/CUT_0002 In a 48-day trial, Nile tilapia juveniles (about 21 g) fed 70% of|CUT_0002]]), and 50% dry-weight replacement for fingerlings ([[Truths/Fish Growth and Feed/CUT_0003 Dried duckweed replaced 50% (11 dry weight) of a 40% crude-protein|CUT_0003]]).
- **Electricity is small at hobby scale** ("about $20 a month"), but those systems are far smaller than the 100 m² unit, where aeration and pumping run around the clock.
- **Used IBC tanks, rainwater, own fingerlings, no water heating in warm climates** are common; the catalog already holds used IBCs for the Netherlands.

## What to do next, in order

1. **A tilapia farm-gate price (UQ-024).** Ajit has none today. Karnataka: a state fisheries or NFDB market report, a KVAFSU rate list, or two buyer quotes for 0.5 kg live fish. Netherlands: one quote decides whether €8-10/kg is realistic.
2. **Your tap or borewell alkalinity test** (deferred to the real-farm phase, Ajit 2026-12-04; UQ-019 is closed with a cautious base case).
3. **A summer heat-stress rule for basil**, so dropping the fan-pad is priced honestly, and fan-pad days per year.
4. **A part-year season option** for the Netherlands.
5. **A priced solar PV system and an airlift kWh figure.**
6. **Owner labour as a cost case**: about ₹26 per kg in Karnataka at the state wage.

## Related Notes

- [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]]: priced rooftop PV, hydrated lime and variable-speed pumps from adjacent fields (2026-12-10)
- [[Learnings/Learnings|Learnings]]
- [[Learnings/Location Factors|Location Factors]]
- [[Learnings/Swap Trade-offs|Swap Trade-offs]]
- [[Project/Approvals/Approval Batch 016|Approval Batch 016]]
