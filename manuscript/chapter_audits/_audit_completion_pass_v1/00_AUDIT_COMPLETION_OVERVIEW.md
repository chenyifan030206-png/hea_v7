# 审计完成收口总览 v1

## 完成内容

- 标准化 Chapter 1 Introduction、Chapter 2 framework、Methods 3.1、Methods 3.2 四个既有 audit pack。
- 为每个章节/小节补齐写作数据包、快速状态摘要和开放缺口表。
- 建立跨章节状态矩阵、数据到章节映射、图表依赖矩阵、citation gap register、global claim-boundary register、用户决策清单和写作前 checklist。
- 纳入 `PHYSICS_SANITY_AUDIT.md`：该文件只支持后续 Results 4.3 规划，不进入 Methods 3.2 正文解释。

## 标准化章节

- CH01 Introduction：YELLOW。
- CH02 Multi-objective collaborative screening framework：YELLOW。
- CH03.1 Data foundation and task-role design：YELLOW。
- CH03.2 Feature-optimized multi-task ML implementation：YELLOW。

## 关键剩余缺口

- Fig. 1 final artwork/caption/location 未封板。
- Table 1 是否进主文、是否复用为 Methods 3.1 task-role table 未封板。
- Fig. 3 是否进主文或 SI 未封板。
- 段落级 citation map 缺失，尤其 Introduction / Section 2。
- direct FeCoNiCrAlTi / L1_2 references 仍为 TODO，不能写系统特异 L1_2 证明。
- 3.1 的 release statistics、thresholds、positive ratios、duplicate QA、phase-label QA 应进入 SI 或 Results 4.1，不应挤入 Methods 主文。
- 3.2 的 selected features、hyperparameters、model families、OOF paths、SHAP provenance 需要 SI 细表。

## 是否可以开始写作

- 可开始：中文骨架写作。四个章节/小节均可进入 skeleton-level Chinese drafting。
- 暂不建议：完整中文底稿。除非先确认 Fig. 1、Table 1/Fig. 3 位置、citation map 和 3.1/3.2 SI 计划。
- 禁止：正式英文 prose、Results 数值段落、实验验证结论、CAND optimum alloy claim。

## 必须先解决

1. 用户或主规划助手确认 Fig. 1 最终图文。
2. 用户确认 Table 1 主文/SI，以及 Methods 3.1 是否复用 Table 1。
3. 用户确认 Fig. 3 主文/SI。
4. 建立段落级 citation map，未验证文献一律 TODO。
5. 为 3.1/3.2 确认 SI 表清单。
