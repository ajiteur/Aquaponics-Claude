# Fish and plant diseases

Research report, diseases thread, 2026-12-07. Candidates for Approval Batch 053. Guidance only, not fish safety. No disease-loss rate is used in the model.

## Question

Which diseases and pests hit tilapia, common carp, basil, lettuce and coriander in aquaponics? How do you spot each one early, and which fixes are safe for the fish? (Persona Question Review 2026-12-06, question 9. Ajit chose option A on 2026-12-07: problem cards, no model penalty.)

## Sources read

| Source id | Source | Tier | How read | Used for |
|---|---|---|---|---|
| `fao_tp589_somerville_2014` | Somerville et al. (2014). FAO TP 589, section 7.6 Fish health and disease. | tier_1 | web-fetch tool on the FarmHub reproduction (FAO PDF blocked: proxy 403 and fetch client error) | DIS_0001: stress causes, no antibacterials in the unit, hospital tank, salt bath, 45-day quarantine, white spot |
| `ufifas_fa057_strep` | Yanong and Francis-Floyd (rev. 2024). UF/IFAS FA057, Streptococcal Infections of Fish. | tier_1 | web-fetch tool (PDF) | DIS_0002 |
| `srac_478_mas` | Hanson, Hemstreet, Hawke (2019). SRAC 478, Motile Aeromonas Septicemia. | tier_1 | web-fetch tool (PDF) | DIS_0003 |
| `srac_479_columnaris` | Durborow et al. (1998). SRAC 479, Columnaris Disease. | tier_1 | web-fetch tool (PDF) | DIS_0004 |
| `ufifas_cir920_ich` | Francis-Floyd, Yanong, Pouder (rev. 2026). UF/IFAS FA006, Ich (White Spot). | tier_1 | web-fetch tool (PDF) | DIS_0005 |
| `srac_4700_saprolegnia` | Durborow, Wise, Terhune (2003). SRAC 4700, Saprolegniasis. | tier_1 | web-fetch tool (PDF) | DIS_0006 |
| `ufifas_fa213_tilv`, `woah_tilv_disease_card_2022` | Al-Hussinee et al. (rev. 2023), UF/IFAS FA213; WOAH TiLV disease card (2022). | tier_1 | web-fetch tool (PDF) | DIS_0007 |
| `woah_aquatic_manual_khv` | WOAH Aquatic Manual chapter 2.3.6, KHV. | tier_1 | web-fetch tool (PDF) | DIS_0008 |
| `cfsph_svc_2007` | Spickler (2007). CFSPH, Spring Viremia of Carp. | tier_1 | web-fetch tool (PDF) | DIS_0009 |
| `sahoo_2013_argulosis_loss` | Sahoo et al. (2013). Indian J Fisheries 60(2), argulosis loss in Indian carp ponds. | tier_2 | web-fetch tool, abstract page only | DIS_0010 |
| `cornell_mcgrath_basil_dm_greenhouse` | McGrath (2021). Cornell, Managing Basil Downy Mildew in the Greenhouse. | tier_1 | web-fetch tool (PDF) | DIS_0011 |
| `umd_brust_basil_fusarium_2024` | Brust (2024). UMD Extension, Fusarium Wilt of Basil. | tier_1 | web-fetch tool | DIS_0012 |
| `ucipm_lettuce_downy_mildew` | Koike and Turini (2017). UC IPM, lettuce downy mildew. | tier_1 | web-fetch tool | DIS_0013 |
| `moosavinezhad_meng_2025_tipburn` | Moosavi-Nezhad and Meng (2025). Frontiers in Plant Science, tipburn and airflow fans. | tier_2 | web-fetch tool (PMC) | DIS_0014 |
| `ucipm_cilantro_bacterial_leaf_spot` | Koike, Daugovish, Davis (2023). UC IPM, cilantro bacterial leaf spot. | tier_1 | web-fetch tool | DIS_0015 |
| `umass_smith_tsm` | Smith (2013). UMass Extension, Twospotted Spider Mites. | tier_1 | web-fetch tool | DIS_0016 |
| `raskovic_2022_insecticides_aquaponics` | Rašković et al. (2022). Frontiers in Marine Science 9:1055560. | tier_2 | web-fetch tool (PDF) | DIS_0017 |
| `ksu_aquaponics_production_manual_2021`, `pattillo_isu_aquaponics_pest` | Hager et al. (2021), KSU Aquaponics Production Manual 8.3 (FarmHub); Pattillo, ISU workshop slides. | tier_1 / tier_3 | web-fetch tool | DIS_0018 |
| (in repo) Basil and Greenhouse climate corroboration reports (Layer 1 PDFs in `data/sources/research_reports/raw/`) | | derived | pdftotext | triggers for basil and lettuce downy mildew, tipburn cause |
| (already in canon) OWQ_0038, OWQ_0046, OWQ_0042, NPRB_0001-0003, NCD_0008, FFP_0009, OWQ_0036 | | | | Strep temperature, basil downy mildew trigger, Pythium, damping-off, pests on seedlings, quarantine, cold appetite |

Found but not read: UF/IFAS VM113 (KHV, server error), WOAH SVC chapter 2.3.9, PNW and WSU coriander pages, UConn spider mite biological control sheet.

## Findings

1. **Treat fish outside the unit.** FAO TP 589 says antibacterial chemicals never go into an aquaponic unit. Sick fish go to a hospital tank. Salt baths are done there, and the salt water does not return (it harms plants).
2. **Viruses have no cure.** TiLV (tilapia, 15-30 °C) and KHV (carp, 16-25 °C) kill most young fish in an outbreak and have no common vaccine. The only fix is to buy tested stock and to quarantine for 30-60 days.
3. **Bacteria follow stress.** Streptococcus (warm water), Aeromonas (handling, temperature shock) and columnaris (25-32 °C, low DO, high ammonia or nitrite) all start from stress. The model already tracks the water values that cause the stress.
4. **Parasites and water mould need the fish out of the unit.** Ich needs 7-10 days of treatment in a separate tank, and the unit left without fish for at least a week. Water mould follows cold water below 15 °C.
5. **Plant diseases follow wet leaves.** Basil and lettuce downy mildew need hours of leaf wetness and high night humidity. Fans, ventilation and resistant varieties are the main fixes. Tipburn is a calcium supply problem, fixed by airflow.
6. **Seed brings disease.** Basil Fusarium and coriander bacterial leaf spot are seedborne. Tested seed and resistant varieties are the fixes.
7. **Sprays: sources disagree.** KSU permits neem and pyrethrum products with care; the one aquaponics trial found neem harms tilapia and nitrifiers, while pyrethrum and spinosad barely reached the water. Ticket UQ-026. Bt and beneficial insects are safe in both.

## Gaps

- No sourced disease-loss rate for tank or aquaponic fish (only one Indian pond estimate for fish lice, DIS_0010). The model keeps disease out of the death rate.
- No signs source for carp fish lice (Argulus) was read.
- No source on whether Fusarium spreads through raft water, on water calcium and tipburn in aquaponics, or on a resistant coriander variety.
- No prices for the fixes (vet diagnosis, salt, predatory mites, Bt, fans) in either test market.
- DIS_0001 was read from a reproduction; check it against the FAO PDF pages.
