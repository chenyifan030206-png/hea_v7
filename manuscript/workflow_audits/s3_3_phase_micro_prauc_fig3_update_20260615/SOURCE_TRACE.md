# Source Trace

Project-control files read:
- `manuscript/PROJECT_HANDOFF_LOG.md`
- `manuscript/REPOSITORY_MANAGEMENT.md`
- `manuscript/latex/sections/03_materials_methods.tex`
- `manuscript/latex/figures/fig3/fig3_model_benchmark.tex`

Existing benchmark/audit sources checked:
- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/03_task_best_candidates.csv`
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/04_BENCHMARK_FINAL_MODEL_COMPARISON_TABLE.csv`
- `reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv`
- `reports/feature_optimized_mainline_v2/03_task_best_candidates.csv`
- `reports/feature_optimized_mainline_v2/05_selected_models.csv`
- `manuscript/workflow_audits/fig3_vertical_deconflicted_redraw_20260603/DECONFLICTED_VERTICAL_FIG3_DATA_NO_DUMMY.csv`
- `manuscript/workflow_audits/fig3_vertical_deconflicted_redraw_20260603/plot_fig3_no_dummy.py`

Finding:
- Existing source summaries contained phase-risk micro-PR-AUC for the selected one-vs-rest RF/ET routes, but the complete six-model phase-risk comparator set used by the active Fig.3 phase panel was available only in macro-PR-AUC form.
- Per user instruction, the missing six-model micro-PR-AUC comparator values were computed in this audit without modifying frozen artifacts.

Audit-only computation sources:
- Feature matrix: `data/features/phase_risk_internal/X_all_active.parquet`
- Feature manifest: `data/features/phase_risk_internal/active_feature_manifest.json`
- Label source: `data/releases/phase_risk_internal.csv`
- Feature subset: FS1 Spearman-pruned phase-risk features, tau = 0.975, 148 features.
- Labels: `FCC`, `BCC`, `SS`, `IM`, `B2`, `L12`, `Laves`, `Sigma`, `unknown_phase`.
- Random seeds: `20260509`, `20260510`.
- Cross-validation route: 3-fold KFold OOF predictions.
- Metric: micro-averaged PR-AUC from pooled label-sample decisions.

Generated source tables:
- `PHASE_SIX_MODEL_MICRO_PRAUC_PER_SEED.csv`
- `PHASE_SIX_MODEL_LABEL_PRAUC_PER_SEED.csv`
- `PHASE_SIX_MODEL_MICRO_PRAUC_SUMMARY.csv`
- `PHASE_SIX_MODEL_FEATURES_FS1_T0P975.txt`

Fig.3 rebuild sources:
- First five panels: `manuscript/workflow_audits/fig3_vertical_deconflicted_redraw_20260603/DECONFLICTED_VERTICAL_FIG3_DATA_NO_DUMMY.csv` unchanged.
- Phase-risk panel: `PHASE_SIX_MODEL_MICRO_PRAUC_SUMMARY.csv`.
- Plot template: copied from `plot_fig3_no_dummy.py` and adapted as `rebuild_fig3_phase_micro_prauc.py`.

