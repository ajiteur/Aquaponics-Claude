# Common carp feeding: ration, meals, DO rule and pellet size

Research report, carp feeding thread, 2026-12-06 (Approval Batch 047, candidates). Settles ticket UQ-025 as a context split. Truths: FEED_0013-0021 in `data/knowledge/atomic_facts/fish_feeding_facts.json`. Model: `common_carp` in `data/knowledge/models/feeding_schedule_models.json`.

## Question

The feeding plan used an FAO "experimental" carp table (FEED_0008) that gives 8-10 % of body weight a day for small carp at 23-26 °C. A carp RAS trial found 3 % best for 11-21 g fish (FEED_0010). Which ration is right for carp in tanks, and what are the meal count, DO feeding rule and pellet size?

## Answer

Both are right for different goals.

- **Production-optimal ration (fast growth, fair feed conversion).** Huisman's tank trials at Wageningen (1974) give 10, 8, 5 and 4 % at 23 °C for 1.5-7.5, 7.5-17, 30-100 and 100-1,000 g carp, and 3 % at 17 °C for 30-100 g (FEED_0013). The FAO table is within 2 points of these values. Pond guides give 2-3.5 % for 300-1,000 g fish (FEED_0019, FEED_0020), which also fits.
- **Feed-efficient ration (best feed conversion).** Huisman's "geometric optimum" is 3 % at 23 °C and 2 % at 17 °C for 30 g fish (FEED_0014). The RAS trial found the same 3 % for 11-21 g fish (FEED_0010).
- **Feed conversion at each level.** At 23 °C and about 5 %, Huisman measured FCR 1.18-1.38. At 17 °C, FCR was 3.45 at 5 % and 2.12 at 3 %. The RAS trial had FCR 1.05 at 3 % and 1.83-2.82 at 3.9-6 % (3 meals).
- **Practice in carp aquaponics** fed 2 %, then 1 % and 0.5 % as the water cooled, once a day (FEED_0021).

## Meals

Huisman fed equal portions over 10-12 h, 5 to 10 times a day (FEED_0015). Three meals beat one or two at 4 % for 23 g fish (FEED_0011). With 3 meals, rations above 3 % wasted feed (FEED_0010). Pond and aquaponic farms feed once a day (FFP_0011, FEED_0021).

## DO rule

Roy and Mraz (2025, ponds) feed only above 3 mg/L DO, stop at or below 2 mg/L, and may cut to 1 % near 3 mg/L in cold water (FEED_0018). The text gives two DO levels, so confidence is low. Huisman kept tank outflow DO above about 3.0 mg/L (FEED_0015). Carp survive 0.3-0.5 mg/L (CARP_0001), but survival is not a feeding rule.

## Pellet size

Commercial tank/cage carp feeds (FAO AFFRIS Table 7, FEED_0017) and Huisman's pellet use (FEED_0016) agree: about 0.5-1 mm under 1 g, 1-2 mm for 1-15 g, 2 mm for 15-50 g, 3-4 mm for 50-300 g and 4-6 mm above.

## Sources read

| Source | Tier | Method of reading | Used for |
|---|---|---|---|
| Huisman 1974, Wageningen thesis, edepot.wur.nl/200285 | tier_2 | web-fetch tool (curl blocked by the proxy) | FEED_0013-0016 |
| FAO AFFRIS common carp Table 7 (commercial feeds) | tier_1 | web-fetch tool | FEED_0017 |
| FAO AFFRIS common carp Table 8.1 (pond chart, Hepher 1988) | tier_1 | web-fetch tool | FEED_0020 |
| Roy and Mraz 2025, FFPW Methodics 211 | tier_2 | web-fetch tool | FEED_0018, FEED_0019 |
| Maucieri et al. 2019, PLOS ONE | tier_2 | web-fetch tool | FEED_0021 |
| FAO CDrom common carp fact sheet | tier_1 | web-fetch tool | checked; 3-5 % for two-summer pond carp fed cereals; no DO feeding rule |
| Alltech Coppens carp species tool | tier_3 | web-fetch tool | checked; no feeding table |
| CIFA "Application and practices of fish feed" | - | not readable (robots.txt) | gap |

## Gaps

- No carp tank ration trial above 26 °C.
- Feed-efficient ration only for 11-35 g fish at 17 and 23 °C.
- The DO rule comes from one pond method.
- The engine has no carp growth model, so a year run cannot test the ration.
