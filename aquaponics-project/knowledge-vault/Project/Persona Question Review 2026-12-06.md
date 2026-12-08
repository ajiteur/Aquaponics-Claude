# Persona Question Review 2026-12-06

The first run of the [[Project/Glados Question Persona|Glados Question Persona]]. Claude wrote 15 questions in Ajit's style and judged each one with the persona checklist. Written by hand, 2026-12-06, on `main` after PR #129.

**Result.** 4 of 15 questions are worth picking up. 2 are worth a smaller part. 2 are already answered in the repo. 7 are not worth picking up now (2 not now, 5 reject). The rejects come from five thinking patterns, listed after the table.

No simulation was run for this review. The verdicts rest on the repo files cited. No new numbers are added.

## Questions and verdicts

Checks: 1 already answered, 2 base unit first, 3 location-agnostic, 4 cost-first, 5 evidence exists, 6 moves the result, 7 blocked claim. "Checks failed" lists the checks that the question fails.

| # | Question (persona) | Verdict | Checks failed | Error in the thinking | Evidence |
|---|---|---|---|---|---|
| 1 | If the power goes off at night, how many minutes do the fish have, and what size of battery backup do we need and at what cost? | **pick up** | none | none | [[Learnings/Setup and Operation Problems\|Setup and Operation Problems]] has the "Power cut" card with fixes, but no time to low DO. `src/motor_control.py` steps DO hour by hour and has no outage case. Power-cut frequency stays deferred (Decisions Log, 2026-12-02); the time to harm is base-unit physics. |
| 2 | Can we not find the size where the unit gets cheaper per kg? Does a bigger farm make each kg cheaper? | **not now** | 2, 6 | It looks for scale gains where the model has few. Build costs are only about 6-12 % of cost per kg, and the large scale gain is labour, which is not counted yet. | [[Learnings/Cost Levers\|Cost Levers]] ("scale and a simple raceway layout cut labour per m² about sevenfold"); [[Learnings/Simulation Findings Log\|Simulation Findings Log]] (cost sensitivity entry: build is 6 % of the Netherlands mid cost and 12 % of the Karnataka mid cost). Do question 3 first. |
| 3 | How many hours a day does the unit need, and which tasks take the most time (feeding, harvest, cleaning, packing)? | **pick up** | none | none | [[Learnings/Location Factors\|Location Factors]] lists "hours per task missing" as a gap. Hours are location-agnostic; the wage stays deferred. The game also needs tasks with a time cost. |
| 4 | Can we not grow duckweed or insects in the system so we buy less fish feed? How much would it save? | **narrow it** | 1 | It asks the whole question again. The saving is already estimated; only the duckweed area and labour are missing. | [[Learnings/Cost Levers\|Cost Levers]], lever 4: duckweed for 30 % of the ration, about −₹15.5/kg Karnataka, low confidence, "duckweed area and labour not costed". Pick up only the area and labour gap. |
| 5 | Why do we plant new basil every time? Can we not cut it and let it grow back to save seedlings? | **already answered** | 1 | It did not check the repo first. | [[Learnings/Planting Schedule\|Planting Schedule]]: basil is cut every 7 days in groups, 4 cuts per planting; the UVI regrowth harvests are the yield anchor. |
| 6 | If the Netherlands does not break even, can we not drop it and only do India? | **reject** | 3 | It treats a test market as a target market. The Netherlands is there to test that the model generalises. | Decisions Log, 2026-12-02: "One location-agnostic model, test markets only". |
| 7 | Instead of basil, why not grow the crop with the highest price per kg, like microgreens? | **reject** | 2, 4 | It starts from the sale price, not the cost. A high price per kg says nothing about cost per kg or kg per m². | Decisions Log, 2026-11-25: "Start from cost of production, not market price". Base unit order (2026-12-02): 2 crops first, then populate. |
| 8 | Can we not put solar panels on the roof so the electricity is free? | **narrow it** | 4 | "Free" ignores the panel price, the life and the battery. Solar is a cost swap, not zero cost. | [[Learnings/Cost Levers\|Cost Levers]]: electricity is ₹62 of ₹158 per kg in Karnataka; "no priced system in the catalog"; item 5 asks for a priced PV system. Pick up a priced PV part with a cost per kWh. |
| 9 | What diseases do tilapia and the plants get, how do we spot them early, and what does each fix cost? | **pick up** | none (5 partly) | none. Disease rates are scarce, so the output is problem cards with fixes, not a model penalty. | The problem guide has one fish-disease row ("Stocking shock and disease from new fish"). [[Learnings/Location Factors\|Location Factors]] lists "a disease-loss rate" as a gap. It also feeds the farm-visit questions (Ajit, 2026-12-05). |
| 10 | Can we not grow basil and lettuce in the same bed so the plants use the nitrogen better? | **reject** | 2, 5, 6 | It assumes the plants waste nitrogen. In the starter unit the plants are short of nitrogen, and the two crops want different water temperatures. | [[Learnings/Nitrogen Balance\|Nitrogen Balance]] ("the plants are short of nitrogen, not over-fed"); [[Project/Water Temperature Targets\|Water Temperature Targets]] (lettuce best at about 20-24 °C water). No mixed-bed source in the repo. |
| 11 | Can we not let a bot play 1,000 farm setups and tell us which one is best? | **not now** | 5, 6 | It searches for a best answer before the inputs are firm. A search over scenario estimates finds the input with the widest range, not the best farm. | The break-even view already runs every crop with every fish. [[Learnings/Sensitivity Ranking\|Sensitivity Ranking]]: the density limit and the ration lead the swing. Run it again after more species are in. |
| 12 | Can we not sell the fish sludge as fertiliser for extra money? | **reject** (as asked) | 2, 4, 5 | It adds a sale before the base unit is costed. No sludge price is in the repo. | Cost-first decision (2026-11-25). The valid part is cost: sludge water is already in the water balance ([[Learnings/Water Use Compared\|Water Use Compared]]). |
| 13 | Aquaponic fish are clean. Can we not charge more for them? | **reject** | 4, 5 | It assumes buyers pay for the method. The research says the sales channel sets the price. | [[Learnings/Price Drivers\|Price Drivers]]: "The price depends most on the sales channel"; a direct channel is "the only lever the grower controls". |
| 14 | Which water tests do I buy, and how often do I test, to check the model on a real farm? | **already answered** | 1 | It did not check the repo first. | [[Learnings/Fish Farm Practice\|Fish Farm Practice]] (records checklist: test daily in commercial tanks, weekly in small units); [[Project/Warm Water Lettuce Plan\|Warm Water Lettuce Plan]] (logger prices). The open gap is a daily mortality rate. |
| 15 | What happens in the first weeks, when the biofilter is not ready? How many fish can I put in on day 1? | **pick up** | none | none | The problem guide has "Fish stocked before the biofilter is ready", but the engine has no start-up phase. Status and Roadmap lists "nitrite start-up" as a next step for the game. |

## What is wrong with the thinking (the patterns)

The 7 "not now" or "reject" questions and the 4 narrowed or answered questions come from five patterns:

1. **Not checking the repo first** (questions 4, 5, 14). The answer was already in the vault. Fix: search the vault before asking. This is Ajit's own rule (2026-12-04).
2. **Price-first drift** (questions 7, 12, 13). The question starts from a sale price, a premium or a new product. Fix: ask "what does it cost per kg?" first. The cost-first rule is from 2026-11-25.
3. **Treating a test market as the target** (question 6). Fix: keep both markets as tests of one model.
4. **Optimising or adding before the base unit is firm** (questions 2, 10, 11). Fix: first ask "which value moves the result most?" ([[Learnings/Sensitivity Ranking|Sensitivity Ranking]]), then search.
5. **"Free" framing** (questions 4, 8). A swap is never free: it moves the cost to a part, an area or labour. Fix: ask "what does it cost instead?"

One style pattern also hides good questions: chained asks ("as well as ...") put a strong question next to weak ones. Fix: send one question per line, so each one gets its own verdict.

## Top picks

Recommended order, each with one check:

1. Question 15, biofilter start-up → verify: the year run shows TAN and nitrite in the first weeks for one stocking rule, and the UVI check stays within 5 %.
2. Question 1, time to low DO in a power cut → verify: the hourly DO model gives minutes to the DO limit for the starter unit at night, mid case.
3. Question 3, labour hours per task → verify: each task has sourced hours or a written gap.
4. Question 9, fish and plant diseases → verify: each new problem card has a source, a sign to spot and short, medium and long fixes.
5. Question 8 (narrowed), a priced PV part → verify: the catalog has a PV part with a price and a life for both test markets.

These are suggestions for Ajit. None is started.

## Related Notes

- [[Project/Glados Question Persona|Glados Question Persona]]
- [[Project/Project|Project]]
