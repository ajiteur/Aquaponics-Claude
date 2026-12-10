---
description: Ontology type plant_species: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Plant species

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

A crop species that the unit can grow. One record per species; markets, prices and legal status are separate records.

- Type id: `plant_species` in `data/knowledge/ontology/organisms.yaml`
- Is a: [[Ontology/Types/Organism|Organism]]

## Where the records live

- `data/catalog/species_sizing_v0.json#plants`
- `data/knowledge/species/plants/*.json`
- `data/knowledge/regulatory/species_legal_status_v0.json#species`

## Links

- Plant species **takes up** [[Ontology/Types/Nitrate|Nitrate]]
- Plant species **takes up** [[Ontology/Types/Plant nutrient element|Plant nutrient element]]
- Plant species **needs** [[Ontology/Types/Daylight (DLI)|Daylight (DLI)]]
- Plant species **transpires** [[Ontology/Types/Make-up water|Make-up water]]
- [[Ontology/Types/Planting group|Planting group]] **is a group of** Plant species

## Concepts

- [[Concepts/Planting Density|Planting Density]]
- [[Concepts/Lettuce in Warm Water|Lettuce in Warm Water]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
