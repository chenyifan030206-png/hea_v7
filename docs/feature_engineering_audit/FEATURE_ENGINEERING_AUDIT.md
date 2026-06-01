# Feature Engineering Audit — HEA_v7

**Date:** 2026-05-27
**Scope:** Read-only audit of all feature identifiers, descriptor groups, construction logic, and feature selection methods.
**Protected files:** Not modified.

## 1. Audit Summary

| Item | Status |
|---|---|
| Total active features per task | 180 (HV-reg/HV-high tasks), 179 (phase-risk); 186 original, 6 inactive |
| Descriptor groups | 5 confirmed (composition, physical_descriptor, active_thermo, mechanism_proxy, context) |
| Feature selection methods | 8 confirmed (FS0–FS7) |
| Frozen subset feature counts | 50/120/135/137/62/148 — all verified |
| S3.2 current wording | Mostly SUPPORTED; 2 claims need rephrasing |

## 2. Descriptor Groups — Verified

### 2.1 Composition (50 features)
- **Construction:** `at_{Element}` columns parsed from alloy composition records. Includes ~50 elements, not just Fe-Co-Ni-Cr-Al-Ti. Values are atomic fractions in [0, 1].
- **Source:** `data/features/{task}/X_all_active.parquet`
- **Missing handling:** Elements not present in a given alloy are implicitly zero in the feature table.
- **Feature_group() rule:** `name.startswith("at_") or name.startswith("at_frac_")`

### 2.2 Physical Descriptors (~113 features)
- **Construction:** Weighted statistics (mean, std, range, max, min) of elemental properties across alloy composition, plus composition-derived statistics (Herfindahl index, equiatomicity score, etc.).
- **Examples:** `metallic_radius_weighted_mean`, `shear_modulus_GPa_weighted_std`, `atomic_size_mismatch_delta`, `valence_electrons_weighted_mean`, `VEC`, `melting_point_K_weighted_std`, `n_elements`, `max_fraction`
- **Elemental property sources:** Elemental property tables (atomic radius, VEC, shear modulus, bulk modulus, electronegativity, density, melting point, specific heat, metallic radius, etc.). The weighted statistics are computed per-alloy from composition fractions.
- **Feature_group() rule:** default (not caught by other groups)

### 2.3 Active Thermo (5 features)
- **Construction:** Configurational entropy (R and J/mol·K units), ideal configurational entropy, omega parameter.
- **Examples:** `composition_entropy_R_units`, `ideal_configurational_entropy_R_units`, `omega_missing_flag`
- **Note:** `omega_missing_flag` is technically a missing-data indicator, not a thermodynamic quantity, but is classified under active_thermo.
- **Feature_group() rule:** keyword match on `entropy`, `omega`, `enthalpy`, `thermo`

### 2.4 Mechanism Proxy (6 features)
- **Construction:** Heuristic rules based on composition ratios and phase stabilizer tendencies.
- **Examples:** `Al_over_Ti_safe`, `Ni_over_AlTi_safe`, `BCC_B2_stabilizer_sum`, `L12_readiness_heuristic`, `B2_risk_heuristic`, `Laves_risk_heuristic`
- **IMPORTANT:** These are **proxy/heuristic** features — not confirmed phase predictions. They indicate tendency based on composition rules, not direct phase fraction evidence.
- **Feature_group() rule:** keyword match on `l12`, `b2`, `laves`, `sigma`, `feconicralti`, `al_over_ti`, `ni_over`

### 2.5 Context (6 features)
- **Construction:** Literature metadata from the source records.
- **Examples:** `proc_CAST`, `proc_ANNEAL`, `test_temperature_C`, `is_room_temperature_test`, `is_high_temperature_test`, `test_temperature_missing_flag`
- **Leakage risk:** These are metadata, not alloy-intrinsic. SHAP audit confirmed context features dominate top rankings for YS-high, UTS-high, and EL-good tasks.
- **Feature_group() rule:** keyword match on `processing`, `process`, `temperature`, `cast`, `anneal`, `route`

## 3. Feature Selection Methods — Verified

| Method | Implementation | Function |
|---|---|---|
| FS0_active_current | All active features, no filtering | `static_feature_subsets()` |
| FS1_correlation_pruned | Spearman correlation pruning at t=0.90, 0.95, 0.975, 0.99 | `corr_prune()` |
| FS2_l1_stable_fold_local | Fold-local L1 regularization (in-pipeline, not static) | Not in static_subsets |
| FS3_rfecv_tree_budget | Recursive tree-importance halving to ~55% original | `rfecv_budget_subset()` |
| FS4_ga_multiobjective_pilot | Seeded random masks + group-coverage penalty + tree-importance evaluation | `ga_pilot_subset()` |
| FS5_shap_permutation_consensus | Top-N by ExtraTrees importance (N=50, 80, 120) | `top_importance_subset()` |
| FS6_group_ablation_minimal | Keep only composition + physical + mechanism_proxy + active_thermo groups | `group_subset()` |
| FS7_hybrid_consensus | Features with ≥2 votes from FS1/FS3/FS4/FS5/FS6 + group coverage | `hybrid_subset()` |

**Key details:**
- Correlation pruning uses **Spearman** rank correlation (line 173).
- Importance ranking uses **ExtraTrees** feature_importances_ (n_estimators=80 for binary/regression, 60 for multilabel).
- All selection is task-specific and label-aware.
- Selection is done on development input; final evaluation uses OOF CV to avoid leakage.

## 4. Frozen Subset Verification

| Task | Method | Count | File |
|---|---|---|---|
| HV regression | FS5 (top 50) | 50 | `05_selected_feature_subsets.csv` / `02_final_model_composition.csv` |
| HV-high | FS5 (top 120) | 120 | same |
| YS-high | FS1 (t=0.95) | 135 | same |
| UTS-high | FS1 (t=0.95) | 137 | same |
| EL-good | FS4 (GA pilot) | 62 | same |
| phase-risk | FS1 (t=0.975) | 148 | same |

All counts verified against `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv` and `reports/feature_optimized_mainline_v2/05_selected_feature_subsets.csv`.

## 5. Leakage Control

- Feature selection is branch-local and label-aware.
- Track B (OOD/calibration) is NOT used as a ranking objective for feature selection.
- Candidate identities are NOT used for feature selection.
- The `02_leakage_checks.csv` documents leakage-safe protocol.

## 6. Risk Points

1. **Context features dominate SHAP for YS/UTS/EL tasks** — already audited in SHAP interpretation protocol. S3.2 should note that context features are included in modeling but treated cautiously in interpretation.
2. **Phase-risk feature count (148) is close to the baseline pool (179)** — the correlation pruning threshold t=0.975 retains most features. The sealed metric (0.8585) is substantially higher than the v2 metric (0.7074), suggesting the v2 branch may not be optimal for phase-risk.
3. **omega_missing_flag classified as active_thermo** — actually a missing-data indicator, but its group classification is cosmetic only (does not affect modeling).
