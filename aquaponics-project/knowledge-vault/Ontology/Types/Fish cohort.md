---
description: Ontology type fish_cohort: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Fish cohort

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

A batch of fish of one species, stocked together into one tank and harvested together.

- Type id: `fish_cohort` in `data/knowledge/ontology/organisms.yaml`

## Where the records live

- `src/nitrogen_balance.py`
- `data/knowledge/models/nitrogen_balance_models.json`

## Links

- Fish cohort **is a batch of** [[Ontology/Types/Fish species|Fish species]]
- Fish cohort **is in stage** [[Ontology/Types/Fish life stage|Fish life stage]]
- [[Ontology/Types/Fish tank|Fish tank]] **holds** Fish cohort
- [[Ontology/Types/Feeding plan|Feeding plan]] **sets meals for** Fish cohort
- [[Ontology/Types/Stocking event|Stocking event]] **starts** Fish cohort
- [[Ontology/Types/Harvest event|Harvest event]] **ends** Fish cohort

## Concepts

- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
