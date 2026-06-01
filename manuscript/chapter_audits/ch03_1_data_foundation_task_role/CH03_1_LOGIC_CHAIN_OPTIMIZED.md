# CH03.1 Logic Chain Optimized

【章节功能】
- Methods 3.1 负责用 Acta-style data quality logic 说明 source -> inclusion/exclusion -> label role -> QA -> task-role mapping。

【本节解决什么问题】
- 解决 Section 2 的 conceptual signal roles 如何落到可建模的数据和标签。
- 区分 HV regression、HV-high、YS-high、UTS-high、EL-good、phase-risk/support 的 screening role。

【为什么前一节还不够】
- Section 2 只定义框架角色，不说明数据来源、标签构造和 QA。
- 没有 3.1，3.2 的 feature/model implementation 缺少数据基础。

【本研究在本节的响应】
- 说明 literature-derived alloy records 的 harmonization。
- 说明 task labels 只提供 screening-level support。
- 将 release statistics、thresholds、positive ratios、duplicate QA、phase-label QA 放入 SI 或 Results 4.1，而不是 Methods 主文堆叠。

【需要哪些数据/图表支撑】
- task release inventory。
- final model composition as task availability pointer。
- task-role table or Table 1 reuse。
- SI release/label/QA tables。

【允许推出的 claim】
- 数据基础支持 task-role design。
- 各任务提供筛选层级证据。
- phase-support 提供相兼容性支持。

【不能推出的 claim】
- 数据证明涂层性能。
- task labels 等同实验验证。
- phase fraction prediction。
- complete generalization。
- optimum alloy。

【与上一节的衔接】
- 接 Section 2 的 evidence roles，将概念角色落到数据任务。

【与下一节的衔接】
- Methods 3.2 在这些 task-role datasets 上进行 descriptor representation、feature optimization 和 model implementation。

【关键句骨架】
- 关键句骨架：本节的重点是数据和标签如何服务筛选角色，而不是证明候选涂层性能。
- 关键句骨架：release QA 细节应支撑数据可信度，但密集统计应放入 SI 或 Results 4.1。

【写作风格提醒】
- 使用 source -> label -> QA -> role 的顺序。
- 不写模型性能，不写 SHAP，不写 CAND。
