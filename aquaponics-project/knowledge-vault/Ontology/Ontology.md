---
description: Map of what exists in the farm model and how it links. Start here.
generated_by: src/export_ontology.py
---

# Ontology

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

The ontology lists the kinds of things in the model (types), how they link (relations), and where
their records live. Use it to find a record, to check a new species, and to read the system as one map.

- **95 types** in 8 files, **87 relations**.
- Status: candidate, approval batch 063.
- [[Ontology/Species Template|Species Template]]: which fields each species has, and what a new species needs.
- Machine copy for tools: `data/knowledge/ontology/aquaponics_ontology.ttl` (OWL, Turtle).
- Agents: `python src/ontology.py --where <type_id>` prints where a type's records live.

## The nutrient loop

```mermaid
flowchart LR
  fish_species["Fish species"] -->|"eats"| fish_feed["Fish feed"]
  fish_species["Fish species"] -->|"uses"| dissolved_oxygen["Dissolved oxygen (DO)"]
  fish_species["Fish species"] -->|"has limits for"| water_temperature["Water temperature"]
  fish_species["Fish species"] -->|"has limits for"| unionized_ammonia["Un-ionized ammonia (NH3)"]
  nitrifying_bacteria["Nitrifying bacteria"] -->|"convert"| tan["TAN (total ammonia nitrogen)"]
  nitrifying_bacteria["Nitrifying bacteria"] -->|"make"| nitrate["Nitrate"]
  nitrifying_bacteria["Nitrifying bacteria"] -->|"use"| dissolved_oxygen["Dissolved oxygen (DO)"]
  nitrifying_bacteria["Nitrifying bacteria"] -->|"use up"| alkalinity["Alkalinity"]
  plant_species["Plant species"] -->|"takes up"| nitrate["Nitrate"]
  fish_feed["Fish feed"] -->|"releases (through the fish)"| tan["TAN (total ammonia nitrogen)"]
  ph["pH"] -->|"sets the share of"| unionized_ammonia["Un-ionized ammonia (NH3)"]
  water_temperature["Water temperature"] -->|"sets the share of"| unionized_ammonia["Un-ionized ammonia (NH3)"]
  tan["TAN (total ammonia nitrogen)"] -->|"becomes"| nitrite["Nitrite"]
  nitrite["Nitrite"] -->|"becomes"| nitrate["Nitrate"]
  base_dose_chemical["Base (pH buffer) chemical"] -->|"restores"| alkalinity["Alkalinity"]
  alkalinity["Alkalinity"] -->|"buffers"| ph["pH"]
  water_temperature["Water temperature"] -->|"sets saturation of"| dissolved_oxygen["Dissolved oxygen (DO)"]
  aeration["Aeration (O2 transfer)"] -->|"is done by"| aerator["Aerator"]
  aeration["Aeration (O2 transfer)"] -->|"supplies"| dissolved_oxygen["Dissolved oxygen (DO)"]
  biofilter["Biofilter"] -->|"hosts"| nitrifying_bacteria["Nitrifying bacteria"]
```

## Organisms

Living things in the unit: fish, plants and the nitrifying bacteria, and how they are grouped (stages, cohorts, planting groups). Pests and pathogens are in risks.

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Organism|Organism]] |  | A living thing that the unit keeps or depends on. |
| [[Ontology/Types/Fish species|Fish species]] | [[Ontology/Types/Organism|Organism]] | A fish species that the unit can stock. One record per species; markets, prices and legal status are separate records. |
| [[Ontology/Types/Plant species|Plant species]] | [[Ontology/Types/Organism|Organism]] | A crop species that the unit can grow. One record per species; markets, prices and legal status are separate records. |
| [[Ontology/Types/Nitrifying bacteria|Nitrifying bacteria]] | [[Ontology/Types/Organism|Organism]] | The bacteria community on the biofilter media that turns TAN into nitrite and nitrite into nitrate. |
| [[Ontology/Types/Fish life stage|Fish life stage]] |  | A size band of a fish species (fry, fingerling, juvenile, grow-out, market) with its own density limit and tank. |
| [[Ontology/Types/Fish cohort|Fish cohort]] |  | A batch of fish of one species, stocked together into one tank and harvested together. |
| [[Ontology/Types/Planting group|Planting group]] |  | Plants of one species sown or transplanted on the same day into one bed area. |

## Water, air and inputs

Water chemistry and the physical conditions of the water and air: nitrogen forms, oxygen, CO2, pH, alkalinity, nutrients, solids, temperature, light and the inputs that change them (feed, base, make-up water).

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Water or air variable|Water or air variable]] |  | A measured or modelled condition of the water or the air around the plants. |
| [[Ontology/Types/TAN (total ammonia nitrogen)|TAN (total ammonia nitrogen)]] | [[Ontology/Types/Water or air variable|Water or air variable]] | NH3-N plus NH4+-N. A load (g/day) is not a concentration (mg/L). |
| [[Ontology/Types/Un-ionized ammonia (NH3)|Un-ionized ammonia (NH3)]] | [[Ontology/Types/Water or air variable|Water or air variable]] | The toxic share of TAN. pH and temperature set the share. |
| [[Ontology/Types/Nitrite|Nitrite]] | [[Ontology/Types/Water or air variable|Water or air variable]] | NO2-, the middle step of nitrification. |
| [[Ontology/Types/Nitrate|Nitrate]] | [[Ontology/Types/Water or air variable|Water or air variable]] | NO3-, the end product of nitrification and the main N source for plants. |
| [[Ontology/Types/Dissolved oxygen (DO)|Dissolved oxygen (DO)]] | [[Ontology/Types/Water or air variable|Water or air variable]] | O2 in the water. Measured DO is not aeration adequacy. |
| [[Ontology/Types/Dissolved CO2|Dissolved CO2]] | [[Ontology/Types/Water or air variable|Water or air variable]] | CO2 in the water from fish and bacteria respiration. |
| [[Ontology/Types/pH|pH]] | [[Ontology/Types/Water or air variable|Water or air variable]] | Acidity of the water. Sets the NH3 share and nutrient availability. |
| [[Ontology/Types/Alkalinity|Alkalinity]] | [[Ontology/Types/Water or air variable|Water or air variable]] | Acid-buffering capacity of the water (as CaCO3). Nitrification uses it up. |
| [[Ontology/Types/Plant nutrient element|Plant nutrient element]] | [[Ontology/Types/Water or air variable|Water or air variable]] | A plant nutrient other than N, for example Fe, K, Ca, Mg, P. |
| [[Ontology/Types/Suspended solids|Suspended solids]] | [[Ontology/Types/Water or air variable|Water or air variable]] | Uneaten feed and faeces in the water. Dry-solids potential is not TSS or wet sludge. |
| [[Ontology/Types/Water temperature|Water temperature]] | [[Ontology/Types/Water or air variable|Water or air variable]] | Temperature of the system water; fish-tank scope is not the whole-system average. |
| [[Ontology/Types/Air climate|Air climate]] | [[Ontology/Types/Water or air variable|Water or air variable]] | Air temperature, humidity and solar radiation at the site, by month. |
| [[Ontology/Types/Daylight (DLI)|Daylight (DLI)]] | [[Ontology/Types/Water or air variable|Water or air variable]] | Daily light integral reaching the plants, from sun and lamps. |
| [[Ontology/Types/Fish feed|Fish feed]] |  | Pelleted feed given to the fish. The only daily N input in a coupled unit. |
| [[Ontology/Types/Base (pH buffer) chemical|Base (pH buffer) chemical]] |  | A base added to restore alkalinity, for example KOH or Ca(OH)2. |
| [[Ontology/Types/Make-up water|Make-up water]] |  | Water added to replace losses (transpiration, evaporation, exchange, sludge). |

## Processes

What happens in the unit over time. Each process names the model or code that computes it. process_models/*.yaml point here.

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Process|Process]] |  | A change over time that a model computes. |
| [[Ontology/Types/Feeding|Feeding]] | [[Ontology/Types/Process|Process]] | Fish get feed by ration and meal times. |
| [[Ontology/Types/Fish growth|Fish growth]] | [[Ontology/Types/Process|Process]] | Fish gain weight from feed, set by ration, temperature, DO and NH3. |
| [[Ontology/Types/Fish excretion|Fish excretion]] | [[Ontology/Types/Process|Process]] | Feed N not kept in fish leaves as TAN; feed solids leave as faeces. |
| [[Ontology/Types/Fish respiration|Fish respiration]] | [[Ontology/Types/Process|Process]] | Fish use O2 and release CO2, by size, temperature and after meals. |
| [[Ontology/Types/Fish deaths|Fish deaths]] | [[Ontology/Types/Process|Process]] | Fish die by phase base rate and by lethal-limit events. |
| [[Ontology/Types/Nitrification|Nitrification]] | [[Ontology/Types/Process|Process]] | Bacteria turn TAN into nitrite and nitrate; uses O2 and alkalinity. |
| [[Ontology/Types/Biofilter start-up (cycling)|Biofilter start-up (cycling)]] | [[Ontology/Types/Process|Process]] | The bacteria population grows until the biofilter handles the full feed. |
| [[Ontology/Types/Nitrate removal|Nitrate removal]] | [[Ontology/Types/Process|Process]] | Nitrate leaves by plant uptake, water exchange or denitrification. |
| [[Ontology/Types/Plant N uptake|Plant N uptake]] | [[Ontology/Types/Process|Process]] | Plants take up nitrate-N as they grow. |
| [[Ontology/Types/Plant growth|Plant growth]] | [[Ontology/Types/Process|Process]] | Plants gain fresh mass, set by light, temperature, N and density. |
| [[Ontology/Types/Propagation (nursery)|Propagation (nursery)]] | [[Ontology/Types/Process|Process]] | Seeds germinate and grow to transplant size in the nursery. |
| [[Ontology/Types/Aeration (O2 transfer)|Aeration (O2 transfer)]] | [[Ontology/Types/Process|Process]] | Aerators move O2 into the water. Nitrification O2 demand is not total O2 demand. |
| [[Ontology/Types/Base dosing|Base dosing]] | [[Ontology/Types/Process|Process]] | A base is added to hold pH and alkalinity. |
| [[Ontology/Types/Solids capture|Solids capture]] | [[Ontology/Types/Process|Process]] | Filters take solids out of the water. |
| [[Ontology/Types/Water balance|Water balance]] | [[Ontology/Types/Process|Process]] | Water in (make-up) and out (transpiration, evaporation, exchange, sludge). |
| [[Ontology/Types/Heating|Heating]] | [[Ontology/Types/Process|Process]] | Heat added to hold water or air temperature. |
| [[Ontology/Types/Cooling|Cooling]] | [[Ontology/Types/Process|Process]] | Heat removed (shade, fan-pad, other) to hold temperature. |
| [[Ontology/Types/Supplemental lighting|Supplemental lighting]] | [[Ontology/Types/Process|Process]] | Lamps add light when daylight is short. |
| [[Ontology/Types/Energy use|Energy use]] | [[Ontology/Types/Process|Process]] | Electricity and fuel used by pumps, aerators, heat and light. |

## Infrastructure

Physical parts of the unit and how they are put together. Each component type maps to one catalog category, so a new part needs no new type.

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Component|Component]] |  | A buyable part of the unit, with a price per market. |
| [[Ontology/Types/Fish tank|Fish tank]] | [[Ontology/Types/Component|Component]] | Holds fish cohorts. |
| [[Ontology/Types/Grow unit|Grow unit]] | [[Ontology/Types/Component|Component]] | Holds plants: raft (DWC), media bed or NFT. |
| [[Ontology/Types/Biofilter|Biofilter]] | [[Ontology/Types/Component|Component]] | Media where nitrifying bacteria live. |
| [[Ontology/Types/Solids filter|Solids filter]] | [[Ontology/Types/Component|Component]] | Takes solids out (settler, swirl, drum). |
| [[Ontology/Types/Water pump|Water pump]] | [[Ontology/Types/Component|Component]] | Moves water around the loop. |
| [[Ontology/Types/Aerator|Aerator]] | [[Ontology/Types/Component|Component]] | Air pump and diffusers that add O2. |
| [[Ontology/Types/Backup power|Backup power]] | [[Ontology/Types/Component|Component]] | Battery, inverter or generator for power cuts. |
| [[Ontology/Types/Heater|Heater]] | [[Ontology/Types/Component|Component]] | Adds heat to water or air. |
| [[Ontology/Types/Grow light|Grow light]] | [[Ontology/Types/Component|Component]] | Lamp for supplemental light. |
| [[Ontology/Types/Shading|Shading]] | [[Ontology/Types/Component|Component]] | Shade net or screen that cuts heat and light. |
| [[Ontology/Types/Structure|Structure]] | [[Ontology/Types/Component|Component]] | Greenhouse, tunnel or building around the unit. |
| [[Ontology/Types/Monitoring device|Monitoring device]] | [[Ontology/Types/Component|Component]] | Meter, probe or test kit. |
| [[Ontology/Types/Water treatment|Water treatment]] | [[Ontology/Types/Component|Component]] | UV, dosing or other water treatment part. |
| [[Ontology/Types/Harvest and post-harvest gear|Harvest and post-harvest gear]] | [[Ontology/Types/Component|Component]] | Nets, scales, crates, cold storage. |
| [[Ontology/Types/Unit design|Unit design]] |  | A set of components in one layout: coupled or decoupled, raft or media, sized by a feed-to-plant ratio. |
| [[Ontology/Types/Site|Site]] |  | A place where a unit stands: climate, water source, power supply. A site is in one market. |

## Operations

What people do on the farm: tasks, routines, SOPs, schedules and records.

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Farm task|Farm task]] |  | One unit of work with hours per week or per event. |
| [[Ontology/Types/Standard operating procedure|Standard operating procedure]] |  | A written step list for one task (stocking, harvest, transplant). |
| [[Ontology/Types/Feeding plan|Feeding plan]] |  | Ration, meal times and stop rules per species and size. |
| [[Ontology/Types/Planting schedule|Planting schedule]] |  | When each planting group is sown, moved and cut. |
| [[Ontology/Types/Cycle timeline|Cycle timeline]] |  | Sequence of start-up and steady-state events from day 0. |
| [[Ontology/Types/Stocking event|Stocking event]] |  | Fish of one cohort go into a tank. |
| [[Ontology/Types/Harvest event|Harvest event]] |  | Fish or plants leave the unit for sale. |
| [[Ontology/Types/Farm record|Farm record]] |  | A logged measurement or event (water test, feed, deaths, harvest). |
| [[Ontology/Types/Maintenance task|Maintenance task]] | [[Ontology/Types/Farm task|Farm task]] | Cleaning, part replacement and checks on a schedule. |

## Economics and markets

Markets, prices, taxes, costs and legal status. Markets are records, never types: the model stays location-agnostic. Scenario outputs are not canon.

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Market|Market]] |  | A jurisdiction with its own prices, taxes, currency and rules (country or state). |
| [[Ontology/Types/Price|Price]] |  | A price for one item in one market, with VAT basis, source tier and confidence. |
| [[Ontology/Types/Sales channel|Sales channel]] |  | Who buys and in what form (bulk, live direct, wholesale). |
| [[Ontology/Types/Tax rule|Tax rule]] |  | VAT or GST rate per market and item class. |
| [[Ontology/Types/Labour regime|Labour regime]] |  | How labour hours are counted and costed. |
| [[Ontology/Types/Capital cost|Capital cost]] |  | One-off cost of a component, spread over its life. |
| [[Ontology/Types/Running cost|Running cost]] |  | Cost per year of feed, power, water, base, seed, fingerlings. |
| [[Ontology/Types/Cost per kg (scenario estimate)|Cost per kg (scenario estimate)]] |  | Scenario estimate output; never canon. Excludes transport, own labour, land and packaging. |
| [[Ontology/Types/Legal status|Legal status]] |  | Whether a species may be cultured or its seed imported in a market. |

## Risks and countermeasures

What can go wrong, how it shows, why, how likely, and what to do (short, medium, long term). Problems are framed as issues plus countermeasures, not model penalties.

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Problem|Problem]] |  | Something that can go wrong in setup or operation, with signs, causes and countermeasures. |
| [[Ontology/Types/Countermeasure|Countermeasure]] |  | An action against a problem, by term: short, medium or long. |
| [[Ontology/Types/Pathogen or pest|Pathogen or pest]] | [[Ontology/Types/Organism|Organism]] | A disease agent, parasite or insect that harms fish or plants. |
| [[Ontology/Types/Fish disease|Fish disease]] | [[Ontology/Types/Problem|Problem]] | A disease of fish. |
| [[Ontology/Types/Plant disease or pest damage|Plant disease or pest damage]] | [[Ontology/Types/Problem|Problem]] | A disease or pest damage of plants. |
| [[Ontology/Types/Lethal-limit event|Lethal-limit event]] | [[Ontology/Types/Problem|Problem]] | A water condition past a lethal limit (NH3, DO, temperature). |
| [[Ontology/Types/Power cut|Power cut]] | [[Ontology/Types/Problem|Problem]] | Loss of power to pumps and aerators. |
| [[Ontology/Types/Likelihood class|Likelihood class]] |  | How often a problem happens, from surveys or the model, or a named gap. |

## Knowledge and evidence

The evidence layer: truths, sources, concepts, topics, models and approval batches. It says how a value is known, not what the farm is.

| Type | Is a | Definition |
|---|---|---|
| [[Ontology/Types/Truth (atomic fact)|Truth (atomic fact)]] |  | One evidence-backed statement with source tier, confidence and corroboration. |
| [[Ontology/Types/Source|Source]] |  | A paper, report, listing or dataset that a truth cites. |
| [[Ontology/Types/Concept|Concept]] |  | A question that several truths answer. Fixed list in src/truth_tags.py CONCEPTS. |
| [[Ontology/Types/Topic|Topic]] |  | A top-level subject folder. Fixed list in src/truth_tags.py TOPICS. |
| [[Ontology/Types/Model|Model]] |  | Rules and parameters that compute a process; status and approval batch per file. |
| [[Ontology/Types/Published system|Published system]] |  | A real farm or trial with published data, used to check the model. |
| [[Ontology/Types/Approval batch|Approval batch]] |  | A list of candidate items that Ajit approves together. |
| [[Ontology/Types/Contradiction ticket|Contradiction ticket]] |  | Two sources disagree in the same context. |

## Related Notes

- [[Home|Home]]
- [[Concepts/Concepts|Concepts]]
- [[Species/Species|Species]]
- [[Project/Vault Structure Decisions|Vault Structure Decisions]]
