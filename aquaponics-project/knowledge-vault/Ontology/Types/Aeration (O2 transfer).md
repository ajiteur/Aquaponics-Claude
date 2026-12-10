---
description: Ontology type aeration: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Aeration (O2 transfer)

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

Aerators move O2 into the water. Nitrification O2 demand is not total O2 demand.

- Type id: `aeration` in `data/knowledge/ontology/processes.yaml`
- Is a: [[Ontology/Types/Process|Process]]

## Where the records live

- `src/oxygen_aeration.py`
- `src/motor_control.py`
- `data/knowledge/models/pump_aeration_models.json`

## Links

- Aeration (O2 transfer) **is done by** [[Ontology/Types/Aerator|Aerator]]
- Aeration (O2 transfer) **supplies** [[Ontology/Types/Dissolved oxygen (DO)|Dissolved oxygen (DO)]]
- [[Ontology/Types/Power cut|Power cut]] **stops** Aeration (O2 transfer)

## Concepts

- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
