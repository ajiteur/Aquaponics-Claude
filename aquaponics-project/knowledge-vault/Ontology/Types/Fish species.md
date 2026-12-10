---
description: Ontology type fish_species: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Fish species

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

A fish species that the unit can stock. One record per species; markets, prices and legal status are separate records.

- Type id: `fish_species` in `data/knowledge/ontology/organisms.yaml`
- Is a: [[Ontology/Types/Organism|Organism]]

## Where the records live

- `data/catalog/species_sizing_v0.json#fish`
- `data/knowledge/species/fish/*.json`
- `data/knowledge/regulatory/species_legal_status_v0.json#species`

## Links

- Fish species **eats** [[Ontology/Types/Fish feed|Fish feed]]
- Fish species **uses** [[Ontology/Types/Dissolved oxygen (DO)|Dissolved oxygen (DO)]]
- Fish species **releases** [[Ontology/Types/Dissolved CO2|Dissolved CO2]]
- Fish species **has limits for** [[Ontology/Types/Water temperature|Water temperature]]
- Fish species **has limits for** [[Ontology/Types/Un-ionized ammonia (NH3)|Un-ionized ammonia (NH3)]]
- [[Ontology/Types/Fish cohort|Fish cohort]] **is a batch of** Fish species
- [[Ontology/Types/Fish life stage|Fish life stage]] **is a stage of** Fish species

## Concepts

- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
