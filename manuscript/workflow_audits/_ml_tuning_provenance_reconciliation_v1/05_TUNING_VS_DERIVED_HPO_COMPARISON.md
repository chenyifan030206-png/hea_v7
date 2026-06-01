# Original v2 tuning vs derived Optuna HPO comparison

## Same tasks
- overlapping tasks: performance_elong_good_cls, performance_hv_high_cls, performance_hv_regression, performance_uts_high_cls, performance_ys_high_cls

## Protocol relationship
- original v2 tuning: branch-local controlled lightweight sweep/proxy from `feature_optimized_mainline_v2`.
- derived Optuna HPO: later audit-only Optuna_TPESampler run under `_ml_hpo_gap_closure_v1`.
- same split/protocol: no. Derived HPO is marked `derived_not_same_protocol`.

## Replacement decision
- derived HPO should replace original tuning: no.
- derived HPO can be SI robustness audit: yes, if labelled as derived audit.
- mainline provenance: original v2 tuning + final innovation seal model composition remain the mainline provenance.

## Derived HPO comparison rows
- performance_hv_regression: metric=R2, baseline=0.8180030907350329, hpo=0.7751457413792285, validity=derived_not_same_protocol
- performance_hv_high_cls: metric=ROC_AUC, baseline=0.9494857248446704, hpo=0.9652262968613774, validity=derived_not_same_protocol
- performance_ys_high_cls: metric=ROC_AUC, baseline=0.8953926035629609, hpo=0.8245489158492514, validity=derived_not_same_protocol
- performance_uts_high_cls: metric=ROC_AUC, baseline=0.8697596321341482, hpo=0.8623617922647527, validity=derived_not_same_protocol
- performance_elong_good_cls: metric=ROC_AUC, baseline=0.8706802493399846, hpo=0.7915542211835349, validity=derived_not_same_protocol
