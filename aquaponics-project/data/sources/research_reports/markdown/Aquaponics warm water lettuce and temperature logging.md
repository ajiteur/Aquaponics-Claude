# Aquaponics warm water lettuce and temperature logging

Research date: 2026-12-02. Asked by Ajit after Approval Batch 014: instead of a lettuce yield penalty, list the problems warm water causes, what counters each one, short-, medium- and long-term fixes with time frames, weighed by cost (the base unit must break even or make a profit first); and say which temperature probe to use and what it costs in the Netherlands and India.

Status: evidence summary. New truths OWQ_0053-0056 and three catalog parts are candidates (Approval Batch 015). Nothing here changes the simulation. Builds on `Aquaponics water temperature ranges.md` (truths OWQ_0034-0052), which is not repeated.

## 1. The core conflict in a coupled system

Tilapia grow best at about 27-32 °C (OWQ_0037, accepted) and lettuce roots at about 20-24 °C (OWQ_0040, accepted). In a coupled system the fish and the plants share one water loop, so any water temperature is a compromise: cooling the whole loop to lettuce temperature slows the fish, and holding the fish optimum puts lettuce roots in the range where Pythium and bolting appear. This is the main reason warm water is a lettuce problem in Karnataka and a summer-only problem in a Dutch greenhouse. Basil does not share the conflict: its growth kept rising with air temperature up to about 29 °C (OWQ_0045).

## 2. Problems warm water causes, and when they show up

| Problem | Trigger (sourced) | When it shows up | Evidence |
|---|---|---|---|
| Seeds fail to germinate (thermoinhibition) | 'Dark Green Boston' in the dark: 96 % at 20 °C, 83 % at 22.5 °C, 40 % at 25 °C, 3 % at 27.5 °C, 0 % at 30 °C and above | Within the first 7 days after sowing; the first hours of soaking decide it | Nascimento 2003 (OWQ_0054); UF/IFAS PROPG (above 25 °C) |
| Root rot (Pythium) | P. aphanidermatum rots roots severely at about 23-27 °C and above; P. dissotocum also attacks in cool water | Not timed in the sources read. Near 40 °C solution, seedlings died within a week (OWQ_0048) | OWQ_0042; Zinnen 1988 as cited in Amaradasa 2024 (not read in the original) |
| Bolting, bitterness, tipburn | Leafy greens bolt at 26 °C and above (FAO); in a Florida summer NFT house (air peaks 35-43 °C, solution chilled to about 22-29 °C) bolting ranged from almost none to severe by cultivar | In the last week or two of a crop: trials ran about 4-5 weeks from transplant to harvest | OWQ_0043; Hochmuth et al. 2017 (OWQ_0053) |
| Slower growth, plant deaths | Roots at ambient 23-40 °C grew much worse and died more than roots cooled to 20-24 °C (Singapore) | Over the crop cycle | OWQ_0040 (accepted) |
| Less oxygen in the water | DO saturation falls from 9.09 mg/L at 20 °C to 7.56 mg/L at 30 °C, and further with altitude | Continuous, worst on hot afternoons | OWQ_0012, OWQ_0013 (accepted), oxygen model |

Not found: how quickly Pythium spreads through a whole system after the first infection, and a lettuce yield loss per degree above 24 °C. Both stay gaps.

## 3. What counters each problem, by time frame and cost

Costs are given only where a source gives them. "Not priced" means no source was read for the price.

### Short term: days, low or no capital cost

| Fix | Counters | Evidence | Cost |
|---|---|---|---|
| Choose heat-tolerant cultivars | Bolting, bitterness, unmarketable heads | In summer NFT (Florida), Rex, Flandria, Frank, Green Butter, Muir and Red Oakleaf held up; Starfighter gave 0 % marketable heads in August (OWQ_0053) | Seed only; prices not read. Cultivar availability in India not checked |
| Germinate cool (below about 20-22 °C), or prime seed | Germination failure | Soaking 16 h at 20 °C, then 35 °C still gave 97 %; seed primed 3 days at 15 °C (PEG, -1.2 MPa) germinated 100 % at 35 °C against 4 % unprimed (OWQ_0054) | A cool corner or night sowing costs nothing; primed seed or PEG not priced |
| Harvest a few days earlier in hot spells | Bolting before harvest | Hochmuth 2017 says the October crop could have been harvested a couple of days earlier; no number for the gain | Smaller heads; no figure |
| Shade (50 % shade net) | Air and solution heat | Used in the Florida trial with a chiller, so its own effect is not separated | Not priced |
| Wet jute wrap on NFT pipes | Solution heat | Up to 5 °C cooler; with a non-electric pot cooler, solution held at 26-28 °C at 30-46 °C air (OWQ_0048, one study, open air) | Jute and pots; not priced |
| Log water temperature | Knowing when you are in the danger band | See section 4 | About Rs 690 or EUR 12 for a DIY logger |

### Medium term: weeks to one season, moderate cost

| Fix | Counters | Evidence | Cost |
|---|---|---|---|
| Grow lettuce only in the cooler months; grow basil in the hot months | All lettuce heat problems | Basil grows best in warm air (OWQ_0045); no Karnataka month-by-month water temperature read yet | No extra equipment; needs a site temperature record (a logger) |
| Biological root protection (Pseudomonas strain IALR1619) | Pythium | Shoot weight 29-42 % higher in Pythium-inoculated DWC lettuce (OWQ_0055); one lab, a research strain, not a product | Commercial products and prices not checked; strain not sold |
| Non-electric evaporative coolers | Solution heat | OWQ_0048; works best in dry air; humid Karnataka monsoon months not tested | Not priced |

### Long term: a season or more, capital and running cost

| Fix | Counters | Evidence | Cost |
|---|---|---|---|
| Electric chiller on the plant water | Root rot, slow growth | A converted 1 HP split air conditioner cooled 25 L of nutrient solution from 27.6 to 17 °C in 18 minutes at about 32 °C air, with a measured COP of 4.02 (OWQ_0056); matches the 3.5-4.5 COP guide (OWQ_0050) | Daily kWh and cost per kg not measured in any source read. Can be estimated later from the heat model |
| Separate (decoupled) plant loop, cooled; fish loop stays warm | The fish-versus-lettuce conflict itself | Follows from OWQ_0037 and OWQ_0040; no costed aquaponics example read | Extra sump, pump and heat exchanger; not priced |
| Cooled room or air conditioning | All heat problems | Malaysian NFT trial: cooling the air beat cooling only the solution for early growth, but it had no uncooled control and its labels conflict (not used as a truth) | High; not priced |

## 4. Which temperature probe, and what it costs

A DS18B20 waterproof probe (±0.5 °C from -10 to 85 °C, OWQ_0051) on a small ESP32 Wi-Fi board can log water temperature every hour or every minute. A ready-made sealed logger (HOBO MX2201) is the no-electronics option.

| Option | Netherlands | India |
|---|---|---|
| DS18B20 waterproof probe, 1 m | EUR 4.49 excl. BTW (Kiwi Electronics; out of stock on 2026-12-02) | Rs 261 incl. GST (Robocraze, 7Semi; shown as a discount from Rs 303). Robu.in listing showed no price |
| ESP32 Wi-Fi board | EUR 9.00 incl. BTW, 7.44 excl. (TinyTronics) | Rs 428 incl. GST (Robu.in) |
| DIY total (probe + board) | about EUR 12 excl. BTW | about Rs 689 incl. GST |
| Not included in the DIY total | USB power supply, enclosure, cable, software set-up time | Same |
| HOBO MX2201 sealed logger (±0.5 °C, -20 to 50 °C in water, 96,000 readings, 1-2 year battery, Bluetooth) | EUR 93.60 excl. BTW, 113.26 incl. (Veldshop); Onset lists USD 95 excl. tax | Not found on an Indian site |

Firmed later the same day at Ajit's request (Batch 015): a complete DIY logger (probe, ESP32, 5 V 2 A supply, IP65 box) costs EUR 21.07-33.77 excl. BTW (25.50-40.86 incl.) in the Netherlands (TinyTronics, Kiwi, RS) and Rs 946-2,146 incl. GST (about 802-1,819 excl. at 18%) in India (ThinkRobotics, Robocraze, Robu, Probots). The part-by-part table is in the vault note Project/Warm Water Lettuce Plan and in the catalog. All are retail asking prices read on 2026-12-02 (Tier 3). The probe's ±0.5 °C is enough to tell 24 °C from 26 °C, which is the decision that matters here; a Pt100 Class A (OWQ_0051) is only needed for calibration work.

## 5. Sources read

- Hochmuth R, Simonne A, Laughlin W, Martin E, Parkell N, Guo J, Naccour R. 2017. Yield, market quality, and bitterness of lettuce cultivars grown hydroponically in a North Florida greenhouse during the summer. Proc. Fla. State Hort. Soc. 130:94-99. https://svaec.ifas.ufl.edu/media/svaecifasufledu/docs/pdf/svreports/crops/leafygreens/FSHS-Summer-Lettuce-Production-and-Bitterness.pdf
- Nascimento WM. 2003. Preventing thermoinhibition in a thermosensitive lettuce genotype by seed imbibition at low temperature. Scientia Agricola 60(3):477-480. https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/774280/1/Preventing-thermoinhibition.pdf
- UF/IFAS PROPG. Seed dormancy: thermodormancy (2023). https://propg.ifas.ufl.edu/04-seeds/04-dormancy/13-seedsdormancy-thermodormancy.html
- Amaradasa BS et al. 2024. Biocontrol potential of endophytic Pseudomonas strain IALR1619 against two Pythium species in cucumber and hydroponic lettuce. PLoS ONE 19(2):e0298514. doi:10.1371/journal.pone.0298514
- Fatwasauri I, Suhanto RN, Afadillah F. 2026. Performance evaluation of a chiller system for nutrient solution temperature control in lowland tropical hydroponic strawberry cultivation. Jurnal Keteknikan Pertanian 14(1):162-177. doi:10.19028/jtep.014.1.162-177
- Ilahi WFF, Rosdi NSI, Tajri AA. 2024. Evaluating temperature variation of nutrient solution in NFT cooling system for temperate vegetable. JTRSS 12(1):47-50. doi:10.47253/jtrss.v12i1.1364 (read; not used as a truth: no uncooled control, labels conflict)
- Miller A, Nemali K. 2019. Growing hydroponic lettuce using heated nutrient solution under cooler air temperature. Purdue CEA newsletter (read; cool-air study, not heat stress)
- Retail listings (2026-12-02): kiwi-electronics.com (DS18B20), tinytronics.nl (ESP32), veldshop.nl and hobodataloggers.com (HOBO MX2201), robocraze.com (DS18B20), robu.in (ESP32).
- Not readable: Sutton et al. 2006 Pythium review (SciELO returned an error); PMC2850532 (blocked).
