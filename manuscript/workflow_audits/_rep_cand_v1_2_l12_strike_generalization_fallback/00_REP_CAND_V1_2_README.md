# REP-CAND v1.2 README

## 任务范围
本目录只记录 REP-CAND v1.1 的定位修订：从“L1_2 optional mechanism only”调整为“L1_2-strike first, experimental generalization fallback”。

## 输入来源
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/03_FINAL_MANUSCRIPT_CANDIDATE_TABLE.csv`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/05_METHODS_3_3_FINAL_LOGIC.md`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/06_RESULTS_4_4_FINAL_LOGIC.md`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/07_CLAIM_BOUNDARY_FOR_REP_MAINLINE.md`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/08_REMAINING_RISKS_AFTER_REPLACEMENT.md`

## 产出性质
- 这是 planning-audit refinement。
- 不写正式 manuscript prose。
- 不生成 figure。
- 不重新计算 REP rank。
- 不修改 frozen ML outputs、candidate artifacts、SHAP artifacts、figures 或 `manuscript/latex/sections/`。

## 核心修订
REP-CAND v1.1 仍作为 manuscript candidate-prioritization mainline。v1.2 将实验叙事优先级调整为：
1. 优先尝试 L1_2-strike：重点关注 CAND_00002、REP_05、REP_04，并可将 REP_01/REP_02 作为 Ti-rich caution 下的算法主候选/近邻候选。
2. 若 L1_2 未被 TEM 证实，则用实际成分、相组成、力学响应和角色分化趋势支撑 REP-CAND 的 experimental generalization / transferability。
