# Warm Water Lettuce Plan

Hand-written summary of the warm-water lettuce research (2026-12-02), asked by Ajit instead of a yield penalty: what goes wrong when lettuce water runs warm, what counters it, and on what time frame, weighed by cost, because the base unit must break even or make a profit first. Evidence, not a validated plan. Truths: [[Concepts/Lettuce in Warm Water|Lettuce in Warm Water]] (OWQ_0039, 0040, 0042, 0043, 0053-0055). Full report: `data/sources/research_reports/markdown/Aquaponics warm water lettuce and temperature logging.md`. Approvals: [[Project/Approvals/Approval Batch 015|Approval Batch 015]].

## The core conflict

Tilapia grow best at about 27-32 °C and lettuce roots at about 20-24 °C. In a coupled system they share the water, so one of them is always off its best. Basil does not have this problem: it grows well in warm water. See [[Project/Water Temperature Targets|Water Temperature Targets]].

## Problems and when they show up

| Problem | Trigger | When |
|---|---|---|
| Seeds don't germinate | Above about 25 °C (40% at 25 °C, 0% at 30 °C in a heat-sensitive cultivar) | First week after sowing |
| Root rot (Pythium) | About 23-27 °C and above | Not timed in the sources; seedlings died within a week near 40 °C |
| Bolting, bitterness, tipburn | 26 °C and above; strongly cultivar-dependent | Last week or two of a 4-5 week crop |
| Slow growth, plant deaths | Roots at 23-40 °C vs cooled to 20-24 °C | Whole crop |
| Less oxygen in the water | 9.09 mg/L saturation at 20 °C, 7.56 at 30 °C | Every hot afternoon |

## Counter-measures, cheapest first

| Time frame | Fix | Counters | Cost (sourced only) |
|---|---|---|---|
| Short (days) | Heat-tolerant cultivars (Rex, Flandria, Frank, Green Butter, Muir, Red Oakleaf) | Bolting, bitterness | Seed only (not priced) |
| Short | Germinate below about 20-22 °C, or primed seed | Germination failure | Free (night or cool corner) |
| Short | Harvest a few days early in hot spells | Bolting | Smaller heads (no figure) |
| Short | Shade net, wet jute on NFT pipes | Solution heat (up to 5 °C cooler) | Not priced |
| Short | Log water temperature | Knowing when you're in the danger band | DIY logger Rs 946-2,146 incl. GST, EUR 21-34 excl. BTW |
| Medium (a season) | Pick the crop by the site's water temperature (lettuce when it is cool, basil when it is warm), as a generic rule from location inputs | All of the above | Nothing extra; needs the site's water temperature by month |
| Medium | Biological root protection | Pythium (+29-42% shoot weight in one study, research strain only) | Products not checked |
| Medium | Passive evaporative coolers | Solution heat (held 26-28 °C in dry heat) | Not priced; untested in humid months |
| Long (capex) | Chiller on the plant water | Root rot, slow growth (COP about 4 measured) | kWh per day not measured anywhere read |
| Long | Separate cooled plant loop, warm fish loop | The fish-vs-lettuce conflict itself | Not priced |

## Temperature probe

A DS18B20 waterproof probe (±0.5 °C) on an ESP32 Wi-Fi board, logging hourly, in a splash-proof box with a 5 V supply. Prices firmed on 2026-12-02 (asking prices, 2-3 sellers per part; Batch 015 approved):

| Part | Netherlands, excl. BTW (incl.) | India, incl. GST (excl., at 18%) |
|---|---|---|
| DS18B20 probe, 1 m | EUR 4.13-4.49 (5.00-5.43); TinyTronics, Kiwi | Rs 100-269 (85-228); ThinkRobotics, Robocraze |
| ESP32 board | EUR 7.44 (9.00); TinyTronics | Rs 428-499 (363-423); Robu, Robocraze, Probots |
| 5 V 2 A power supply | EUR 5.37-16.88 (6.50-20.42); TinyTronics, RS | Rs 169-429 (143-364); Robu |
| IP65 box | EUR 4.13-4.96 (5.00-6.00); TinyTronics | Rs 249-949 (211-804); Probots |
| **Complete logger** | **EUR 21.07-33.77 (25.50-40.86)** | **Rs 946-2,146 (about 802-1,819)** |

Not included: pull-up resistor (a few cents; in the Kiwi kit), cable glands, wire, delivery and set-up time. A premium Adafruit probe costs EUR 13.85 excl. and is left out. Ready-made sealed option: HOBO MX2201, EUR 93.60 excl. BTW (113.26 incl.); not found in India. Catalog parts: `monitor_temp_logger_diy_nl`, `monitor_temp_logger_diy_in`, `monitor_temp_logger_hobo_nl`.

## Gaps

- Lettuce yield loss per degree above 24 °C, and how fast Pythium spreads once in a system.
- Chiller kWh per day for a real plant loop (can be estimated later from the heat model).
- Water temperature by month for any site (a location input; a logger on site would measure it).
- Indian availability and price of heat-tolerant lettuce seed and of biological root treatments.

## Related Notes

- [[Project/Water Temperature Targets|Water Temperature Targets]]
- [[Species/Lettuce|Lettuce]]
