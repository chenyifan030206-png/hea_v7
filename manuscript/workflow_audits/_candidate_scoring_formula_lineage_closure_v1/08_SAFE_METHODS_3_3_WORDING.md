# Safe Methods 3.3 wording

## 可写 formula-level 的部分
- final seal 层：`final_innovation_score = total_risk_gated_score_v2 + 0.02 novelty bonus for new_CAND_candidate`。
- v2 refreeze per-dilution 层：`total_risk_gated_score_v2 = benefit_score_v2 - 0.35 phase_risk_penalty_v2 - 0.20 ood_penalty_v2`。
- v2 benefit 层：按 HV regression、HV-high、YS-high、UTS-high、EL-good 的 hard-coded weights 组合。
- v2 phase-risk 层：B2/Laves/Sigma hard-coded weights 组合。

## 只能 column-level 保守写的部分
- `configs/candidate_scoring.yaml` 与 final seal artifacts 的关系：不能写成 final seal script 直接读取该 YAML。
- `configs/candidate_space.yaml` 与 final seal artifacts 的关系：不能写成 final seal script 直接读取该 YAML；只能写候选 grid/dilution grid 的上游 lineage。
- AlSi10Mg dilution lineage 与当前 316L route：不能混写为当前 316L coating validation formula。

## 禁止写法
- global optimum / optimum alloy / best alloy。
- CAND ranking proves coating performance。
- nominal composition equals actual coating composition。
- phase fraction prediction。
- 当前 316L validation route 已由 AlSi10Mg dilution config 支撑。
