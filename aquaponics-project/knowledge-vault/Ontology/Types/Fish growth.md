---
description: Ontology type fish_growth: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Fish growth

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

Fish gain weight from feed, set by ration, temperature, DO and NH3.

- Type id: `fish_growth` in `data/knowledge/ontology/processes.yaml`
- Is a: [[Ontology/Types/Process|Process]]

## Where the records live

- `src/fish_growth.py`
- `data/knowledge/species/fish/*.json#growth_feed_model`

## Links

- Fish growth **moves fish to the next** [[Ontology/Types/Fish life stage|Fish life stage]]
- [[Ontology/Types/Water temperature|Water temperature]] **sets the rate of** Fish growth

## Concepts

- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
