# SHAP Artifact Audit for Fig. 6 Redesign

## Audit scope

The prototype redesign searched the project for files matching these artifact classes:

- raw feature-level SHAP values: `*shap*.csv`, `*shap*.parquet`, `*shap*.npz`, `*shap*.pkl`, `*shap*.joblib`
- feature-value companions: `*feature_values*.csv`, `*X_*test*.csv`, `*X_*oof*.csv`
- explanation objects: `*explanation*.pkl`

## Files found

Verified manuscript-relevant summary files:

- `reports/shap_group_importance.csv`
- `reports/shap_global_importance.csv`
- `reports/audit/r6_shap_group_consistency_audit.csv`
- `reports/audit/r6_shap_global_consistency_audit.csv`

FeatureOpt-v1 also contains FS5 manifest files whose names include `shap_permutation_consensus`, but these are feature-subset manifests rather than raw SHAP matrices.

## Classification

| Class | Availability | Evidence |
|---|---:|---|
| A. raw feature-level SHAP values | Not found | No per-sample SHAP matrix file was identified. |
| B. matching feature values | Not found for SHAP plotting | No companion feature-value matrix tied to raw SHAP values was identified. |
| C. group/global summary importance | Available | `reports/shap_group_importance.csv` and `reports/shap_global_importance.csv`. |
| D. no SHAP artifact | Not applicable | Summary-level SHAP artifacts are available. |

## Plotting consequence

Current data support only group-level and feature-level summary contribution audits. They do not support beeswarm plots, dependence plots, interaction matrices, heatmaps over instances, or individual force plots.

The redesigned Fig. 6 script therefore generates a supplementary-style descriptor-group contribution audit. It should not be described as a full SHAP analysis figure. A main-text feature-level SHAP visualization requires frozen per-sample SHAP arrays and the corresponding feature-value matrix.
