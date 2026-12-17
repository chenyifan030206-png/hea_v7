# R06 Discussion 再精简 — 作者批准版（2026-12-15）

状态：AUTHOR_APPROVED_TEXT / ARCHIVED / INTEGRATION_PENDING。总清单 [Issue #73](https://github.com/chenyifan030206-png/hea_v7/issues/73)，统一独立修订 [Draft PR #72](https://github.com/chenyifan030206-png/hea_v7/pull/72)。

## 归档依据与执行范围
R05 负责逐句机制证据，R06 负责 Discussion 精简；R07 负责参考文献压缩，R08/R09 负责构建与验收。作者在聊天中明确批准 3.5 Experimental validation and strength–ductility mechanisms 的完整中文版本。其 TeX 已在 PR #75 提交 `050b7baab0bd62b624eec6a6cdf5443d97e6c2a0`，本目录 `APPROVED_SECTION_3_5.tex` 为该文件逐字复制，保留所有数值、段落、R1–R14 的实际引用键、图件及标签；不再润色。原旧 4.5 V3 正文归档为 `ORIGINAL_SECTION_4_5.tex`（基线 `3889ef1d9e0248099b12894bad1552386e538fe1`，原活动 Results 的对应尾段）。R02 迁移完成后旧4.5即新3.5。

## 精简对账
原 V3 机制节汉字 7756 个，作者确定版 3783 个，减少 51.22%。计数仅统计正文汉字（去除图环境、标题/标签/输入、引用键及 LaTeX 控制词后），不等同英文投稿词数。作者批准优先于 R06 暂定20–30%目标，禁止为达比例再删科研细节。3.5 保留 14 个独立引用键、20 次键出现。R5 四次，R7/R9/R11 各两次，按作者版本保留。

## 证据与引用
- R05 后续原文及原件核验：PR #74 固定提交 `fd9513cd4b1c8e2caa810dd14b3bee15d0f6ad1f`，证据卡、C 局部 EDS、热图距离及待补项目均见该分支。无需重复审核实验真实性。
- `SOURCE_TRACE_MAP.csv` 给出14篇文献映射及数据来源。R6 为 MaWu2019_HeterogeneityStrengthDuctility；正式 BibTeX 已存在全部14键。
- R07 的 50–60 篇为作者更新后的目标，六篇学校文献继续保护。此前 PR #75 组装稿 54 个独立键，包含尚未获作者批准的 3.1/3.3/SI 引用精简方案；不得覆盖 R04 批准稿。按当前未改 R04 批准稿、R06 3.5 及 V3 其余段落、R03 SI 组合，主文 55、SI 10、并集 60 个直接引用键（统计范围不含未检查外置图注；结论/摘要等另待R07最终计数）。最终取舍由 R07 审阅，不在 R06 自动执行。
- 语言要求：文献关键结论直接嵌入机制句，不要求逐篇介绍研究过程；保留 D→B→C→A，实际局部成分→凝固组织→性能→损伤容纳，不引入 L12 或未经表征的位错结构。

## R09 统一回填说明
1. 先应用 R01–R04 作者批准文件；R06 仅替换 `sections/04_results_discussion.tex` 中从 `Experimental validation and strength--ductility mechanisms` 标题开始至该小节末尾的正文。保留原 label、Fig.9–13 及前文 3.1–3.4。
2. R07 另按批准清单应用引用修改；R06 批准稿不得被 PR #75 前两轮候选稿覆盖。保留 D 热图归一化0–1，A/B/C窗口约6.96 μm（C为数字化估计）的图注；如需额外热图方法说明，按 R05 原文记录放 SI/图注候选，先审核，不擅改已批准正文。
3. R08/R09 最终统一由 Codex 回填、编译、交叉引用检查及保护核验；本轮没有本地 Codex、编译或合并。正式主稿、R01–R04、活动精简稿 TeX、图、实验数据、模型、排名、正式 BibTeX 均未修改。

## 读取记录
Issue #73 原始九项及评论；PR #72/#74/#75；根 README/AGENTS/manuscript README、work-logging-gate、PROJECT_HANDOFF_LOG、R04/R05/R07 README、V3 Results、R03/R04 批准稿、PR #75 作者确定版及引用统计。旧规则中历史机制描述不得替代最新作者已批准的 A–D FCC 主线。
