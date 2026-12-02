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
| Short | Log water temperature | Knowing when you're in the danger band | About Rs 690 or EUR 12 (DIY) |
| Medium (a season) | Pick the crop by the site's water temperature (lettuce when it is cool, basil when it is warm), as a generic rule from location inputs | All of the above | Nothing extra; needs the site's water temperature by month |
| Medium | Biological root protection | Pythium (+29-42% shoot weight in one study, research strain only) | Products not checked |
| Medium | Passive evaporative coolers | Solution heat (held 26-28 °C in dry heat) | Not priced; untested in humid months |
| Long (capex) | Chiller on the plant water | Root rot, slow growth (COP about 4 measured) | kWh per day not measured anywhere read |
| Long | Separate cooled plant loop, warm fish loop | The fish-vs-lettuce conflict itself | Not priced |

## Temperature probe

DS18B20 waterproof probe (±0.5 °C) on an ESP32 Wi-Fi board, logging hourly: about Rs 689 incl. GST in India (Robocraze + Robu) and EUR 11.93 excl. BTW in the Netherlands (Kiwi + TinyTronics), plus a USB power supply and enclosure (not priced). Ready-made sealed option: HOBO MX2201, EUR 93.60 excl. BTW (Veldshop); not found in India. Catalog parts: `monitor_temp_logger_diy_nl`, `monitor_temp_logger_diy_in`, `monitor_temp_logger_hobo_nl` (candidates, Batch 015).

Ajit (2026-12-02): India and the Netherlands are test markets, not the base model. These fixes are generic and apply wherever the water runs warm; the model stays one location-agnostic system.

## Gaps

- Lettuce yield loss per degree above 24 °C, and how fast Pythium spreads once in a system.
- Chiller kWh per day for a real plant loop (can be estimated later from the heat model).
- Water temperature by month for any site (a location input; a logger on site would measure it).
- Indian availability and price of heat-tolerant lettuce seed and of biological root treatments.

## Related Notes

- [[Project/Water Temperature Targets|Water Temperature Targets]]
- [[Species/Lettuce|Lettuce]]
