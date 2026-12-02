# Water Temperature Targets

Hand-written summary of the water temperature research (2026-12-02). The values are evidence, not fish safety: a lethal limit is where fish died in tests, not a range to run at. Truths: OWQ_0032-OWQ_0052 (see [[Concepts/Water Temperature Limits|Water Temperature Limits]] and [[Concepts/Water Temperature Control and Measurement|Water Temperature Control and Measurement]]). Full report: `data/sources/research_reports/markdown/Aquaponics water temperature ranges.md`.

## Bands by species (water or root zone unless marked air)

| Species | Survival limits | Growth slows or stops | Best growth | Risk bands |
|---|---|---|---|---|
| Tilapia | Cold about 10-12 °C (deaths 7.5-13.6 °C, small fish first); heat about 38.8-40 °C (FAO 42 °C) | Feeding stops below about 17.2 °C (FAO model 18.7 °C); about one third of best growth at 22 °C | About 27-32 °C (SRAC 27-29 tank, 29.4-31.1 general; FAO model 32.4) | Cold diseases below 20 °C; Streptococcus worst at 30-33 °C in one trial (another also at 24 °C) |
| Lettuce | No cold root-zone limit found; solution near 40 °C killed seedlings | Warm roots (ambient 26-41 °C in the tropics) much worse than cooled roots | About 20-24 °C water (24 °C best in a raft trial; synthesis, not one study) | Pythium severe from about 23-27 °C (other crops); bolting at 26 °C and above (guide) |
| Basil (air) | Avoid below 12 °C (leaves blacken) | Minimal growth at 11 °C | Rising to about 29 °C air, slight dip at 35 °C | Downy mildew when humidity is above 85%, across 5-28 °C |

Basil root-zone temperature: no data found (gap).

## What it means per site (scenario reading, not validated)

- **Netherlands:** the water must be heated for tilapia; 24 °C water suits lettuce but gives tilapia about half of full feeding (FAO model, derived), 26 °C about 80%. Make-up water at 10-15 °C in winter is what pulls a heated system down (GEOFOOD, Wageningen).
- **Karnataka:** water at about 25-32 °C suits tilapia and basil; lettuce sits in its bolting and root-rot range there, so lettuce would need root-zone cooling (shading, wet jute wraps, insulation or a chiller). Problems and fixes by time frame: [[Project/Warm Water Lettuce Plan|Warm Water Lettuce Plan]]. Warm water and the 920 m altitude also cut dissolved oxygen headroom (see the oxygen model).

## How to reach the range

- **Heat:** heat exchanger on the greenhouse heat network (GEOFOOD held 28 °C to within 0.2 °C), heat pump (COP above 4, trade figure), electric in-tank heaters (the largest electricity use in a small US system), double greenhouse cover (keeps 30% more heat).
- **Cool:** wet jute wraps on NFT pipes plus a passive cooler (3-8 °C cooler, held 26-28 °C in Pakistan), root-zone chilling (Singapore), water chiller (aim for COP 3.5-4.5). Deep-water rafts ran slightly warmer than NFT in one greenhouse (28.8 vs 28.0 °C), so more water is not automatically cooler.
- **Gaps:** no measured energy for root-zone cooling, solar heating, insulation or tank covers.

## How to measure

- **Sensors:** DS18B20 digital probe, ±0.5 °C; Pt100 Class A, about ±0.21 °C at 30 °C (derived from IEC 60751).
- **Logging:** hourly or more often (the research studies logged hourly).
- **Calibration:** check sensors against a reference thermometer; a faulty sensor pushed one Dutch system about 0.8 °C over its target. No published calibration interval was found.
- **Placement:** suggested at four points: fish tank, sump, plant-bed outlet and make-up water inlet. This is an inference, not a published protocol.

## Related Notes

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Project/Status and Roadmap|Status and Roadmap]]
- [[Project/Approvals/Approval Batch 014|Approval Batch 014]]
