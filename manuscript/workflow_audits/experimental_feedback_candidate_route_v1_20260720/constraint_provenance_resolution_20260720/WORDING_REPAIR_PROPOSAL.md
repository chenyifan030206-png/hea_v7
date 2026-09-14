# S3.4 wording repair proposal

Status: **proposal only; user approval required before editing LaTeX**

## Defect to repair

The active S3.4 paragraph pairs the 75,885 frozen candidate count with element and ratio ranges from a separate, narrower virtual-alloy design envelope. This makes the stated generation method inconsistent with the frozen source artifacts.

## Proposed manuscript-facing replacement

```latex
候选空间由 Fe--Co--Ni--Cr--Al--Ti 六元名义成分构成。本文首先在 1 at.\% 步长下枚举满足原子分数总和为 100 at.\% 的虚拟成分网格；元素搜索区间设置为 Fe 18--30 at.\%、Co 15--28 at.\%、Ni 20--38 at.\%、Cr 10--24 at.\%、Al 3--10 at.\% 和 Ti 1--8 at.\%。组合约束进一步限定 Al+Ti 为 4--14 at.\%、Al/Ti 为 0.5--4.0、Ni/(Al+Ti) 为 2.0--7.0，并要求 Fe+Co+Ni+Cr 不低于 82 at.\%。三个预设参考成分与约束网格合并后按六元成分去重，共得到 75,885 个 nominal candidates，随后进入冻结模型预测和多目标优先级分析。
```

## Approval boundary

This proposal changes only the method description to match the frozen source. It does not change the 75,885 candidates, frozen scores, T1--T5, Pareto ranks, profiles, or validation compositions. No LaTeX change was made in this task.

