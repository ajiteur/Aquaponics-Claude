# Whole-system gap audit before adding species

Written 2026-12-09 (Amsterdam). Status: plan for Ajit's approval. Nothing is built yet.
Repo state checked: `main` at eeb2db9 (PR #152) and the daily fold branch (legal register, PR #151).
Cost figures are scenario estimates, not validated. Counted cost excludes transport, own labour, land and packaging (deferred by Ajit).

## 1. Answer

- Most stages of the system are already in the repo. 533 truths, 20 model files and about 30 runs cover design, start-up, daily operation, fish stages, nursery, harvest timing, problems and break-even.
- **Four gaps stop new species from running in the year simulation.** Without a fix, a new fish or crop becomes a card only, not a run:
  1. The fish growth model and the year run work for tilapia only. Common carp already has no daily growth.
  2. Water temperature is fixed at 27-29 °C. A trout or a catfish cannot be compared across sites.
  3. The plant side has no species profile for coriander and no general plant template. Coriander is `simulation_supported: false`.
  4. Only nitrogen and pH base are balanced. Iron, potassium and calcium are not dosed or priced in a coupled unit. Fruit crops (tomato, cucumber, pepper in the species plan) need them most.
- **Recommendation: fix these four first (option A, about 3 small PRs), then populate.** Every other gap can wait. Section 5 gives the options.

## 2. Where the money goes (base for the ranking)

Karnataka basil, 100 m² raft, mid case, `run.bat configure_basil_dwc_karnataka` (run 2026-12-09). Share of counted cost per kg of basil, no fish credit:

| Line | Share |
|---|---:|
| Fish feed | 37.7 % |
| Aeration electricity (rated power x 24 h) | 17.7 % |
| pH base (KOH) | 14.5 % |
| Pump electricity | 8.8 % |
| Structure (polyhouse) | 6.6 % |
| Make-up water | 5.5 % |
| Fingerlings | 4.4 % |
| All other build parts | about 4 % |

Sensitivity ([[Learnings/Sensitivity Ranking]]): density limit (102 %), ration within the band (74 %) and lettuce yield (134 %) lead. Feed and fish growth decide most of the cost, so the fish growth model per species is the top item.

## 3. Life-cycle checklist

State: **Costed** = in cost per kg. **Run** = modelled, report only. **Evidence** = truths, no model. **Gap** = nothing. **Deferred** = Ajit deferred it.

| # | Stage / item | State | What exists | What is missing | Impact |
|---|---|---|---|---|---|
| 1 | Site climate | Costed | Air temp, ET, heat demand (NL), radiation (NL) | Bengaluru radiation; monthly humidity | Yield (light), disease |
| 2 | Structure, heating, cooling | Costed | Polyhouse, shade net, gas, heat pump, fan-pad swap | Boiler and fan-pad hardware price | NL heat is large |
| 3 | **Water temperature** | Gap | Fixed 27-29 °C; bands per species in truths | Water heat balance by month; heater or chiller cost | **Blocks fish choice by site** |
| 4 | Fish tanks, sump, plumbing | Costed | Tanks, plumbing allowance (fraction of hardware) | Pipe and head-loss sizing | Small |
| 5 | Solids removal, sludge | Run, partly | Settling tank part; dry-solids context; sludge water 342 L/day | Capture model (UQ-009); sludge use or disposal; mineralisation | Water 5.5 %; nutrients |
| 6 | Biofilter | Run | Nitrification model, start-up weeks | Raft capacity 10x published rates (open) | Low now |
| 7 | Pumps, aeration | Costed (rated) | Motor model and O2 balance, report only in cost | Cost uses rated power x 24 h; carp O2 table | Aeration 17.7 % |
| 8 | Power and backup | Run | Power-cut survival, backup sizing | Outage frequency | Deferred |
| 9 | Lighting | Costed (NL) | Switch-on rule | Lettuce light response | Yield |
| 10 | Monitoring, test kits | Evidence | Parts in catalogue | Lifetimes, so no yearly cost | Small |
| 11 | Build and start-up | Run | Timeline, biofilter cycling | Build time; year-1 output loss not in cost per kg | Year-1 cost |
| 12 | Fingerlings by size | Costed | Tilapia, carp prices; stocker option | NL quotes (known) | 4.4 % |
| 13 | Seeds, plugs | Costed | Seed and plug prices | None for current crops | 0.1 % |
| 14 | Fish feed | Costed | One feed price; protein drives TAN | **Feed type and price per species** (protein level) | **Feed 37.7 %** |
| 15 | pH buffer | Costed | KOH base rule | NL KOH price (known) | 14.5 % |
| 16 | **Iron, K, Ca supplements** | Gap (coupled) | Priced only for no-fish units; Fe named in timeline truths | Dose rule and price in coupled units | Small cost, **blocks fruit crops** |
| 17 | Feeding, water quality, N balance, O2 | Run | Feeding plan, TAN/NH3, year N balance, hourly DO | Tilapia only in the year run | **Blocks new fish** |
| 18 | Labour | Run (hours) | 20 tasks, hours per week | Wage | Deferred |
| 19 | Records | Evidence | Farm records checklist | None | None |
| 20 | Fish stages, nursery, grow-out | Run | Stages, densities, deaths: tilapia and carp | **Carp daily growth** | **Blocks carp** |
| 21 | Plant nursery | Run | Days, trays, conditions for 3 crops | None for current crops | None |
| 22 | Harvest | Run | Plant cuts, fish harvest by channel size | Purge days (3-5 d) not in tank time | Small |
| 23 | Post-harvest | Evidence | Shelf life and cold chain named in gaps | Processing yield (whole vs fillet), cold chain | Deferred with logistics |
| 24 | Sales channels, prices, VAT | Costed | Channels, with and without VAT/GST | NL fish price; coriander and carp NL prices | Score only |
| 25 | Maintenance, spares | Evidence | Schedule and prices (Batch 044) | Not in cost per kg | Est. a few % |
| 26 | Problems, diseases, biosecurity | Evidence | 28 + 13 + 7 problem cards, quarantine rule | Disease-loss rate (none sourced) | Kept as cards |
| 27 | Legal: species | Evidence | Legal register, India + EU (daily fold) | None for current species | Filter |
| 28 | Legal: farm permits, food safety | Gap | None | Farm registration, water discharge, food-safety registration per market | Small cost; needed before sale |
| 29 | Finance | Costed, partly | Straight-line depreciation, no interest | Financing, working capital in start-up | Later |
| 30 | Scale-up | Gap | One unit size | Cost per kg against size | Not now (Glados 12-06 Q2) |
| 31 | End of life | Gap | None | Salvage, liner and raft disposal | Very small |

## 4. Per-species run template

Every field the engine reads to run a species in the year simulation, not only a card. Y = has it, P = partly, N = missing.

### Fish

| Field | Where it lives | Tilapia | Carp |
|---|---|:-:|:-:|
| Species profile: pH, temperature, DO, NH3 limits | `species/fish/*.json` | Y | N |
| Growth model: ration by size, FCR, temperature response, upkeep feed | profile `growth_feed_model` | Y | **N** |
| Feed protein and feed price per species | catalogue | P (one feed) | N |
| Stage sizes, stocking size, market size by channel | `fish_stage_models.json` | Y | Y |
| Density limit by system type | same | Y | P (general FAO value) |
| O2 use by size and temperature | same | Y | **N** (gap) |
| Feeding plan: ration, meals, pellet, stop rules | `feeding_schedule_models.json` | Y | Y |
| Deaths: phase rates, lethal events | `fish_mortality_models.json` | Y | Y |
| Sizing: FCR, kg/m³/yr, harvest weight, survival | `species_sizing_v0.json` | Y | Y |
| Fingerling price by size | catalogue | Y | Y (India) |
| Sale price by channel, with and without VAT | catalogue | Y | P (India only) |
| Legal status per market | legal register | Y | Y |
| Disease cards | disease truths | Y | Y |
| Year run accepts the species | `src/nitrogen_balance.py` | Y | **N** (tilapia hard-coded) |

### Plants

| Field | Where it lives | Basil | Lettuce | Coriander |
|---|---|:-:|:-:|:-:|
| Species profile: pH, air and root temperature, EC | `species/plants/*.json` | Y | Y | **N** |
| Yield anchor with its context | sizing catalogue | Y | Y (conflicting 23.6-71.2) | Y |
| Light response (DLI) | profile `yield_response_model` | Y | **N** | **N** |
| N uptake shape | `nitrogen_balance_models.json` | Y | Y | **N** |
| N per kg fresh | `hydroponic_n_need_g_per_kg_fresh` | Y | **N** | Y |
| K, Ca, Fe need | none | N | N | N |
| Cycle days, cut or head regime, density | sizing catalogue | Y | Y | Y |
| Nursery days and conditions | nursery models | Y | Y | Y |
| Water use (Kc, L/kg) | sizing catalogue | Y | Y | Y |
| Labour minutes by crop | labour models | Y | Y | Y |
| Seed price, sale price with and without VAT | catalogue | Y | Y | P (India only) |
| Legal status; disease cards | register; truths | Y | Y | Y |
| Engine runs it daily | `simulation_supported` | Y | Y | **N** |

**Result.** A new species needs about 14 fish fields or 14 plant fields to run. Today only tilapia, basil and lettuce have all the run fields. Carp and coriander are card-and-cost species.

## 5. Ranked gaps and options

Ranked by impact on cost per kg and on whether a species can run.

| Rank | Gap | Why it ranks here | When |
|---:|---|---|---|
| 1 | Generic fish growth in the year run (carp as the test) | Feed is 37.7 % of cost; every new fish is blocked | Before populating |
| 2 | Water temperature by month from site climate, with a fit check against the species band | Fish choice by site depends on it; trout and catfish need it | Before populating |
| 3 | Generic plant template; coriander profile, uptake shape, lettuce N need | Every new crop is blocked; coriander is the test | Before populating |
| 4 | Fe, K, Ca dose rule and price in coupled units | Fruit crops need it; small cost for leafy crops | Before fruit crops |
| 5 | Feed type and price per species (protein level) | Part of rank 1; feed is the largest cost | With rank 1 |
| 6 | Aeration cost from the O2 balance, not rated power | 17.7 % of cost; species O2 differs | After wave 1 |
| 7 | Maintenance and spares into cost per kg (Batch 044 data) | Data exists; a few % | After wave 1 |
| 8 | Solids capture, sludge use, mineralisation (UQ-009) | Largest water loss; may cut nutrient buying | Later |
| 9 | Farm permits and food-safety registration per market | Needed before a sale, small cost | Later (before real farm) |
| 10 | Year-1 start-up loss and working capital | Changes year-1 cost, not steady state | Later |
| 11 | Monitoring lifetimes, purge days, processing yield | Small | Later |
| 12 | Scale-up curve; end of life | Small or not now | Not now |

**Option A (recommended): make the run template first, then populate.** Three PRs, each with a check:

1. Generic fish growth interface and feed per species; carp runs in the year run. -> verify: tilapia year run gives the same result as today (test); carp gives fish cycles per year with the source of every value.
2. Monthly water temperature from site climate plus a species band fit (no heater cost yet). -> verify: Karnataka and NL tilapia runs stay within today's result where water is in band; months out of band are flagged.
3. Generic plant template; coriander runs; Fe/K/Ca dose rule. -> verify: basil and lettuce results do not change; coriander `simulation_supported` is true; integrity check and full tests pass.

Then the species thread populates with the full template. Wave 1 = leafy crops and warm-water fish. Fruit crops come after step 3.

**Option B: populate cards now, fix the run in parallel.** Faster cards. Risk: new fish and crops show cost from catalogue sizing only, and the all-pairs grid mixes run species with card-only species.

**Option C: fix all 12 gaps first.** Most complete. Slow, and ranks 6-12 do not block species. Glados rejects it (Q4).

## 6. Glados on this audit

Checks: 1 already answered, 2 base unit first, 3 location-agnostic, 4 cost-first, 5 evidence exists, 6 moves the result, 7 blocked claim.

| # | Question (Glados) | Verdict | Error in the thinking |
|---|---|---|---|
| 1 | Can we not just add the fish as cards and run them later? | narrow it | A card with no growth model cannot show fish cycles or feed per kg, and feed is the largest cost. Cards are fine for crops and fish that wait for wave 2. |
| 2 | Why does carp not run when we added it on 12-04? | pick up | None. It was added through data only; the growth model and year run stayed tilapia-only. Rank 1. |
| 3 | If we put trout in, what water temperature does the model use in Bengaluru? | pick up | None. The model uses 27-29 °C everywhere, so trout would look wrong. Rank 2. |
| 4 | Can we not fix everything on the list before we add any species? | reject | It treats every gap as a blocker. Only 4 of 12 stop a species from running. |
| 5 | Do we buy iron for the plants, and at what cost? | pick up | None. The coupled unit has no iron line. Rank 4. |
| 6 | Can we not sell the sludge instead of paying for water? | reject (as asked) | Same as 12-06 Q12: it starts from a sale. The valid part is the solids model (rank 8). |
| 7 | Do we need a licence to sell fish and basil, and what does it cost? | not now | Right question; it matters before the first sale, not before the species step. |
| 8 | How much does maintenance add per kg now that we have the schedule? | narrow it | The data exists (Batch 044); only wiring is missing. Rank 7, after wave 1. |
| 9 | Is the aerator cost real if it runs at full power all day? | pick up later | None. It overstates cost if the motor model is right; rank 6. |
| 10 | Bigger farm, cheaper kg? | not now | Same as 12-06 Q2; wage and land are still deferred. |

Thinking patterns: treat every gap as a blocker (Q4); start from a sale (Q6); ask again what the repo answers (Q8, Q10).

## 7. Known-deferred (not new gaps)

- Land price, power-cut frequency, state subsidy tables: until a prototype of the whole system (Ajit, 2026-12-02).
- Transport, own labour cost (wage), land, packaging, logistics, cold chain: until the logistics layer.
- Farm go/no-go: shelved (2026-11-26).
- Tap-water alkalinity test: real-farm phase (2026-12-04).
- EU "closed facility" test and NVWA permit: wait for the first real unit (2026-12-08).
- Lettuce yield conflict (23.6-71.2 kg/m²/yr) and NL supplier quotes: known open facts, not new.
