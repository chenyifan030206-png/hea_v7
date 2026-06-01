# Results 4.4 Revised Logic

## 结果功能
Results 4.4 展示 REP-CAND 如何给出 role-defined validation-priority candidate set，并明确该 set 的双路径实验解释：
1. L1_2-strike first；
2. experimental generalization fallback。

## 推荐展示顺序
1. 先展示 REP-CAND v1.1 / v1.2 作为当前 candidate-prioritization mainline。
2. 说明候选角色不是单一分数排名，而是由 evidence-role、Pareto/profile/consensus 和 chemistry readiness 共同定义。
3. 将 `CAND_00002`、`REP_05`、`REP_04`作为 L1_2-strike priority candidates。
4. 将 `REP_01`作为 algorithmic primary / generalization anchor，并保留 Ti-rich / Cr-boundary caution。
5. 将 `REP_02`作为 near-neighbor robustness。
6. 将 `REP_03`作为 ductility-safe generalization fallback。
7. 将 `REP_06`作为 SI center reference。

## 双 outcome 包装
如果 TEM/SAED/HRTEM/STEM-EDS 证实 L1_2-related precipitates：
- 结果可以围绕 L1_2-strike success 展开，但仍需连接 actual composition、XRD phase constitution 和 mechanical response。

如果未证实 L1_2：
- 结果不能写失败终局；
- 应转为检验 REP-CAND 是否能产生 role-consistent experimental trends，包括实际成分转移、相组成、硬度/力学响应和 OOD/extrapolative validation closure。

## 结果边界
Results 4.4 本身仍不能提前写实验验证结论。L1_2 证据属于后续 Results 4.7；actual composition 和 phase constitution 属于 Results 4.5；mechanical response 属于 Results 4.6。
