# HPO gap closure README

## 目的
对现有 feature-optimized ML tasks 做受控派生 HPO 审计，补充 missing hyperparameter evidence 和 robustness evidence。

## 边界
- derived audit only; not mainline rerun.
- no candidate screening; no CAND ranking change.
- no model objects saved as final models.
- outputs only under `_ml_hpo_gap_closure_v1` and `reports/derived_ml_hpo_v1`.

## Tuned tasks
- performance_hv_regression
- performance_hv_high_cls
- performance_ys_high_cls
- performance_uts_high_cls
- performance_elong_good_cls

## Skipped tasks
- phase_risk_internal: skip: multilabel/phase internal target not handled in this controlled HPO script;
