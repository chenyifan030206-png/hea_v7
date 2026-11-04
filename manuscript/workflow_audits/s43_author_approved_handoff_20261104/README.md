# 4.3 作者批准正文与 Codex 正式回填交接（2026-11-04）

**AUTHOR_TEXT_APPROVED → CODEX_HANDOFF_INSTRUCTED**。作者已明确确认本版 4.3 文本，并要求 Codex 将其正式撰写到论文。此分支是**交接资料**，不是已经集成或编译的论文结果。

## 唯一正文来源

- `SECTION_4_3_AUTHOR_APPROVED_ZH.md`：作者在当前对话完整认可的 §4.3（标题＋10段正文），保留原始写作占位语法，内容 5125 个 JS 字符。
- `CODEX_FORMAL_INTEGRATION_INSTRUCTIONS.md`：必须按本指令在本地最新正式稿中完成TeX/Bib编译、图注(c/d)正确性核对、逐页PDF审查和独立 Draft PR。
- 来源审核：PR #38 commit `070517795d1455c007e8f2d024b9b4e2579941ab`，具有29次旧引文核验的证据矩阵。其审阅稿 **不是**这次的作者定稿；新稿包含 Zhuang2025 G03 引用。
- 正文含 18 个不同 `citation key`、25 组 `\\cite`、3 处句末引用标点需规范处理。不要假称这些是实际编译输出。

## 可事先确定的最小技术修复

1. 将 `图\\~\\ref{fig}` 改成仓库实际标签 `图~\\ref{fig:shap_descriptor_attribution}`；清除 `\\~` 字面反斜线使LaTeX正常。
2. 第一段作者输入的 `Lundberg2017_SHAP，Lee2022_MPEAPhaseInterpretability` 全角逗号须改英文逗号；Lee研究使用 breakdown/CP，不可报告其直接使用SHAP。若需拆分解释请单列待作者批准的最小建议。
3. 句号与 `\\cite` 位置、连续句号等排版错误按Elsevier模板进行技术修复，记录可读 diff。
4. Figure 7 冻结图面原为 (c) UTS-high, (d) YS-high；活动 fig7.tex 图注先前 (c/d) 写反，核验实际图后仅改 caption 文字，不改图片/脚本/模型。
5. 本地 `references.bib` 新增被核身份的真实来源，G03 `Zhuang2025_TiEnhancedCladding` DOI `10.1016/j.apsusc.2025.163085` 要复审适配证据等级。PR38原有的五篇FULLTEXT_PENDING保持显式登记，不能伪报L3。

**不可跳过：** 本地正式主稿状态与备份、保护1494+项目文件，不能推送覆盖尚未合并的他人工作；也不能把PR38整包合并进主稿。最终新Draft PR由Codex执行后提交，**此交接分支尚未包含正式源码更改或PDF**。
