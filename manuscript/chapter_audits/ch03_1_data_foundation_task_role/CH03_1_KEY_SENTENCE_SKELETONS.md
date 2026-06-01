# Methods 3.1 Key Sentence Skeletons

## P1

- 关键句骨架：本小节应说明，多目标协同筛选在进入模型实现前，需要先建立可追溯的文献数据基础和任务标签体系。
- 关键句骨架：这里强调 data foundation 的方法功能，而不是把数据集本身写成实验验证证据。

## P2

- 关键句骨架：文献来源的 alloy records 应经过统一的成分、性能目标和 phase-text 处理后，形成面向不同任务的 release。
- 关键句骨架：标签和阈值只用于 screening-level task definition，完整统计与 QA 细节应放入 SI 或 Results 4.1。

## P3

- 关键句骨架：HV regression、HV-high、YS-high、UTS-high、EL-good 与 phase-risk / phase-support 分别承担不同证据角色。
- 关键句骨架：这些任务共同服务于候选优先级判断，但任何单一任务都不能写成最终涂层性能证明。

## P4

- 关键句骨架：phase-support 在本方法中只应作为相兼容性支持，用于约束候选筛选中的相风险表述。
- 关键句骨架：该任务不能被写作 phase fraction prediction，也不能替代后续 XRD 或 TEM 验证。

## P5

- 关键句骨架：由于文献数据存在来源差异和适用域边界，Methods 3.1 应明确 claim-boundary 和 applicability-domain control。
- 关键句骨架：warning 或 applicability 信息应用于限制声明强度，而不是在主文中写成 failed gate 或 poor generalization。

## P6

- 关键句骨架：在完成数据基础和任务角色定义后，下一小节再说明 feature-optimized modeling 的具体实现。
- 关键句骨架：本小节不展开特征优化、模型训练、模型性能或候选排序结果。
