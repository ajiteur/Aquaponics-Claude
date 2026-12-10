# Ontology contract

Status: candidate (Approval Batch 063). Owner files: `data/knowledge/ontology/*.yaml`.

## Purpose

The ontology lists the kinds of things in the farm model (types), how they link (relations), where
their records live, and which fields a species needs (species template). People read it in Obsidian
(`knowledge-vault/Ontology/`). Agents and tools read the YAML files or the OWL copy.

## Files

| File | Holds |
|---|---|
| `organisms.yaml` | Fish and plant species, bacteria, life stages, cohorts, planting groups; species template; GBIF ids |
| `chemicals.yaml` | Water and air variables (TAN, NH3, nitrite, nitrate, DO, CO2, pH, alkalinity, nutrients, solids, temperature, climate, light) and inputs (feed, base, make-up water) |
| `processes.yaml` | Processes and the code or model file that computes each one |
| `infrastructure.yaml` | Component types (one per catalog category), unit design, site |
| `operations.yaml` | Tasks, SOPs, plans, schedules, events, records |
| `economics.yaml` | Markets, prices, channels, tax rules, costs, legal status |
| `risks.yaml` | Problems, countermeasures, pathogens and pests, lethal events, power cuts, likelihood |
| `knowledge.yaml` | Truths, sources, concepts, topics, models, approval batches, contradictions |
| `aquaponics_ontology.ttl` | Generated OWL (Turtle) copy. Do not edit. |
| `harvest_saleability.yaml` | Separate review vocabulary (full YAML). Not read by the ontology code. |

`data/knowledge/process_models/*.yaml` are pointer files to `processes.yaml`.

## Rules

1. The body of each ontology file is JSON. JSON is valid YAML 1.2, and CI reads it with the standard
   library only. Lines that start with `#` are comments.
2. A type has `label`, `parent` (or null), `definition`, `records_in` (paths that exist; `#part` names a
   section), and `concepts` (slugs from `src/truth_tags.py` CONCEPTS). Optional: `agrovoc`,
   `catalog_category`, `record_check`.
3. Every concept maps to at least one type. Every component category maps to one type.
4. Markets, species and parts are records, not types. Add a market or a species as data; do not add a type.
5. No numbers in the ontology. Values stay in canon with their source, tier and confidence.
6. Outside ids (GBIF, AGROVOC) identify names only. They are not evidence for any value.
   AGROVOC links are `skos:closeMatch`, never `exactMatch`.
7. After a change run `python src/export_ontology.py`, then `python -m unittest tests.test_ontology`.

## Commands

- `python src/ontology.py` checks the ontology against the data.
- `python src/ontology.py --where <type_id>` prints where a type's records live and its links.
- `python src/ontology.py --species` prints the card and run fields each species is missing.
- `python src/export_ontology.py` writes the OWL file and the vault notes.

## Species template

A **card** field is needed for a species card and a cost row. A **run** field is needed for the daily and
year run. `tests/test_ontology.py` fails when a catalog species lacks a card field, or when tilapia, basil
or lettuce lacks any field. Run gaps of other species are reported, not failed.
