# Reference Game Study

Date: 2026-12-02. Asked by Ajit, who shared the Steam game "Aquaponics Life" (Maulidan Games, Steam app 665980) as a reference for data breakdown and style of play.

This is a study of public material only. It is inspiration for our own original design ([[Project/Game Design Proposal|Game Design Proposal]]); nothing here is canon, and no name, art, assets or content are taken.

## Main finding

**The reference game was never released, so there is very little to study.** Its Steam page says the release date is "To be announced", shows "No user reviews", and also carries a notice that it is no longer available on the store. Its developer said in June 2019 that they "decided to hold Aquaponics Life development" because the concept was "still too big", and made a smaller fish-pond game, Aquaculture Land, instead. No trailer analysis, wiki, guide or player review of the aquaponics game was found.

So "matching its data depth" is a low bar: going by its public description, our engine already shows more water chemistry, biology and cost detail than it advertises. What is worth borrowing is the shape of its play loop, not its numbers.

## What the game says it has

From the Steam store page (current) and an older RAWG listing (user-edited, last changed 2019):

| Layer | What is described | How deep |
|---|---|---|
| Water chemistry | "monitor the nitrite, ammonia, nitrate, temperature, and pH" (RAWG only; not on the Steam page) | Named only; no ranges, effects or rates described |
| Fish and plants | Several species, each with its own growth and profit; find the best combinations; "nutrients" to boost growth | Species not named |
| Equipment | Grow-bed styles; a building for electricity, water and pipe maintenance; customisable worker robots | No specifications described |
| Layout | Plant positions, greenhouse full of systems, first-person 3D (Steam tags) | |
| Economy | Harvest and sell; set prices by quality; sales capped per period; customers with preferences and spending power; start at a corner shop, later your own mall after building reputation and brand | The most detailed layer described |
| Late game | Design and sell decorative aquascape setups | |
| Tags | Farming sim, management, economy, time management, resource management, sandbox, realistic | |

Not described anywhere: how water values change, what happens when they go wrong, oxygen, alkalinity, energy use, build cost per part, or any real-world source.

## What its sibling game shows about the loop

Aquaculture Land (same developer, Steam Early Access from June 2019) is the nearest released game and shows what the studio actually shipped:

- Loop, in the developer's words: "build pond, nurturing fish, harvest fish, and then sell it to market or through customer order".
- Ponds show statuses such as oxygen and living space, and each fish's minimum needs.
- Machines (filter, aerator, generator) cost money to buy, run and maintain, and break down; they can be set to auto-repair. Workers can be automatic or directed. Breeding raises growth speed, weight and quality.
- Two income routes: open market and customer orders. Only a free sandbox mode existed; a career mode was still in development.
- The one press review found (Virtual SEA, February 2020, free review copy) praised "a low-pressure, relaxing experience featuring plenty of automation and the simple joys of fulfilling orders", but found it "a little shallow" and the machine power and breakdown rules confusing.

Player feedback is very thin: one itch.io rating, no Steam review text, one press review. Treat it as an anecdote, not a trend.

## What this means for us

1. **Data depth: we are already ahead.** Our daily engine tracks TAN, free ammonia, nitrate, pH, alkalinity, dissolved oxygen, water temperature, fish weight with temperature-limited appetite, plant growth with nitrate, pH, light and density limits, heat demand, lighting and cost per kg by component, each with a source and a trust level. The game only names five water readings.
2. **Gaps the reference loop exposes in our engine:** nitrite (we go straight from ammonia to nitrate), equipment breakdowns and power cuts, worker time, quality grades, customer orders and sales limits. See the gap list in [[Project/Game Design Proposal|Game Design Proposal]].
3. **Loop ideas worth taking as genre patterns** (common to farm and management games, not specific to this one): start small and grow into bigger sales channels; a sandbox mode next to a goal-driven mode; automation that removes chores once learned; per-species minimum needs shown on screen.
4. **Pitfalls to avoid**, from the one review and from the project stalling: a scope too big to finish ("still too big"), and rules the player can't see (power and breakdowns that feel arbitrary). Our answer: build in thin phases on the existing engine, and show every rule and its source.

## Reliability of this study

| Source | Kind | Tier | Notes |
|---|---|---|---|
| Steam store page, app 665980 | Developer's own store text | tier_3 | Current, but marketing copy; status conflicts on the page itself |
| RAWG listing | User-edited database | tier_3 | Last changed 2019; only source naming water readings |
| Steam announcement for Aquaculture Land (via SteamDB, 2019-06-07) | Developer statement | tier_3 | Says Aquaponics Life was put on hold |
| maulidangames.itch.io pages and forum post (2019) | Developer statements | tier_3 | Feature lists, no numbers |
| Virtual SEA review (2020-02-17) | Press review, free copy | tier_3 | Single review |

Confidence: **medium** that the game is unreleased and its described depth is as above (three developer sources agree); **low** on what players think, because almost no player feedback exists. No truths were added to canon: this is design input, not aquaponics evidence.

Sources: [Steam store page](https://store.steampowered.com/app/665980/Aquaponics_Life/), [RAWG](https://rawg.io/games/aquaponics-life), [Aquaculture Land launch post on SteamDB](https://steamdb.info/patchnotes/3895914), [Maulidan Games on itch.io](https://maulidangames.itch.io), [Aquaculture Land on itch.io](https://maulidangames.itch.io/aquaculture-land), [itch.io forum post](https://itch.io/t/555382/aquaculture-land-a-freshwater-aquafarming-management-simulation-game), [Virtual SEA review](https://virtualseasia.com/?p=3279).

## Related Notes

- [[Project/Game Design Proposal|Game Design Proposal]]
- [[Project/Decisions Log|Decisions Log]]
- [[Project/Project|Project]]
