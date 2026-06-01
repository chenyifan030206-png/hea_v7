# Remaining formula gaps

- `candidate_scoring.yaml` 与 v2 refreeze hard-coded formula 权重不一致；需要主规划助手决定 Methods 3.3 是否引用 YAML，或只引用 build script/artifact columns。
- `candidate_space.yaml` 中 dilution substrate 为 AlSi10Mg；当前用户主线为 316L validation route。该 legacy substrate lineage 需要明确隔离。
- final seal build script 未保存 explicit YAML provenance/hash；只能通过脚本和上游 artifacts 追踪。
- `total_risk_gated_score_v2` candidate-level row 是 worst dilution score，不能从 same row 的 d0 driver columns 直接复现。
- `uncertainty_warning_v2` 为 `unavailable_single_model`，没有进入 numeric final score。
