---
description: Ontology type ph: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# pH

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

Acidity of the water. Sets the NH3 share and nutrient availability.

- Type id: `ph` in `data/knowledge/ontology/chemicals.yaml`
- Is a: [[Ontology/Types/Water or air variable|Water or air variable]]

## Where the records live

- `src/ph_buffer.py`
- `src/ph_swing.py`

## Links

- pH **sets the share of** [[Ontology/Types/Un-ionized ammonia (NH3)|Un-ionized ammonia (NH3)]]
- pH **sets availability of** [[Ontology/Types/Plant nutrient element|Plant nutrient element]]
- [[Ontology/Types/Alkalinity|Alkalinity]] **buffers** pH

## Concepts

- [[Concepts/pH Operating Range|pH Operating Range]]
- [[Concepts/pH and Nutrient Availability|pH and Nutrient Availability]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
