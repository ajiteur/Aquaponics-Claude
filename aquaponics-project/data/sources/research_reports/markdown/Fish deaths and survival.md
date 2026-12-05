# Fish deaths and survival

Research report, 2026-12-05. Thread "Add fish deaths to the model". Approval Batch 043.

**Question (Ajit, 2026-12-05):** fish counts never fall in the model. What daily or cycle death rate per stage do tilapia and common carp have in tanks, RAS and aquaponics? When do events (low oxygen, high ammonia, cold or hot water, handling) kill fish?

**Scope:** background survival per phase (nursery, grow-out) and lethal limits for events. Sources may come from general aquaculture, not only aquaponics. Disease outbreaks and predators are noted, not modelled.

**Method:** web reads of extension sheets, FAO fact sheets, system-operator reports and peer-reviewed tests. Each source has a tier per the Trusted Source Map. Numbers are quoted from the source. The model turns cycle survival into a daily rate with arithmetic only (1 - S^(1/days)).

## Sources read

| Source id | Source | Tier | What it gave |
|---|---|---|---|
| `uvi_ista6_rakocy_2004` | Rakocy et al., UVI aquaponic system update (ISTA 6) | 2 | Nile tilapia 98.3 % survival at 77 fish/m3; red tilapia 89.9 % at 154 fish/m3 |
| `rakocy_ista6_tank_biofloc` | Rakocy et al., tank culture with suspended bacterial treatment (ISTA 6) | 2 | 78.9 % (175 d) and 81.0 % (201 d) survival; heron predation |
| `nfdb_ras_recent_trends` (in canon, FST_0008) | NFDB GIFT tilapia RAS model | 1 | 90 % survival over 6 months |
| `fao_nile_tilapia_fact_sheet_rakocy` | FAO CASIP Nile tilapia | 1 | Lethal 11-12 °C and 42 °C; cages in Colombia 65 % survival (streptococcosis) |
| `suryadi_2019_wnofns_27_85` | Suryadi et al. 2019, circular nursery tanks | 3 | 92 %, 86.5 % and 52 % survival over 42 d (2-3 cm fish) |
| `fao_ac182e_tilapia_seed_production` | FAO tilapia seed production text | 1 | About half survive sex reversal; at least 50 % fry pond loss; 12.93 % loss in a year in fingerling cages |
| `mihaly_karnai_2025_carp_ras_hungary` | Mihaly-Karnai et al. 2025, carp RAS | 1 | Nursery 1.05 to 120 g in 90 d, 20 % loss; grow-out 120 g to 3 kg in 215 d, 97 % survival |
| `maucieri_2019_carp_aquaponics_plos_one` (in canon, CARP_0005) | Maucieri et al. 2019, carp aquaponics | 1 | 3 % loss in 133 d |
| `fao_casip_common_carp` | FAO CASIP common carp | 1 | Pond fingerling survival 40-50 % and 25-30 %; survives 0.3-0.5 mg/L O2 |
| `boyd_2013_gsa_ammonia_toxicity` | Boyd 2013, Global Aquaculture Advocate | 2 | Tilapia 96 h LC50 2.88 mg/L NH3-N; warmwater 1.0-3.0; safe = 0.05-0.1 x LC50 |
| `motamedi_tehrani_2025_sci_rep_15_559` | Motamedi-Tehrani et al. 2025, Scientific Reports | 1 | 96 h LC50 0.86 mg/L ammonia-N, 57 g juveniles (form not stated) |
| `el_greisy_2016_ejar_42_215` | El-Greisy et al. 2016 | 1 | Eggs and larvae: 96 h LC50 0.8 mg/L NH3-N |
| `gau_japu_article_4030_carp_nh3` | Gorgan University journal, carp NH3 test | 3 | Carp 3.1 g: 96 h LC50 1.17 mg/L NH3 |
| `chatterjee_2004_j_therm_biol_29_265` | Chatterjee et al. 2004 | 1 | Carp CTmax 39.7-42.9 °C, CTmin 8.4-10.2 °C (acclimated 25-35 °C) |
| `bergstedt_2021_cbp_a_257_110956` | Bergstedt et al. 2021 | 1 | Tilapia hold out at 10 % O2 saturation for hours; loss of balance only near anoxia |
| `yang_2023_peerj_11_e15599` | Yang et al. 2023, PeerJ | 1 | Cites semi-lethal low temperature 9.39-10.13 °C for Nile tilapia |
| `srac_282_tank_culture_tilapia_2009` | SRAC 282 | 1 | Farms add a mortality allowance to the stocking number; little loss in 18 h transport; DO 4 mg/L or more while crowding |

Already in canon and reused: OWQ_0001 (survive under 10 min at 0.8 mg/L), OWQ_0034 (cold death 10-12 °C), CARP_0001, CARP_0004, FISH_0006, FST_0008, FFP_0005 (ASC floor 65 %), FISH_0027 (47 % deaths at 0.2 mg/L TAN in 74 d).

## Findings

1. **Tank grow-out survival of Nile tilapia is 90-98 % per cycle.** UVI aquaponics 98.3 % in 24 weeks; the NFDB RAS model plans 90 % in 6 months. As a daily rate this is 0.010-0.059 % a day. Lower values come from causes a tank can avoid: birds in open tanks (79-81 %), streptococcosis in cages (65 %), or the red strain at double density (89.9 %).
2. **Nursery loses far more per day than grow-out.** One small tilapia tank trial kept 86.5-92 % over 42 days (0.20-0.34 % a day). The carp RAS nursery lost 20 % over 90 days (0.25 % a day). Fry and pond figures are much worse (25-70 %) because of cannibalism and predators.
3. **Common carp grow-out keeps about 97 %** in RAS (215 d) and in aquaponics (133 d).
4. **Acute ammonia limits disagree by about three times.** Tilapia 96 h LC50: 2.88 mg/L NH3-N (Boyd's table) against 0.86 mg/L "ammonia-N" (2025 test, form not stated). Carp: 1.17 mg/L NH3, which is 0.96 mg/L NH3-N. All are far above the 0.2 mg/L warning level the engine already uses for growth. A chronic study (FISH_0027) found 47 % deaths at only 0.2 mg/L TAN over 74 days; this conflicts with the acute values and is kept as a conflict.
5. **Oxygen:** tilapia survive under 10 minutes at 0.8 mg/L (SRAC 282) yet hold out for hours at 10 % saturation in a lab (Bergstedt 2021). Carp survive 0.3-0.5 mg/L. No source gives the share of fish that die per hour or day below these values.
6. **Temperature:** tilapia die at about 10-12 °C and at 42 °C. Carp critical limits are 8.4-10.2 °C and 39.7-42.9 °C, but only for small, warm-acclimated fish.
7. **Handling and stocking:** SRAC 282 says farms add a mortality allowance to the stocking number, and live fish travel 18 h with little loss. No source gives a rate.

## How the model uses this

See `data/knowledge/models/fish_mortality_models.json` and `src/fish_mortality.py`. Background rate per phase as a low, mid and high case. An event share of 1 - 0.5^(24/96) (about 15.9 % a day) applies when a reading passes a lethal limit. For ammonia this follows from the LC50 definition. For oxygen and temperature it is a convention for Ajit to approve or replace (Batch 043 C1).

## Gaps

- Death rate in the first days after stocking or handling.
- A commercial tilapia nursery tank survival (only one small trial).
- The share of fish that die per day below the oxygen and temperature limits.
- Disease outbreaks (no disease state in the model).
- The ammonia form in the 2025 LC50 test (TAN or NH3-N).
