# REP-CAND v1.1 mainline-readiness package

本包基于 REP-CAND v1 输出创建，不重跑模型、不重跑 candidate screening、不修改任何主线 artifact。

## 输入
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/12_REP_CAND_SHORTLIST.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv`
- `reports/derived_shap_for_manuscript_v1/PHYSICS_SANITY_AUDIT.md`
- `configs/candidate_space.yaml`
- `configs/candidate_scoring.yaml`

## 输出功能
- 给 REP shortlist 和 CAND_00002 添加 chemistry / L1_2-readiness 审阅标签。
- 固化 manuscript candidate display order。
- 将旧 final innovation seal 定位为 benefit-forward comparator，而不是当前 manuscript candidate-prioritization mainline。
