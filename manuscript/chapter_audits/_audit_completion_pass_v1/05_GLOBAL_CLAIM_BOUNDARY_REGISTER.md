# Global Claim Boundary Register

## Allowed Global Wording

- 多目标协同筛选
- 协同优先级判断
- 适用域感知的协同优先级判断
- 验证优先候选成分
- 相兼容性支持
- 适用域指标
- 描述符解释
- 模型行为解释
- claim-boundary evidence
- applicability-domain indicators
- 316L 激光熔覆验证路线
- planned validation route
- nominal CAND composition
- actual coating composition to be verified by EDS/EPMA

## Forbidden Global Wording

- optimum alloy
- global optimum
- best alloy
- optimal alloy discovered
- phase fraction prediction
- SHAP proves mechanism
- L1_2 proof
- coating validation completed
- nominal equals actual composition
- CAND validated by experiment
- model performance proves coating validation
- bridge / NanoIndent / DFT/OQMD/AFLOW / DISMA / CALPHAD prior-only / trial-only as mainline evidence

## Safer Replacements

- optimum alloy -> validation-priority CAND composition
- global optimum -> prioritized candidate within the defined screening space
- best alloy -> high-priority validation candidate
- phase fraction prediction -> phase-compatibility support
- SHAP proves mechanism -> SHAP supports descriptor-level model-behavior interpretation
- L1_2 proof -> TEM-based L1_2 verification target
- coating validation completed -> planned 316L laser cladding validation route
- nominal equals actual composition -> nominal powder composition; actual coating composition requires EDS/EPMA
- failed gate / poor generalization -> applicability-domain indicator or claim-boundary evidence

## Section-Specific Notes

- CH01 不列 CAND 完整结果，不写实验已完成。
- CH02 不使用 “warning-labeled prioritization” 作为主文术语；若保留，只标为 internal wording。主文优先用“适用域感知的协同优先级判断”“claim-boundary evidence”“applicability-domain indicators”。
- CH03.1 中 `reports/task_deployment_role_policy.csv` 不能覆盖 final innovation-seal model composition。
- CH03.2 中 SHAP physics sanity 只服务 Results 4.3 planning，不进入 Methods 3.2 机制解释。
