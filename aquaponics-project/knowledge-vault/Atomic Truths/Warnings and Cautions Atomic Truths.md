# Warnings and Cautions Atomic Truths

Generated at: `2026-12-03T03:13:53Z`

Source JSON: `data/knowledge/atomic_facts/warnings_and_cautions.json`

Fact count: **3**

## WARN_0001

- Statement: Using earthen ponds can lower the water and nutrient use efficiency of the system.
- Truth note: [[Truths/System Basics/WARN_0001 Using earthen ponds can lower the water and nutrient use efficiency|WARN_0001]]
- Domain: `operations`
- Type: `risk`
- Confidence: `medium`
- Status: `provisional`
- Provisional reason: `candidate_pending_user_review`
- Source metadata:
  - Source ID: `wur_aquaponics_basics`
  - Section ID: `section_001`
  - Source type: `peer_reviewed_article`
  - Source tier: `tier_1`
- Review metadata:
  - reviewed_from_file: `review_wur_aquaponics_basics_20260404T214315Z.json`
  - source_gate: `trusted`
  - source_gate_reason: `trusted_source`
  - confidence_reason: `Tier 1 book chapter, but only one source states it and no second source was found. Moved back to candidate by Ajit on 2026-12-01; confidence lowered from high to medium.`
  - corroboration: `{'status': 'single_source', 'source_ids': []}`
  - source_tier_reason: `Wageningen/Springer open-access aquaponics book chapter; Tier 1 in the Trusted Source Map.`
  - reliability_backfill: `{'date_local': '2026-12-01', 'by': 'Claude (vault audit thread)', 'status': 'accepted_by_user', 'note': 'Tier, confidence reason and corroboration added to a legacy truth on 2026-12-01 and accepted by Ajit in Batch 009.', 'approval': {'approved_by': 'Ajit', 'approved_date_local': '2026-12-01', 'scope': 'backfilled source tier, confidence reason and corroboration accepted as recorded', 'record': 'Approval Batch 009 B2, approved as recommended (project chat 2026-12-01 23:39 Europe/Amsterdam)'}}`
  - status_change: `{'changed_by': 'Ajit', 'date_local': '2026-12-01', 'from_status': 'accepted', 'to_status': 'provisional', 'scope': 'moved from accepted back to candidate: single source (AGENTS.md 6A)', 'record': 'Approval Batch 009 B1, approved as recommended (project chat 2026-12-01 23:39 Europe/Amsterdam)'}`

## WARN_0002

- Statement: The proportion of non-toxic to toxic ammonia increases greatly as pH increases.
- Truth note: [[Truths/Nitrogen Cycle/WARN_0002 The proportion of non-toxic to toxic ammonia increases greatly as pH|WARN_0002]]
- Domain: `water_chemistry`
- Type: `dependency`
- Confidence: `high`
- Status: `accepted`
- Source metadata:
  - Source ID: `nmsu_cr680_water_quality_parameters`
  - Section ID: `ph_section_001`
  - Source type: `university_extension`
  - Source tier: `tier_1`
- Review metadata:
  - reviewed_from_file: `review_nmsu_cr680_water_quality_parameters_20260404T222043Z.json`
  - source_gate: `trusted`
  - source_gate_reason: `trusted_source`
  - confidence_reason: `Tier 1 extension statement of standard ammonia equilibrium chemistry; UF/IFAS FA031 states the same dependence and gives the table.`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['uf_ifas_fa031_ammonia_in_aquatic_systems']}`
  - source_tier_reason: `New Mexico State University extension circular CR-680; Tier 1 (university extension) in the Trusted Source Map.`
  - cross_check_note: `Checked against: UF/IFAS FA031 'Ammonia in Aquatic Systems' (Tier 2 in the Trusted Source Map), https://ask.ifas.ufl.edu/publication/FA031 (read 2026-12-01).`
  - reliability_backfill: `{'date_local': '2026-12-01', 'by': 'Claude (vault audit thread)', 'status': 'accepted_by_user', 'note': 'Tier, confidence reason and corroboration added to a legacy truth on 2026-12-01 and accepted by Ajit in Batch 009.', 'approval': {'approved_by': 'Ajit', 'approved_date_local': '2026-12-01', 'scope': 'backfilled source tier, confidence reason and corroboration accepted as recorded', 'record': 'Approval Batch 009 B2, approved as recommended (project chat 2026-12-01 23:39 Europe/Amsterdam)'}}`

## WARN_0003

- Statement: Warmer water has more toxic NH3 at a given pH than cooler water.
- Truth note: [[Truths/Nitrogen Cycle/WARN_0003 Warmer water has more toxic NH3 at a given pH than cooler water|WARN_0003]]
- Domain: `water_chemistry`
- Type: `dependency`
- Confidence: `high`
- Status: `accepted`
- Source metadata:
  - Source ID: `nmsu_cr680_water_quality_parameters`
  - Section ID: `ph_section_001`
  - Source type: `university_extension`
  - Source tier: `tier_1`
- Review metadata:
  - reviewed_from_file: `review_nmsu_cr680_water_quality_parameters_20260404T222043Z.json`
  - source_gate: `trusted`
  - source_gate_reason: `trusted_source`
  - confidence_reason: `Tier 1 extension statement of standard ammonia equilibrium chemistry; UF/IFAS FA031 states the same dependence and gives the table.`
  - corroboration: `{'status': 'corroborated', 'source_ids': ['uf_ifas_fa031_ammonia_in_aquatic_systems']}`
  - source_tier_reason: `New Mexico State University extension circular CR-680; Tier 1 (university extension) in the Trusted Source Map.`
  - cross_check_note: `Checked against: UF/IFAS FA031 'Ammonia in Aquatic Systems' (Tier 2 in the Trusted Source Map), https://ask.ifas.ufl.edu/publication/FA031 (read 2026-12-01).`
  - reliability_backfill: `{'date_local': '2026-12-01', 'by': 'Claude (vault audit thread)', 'status': 'accepted_by_user', 'note': 'Tier, confidence reason and corroboration added to a legacy truth on 2026-12-01 and accepted by Ajit in Batch 009.', 'approval': {'approved_by': 'Ajit', 'approved_date_local': '2026-12-01', 'scope': 'backfilled source tier, confidence reason and corroboration accepted as recorded', 'record': 'Approval Batch 009 B2, approved as recommended (project chat 2026-12-01 23:39 Europe/Amsterdam)'}}`

## Related Notes

- [[Home|Home]]
- [[Atomic Truths/Atomic Truths|Atomic Truths]]
- [[Sources/Source Register|Source Register]]
- [[Learnings/Learnings|Learnings]]
- [[Components/Components|Components]]
