---
description: Ontology type tan: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# TAN (total ammonia nitrogen)

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

NH3-N plus NH4+-N. A load (g/day) is not a concentration (mg/L).

- Type id: `tan` in `data/knowledge/ontology/chemicals.yaml`
- Is a: [[Ontology/Types/Water or air variable|Water or air variable]]
- AGROVOC (close match): <http://aims.fao.org/aos/agrovoc/c_349>

## Where the records live

- `src/feed_waste_tan_loads.py`
- `src/mvp_tan_nh3_risk.py`

## Links

- TAN (total ammonia nitrogen) **becomes** [[Ontology/Types/Nitrite|Nitrite]]
- [[Ontology/Types/Nitrifying bacteria|Nitrifying bacteria]] **convert** TAN (total ammonia nitrogen)
- [[Ontology/Types/Fish feed|Fish feed]] **releases (through the fish)** TAN (total ammonia nitrogen)

## Concepts

- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
