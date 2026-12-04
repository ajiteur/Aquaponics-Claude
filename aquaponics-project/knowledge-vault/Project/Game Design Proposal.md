# Game Design Proposal

Status: proposal, 2026-12-02. No game code yet. For Ajit to review.

This is the design direction for our own original aquaponics game and configurator. It uses the study in [[Project/Reference Game Study|Reference Game Study]] as inspiration only: no name, art, assets or specific content are taken from any other game. Every number a player sees comes from our engine and our vault, never from another game.

## The idea in one line

A farm-building game where every number is real: the player designs an aquaponics unit for a real place, runs it day by day, deals with problems using real countermeasures, and sees where each number comes from and how much it can be trusted.

That last part is what no aquaponics game offers today, and it is what our project already has: every truth carries a source tier, a confidence and an approval.

## Core play loop

One loop, repeated at three speeds (a day, a crop cycle, a season):

1. **Pick a site.** Climate, light, elevation, power and water prices, VAT. Today: the Netherlands and four South Indian states, all from [[Learnings/Location Factors|Location Factors]].
2. **Design the unit.** Pick a fish, a crop, a grow architecture and one part per role from the [[Components/Catalog/Component Catalog|Component Catalog]]. The configurator sizes it and shows build cost, minimum area, water, feed and energy before the first day. This exists today (`scripts/configure_system.py`).
3. **Start up.** Cycle the biofilter before stocking fish. Ammonia rises, then nitrate; the player decides when it is safe to stock. Needs a nitrite step (gap, see below).
4. **Run days.** Each day the engine advances: fish eat and grow (appetite falls in cool water), they make ammonia, bacteria turn it to nitrate, plants take up nitrate, pH drifts down and alkalinity drains, oxygen is used, heat is lost or gained. The player sets feed, aeration, heating or cooling, lights, base dosing and water top-up.
5. **Respond to problems.** Problems arrive as readings, not pop-ups: falling pH, warm water for lettuce, low oxygen at night. Each has countermeasures sorted short, medium and long term, cheapest first, as in [[Project/Warm Water Lettuce Plan|Warm Water Lettuce Plan]]. This is Ajit's "issues plus countermeasures" framing used as game content.
6. **Harvest and sell.** Harvest mass comes from the calibrated simulation. Sale prices are per market and shown with and without VAT. Shown as a scenario estimate.
7. **Reinvest and swap.** Swap a part and see the trade-off on cost per kg, energy and risk ([[Learnings/Swap Trade-offs|Swap Trade-offs]]). Expand, or move to a new site.

## Data layers the player can open

Each layer is a panel. Each number in it has a small trust mark (accepted, candidate, or gap) that opens its source card.

| Layer | What it shows | Where it comes from now |
|---|---|---|
| Water | Water temperature, TAN, free ammonia (NH3), nitrate, pH, alkalinity, dissolved oxygen | Daily output of `simulate_crop_cycle.py`, `ph_buffer.py`, `oxygen_aeration.py` |
| Fish | Count, mean weight, daily feed, appetite, FCR, days to harvest | `fish_growth.py` |
| Plants | Plants per m², growth score, harvestable mass, days in cycle, nitrate uptake | `simulate_crop_cycle.py` |
| Equipment | Each part: sizing, build cost, life, energy use, trade-offs | `data/catalog/components_v0.json` |
| Site | Monthly climate, daylight, heat or cooling demand, tariffs, elevation | `heat_demand.py`, grow-light rule, location inputs |
| Money | Cost per kg split by part, running costs, scenario revenue range | `configure_system.py`, `cost_sensitivity.py` |
| Knowledge | Why a number is what it is: truth notes, tier, confidence, approval | The vault's Truths and Source Register |

The Knowledge layer is our own idea: it turns the evidence base into part of play. A player can see that a value is a candidate from one shop listing and decide whether to rely on it.

## Progression

- **Sites** are the levels. Easy: warm water and cheap power for tilapia. Hard: a Dutch winter, or lettuce in South Indian heat.
- **Species and parts unlock as the knowledge base grows.** A species becomes playable once its key truths are accepted. Game content and research grow together.
- **Goals per run**: reach break-even cost per kg against the local price band (scenario), keep fish within their temperature band all year, or cut energy per kg by a set share.
- **Three modes on one engine**: Sandbox (the configurator), Challenge (fixed site, budget and goal), and Real farm (plan a real unit with no game simplifications). Real farm mode is the path back to Ajit's farm decision.

## Design rules

1. The game never changes the physics or biology for fun. Difficulty comes from the site, the budget, the goals and events, not from made-up numbers.
2. Money outputs carry "scenario estimate, not validated".
3. Gaps are shown as gaps. A missing value is a grey cell with a reason, not a guess.
4. The engine stays location-agnostic: a new market is a data file, not code.
5. Original look, name and content. Our species, parts and markets come from our catalog.

## What the engine is missing for this loop

Ordered by how much the loop needs it.

1. **A day-step interface.** The engine runs whole cycles from a scenario file. The game needs "advance one day with these player actions" and a saved state. Most of the state already exists in the daily output; it needs one contract (a JSON state snapshot per day).
2. **Nitrite.** Ammonia goes straight to nitrate. Start-up and new-tank problems need the two-step path.
3. **Player actions as inputs.** Feed rate, aeration on or off, base dose, water top-up, heater and light set points, harvest timing. Some exist as scenario parameters; none are per-day inputs yet.
4. **Events and failures.** Power cuts, pump failure, heat waves, disease or root rot risk. Power-cut frequency is deferred by Ajit until after the base unit prototype.
5. **Crowding and low oxygen effects on fish growth** (open question UQ-022) and standing plant biomass (still a fixed 4 g per plant per day).
6. **Labour time.** The tasks a player or worker does each day, and the hours they cost. Wages exist as running inputs; task time does not.
7. **Selling.** Market price bands exist; demand limits, quality grades and buyer types do not. Keep these out until the base unit's cost per kg is settled, as Ajit asked.

## Suggested phases

| Phase | What | Needs |
|---|---|---|
| 0 | Day-state contract: one JSON snapshot per day with all layers and their trust marks | Engine work only |
| 0 status | Built 2026-12-03 as `farm_day_snapshot_v0`: `src/farm_day_snapshot.py`, contract in `docs/farm_day_snapshot_contract.md` | In review |
| 1 status | Built 2026-12-04 as the farm game v1: `src/game_step.py`, `data/game/farm_game_v0.json`, `dashboard/farm_game.html`. The engine runs in the browser (Pyodide). Feed and base dosing are the first player actions; problems show with countermeasures (part of phase 2) | In review |
| 1 | Text or web day-stepper over the existing engine: pick parts, press "next day", read the panels | Phase 0 |
| 2 | Nitrite start-up, player actions, problems with countermeasures | Phases 0-1, research for nitrite rates |
| 3 | Goals, sites as levels, unlocks tied to accepted truths | Phase 2 |
| 4 | Visual front end and original art | A separate decision on engine and art |

Phase 0 also makes the simulator better for the farm path, so it is worth doing whichever way the fork goes.

## Related Notes

- [[Project/Reference Game Study|Reference Game Study]]
- [[Project/Status and Roadmap|Status and Roadmap]]
- [[Project/Decisions Log|Decisions Log]]
- [[Project/Project|Project]]
