# S4.3 Fig.7 SHAP Method and Claim Boundary Report
## 2026-06-10

### 1. SHAP computation scope

SHAP values were computed **read-only** from frozen surrogate models and frozen feature tables. No model was retrained, no feature subset was changed, and no candidate prediction was regenerated for this report.

- Frozen models loaded from: `models/feature_optimized_mainline_v2_refreeze_completion/`
- Feature tables loaded from: frozen active-descriptor releases under `data/features/`
- SHAP explainer: `shap.TreeExplainer` (exact, not approximated)
- Computation script: `scripts/generate_shap_formal_final.py` (final v4)
- Computation environment: isolated venv `.venv_hea_umap_py310` (numpy 1.26.4, numba 0.59.1)

### 2. SHAP interpretation boundary

**SHAP is model attribution, not causal proof.** The SHAP values reported here describe how the frozen surrogate models weight input descriptors to reach predictions. They do NOT establish causal relationships between composition features and material properties.

For all task lines:
- SHAP direction (positive/negative) refers to model output: higher SHAP → pushes model prediction higher (for regression) or toward the positive class (for binary classifiers).
- For binary classifiers (HV-high, YS-high, UTS-high, EL-good), the positive class is defined as: label = 1 (exceeds the task threshold).
- For HV regression, SHAP is in units of predicted HV.
- For phase-risk, each of the 9 ovr estimators has its own positive class; the global panel aggregates SHAP magnitudes across estimators.

### 3. Phase-risk multilabel aggregation

The phase-risk task uses `MultiOutputClassifier(RandomForestClassifier)` with 9 binary ovr estimators (one per phase label: FCC, BCC, SS, IM, B2, L1_2, Laves, Sigma, unknown_phase).

- **Global panel (Fig.7f):** SHAP values are aggregated across all 9 estimators by taking the mean of absolute SHAP values per feature. Feature ranking represents average contribution magnitude across the full multilabel response.
- **Label-wise top-10 table (S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv):** Per-label SHAP rankings are computed from each individual ovr estimator. These reveal label-specific descriptor attribution patterns (e.g., FCC labels are dominated by VEC and atomic radius; B2 labels are dominated by Ni×Al and Al content).
- The phase-risk SHAP is interpreted as **phase-compatibility screening signal** — it identifies which descriptors the model uses to discriminate among phase labels, NOT which features cause phase formation.

### 4. Feature display label audit

All feature display labels were cross-checked against `final_display_feature_table.csv` (formal final v4). No duplicate display labels exist. The `FINAL_DISPLAY_NAME_MAP` in `scripts/generate_shap_formal_final.py` provides the canonical raw→display mapping.

Features excluded from Fig.7 panels due to forbidden-token policy (e.g., heuristics used only as internal audit features, not manuscript-facing): documented in `s4_3_shap_formal_final_v4_20260609/excluded_feature_table.csv`.

### 5. Dependence plot features

Dependence features (4 per task × 6 tasks = 24 features) were selected from priority lists with QC criteria:
- n_points ≥ 80
- unique_x ≥ 20
- dominant_level_fraction ≤ 0.30 (for categorical features)
- Features were hardcoded per task via `FIXED_DEP_FEATURES` dictionary (no auto-selection).

### 6. Protected artifacts confirmation

The following were NOT modified during SHAP computation or this source package assembly:

- Frozen model pipelines (6 joblib files)
- Feature selection outputs (6 feature subsets)
- Candidate predictions (75,885 candidates × 6 tasks)
- T1-T5 evidence scores
- Pareto rank assignments
- Reference profile scalarization
- Validation composition (VC) selections
- Experimental data
- SHAP was computed from snapshots of frozen model `.predict()` and `shap.TreeExplainer` — no `.fit()` call was made.

### 7. Source data provenance

| Data | Source |
|---|---|
| HV regression SHAP | `fig6_hv_reg_v2_20260609/hv_reg_intrinsic_shap_ranking_used_for_figure.csv` |
| HV-high SHAP | `s4_3_shap_completion_20260608/shap_summary_HV_high.csv` |
| YS-high SHAP | `s4_3_shap_completion_20260608/shap_summary_YS_high.csv` |
| UTS-high SHAP | `s4_3_shap_completion_20260608/shap_summary_UTS_high.csv` |
| EL-good SHAP | `s4_3_shap_completion_20260608/shap_summary_EL_good.csv` |
| phase-risk SHAP (global) | `s4_3_shap_completion_20260608/shap_summary_phase_risk.csv` |
| phase-risk SHAP (label-wise) | `s4_3_shap_completion_20260608/phase_risk_labelwise_shap_top10.csv` |
| Dependence features | `s4_3_shap_formal_final_v4_20260609/final_dependence_feature_table.csv` |
| Display name map | `s4_3_shap_formal_final_v4_20260609/display_name_map.csv` |
| Excluded features | `s4_3_shap_formal_final_v4_20260609/excluded_feature_table.csv` |

### Status: SHAP SOURCE PACKAGE COMPLETE
