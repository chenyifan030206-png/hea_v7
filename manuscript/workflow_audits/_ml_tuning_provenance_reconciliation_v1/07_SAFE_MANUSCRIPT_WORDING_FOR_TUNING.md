# Safe manuscript wording for tuning

## Allowed wording
- task-wise benchmark
- feature-optimized task models
- branch-local controlled tuning
- derived HPO robustness audit
- selected model-feature configurations

## Forbidden wording
- exhaustive global hyperparameter optimization
- globally optimal model
- HPO proves coating performance
- tuning changed CAND ranking
- derived HPO refroze mainline
- candidate ranking used for model tuning

## 中文安全表达
- 本研究在 feature-optimized mainline v2 中记录了任务级模型-特征组合的 benchmark 与 branch-local controlled tuning evidence。
- 最终封板采用 selected model-feature configurations；由于当前 artifact 未保存完整逐项超参数，正文不应写成 exhaustive HPO。
- 派生 Optuna HPO 只能作为 robustness/SI audit，不能替代 frozen mainline，也不能改变 CAND 排名。
