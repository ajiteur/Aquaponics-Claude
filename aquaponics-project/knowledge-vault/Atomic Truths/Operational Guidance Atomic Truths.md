# Operational Guidance Atomic Truths

Generated at: `2026-12-03T03:21:21Z`

Source JSON: `data/knowledge/atomic_facts/operational_guidance.json`

Fact count: **9**

## OPG_0001

- Statement: To hold pH as nitrification acidifies the water, aquaponics extension guidance doses calcium hydroxide and potassium hydroxide in alternation (SRAC 454: 500 to 1,000 g of each base, alternated several times a week in the UVI-sized system); UVI dosed through a 189 L base tank and checked pH daily to hold 7.0 to 7.5.
- Truth note: [[Truths/pH and Alkalinity/OPG_0001 To hold pH as nitrification acidifies the water, aquaponics extension|OPG_0001]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `medium`
- Status: `accepted`
- Source metadata:
  - Source ID: `srac_454`
  - Section ID: `unknown`
  - Source type: `extension_fact_sheet`
  - Source tier: `tier_1`
  - Citation: Rakocy, Masser & Losordo 2006, SRAC 454 Recirculating Aquaculture Tank Production Systems: Aquaponics, https://pods.okstate.edu/fact-sheets/SRAC-454pod.pdf; Rakocy et al., ISTA6 UVI update, https://ag.arizona.edu:443/azaqua/ista/ista6/ista6web/pdf/676.pdf
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Tier 1 extension fact sheet written by the UVI system operators.`
  - confidence_reason: `Two sources from the same UVI team agree on the practice; the dose size is for one 111 m3 system and scales with feed, so it is not a general dose rule.`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['srac_454', 'rakocy_ista6_uvi_update', 'osu_nitrification_media_bed_hla_6729']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics pH buffer and alkalinity.md`
  - cross_check_note: `Checked against canon PHB_0002 (UVI dose totals, accepted), PROV_GUIDE_0001/0002 (OSU: base is often needed; KOH and Ca(OH)2) and PHB_0001 (nitrification uses about 7 g alkalinity per g TAN-N).`
  - approval: `{'approved_by': 'Ajit', 'approved_date_local': '2026-12-03', 'scope': 'Approval Batch 020 A1: accepted as a truth', 'record': 'Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)'}`

## OPG_0002

- Statement: Aquaponics guidance does not use sodium bicarbonate to raise pH or alkalinity, to keep sodium below about 50 mg/L for the plants; the bases used instead are calcium hydroxide and potassium hydroxide (SRAC 454, FAO 589), potassium carbonate (Cornell, daily 1 M K2CO3 to hold pH 7.0) or calcium hydroxide with potassium bicarbonate (Savidov).
- Truth note: [[Truths/pH and Alkalinity/OPG_0002 Aquaponics guidance does not use sodium bicarbonate to raise pH or|OPG_0002]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `medium`
- Status: `accepted`
- Source metadata:
  - Source ID: `srac_454`
  - Section ID: `unknown`
  - Source type: `extension_fact_sheet`
  - Source tier: `tier_1`
  - Citation: SRAC 454; Somerville et al. 2014, FAO Fisheries and Aquaculture Technical Paper 589; Vandam et al. 2017, Horticulturae 3(2):32, https://www.mdpi.com/2311-7524/3/2/32; Savidov 2005 (Alberta greenhouse aquaponics report)
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Tier 1 extension guidance, matched by FAO 589 and two research systems.`
  - confidence_reason: `Two extension sources agree on avoiding sodium; the alternative bases come from single research systems each. The sodium figure is guidance, not a measured plant-damage threshold.`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['srac_454', 'fao_tp_589', 'vandam_2017_horticulturae_3_32', 'savidov_2005_alberta']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics pH buffer and alkalinity.md`
  - cross_check_note: `Overlaps canon PHB_0005 (accepted), which records the same sodium rule inside an alkalinity range; this truth records it as an operating rule and adds the other bases. SRAC 452's RAS rule of 0.17-0.20 kg NaHCO3 per kg feed does not carry over to the plant loop.`
  - approval: `{'approved_by': 'Ajit', 'approved_date_local': '2026-12-03', 'scope': 'Approval Batch 020 A2: accepted as a truth', 'record': 'Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)'}`

## OPG_0003

- Statement: Tilapia guidance links feeding to dissolved oxygen: keep DO above 5 mg/L, feed less when DO is 3 to 5 mg/L and stop feeding at 3 mg/L or lower.
- Truth note: [[Truths/Fish Growth and Feed/OPG_0003 Tilapia guidance links feeding to dissolved oxygen keep DO above 5 mg|OPG_0003]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `low`
- Status: `provisional`
- Provisional reason: `candidate_pending_user_review`
- Source metadata:
  - Source ID: `abd_el_hack_2022_ijb`
  - Section ID: `unknown`
  - Source type: `peer_reviewed_review_citing_extension`
  - Source tier: `tier_3`
  - Citation: Riche & Garling 2003 and DeLong et al. 2009 (SRAC 282), as cited in the Abd El-Hack et al. 2022 tilapia review; read through the review only (see the fish growth report)
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `conditional`
  - source_gate_reason: `The rule is read second-hand through a review (Tier 3 via review); the underlying SRAC 282 is Tier 1.`
  - confidence_reason: `The direction is corroborated by SRAC 282 read directly (chronic DO below 3.5 mg/L cuts growth and conversion) and by satiation trials (intake falls at low DO), but the 3 and 5 mg/L feeding cut-offs themselves were only read through the review.`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['abd_el_hack_2022_ijb', 'srac_282', 'tran_duy_2012_aquac_res']}`
  - research_report: `data/sources/research_reports/markdown/Tilapia growth in cool, low-oxygen and crowded water.md`
  - cross_check_note: `Checked against canon OWQ_0001 (SRAC 282 operating DO 5.0-7.5 mg/L, accepted), OWQ_0002 (intake rises to about 5.5 mg/L in big fish, accepted) and FISH_0013 (intake falls at low DO). Not a claim of fish safety or aeration adequacy.`

## OPG_0004

- Statement: Fish-culture guidance protects fish against nitrite by adding salt to raise chloride relative to nitrite, but the recommended ratio differs in basis: SRAC 452 gives 6-10 parts chloride per part NO2-N in its text and 5-6 in its table, and UF/IFAS gives 6 per NO2- ion with at least 20 mg/L chloride.
- Truth note: [[Truths/Oxygen and Water Quality/OPG_0004 Fish-culture guidance protects fish against nitrite by adding salt to|OPG_0004]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `low`
- Status: `provisional`
- Provisional reason: `candidate_pending_user_review`
- Source metadata:
  - Source ID: `srac_452`
  - Section ID: `unknown`
  - Source type: `extension_fact_sheet`
  - Source tier: `tier_1`
  - Citation: Masser, Rakocy & Losordo 1999, SRAC 452; Francis-Floyd, UF/IFAS VM 86, https://edis.ifas.ufl.edu/publication/VM007/pdf; Yanbo et al. 2006, Fish Physiol. Biochem. 32:49-54
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Tier 1 extension sources, but they disagree with each other on the basis of the ratio.`
  - confidence_reason: `Chloride protection is shown in tilapia (Yanbo 2006), but the dose ratio conflicts between sources and SRAC 452 contradicts itself; salt also adds sodium, which aquaponics guidance keeps below about 50 mg/L (OPG_0002), so the rule may not carry over to a plant loop.`
  - corroboration: `{'status': 'conflicting', 'source_ids': ['srac_452', 'uf_ifas_vm86', 'yanbo_2006_fpb_32_49']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics oxygen and water quality.md`
  - cross_check_note: `Same evidence as candidate OWQ_0027, which already carries the conflict; no new contradiction ticket opened. Conflict with the sodium rule in OPG_0002 is a reasoned caution, not a sourced finding.`

## OPG_0005

- Statement: In hot conditions, lettuce seed should be germinated cool, below about 20-22 C: a heat-sensitive cultivar germinated 96 percent at 20 C but 40 percent at 25 C, and soaking the seed 16 hours at 20 C or priming it 3 days at 15 C let it germinate at 35 C.
- Truth note: [[Truths/Plants and Light/OPG_0005 In hot conditions, lettuce seed should be germinated cool, below|OPG_0005]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `medium`
- Status: `accepted`
- Source metadata:
  - Source ID: `nascimento_2003_sci_agric_60_477`
  - Section ID: `unknown`
  - Source type: `peer_reviewed_journal`
  - Source tier: `tier_1`
  - Citation: Nascimento WM 2003, Scientia Agricola 60(3):477-480; UF/IFAS PROPG Seed dormancy: thermodormancy (2023)
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Tier 1 peer-reviewed trial, matched by a university extension page.`
  - confidence_reason: `One cultivar in one trial, but the extension page gives the same 25 C danger line; cultivars differ in heat sensitivity.`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['nascimento_2003_sci_agric_60_477', 'ufifas_propg_thermodormancy']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics warm water lettuce and temperature logging.md`
  - cross_check_note: `Operating form of canon OWQ_0054 (accepted). Short-term countermeasure in the Warm Water Lettuce Plan (days, near-zero cost).`
  - approval: `{'approved_by': 'Ajit', 'approved_date_local': '2026-12-03', 'scope': 'Approval Batch 020 A5: accepted as a truth', 'record': 'Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)'}`

## OPG_0006

- Statement: For lettuce in a hot season, pick bolting-resistant cultivars: in a North Florida summer NFT greenhouse Rex, Flandria, Frank, Green Butter, Muir and Red Oakleaf gave 80-100 percent marketable heads, while Starfighter gave none in August.
- Truth note: [[Truths/Plants and Light/OPG_0006 For lettuce in a hot season, pick bolting-resistant cultivars in a|OPG_0006]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `low`
- Status: `provisional`
- Provisional reason: `candidate_pending_user_review`
- Source metadata:
  - Source ID: `hochmuth_2017_proc_fshs_130_94`
  - Section ID: `unknown`
  - Source type: `peer_reviewed_proceedings`
  - Source tier: `tier_2`
  - Citation: Hochmuth R et al. 2017, Proc. Fla. State Hort. Soc. 130:94-99
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Tier 2 peer-reviewed proceedings from a university extension team.`
  - confidence_reason: `One site and one summer, with 50 percent shade and a chiller in place; cultivar availability in India and the Netherlands was not checked.`
  - corroboration: `{'status': 'single_source', 'source_ids': ['hochmuth_2017_proc_fshs_130_94']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics warm water lettuce and temperature logging.md`
  - cross_check_note: `Operating form of candidate OWQ_0053. Bolting at 26 C and above is in OWQ_0043 (FAO).`

## OPG_0007

- Statement: In hot, dry open-air NFT, wrapping the pipes in wet jute is a low-cost way to cool the nutrient solution: it lowered solution temperature by up to 5 C, and with a non-electric pot cooler held it at 26-28 C at 30-46 C air.
- Truth note: [[Truths/Energy and Climate/OPG_0007 In hot, dry open-air NFT, wrapping the pipes in wet jute is a|OPG_0007]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `low`
- Status: `provisional`
- Provisional reason: `candidate_pending_user_review`
- Source metadata:
  - Source ID: `nisar_2024_front_plant_sci_1340641`
  - Section ID: `unknown`
  - Source type: `peer_reviewed_journal`
  - Source tier: `tier_1`
  - Citation: Nisar et al. 2024, Frontiers in Plant Science, doi:10.3389/fpls.2024.1340641
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Tier 1 peer-reviewed journal.`
  - confidence_reason: `One study in dry Lahore air; evaporative cooling works less in humid air, and humid Karnataka monsoon months were not tested.`
  - corroboration: `{'status': 'single_source', 'source_ids': ['nisar_2024_front_plant_sci_1340641']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics warm water lettuce and temperature logging.md`
  - cross_check_note: `Operating form of candidate OWQ_0048.`

## OPG_0008

- Statement: Where lettuce roots run warm, cooling the plant water to about 20-24 C is the countermeasure with the strongest evidence (much better growth and fewer plant deaths in Singapore greenhouses); a water chiller for this should reach a coefficient of performance of about 3.5-4.5.
- Truth note: [[Truths/Energy and Climate/OPG_0008 Where lettuce roots run warm, cooling the plant water to about 20-24|OPG_0008]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `medium`
- Status: `accepted`
- Source metadata:
  - Source ID: `choong_2016_front_physiol_7_405`
  - Section ID: `unknown`
  - Source type: `peer_reviewed_journal`
  - Source tier: `tier_1`
  - Citation: Choong et al. 2016, Frontiers in Physiology, doi:10.3389/fphys.2016.00405; Nickerson 2010 and 2011, Global Aquaculture Advocate (chiller COP)
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Tier 1 peer-reviewed for the root temperature; the COP target is Tier 3 trade guidance.`
  - confidence_reason: `Root cooling is corroborated (He, Lee & Dodd 2001); the COP target comes from trade articles and matches one measured converted-AC chiller (COP 4.02). In a coupled loop, cooling all the water also slows the fish (OWQ_0037).`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['choong_2016_front_physiol_7_405', 'he_lee_dodd_2001', 'nickerson_2010_2011_gsa_chillers', 'fatwasauri_2026_jtep_14_162']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics warm water lettuce and temperature logging.md`
  - cross_check_note: `Operating form of canon OWQ_0040 (accepted), OWQ_0050 and OWQ_0056. Daily kWh and cost per kg of chilling are not measured in any source read (gap).`
  - approval: `{'approved_by': 'Ajit', 'approved_date_local': '2026-12-03', 'scope': 'Approval Batch 020 A8: accepted as a truth', 'record': 'Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)'}`

## OPG_0009

- Statement: Extension advice is not to expose basil to temperatures below about 12 C; basil growth was minimal with some cold damage at 11 C.
- Truth note: [[Truths/Plants and Light/OPG_0009 Extension advice is not to expose basil to temperatures below about|OPG_0009]]
- Domain: `operations`
- Type: `guidance`
- Confidence: `low`
- Status: `provisional`
- Provisional reason: `candidate_pending_user_review`
- Source metadata:
  - Source ID: `cafre_hydroponic_leafy_salads_herbs`
  - Section ID: `unknown`
  - Source type: `extension_guide`
  - Source tier: `tier_2`
  - Citation: CAFRE hydroponic leafy salads and herbs; Walters 2016, Greenhouse Grower (Iowa State growth-chamber work)
- Review metadata:
  - reviewed_from: `research reports already in the repo (no new web reads)`
  - source_gate: `trusted`
  - source_gate_reason: `Extension guide (CAFRE) and a trade article by the researcher.`
  - confidence_reason: `Two sources agree, but the growth-chamber study was read only as a trade summary and both refer to air temperature, not water.`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['cafre_hydroponic_leafy_salads_herbs', 'walters_2016_greenhouse_grower_basil']}`
  - research_report: `data/sources/research_reports/markdown/Aquaponics water temperature ranges.md`
  - cross_check_note: `Operating form of candidate OWQ_0045. Relevant to Dutch winter greenhouses and to Bengaluru record lows below 10 C (HEAT_0003).`

## Guidance kept in other files

Guidance found by topic research stays in its topic file. These truths are of type guidance or
design rule, or are April guidance candidates:

- [[Truths/Plants and Light/CROP_0005 UVI authors observed that a higher basil planting density than 8|CROP_0005]] (accepted, `crop_cycle_facts.json`): UVI authors observed that a higher basil planting density than 8 plants/m2 could be used in raft culture, but did not test one.
- [[Truths/Components and Design/CUT_0004 Airlift pumps are more energy-efficient than centrifugal pumps in|CUT_0004]] (provisional, `cost_lever_facts.json`): Airlift pumps are more energy-efficient than centrifugal pumps in low-head recirculating systems and aerate as they lift; USDA-ARS and LSU guidance keeps the static lift back into the tank at no more than 30.5 cm with a submergence-to-lift ratio above 80%.
- [[Truths/pH and Alkalinity/GM_0013 Texas A&M extension guidance states that plants prefer pH below 6.5,|GM_0013]] (accepted, `growing_methods_facts.json`): Texas A&M extension guidance states that plants prefer pH below 6.5, Nile tilapia grow best at pH 7-8 and nitrifiers have their optimum near 7.0-8.0 (inhibited at 6.0), so a system pH of 7 is a compromise; it keeps dissolved CO2 below 20 ppm and says limestone or crushed coral buffers pH against acidification from nitrification.
- [[Truths/Energy and Climate/HEAT_0009 Naturally ventilated polyhouses in India typically have no heating or|HEAT_0009]] (accepted, `heating_climate_facts.json`): Naturally ventilated polyhouses in India typically have no heating or cooling devices; cooling is by opening side film, sprinkling and shade nets (ICAR, Bundelkhand). Fan-pad cooling is an optional item in NABARD's model project.
- [[Truths/pH and Alkalinity/PROV_GUIDE_0001 In many systems, it is necessary to add a base|PROV_GUIDE_0001]] (provisional, `provisional_operational_guidance.json`): In many systems, it is necessary to add a base.
- [[Truths/pH and Alkalinity/PROV_GUIDE_0002 Potassium hydroxide and calcium hydroxide are bases that may be added|PROV_GUIDE_0002]] (provisional, `provisional_operational_guidance.json`): Potassium hydroxide and calcium hydroxide are bases that may be added in many systems.
- [[Truths/Costs and Economics/UE_0007 CBI notes that most herbs are best kept near 0 C but basil is the|UE_0007]] (accepted, `unit_economics_facts.json`): CBI notes that most herbs are best kept near 0 C but basil is the exception and is best kept at about 10 C, and that European local basil supply peaks June to September with imports dominating September to May.

## Related Notes

- [[Home|Home]]
- [[Atomic Truths/Atomic Truths|Atomic Truths]]
- [[Sources/Source Register|Source Register]]
- [[Learnings/Learnings|Learnings]]
- [[Components/Components|Components]]
