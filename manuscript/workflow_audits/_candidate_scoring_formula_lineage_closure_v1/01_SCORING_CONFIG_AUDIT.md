# Scoring config audit

- 文件存在：`configs/candidate_scoring.yaml`。
- final seal build script 直接读取该 YAML：no。
- v2 refreeze build script 直接读取该 YAML：no。
- `src/hea_v7/candidate_scoring.py` 读取该 YAML：yes。

## YAML 中显式权重/门控
| config_section | component | weight_or_value | source_path | used_directly_by_final_script | used_directly_by_v2_refreeze_script | notes |
| --- | --- | --- | --- | --- | --- | --- |
| property_score_components | hv_regression_score | 0.30 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| property_score_components | hv_high_probability | 0.20 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| property_score_components | ys_high_probability | 0.12 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| property_score_components | uts_high_probability | 0.08 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| property_score_components | elong_good_probability | 0.10 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| risk_penalty_components | phase_risk_penalty | 0.15 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| risk_penalty_components | ood_penalty | 0.20 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| risk_penalty_components | uncertainty_penalty | 0.15 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| risk_penalty_components | dilution_instability_penalty | 0.20 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。 |
| ood_penalty_levels | in_domain | 0.0 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| ood_penalty_levels | near_domain | 0.25 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| ood_penalty_levels | out_of_domain | 0.65 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| ood_penalty_levels | extreme_ood | 1.0 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| phase_risk_components | B2_present | 0.35 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| phase_risk_components | Laves_or_sigma_present | 0.35 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| phase_risk_components | Sigma_present | 0.20 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| phase_risk_components | IM_present | 0.10 | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| required_gates | extreme_ood | fail | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| required_gates | extreme_uncertainty | fail | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| required_gates | extreme_B2_Laves_Sigma_risk | fail | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |
| required_gates | dilution_instability_extreme | fail | configs/candidate_scoring.yaml | no | no | YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。 |

## lineage 判断
该 YAML 是正式候选 scoring module 的配置来源，但 final innovation seal candidate artifacts 的直接生成路径是：`build_final_innovation_seal.py` -> `03_v2_candidate_ranking.csv` -> `final_innovation_score`。v2 refreeze build script 内的 `benefit_score_v2`、`phase_risk_penalty_v2`、`total_risk_gated_score_v2` 为硬编码公式，权重与 YAML 不完全一致。
