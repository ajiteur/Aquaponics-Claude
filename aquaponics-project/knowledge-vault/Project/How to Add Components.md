# How to Add Components

The configurator builds an aquaponics system from parts, like picking bases in a game, and reports the cost of production per kg. This note says how to add a part, a species or a region. Run it with `run.bat configure_basil_dwc_nl` (see [[Project/How to Run Locally|How to Run Locally]]).

Everything in the catalog is a **candidate** until you approve it. Results are **scenario estimates, not validated**.

## Where things live

| What | File |
|---|---|
| Parts (tanks, grow units, pumps, air, filters, structures, lights, meters, UV, backup power, crates) | `data/catalog/components_v0.json` → `components` |
| Running costs (feed, fingerlings, seeds, water, gas) | same file → `running_inputs` |
| Labour options | same file → `labour_regimes` |
| Sizing rules (retention time, air per kg feed, make-up water...) | same file → `design_rules` |
| Fish and plant sizing numbers | `data/catalog/species_sizing_v0.json` (biology stays in `data/knowledge/species/`) |
| Wage and electricity by location | `data/scenarios/unit_configuration_candidates_v0.json` → `locations` |
| Field rules | `schemas/component_catalog.schema.json` |
| A build you can edit | `runs/configure_basil_dwc_nl.json`, `runs/configure_basil_dwc_karnataka.json` |

## Add a part

1. Copy an existing part in the same `category` and give it a new `component_id` (lowercase, underscores).
2. Set `region` (`netherlands`, `india`, or `any`) and `currency_code`.
3. Set `sizing`: which `driver` it is sized on (for example `fish_tank_volume_m3`, `recirculation_flow_lph`, `air_flow_lpm`, `liner_area_m2`, `structure_area_m2`), and either `capacity_per_unit` (one item covers this much, so the count is rounded up) or `mode: continuous` (paid per m2 or per m).
4. Fill `capex_per_unit` and `lifetime_years` as `{low, high}`, with `price_basis` (incl. or excl. VAT, date read) and `source_ids`. Add the source to `sources` with its tier.
5. Add `energy.power_w_per_unit` if it uses power, and `footprint_m2_per_unit` if it stands on the floor.
6. Write the `trade_offs` in plain words: what you gain and what you give up.
7. Fill `price_reliability`: tier, source gate and reason, confidence and reason, corroboration.
8. Leave a number `null` if you don't have it. The configurator shows it as a gap. It never guesses.

Sizing drivers added on 2026-11-26:

- `trough_wall_face_m2`: both long trough walls at water depth (DWC only), the same geometry as the liner sides.
- `critical_load_w`: the summed power of the chosen pumps and aeration, for backup power.
- `system_count`: one per build, for a meter, a kit or a UV unit.

Parts whose count or running hours are not sourced (crates, lights) take your own value in the build: `"component_overrides": {"light_led_100w_in": {"duty_hours_per_day": 12}, "harvest_crate_in": {"quantity": 20}}`. A light with a rated life in hours (`lifetime_hours`) gets a life in years only once its hours per day are set. Plugs or tray cells for each plant start are opt-in: `"propagation": {"enabled": true}`.

New categories (lighting, monitoring, water_treatment, backup_power, harvest_postharvest) are add-ons: add them under `components` in a build, or see the add-on swaps in [[Learnings/Swap Trade-offs|Swap Trade-offs]]. Every part role needs a Netherlands and an India part; a role that is missing in one market needs a reason in `metadata.role_coverage` of the catalog, and a test checks it.

Then run `python -m unittest tests.test_configure_system`. The catalog test checks the reliability fields and source ids.

Then refresh the Obsidian view with `python src/export_catalog_to_vault.py`. It rewrites [[Components/Catalog/Component Catalog|Component Catalog]] and [[Components/Catalog/Running Inputs|Running Inputs]]; `tests.test_export_catalog_to_vault` fails if they are out of date.

## Add a species

Add an entry under `fish` or `plants` in `species_sizing_v0.json` with `canon_ref` pointing at its profile in `data/knowledge/species/`. A fish needs FCR, production per m3 of tank per year, harvest weight and survival. A plant needs yield per m2 per year (per architecture), feeding rate ratio, and planting density or heads per m2 per year.

A new species is data only (proved with coriander and common carp, 2026-12-04). Do these steps:

1. Add its candidate truths in a new file in `data/knowledge/atomic_facts/` with a new fact-id prefix.
2. Add its catalog entry with `vault_name` (the hub note name) and `tag_keywords` (a regex for the truth tags). Point `canon_ref` at the species profile, or at its truths file until a profile exists.
3. Add its running prices in `components_v0.json`: `<plant>_seed_price_each`, `<fish>_fingerling_price_each` and `<fish>_sale_price_per_kg` per region. A missing price is a gap, never another species' price.
4. Add a build per market in `runs/`, and list the fish in `fish_options` in `runs/break_even_view.json`.
5. Run `python src/truth_tags.py --fill` and the vault exporters. The species hub note is made from the catalog.

## Add a region

A new country is data only. No code changes are needed, and `tests/test_multi_market.py` proves it with a stub third market.

1. Add a `locations.<name>` block in `unit_configuration_candidates_v0.json` with `currency_code`, `wage_per_hour` and `electricity_per_kwh`. Give each rate a `price_year` ({low, high}) and a `price_year_basis`.
2. Add parts and running inputs with that `region`, its `currency_code`, and a `market` block next to each price: `{"region", "currency_code", "price_year": {"low", "high"}, "price_year_basis": "stated_in_source" | "retail_listing_read_date" | "not_recorded" | "not_a_price"}`. Add `place` when the price comes from one city or utility but stands in for the whole region.
3. Run `python scripts/audit_market_tags.py`. It lists every price with its market and year, and flags anything untagged. A build refuses parts or prices in another currency, because no exchange rate is applied inside a build. Its report lists market flags (missing years, single-city prices) above the gaps.

## Compare swaps

`runs/swaps_basil_nl.json` and `runs/swaps_basil_karnataka.json` hold a base build and a list of `options`. Each option is a patch on the base: dicts merge, and lists and values replace. For example, `{"grow_architecture": "nft", "components": {"grow_unit": ["nft_channel_upvc_100x50_in"]}}` swaps the raft for NFT, and `{"heating": {"enabled": true, "source": "heat_pump"}, "components": {"heating": "heating_heat_pump_air_water_nl"}}` swaps gas for a heat pump. Every catalog alternative of each chosen part is added automatically. A new part with a price and life shows up as a swap with no other changes. The report marks a swap with (*) when it opens a cost gap.

The plain-language summary of each swap (what you gain, what you give up, and the confidence) is in [[Learnings/Swap Trade-offs|Swap Trade-offs]]. Regenerate it with `python scripts/compare_swaps.py --vault` after changing the catalog or the swap runs.

## Tax tag (VAT / GST)

Every price gets a `tax` block next to it: `{"vat_included": true | false | null, "vat_rate": 0.21 | null, "vat_rate_basis": "stated_in_source" | "tax_rules.<region>" | null}`, plus optional `other_taxes_included` and `note`. Write `null` when the source doesn't say; never guess. Market rates live in `tax_rules` in `components_v0.json`. Wages carry no VAT. Every configurator run reports cost per kg with VAT and without VAT; set `"tax_view": "excl_vat"` (or `incl_vat`) in a build to use one basis for the main results.

## Reliability check (every new value)

Check the source and look for a second one. Tier 1 is peer-reviewed or official, tier 2 is research notes and extension packs, tier 3 is shop listings and anecdote. Tier 3 or single-source values stay candidate.

## Related Notes

- [[Project/Project|Project]]
- [[Learnings/Simulation Findings Log|Simulation Findings Log]]
