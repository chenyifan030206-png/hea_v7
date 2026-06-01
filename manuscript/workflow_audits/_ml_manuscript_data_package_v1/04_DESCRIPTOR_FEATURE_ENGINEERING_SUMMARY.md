# Descriptor / feature engineering 事实摘要

## 已找到源文件
- `data/features/performance_elong_good_cls/feature_activation_manifest.csv`
- `data/features/performance_hv_high_cls/feature_activation_manifest.csv`
- `data/features/performance_hv_regression/feature_activation_manifest.csv`
- `data/features/performance_uts_high_cls/feature_activation_manifest.csv`
- `data/features/performance_ys_high_cls/feature_activation_manifest.csv`
- `data/features/phase_risk_internal/feature_activation_manifest.csv`
- `reports/feature_activation_summary.md`
- `reports/feature_manifest_summary.csv`
- `reports/feature_quality_audit.md`

## feature_manifest_summary.csv 行数
- 行数：6

## feature_manifest_summary.csv 列
- columns: task, row_count, x_all_feature_count, feature_sets, source_release_freeze_name

## feature_activation_summary.md 摘录
# Feature activation summary

Feature activation by task:
- performance_hv_regression: original=186, active=180, inactive=6, thermo_deferred=6, path=`C:/Users/user/Desktop/科研小论文/hea_v7/data/features/performance_hv_regression/X_all_active.parquet`
- performance_hv_high_cls: original=186, active=180, inactive=6, thermo_deferred=6, path=`C:/Users/user/Desktop/科研小论文/hea_v7/data/features/performance_hv_high_cls/X_all_active.parquet`
- performance_ys_high_cls: original=186, active=180, inactive=6, thermo_deferred=6, path=`C:/Users/user/Desktop/科研小论文/hea_v7/data/features/performance_ys_high_cls/X_all_active.parquet`
- performance_uts_high_cls: original=186, active=180, inactive=6, thermo_deferred=6, path=`C:/Users/user/Desktop/科研小论文/hea_v7/data/features/performance_uts_high_cls/X_all_active.parquet`
- performance_elong_good_cls: original=186, active=180, inactive=6, thermo_deferred=6, path=`C:/Users/user/Desktop/科研小论文/hea_v7/data/features/performance_elong_good_cls/X_all_active.parquet`
- phase_risk_internal: original=186, active=179, inactive=7, thermo_deferred=6, path=`C:/Users/user/Desktop/科研小论文/hea_v7/data/features/phase_risk_internal/X_all_active.parquet`

- High-correlation features remain active.
- Constant features remain active unless all-NaN, nonnumeric, forbidden, infinite, or thermo-deferred.
- Archived feature banks are preserved.


## feature_quality_audit.md 摘录
# Feature quality audit

- Feature tables audited: 36
- Forbidden columns found: 0
- Target leakage-like names found: 0
- Infinite values found: 0
- All-NaN column occurrences: 74
- High-missingness column occurrences (>80%): 74
- High absolute correlation pairs > 0.995: 157
- High-correlation features are reported but not removed.
- No fitted imputation, scaling, feature selection, model fitting, or prediction generation is performed.
