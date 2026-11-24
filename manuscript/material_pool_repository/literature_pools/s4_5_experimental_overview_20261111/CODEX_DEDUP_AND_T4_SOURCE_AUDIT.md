# 前文去重与 T4 冻结评分溯源

日期：2026-11-11。范围：独立研究材料，不修改正式文字、BibTeX、配置、冻结数据；未导入或运行模型/候选生成器。

## 1. 最终 T4 的真实计算链

只读定位到以下连续来源：

1. `outputs/feature_optimized_mainline_v2_refreeze_completion/build_refreeze_completion.py:167-175`：`phase_risk_penalty_v2 = 0.45*p(B2) + 0.35*p(Laves) + 0.20*p(Sigma)`。三项是冻结多标签模型的输出概率；不是实验相分数。此处 **没有 BCC、FCC、IM 或 L12 项**。
2. 同文件179–198行：每个候选从 `dilution_level==0` 的记录取上述相风险；若没有零稀释记录才取组内首行。候选的最坏情景 OOD/总分另有来源，不能把它们混作风险概率的来源。
3. `outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py:178-186`：复制已有 v2 候选表，保留相风险列；本次没有运行该脚本。
4. `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py:249`：`O4_phase_safety = robust_percentile_low(phase_risk_penalty_v2)`。
5. 同目录 `rep_cand_utils.py:9-15`：`robust_percentile_low(x) = 1 - x.rank(method="average", pct=True)`。因此 **T4 是 75,885 个名义候选中风险的反向百分位得分，使用平均秩处理并列；不是 1-风险概率，也不是 FCC 概率**。

已有发布文件的只读算术一致性检查见 `CODEX_T4_NUMERICAL_IDENTITY_CHECK.json`：531,195条候选-稀释记录中风险公式最大差约9.97e-17，零稀释风险复制及最终75,885条T4一致性检查均在浮点舍入精度内。这里仅检验既有列的恒等关系，没有产生、覆盖或发布任何新预测、得分、候选排序。

## 2. A–D 对应

| 样件 | 冻结候选 | p(B2) | p(Laves)/p(Sigma) | 原始加权风险 | 最终 T4 |
|---|---|---:|---:|---:|---:|
| A | CAND_28842 | 0 | 0/0 | 0 | 0.9786716742 |
| B | CAND_46825 | 0 | 0/0 | 0 | 0.9786716742 |
| C | CAND_41073 | 0 | 0/0 | 0 | 0.9786716742 |
| D | CAND_13154 | 0.0037187629 | 0/0 | 0.0016734433 | 0.9329182315 |

A/B/C 的0.979来自零风险预测值的平均并列秩，不代表97.9% FCC；D的0.933同样不代表6.7%风险相。风险列为零也不能当作模型已证明相不存在。

## 3. 必须分开的四种权重/阈值

- 冻结相风险内部系数：B2/Laves/Sigma = 0.45/0.35/0.20。
- 旧 `configs/candidate_scoring.yaml`：外部风险惩罚0.15及内部B2=.35、Laves_or_sigma=.35、Sigma=.20、IM=.10属于另一配置定义，**未被上述最终T4生成链采用**。
- v2总分中相风险外部扣减系数0.35、风险报警阈值0.35也不是T4的权重。
- 五种 reference profiles 中 O4/T4 权重分别为0.18、0.16、0.18、0.32、0.16（balanced/high-strength/ductility-safe/phase-safe/boundary）。它们用于后续偏好排序，不是相风险标签权重。

没有找到可支持“T4权重0.90”的最终源码。外部论文提供相选择策略的条件性依据，**不能替项目推导、校准或证明上述经验系数的最优性**。

## 4. PPT 与本节论点的实质冲突

PPT第5页“因此本文将bcc和b2标注为高风险相”与最终公式不符。保留研究目标中对竞争相和塑性稳定性的关注，但未来写作不得把BCC列为实际已扣分的风险标签。建议审核句为：

> 相兼容性筛选综合了 B2、Laves 和 Sigma 相关的模型风险响应；其高分候选的实验相结构仍需由衍射和组织证据核对。

这是审阅用单句，不写入正式稿。不能用本轮文献去追认一个源代码不存在的BCC权重。

## 5. DOI/key 双重去重结果

见 `CODEX_DUPLICATION_AUDIT.csv` 和 `CODEX_PRIOR_CITATION_OCCURRENCES.csv`，扫描本地最新Introduction、S2、Methods及Results至4.4，不采用研究分支的旧正文：

- Gerdt（10.1007/s11666-024-01902-4）已在Introduction引用1次。若复用，只用于其**局部压入/宏观拉伸**的不同证据角色，不重复泛泛介绍同一Al/Ti例子。
- Kaspar（10.1007/s44210-023-00023-x）已在Introduction引用1次；优先保留为来源背景，不再重复其通用Al/Ti相选择论述。
- Feng（10.1038/s41467-021-23689-6）已在4.3引用2次；本轮作为反例与边界审核，不再复制原机制段落。
- 初池其他4篇与新增6篇的DOI未出现在当前正式Bib及4.5之前引用中；“新”只指该范围，不宣称从未进入其他历史研究池。
- 七篇初池的Li2025标签需要更正为 **Yang2025（第一作者Wei Yang）**；未删除原始初池，新的核验CSV为本轮权威记录。
- Liang论文DOI含2025但卷231期刊年为2026；Gerdt为2024在线、2025卷期。不得仅根据DOI或上传时间选择引用年份。

## 6. 不修改主稿的记录策略

CODEX_CONTINUE明确限定所有新增结果只写本文献池，故本次不改PROJECT_HANDOFF_LOG；本池 `CODEX_HANDOFF_NOTE.md` 留下可供下轮引用的记录。正式文稿的章节截断、Fig9包装/图注同步属于下一次作者批准的集成任务。
