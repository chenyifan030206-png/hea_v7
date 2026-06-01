# SHAP Code Pool v1

General, reusable SHAP analysis and plotting for frozen ML surrogate models.
Developed for HEA_v7 manuscript; designed for extensibility to other projects.

## Purpose

- Standardize SHAP computation and visualization for frozen tree-ensemble models.
- Enforce intrinsic-only SHAP display (context/test-condition features excluded from plots).
- Produce publication-quality composite SHAP figures (beeswarm + dependence grid).
- Maintain auditable source traces.

## Applicable scenarios

- Manuscript-ready SHAP figures for Sections 4.3 (Descriptor interpretation).
- SI supplementary SHAP panels.
- Cross-task SHAP comparison.

## Input requirements

1. Frozen scikit-learn Pipeline or tree-ensemble model (`.joblib`).
2. Feature matrix (`X_all_active.parquet` or CSV).
3. Optional: pre-computed SHAP values.
4. Optional: feature label map CSV.

## Output files

- SVG / PDF / high-DPI PNG figures.
- SOURCE_TRACE_MAP.csv.
- Environment log.
- Caption drafts.

## Quick start: HEA_v7 HV-high example

```bash
cd C:\Users\user\Desktop\科研小论文\hea_v7
python -m scripts.shap_code_pool.examples.run_hv_high_example
```

Output goes to `manuscript/figures/shap_code_pool_examples/hv_high/`.

## How to adapt to other models

1. Copy `examples/hea_v7_hv_high_config.yaml` to a new config.
2. Update `project_root`, `task_name`, `model_path`, `X_data_path`.
3. Update `include_groups` / `exclude_groups` if needed.
4. Run with the new config.

## SHAP interpretation boundaries

1. **SHAP = model sensitivity, not causal mechanism proof.**
2. **Context/test-condition features are excluded from display** but remain in frozen models.
3. **No threshold is fabricated.** Any transition line is a descriptive marker from smoothed SHAP slope.
4. **Feature value colormap uses per-feature 2%–98% quantile normalization.**
5. **Density-aware beeswarm, not random jitter.**

## Forbidden actions

- Do NOT retrain frozen mainline models.
- Do NOT run HPO/Optuna.
- Do NOT cherry-pick random seeds for "better-looking" plots.
- Do NOT delete model input features to hide context-feature dominance.
- Do NOT fabricate thresholds, deltas, or trend directions.
- Do NOT present SHAP as physical mechanism proof.
- Do NOT mix context features with alloy-intrinsic descriptors in the same ranking.

## Module index

| Module | Purpose |
|---|---|
| `config.py` | YAML/JSON config loading with defaults |
| `io_utils.py` | File I/O: save figures, read tables, write JSON/CSV |
| `model_utils.py` | Frozen model loading (READ-ONLY) |
| `shap_compute.py` | Tree SHAP computation on frozen models |
| `feature_labels.py` | Raw → manuscript-facing label mapping |
| `feature_filtering.py` | Intrinsic/context group filtering (display only) |
| `plotting_style.py` | Matplotlib rcParams, colormap, axis cleanup |
| `plot_beeswarm_importance.py` | Dual-axis beeswarm + mean |SHAP| fusion |
| `plot_dependence.py` | Dependence mini-panels with trend/median/transition |
| `plot_composite.py` | Full composite figure assembly |
| `reports.py` | Audit report generation |
