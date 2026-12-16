# HEA_v7 英文翻译工作区

建立日期：2026-12-16。状态：SOURCE_LOCKED / SECTIONS_2_TO_4_APPROVED / CAPTIONS_V2_APPROVED / SI_COMPLETE_REVIEW_WAIVED / FRONTMATTER_INTRO_V3_REVIEW / STATIC_CONSISTENCY_AUDITED。

## 权限与来源
- 工作分支：translation/hea-v7-english-20261216；参考中文稿：codex/condensed-r01-r09-400dpi-20261215 @ 39d7e0d5639596a597c328e692441282575266b4。作者于 2026-12-16 明确确认 R09 Text V2 为翻译底稿，活动源文件位于 `manuscript/latex/drafts/condensed_20261209/`。主文为四章结构；暂存目录名称不改，实际章节编号以 translation_status.csv 为准。不要自动换用 master。
- Skill：`.agents/skills/hea-v7-english-translation/SKILL.md`。原始 v1.0 包保留于初始化提交历史；根据作者要求补充白话精简与语义保护规则，当前文件 SHA 见 skill_manifest.tsv；README 中“未对 GitHub 写入”是原包创建时的历史说明。统计脚本仅供复核，不在本阶段重新计算材料数据。
- 旧 AGENTS、handoff 和历史规划中可能存在早期 VC、纳米析出与不同章节框架等叙述。实际锁定稿、作者当前确认和真实证据优先；旧材料保留作来源记录，不以此改变当前 A–D 正文。未经批准不得修改原有治理文件、中文 tex、图表、数据或代码。

## 单章节协作流程
1. 作者指定一节；ChatGPT 从已锁定 commit 读取该节完整原文与相关引用、图表、前后文，执行 Skill 和逐段科学核对，交付完整译文及必要待核项，不擅改科学结论。
2. 先交作者审阅。可将未批准译稿保存为相应目录的 draft_en.tex（或分小节命名），并附 source_trace.md、review.md；状态 DRAFT_REVIEW。不要把草稿当定稿。
3. 作者批准后才保存 approved_en.tex（或分小节批准文件），记录批准依据、版本、源文件 commit/blob SHA、翻译 commit、术语变化、引用/标签检查，更新 translation_status.csv。每次只提交本节及相关审查文件。原有已批准文件不得未经授权改写。
4. 术语主表只在作者确认后更新，涉及 T1–T5 等既有英文图件的冲突记录为待核差异，不自动改图。按作者要求先翻译摘要和 Introduction，再按新版 §2.1、§2.2–2.6、§3.1–3.5、§4 和图表/SI 推进，最后统一核对摘要。
5. 全部正文、题名摘要、图表/SI 均批准后，才交 Codex 统一编排英文 LaTeX；不得自动生成未批准内容、重译锁定段落、修改原始数据、运行新计算或直接覆盖主稿。先核对最新源稿与译稿对应关系，在独立整合分支保留 labels、citation keys、图表路径、公式与数据，并完成构建及 PDF 排版检查。提交独立 Draft PR 与审计记录，未经作者批准不合并。

## 文件约定
- 每节目录 README.md 是任务登记，不是译文。允许按小节分批存放。
- translation_status.csv 是审阅台账；REFERENCE_ONLY / NOT_STARTED 不表示已批准。
- source_trace.md 记录原文段落范围、源 commit/blob、相关引用与图表；review.md 记录译文核对、待核证据与作者意见。
- 需要同步主稿时严格遵循仓库保护边界和最终作者授权。本分支只做翻译暂存与文档管理。

## SI delivery exception (2026-12-16)
作者明确要求一次完成 SI 并上传、不再逐节审核。S1–S5 完整英文稿及审计见 06_figures_tables_si/SI_completion_record.md；24 项精简 V2 图表题已批准。正文第 2–4 章仍按原批准稿锁定。摘要、Introduction 尚需最终校准，未授权合并主稿。图内标注调整仍仅为建议，最终编译、英文 xr 交叉引用与排版检查留待独立整合分支。

## Final reviewer-oriented audit (2026-12-16)
V3 abstract and Introduction candidates are staged separately; all earlier drafts and approved text are retained. `reviewer_readability_and_consistency_audit.md` records novelty positioning, reader path, 12 prioritized reviewer issues and static source/label checks. Author approval of exact V3 wording and any proposed body corrections remains necessary before Codex integration. No independent peer review, model retraining, bibliography compile or PDF build performed.
