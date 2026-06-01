# Methods 3.3 final logic for REP-CAND

## 本节解决什么问题
说明虚拟 FeCoNiCrAlTi candidate pool 如何在已有 frozen ML 输出基础上转化为 validation-priority compositions。

## 证据输入
- frozen candidate ranking / score columns
- v2 d0 task signals
- REP-CAND Pareto front assignment
- reference profile scalarization
- weight sensitivity consensus
- chemistry/L1_2-readiness review tags

## 方法逻辑
1. 将 hardness、strength、ductility、phase、applicability 五类信号归一化为 evidence-role group scores。
2. 使用 Pareto fronts 保留非单一目标支配的候选。
3. 使用 reference profiles 表达 balanced、high-strength、ductility-safe、phase-safe 和 boundary exploration 角色。
4. 使用 weight sensitivity consensus 检查候选是否对权重扰动稳定。
5. 使用 chemistry ratios 添加 L1_2-readiness tag 和 caution tag。
6. 形成 role-defined shortlist，而不是声称 optimum alloy。

## 禁止越界
不能写 experimental validation completed、不能写 L1_2 proof、不能写 phase fraction prediction、不能写 CAND ranking proves coating performance。
