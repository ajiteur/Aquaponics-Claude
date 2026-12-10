---
description: Ontology type water_temperature: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Water temperature

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

Temperature of the system water; fish-tank scope is not the whole-system average.

- Type id: `water_temperature` in `data/knowledge/ontology/chemicals.yaml`
- Is a: [[Ontology/Types/Water or air variable|Water or air variable]]

## Where the records live

- `data/knowledge/models/water_temperature_models.json`
- `src/water_temperature.py`

## Links

- Water temperature **sets the share of** [[Ontology/Types/Un-ionized ammonia (NH3)|Un-ionized ammonia (NH3)]]
- Water temperature **sets the rate of** [[Ontology/Types/Fish growth|Fish growth]]
- Water temperature **sets saturation of** [[Ontology/Types/Dissolved oxygen (DO)|Dissolved oxygen (DO)]]
- [[Ontology/Types/Fish species|Fish species]] **has limits for** Water temperature
- [[Ontology/Types/Air climate|Air climate]] **drives** Water temperature

## Concepts

- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Concepts/Water Temperature Control and Measurement|Water Temperature Control and Measurement]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
