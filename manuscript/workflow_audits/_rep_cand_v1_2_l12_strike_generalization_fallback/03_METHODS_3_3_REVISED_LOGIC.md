# Methods 3.3 Revised Logic

## 本节定位
Methods 3.3 仍定义 REP-CAND candidate-space prioritization protocol。v1.2 的修订不是重新筛选候选，而是在 method-level role assignment 中加入“L1_2-strike first + generalization fallback”的实验指向。

## 需要说明的流程
1. 使用 frozen candidate pool 和 frozen ML-derived signals。
2. 将 hardness / strength / ductility / phase-compatibility / applicability-domain evidence 组织为 REP-CAND evidence groups。
3. 通过 Pareto front、reference profile、weight sensitivity consensus 得到 role-defined candidate set。
4. 在 role assignment 后追加 chemistry/L1_2-readiness review tag。
5. 将候选分成 L1_2-strike candidates、generalization anchors、near-neighbor robustness candidates、ductility-safe fallback、center reference。

## L1_2-strike first 的方法边界
- L1_2-strike 是实验验证优先级，不是模型输出事实。
- chemistry/L1_2-readiness tag 只来自 nominal composition 和 soft chemistry ratios。
- Methods 3.3 不能写 L1_2 已形成、已观察或已证明。
- Methods 3.3 不能写 coating validation completed。

## Generalization fallback 的方法边界
如果 L1_2 未被 TEM 验证，REP-CAND 的有效性仍可通过以下实验指标检查：
- nominal-to-actual composition transferability；
- XRD phase constitution consistency；
- hardness / mechanical response trend；
- role-based trend across primary、phase-safe、ductility-safe、near-neighbor and center-reference candidates；
- OOD/extrapolative candidate 是否能产生可解释实验响应。

## Methods 3.3 可用表达
- “L1_2-strike target”
- “TEM-based L1_2 verification target”
- “role-defined experimental fallback”
- “generalization anchor”
- “cross-route confirmation”
- “validation-priority composition”

## Methods 3.3 禁止表达
- “L1_2 proof”
- “L1_2-forming alloy”
- “experimentally validated candidate”
- “optimum alloy”
- “nominal composition represents coating composition”
- “model-certified coating performance”
