# Biofilter start-up weeks: research report

Thread "Model biofilter start-up weeks", 2026-12-07. Asked through the persona question review (question 15, `knowledge-vault/Project/Persona Question Review 2026-12-06.md`): "What happens in the first weeks, when the biofilter is not ready? How many fish can I put in on day 1?" Ajit approved plan B (research plus a start-up model) on 2026-12-07.

- Truths BFS_0001-0014 (candidates, Approval Batch 051): `data/knowledge/atomic_facts/biofilter_startup_facts.json`.
- Model: `data/knowledge/models/biofilter_startup_models.json`, `src/biofilter_startup.py`, run `runs/biofilter_startup.json` (`run.bat biofilter_startup`).
- Answer note: `knowledge-vault/Learnings/Biofilter Start-up.md`.

## Questions

1. How many weeks does a new biofilter take, and how does water temperature change it?
2. When do ammonia and nitrite peak?
3. Which start methods exist (fishless, seeded, fish-in), and what do they change?
4. How many fish can go in on day 1, and what should a grower do when ammonia or nitrite rise?

## What the repo had

- A draft record `biofilter_startup_maturation_dynamics` in `nitrification_models.json` (dose 3-5 mg/L, alkalinity 150-250, pH 6.8-7.2, no sources, not used).
- `biofilter_maturity` fixed at 1.0 in the daily engine. No nitrite step: TAN went straight to nitrate.
- PRB_0004 (FAO TP 589): cycling 3-6 weeks; test every 3-5 days; change water above 4 mg/L ammonia; stock after cycling or stock fewer fish.
- Nitrite harm to tilapia and chloride protection: OWQ_0026-0028, FISH_0031-0032, OPG_0004.

## Sources read

| Truth | Source | Tier | How read | Main values |
|---|---|---|---|---|
| BFS_0001 | FAO TP 589 (Somerville et al. 2014), quoted by AquaponicsDIYer | 3 (Tier 1 source through a reproduction) | web-fetch of the grower guide; the FAO PDF is blocked in the cloud and Ajit's PC was offline | 3-5 weeks normal, up to 2 months cool; 25-40 days good conditions; AOB within 5-7 days, nitrite after another 5-7 |
| BFS_0002 | SRAC 4502 (DeLong and Losordo 2012); Losordo and DeLong 2015 | 1 | web-fetch (PDF text) | dose 3-5 mg/L; alkalinity 150, 200-250 for Nitrobacter; pH 6.8-7.2; seed with media; no days |
| BFS_0003 | Tyson and Simonne 2014, UF/IFAS HS1252 | 1 | web-fetch of a full copy (GoFarm Hawaii) | 3-4 weeks; 3-5 ppm TAN dose; add fish when ammonia and nitrite near zero |
| BFS_0004 | Colorado Aquaponics slides (Sawyer) | 3 | web-fetch (TAMU-hosted PDF) | ammonia 10 days, nitrite 10 days, 20-30 days; fish-in at 20 % density |
| BFS_0005 | Carmignani and Bennett 1977, Aquaculture 11:85-88 | 1 | abstract | seeded 10.7 days vs 22.2 days |
| BFS_0006 | Oklahoma State University fact sheet, media bed nitrification | 1 | web-fetch | nitrate after 25 days; 4+ weeks; with fish 2-6 weeks; ammonia not above 4 ppm; test daily 15 days |
| BFS_0007 | Van Hulle et al. 2007, J Chem Technol Biotechnol | 1 | full text | AOB activation energy 60-72 kJ/mol, Arrhenius 0.085-0.1 per C |
| BFS_0008 | Petersen et al. 2002, J Hydroinformatics (ASM1 defaults) | 1 | full text | autotroph growth 0.3/d, decay 0.05/d at 10 C |
| BFS_0009 | Nowka, Daims, Spieck 2015, Appl Environ Microbiol | 1 | PMC full text | Nitrospira Km 9-27 uM (0.13-0.38 mg N/L); generation 13-43 h |
| BFS_0010 | FAO TP 589 quoted by AquaponicsDIYer, plus the guide's own advice | 3 | web-fetch | fish-in at most about 1 kg/m3, fed very lightly; water change above 1 mg/L ammonia or nitrite; dose 1-2 ppm |
| BFS_0011 | Liu and Capdeville 1994, Biotechnology Letters | 1 | abstract (Springer page) | free ammonia above 0.1 mg N/L inhibits Nitrobacter in a biofilm |
| BFS_0012 | Bischoff et al. 2015, Global Aquaculture Advocate | 2 | web-fetch | marine RAS 14.5-16 C: low-density fish start done after 10 weeks; pre-colonised media immediate; bottled product slow |
| BFS_0013 | Kuhn and Drahos 2011, Global Aquaculture Advocate | 2 | web-fetch | "four to eight weeks" by earlier methods; maker co-author |
| BFS_0014 | Scagnelli et al. 2023, J Exotic Pet Med (via Wikipedia) | 3 | Wikipedia summary | four quick-start products no better than none over 14 days |

Not readable: University of Hawaii thesis "Nitrogen cycle in floating-raft aquaponic systems" (scholarspace bot check), ScienceDirect abstract of an improved nitrifying enrichment for aquaria (client error), academia.edu growth-rate review. FAO TP 589 PDF: Ajit saved `i4021e.pdf` on his PC on 2026-12-06, but the PC was offline for this thread. BFS_0001 and BFS_0010 should be checked word for word in it (sections 8.2.1-8.2.2, p126-127).

## Cross-check

- **Cycling time, warm water:** 3-6 weeks (FAO), 3-4 weeks (Tyson and Simonne), 20-30 days (Colorado), 22.2 days unseeded (Carmignani), 25 days to nitrate and 4+ weeks (OSU), 4-8 weeks (Kuhn and Drahos, temperatures mixed). Corroborated: about 3-6 weeks.
- **Phases:** ammonia first, nitrite after a lag of about 1-2 weeks (FAO 5-7 + 5-7 days; Colorado 10 + 10 days; SRAC 4502 shape). Corroborated.
- **Seeding:** media from a working unit roughly halves the time (Carmignani) or starts at once (Bischoff). Bottled products: conflicting (Kuhn and Drahos for, maker co-author; Bischoff and Scagnelli against).
- **Cool water:** Bischoff 10 weeks at 14.5-16 C against 3-5 weeks warm; FAO "up to two months in cool water". The Arrhenius coefficient (BFS_0007) gives about 2.1 times slower for 8 C cooler, in line.
- **Fish-in stocking:** FAO about 1 kg/m3 fed very lightly; Colorado 20 % of density; Bischoff "low density". Context differs; no number agrees exactly.
- **Action levels:** FAO 4 mg/L ammonia (PRB_0004, also OSU 4 ppm) and 1 mg/L ammonia or nitrite after stocking (BFS_0010). The 1 mg/L TAN level conflicts with the mature model (about 1.5 mg/L TAN at full feed in the starter unit; TAN saturation is low confidence), so the model uses 4 mg/L for TAN and 1 mg/L for nitrite.

## Model choices (for Batch 051)

- Bacteria grow on what they oxidise: dC/dt = mu x removal - b x C, capped at the mature surface capacity. Growth rates are fitted to the cycling times (fast 21, mid 28, slow 42 days at 28 C), not measured. Cross-check: AOB mid 1.59 per day at 28 C equals the ASM1 value 0.8 per day at 20 C scaled by the Arrhenius coefficient.
- Plants are not an N sink in the start-up run (seedlings are small); TAN and nitrite are on the high side.
- Free ammonia above 0.1 mg N/L is a flag only (size of slow-down not sourced).
- Ready signs: TAN 1 mg/L or less, nitrite 0.5 mg N/L or less, nitrate rising (a reading of FAO "close to zero").
