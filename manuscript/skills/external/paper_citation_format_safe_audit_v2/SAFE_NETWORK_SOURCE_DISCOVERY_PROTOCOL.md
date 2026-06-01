# Safe Network Source Discovery Protocol for hea_v7

## Allowed
- 联网检索只用于生成 evidence candidate log。
- 每条检索结果必须记录 title、authors、year、venue、DOI/URL、检索关键词和可支持的 claim type。
- 未核验全文或摘要前，只能标记为 `candidate_source`。
- 只允许输出 report，不允许直接修改正文、BibTeX 或 citation commands。

## Forbidden
- 不得自动插入 citation。
- 不得自动生成或补全 BibTeX 并写入 `references.bib`。
- 不得把搜索命中等同于 verified reference。
- 不得改写 manuscript prose。
- 不得引用 pending / unresolved sources 支撑正式 claim。

## Output directory rule
任何联网检索结果必须写入新的 audit/report 目录，不能写入：
- `manuscript/latex/sections/`
- `manuscript/latex/bib/references.bib`
- protected data/model/candidate/SHAP/figure paths

## Claim boundary
检索结果只能辅助 literature gap closure，不得引入当前 VC mainline 之外的 old routes、discarded methods 或过强 alloy optimality wording。
