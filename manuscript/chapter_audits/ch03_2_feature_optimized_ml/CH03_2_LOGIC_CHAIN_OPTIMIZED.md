# CH03.2 Logic Chain Optimized

【章节功能】
- Methods 3.2 负责用 Giles-style model rigor 说明 descriptor groups -> feature optimization -> model implementation -> OOF/evaluation artifacts -> SHAP provenance。

【本节解决什么问题】
- 解决 3.1 的 task-role datasets 如何转化为 feature-optimized multi-task model implementation。
- 说明 descriptor representation 和 task-specific feature selection 的方法角色。

【为什么前一节还不够】
- 3.1 只定义数据和任务角色，没有说明如何建模、评估和生成 model-output artifacts。
- 没有 3.2，3.3 的 candidate prioritization 没有模型输出来源。

【本研究在本节的响应】
- 组织 composition、physical、thermodynamic、FeCoNiCrAlTi-specific、processing/context descriptor groups。
- 使用 task-specific feature optimization 和 final model composition。
- 生成 OOF / performance synthesis artifacts 供 Results 4.2。
- 生成 SHAP provenance / descriptor outputs 供 Results 4.3；SHAP physics sanity 只支持 Results 4.3 planning。

【需要哪些数据/图表支撑】
- `02_final_model_composition.csv`。
- feature manifest / selected feature lists。
- OOF paths and performance synthesis。
- SHAP metadata and PHYSICS_SANITY_AUDIT。
- Fig. 3 or SI workflow table。

【允许推出的 claim】
- feature-optimized task models were implemented。
- task-specific feature selection supports parsimonious model implementation。
- SHAP artifacts provide descriptor-level model-behavior outputs。

【不能推出的 claim】
- feature selection proves mechanism。
- SHAP proves mechanism。
- model performance proves coating validation。
- CAND ranking or Fig. 7。
- optimum alloy。

【与上一节的衔接】
- 接 3.1 的 task-role datasets。

【与下一节的衔接】
- Methods 3.3 接收 model outputs，定义 candidate-space construction and prioritization protocol。

【关键句骨架】
- 关键句骨架：本节应强调模型实现和 artifact provenance，而不是结果解释。
- 关键句骨架：SHAP 只提供模型行为解释入口，物理合理性讨论应留到 Results 4.3。

【写作风格提醒】
- 不报告详细 metrics。
- 不解释 SHAP 物理含义。
- 不出现 CAND ranking。
