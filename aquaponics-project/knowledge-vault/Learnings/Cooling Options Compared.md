# Cooling Options Compared

How to keep a polyhouse and the fish and plant water cool enough in a warm site, what each option costs in money, power and water, and which crop needs which. Written by hand, 2026-12-04. All truths here are candidates in [[Project/Approvals/Approval Batch 032|Approval Batch 032]] unless marked. Model numbers are scenario estimates, not validated.

Evidence: `data/sources/research_reports/markdown/Greenhouse and water cooling options compared.md`. Concepts: [[Concepts/Greenhouse Cooling|Greenhouse Cooling]], [[Concepts/Water Use per kg|Water Use per kg]].

## Short answer

- **Basil in Bengaluru does not need fan-pad.** Outside peaks are 26-34 °C (HEAT_0019). A naturally ventilated house adds about 3-6 °C (HEAT_0011, HEAT_0012). Basil only dips slightly at 35 °C (OWQ_0045). A shade net in March-May is enough.
- **Lettuce needs cool water, not only cool air.** Use the cool season, or cool the plant water (see [[Project/Water Temperature Targets|Water Temperature Targets]]).
- **Fan-pad uses a lot of water.** It took 65-85 % of greenhouse water in Arizona and Riyadh (WAT_0022, WAT_0024). In Bengaluru each hour of running would use about 80-150 L for the 234 m² basil house (our arithmetic). Six hours would double the unit's water.
- **Today's Karnataka basil run pays fan-pad electricity every day, Rs 23/kg (15 % of cost),** but not the fan-pad build cost or its water.

## Options

| Option | Build | Running | Water | Cooling effect | Truths |
|---|---|---|---|---|---|
| Natural ventilation (vents open) | Rs 1,000-1,200/m² | 0 | 0 | House +3-6 °C over outside | HEAT_0009 (accepted), HEAT_0011, HEAT_0012 |
| Shade net, 35-50 % | Rs 14-40/m², 5 yr | Fit and remove | 0 | Needed in summer (ICAR); 30 % shade ≠ 30 % cooler | HEAT_0009 |
| Whitewash / reflective coating | Not priced | Re-apply | 0 | Peaks −3.7 to −7.1 °C (NIR coating, 5 % light loss); whitewash cuts light 32-41 % | HEAT_0014, HEAT_0015 |
| Fogging | Not priced | Not sourced | 1/3-1/5 of fan-pad | Up to 10 °C; humidity raises basil downy mildew risk | HEAT_0013, WAT_0025, OWQ_0046 |
| Fan-pad | Rs 1,500-1,800/m² | 15-18 kWh/day per 120 m² | 80-150 L per running hour (234 m²) | Air about 20-24 °C in Bengaluru | HEAT_0010, WAT_0022-0025 |
| Shade over fish tanks | Cheap | 0 | 0 | Pond −1.25 °C; no growth loss | HEAT_0016, HEAT_0017 |
| Bury or insulate sump; fans over water | Cheap | Fan power | Some evaporation | Grower reports, 1.7-2.8 °C | HEAT_0018 |
| Wet jute on pipes; pot coolers | Cheap | 0 | Some | Up to 5 °C | OWQ_0048, OPG_0007 |
| Chiller on a decoupled plant loop | Not priced | COP 3.5-4.5 | 0 | To 17-22 °C | warm-water lettuce report |

Does not work (growers): ice, water changes, aerators (HEAT_0018).

## Model change (Batch 032 C1-C4, built 2026-12-04)

1. Karnataka basil and lettuce: naturally ventilated polyhouse plus a summer shade net, no fan-pad by default. Fan-pad stays a structure swap.
2. Fan-pad, when chosen, carries its build cost, electricity and pad water (`src/evaporative_cooling.py`, water term `cooling_l`).
3. The Bengaluru climate record has afternoon RH (GKVK) and elevation.

Result (mid case, scenario estimate): basil ₹160 → ₹137/kg; lettuce ₹81 → ₹70/kg. The fan-pad swap adds about ₹24/kg to basil before its build cost (fan-pad life is a gap) and 844 L/day of pad water (unit 674 → 1,517 L/day; 102 → 229 L/kg basil).

## Gaps

No measured Bengaluru polyhouse temperature, no measured South Indian fan-pad water or kWh, no price for coatings or fogging.

## Related Notes

- [[Learnings/Water Use Compared|Water Use Compared]]
- [[Learnings/Location Factors|Location Factors]]
- [[Project/Water Temperature Targets|Water Temperature Targets]]
