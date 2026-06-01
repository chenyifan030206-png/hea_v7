# Experimental Validation Route From Framework / Workflow Files

- framework document found: `manuscript/latex/framework.doc` -> found; size=1109504; modified=2026-05-13T14:45:33
- framework document text extraction: not used as verified text source in this run.

## 实验路线事实（来自 reports / configs）
- `reports/final_review/experiment_execution_summary_for_report.md`: S8/S8.1 provide traceable recipes, single-track plan, dilution measurement, characterization plan, and importable return templates.
- `reports/s8_experiment_planning_summary.md`: single-track experiment count: 21; no new model training; no new candidate generation; candidate selection remains computational screening.
- `reports/single_track_experiment_plan.md`: Stage 1 screens C0 over 1400/1600/1800 W and 400/600/800 mm/min; Stage 2 applies best two C0 settings to C1, C3, C2 with two repeats; powder feed placeholder 8 g/min; spot size lab_default_required.
- `reports/single_track_experiment_matrix.csv`: rows=21; columns=experiment_id, stage, candidate_role, candidate_id, Fe_at, Co_at, Ni_at, Cr_at, Al_at, Ti_at, laser_power_W, scan_speed_mm_min, powder_feed_rate_g_min, shielding_gas, spot_size_mm, preheat, repeat_id, purpose, priority, notes.
- `reports/powder_batch_recipe_100g.csv`: rows=5; columns=role, candidate_id, batch_size_g, Fe_g, Fe_g_rounded_0p001, Co_g, Co_g_rounded_0p001, Ni_g, Ni_g_rounded_0p001, Cr_g, Cr_g_rounded_0p001, Al_g, Al_g_rounded_0p001, Ti_g, Ti_g_rounded_0p001, total_g, total_g_rounded, rounding_error_g, rounding_warning, weighing_order, notes.
- `reports/powder_weighing_instruction.md`: nominal pure elemental powders assumed; real powder purity, oxygen content, and particle-size distribution must be checked experimentally; nominal powder composition is not final coating composition because AlSi10Mg dilution occurs.
- `reports/al-si10mg_dilution_measurement_plan.md`: expected dilution d = 0, 0.03, 0.05, 0.10, 0.20; use EDS/EPMA line scans or area scans; measure Fe/Co/Ni/Cr/Al/Ti/Si/Mg; use Si/Mg as substrate tracers where possible.
- `reports/characterization_test_matrix.md`: Visual/stereomicroscope, OM/SEM, EDS/EPMA, XRD, HV, EBSD, TEM/SAED/HRTEM/STEM-EDS/APT listed; Wear/corrosion optional future performance; Nanoindentation optional and not bulk HV replacement.

## current/legacy mismatch
- 实验路线文件使用 C0/C1/C3/C2/R1 或 VA/VB IDs；当前 ML final innovation mainline uses CAND_00006, CAND_06220, CAND_00595, CAND_12941, CAND_00002.
- 因此实验路线事实可作为 legacy workflow evidence / route template，不可直接当作当前 CAND 已执行实验。