作者于2026-11-04明确批准此版 §4.3 正文并授权正式回填。

**唯一正文**：[SECTION_4_3_AUTHOR_APPROVED_ZH.md](https://github.com/chenyifan030206-png/hea_v7/blob/handoff/s43-author-approved-20261104/manuscript/workflow_audits/s43_author_approved_handoff_20261104/SECTION_4_3_AUTHOR_APPROVED_ZH.md)
**完整执行规范**：[CODEX_FORMAL_INTEGRATION_INSTRUCTIONS.md](https://github.com/chenyifan030206-png/hea_v7/blob/handoff/s43-author-approved-20261104/manuscript/workflow_audits/s43_author_approved_handoff_20261104/CODEX_FORMAL_INTEGRATION_INSTRUCTIONS.md)
**交接说明**：[README.md](https://github.com/chenyifan030206-png/hea_v7/blob/handoff/s43-author-approved-20261104/manuscript/workflow_audits/s43_author_approved_handoff_20261104/README.md)

**Codex 必须执行：** 读取工作流 README 与 Skills、保护本地最新稿并建立备份；只把作者锁定的 §4.3 文字回填活动 TeX，不自行重写；核实本节18个键并按真实DOI规范补齐 BibTeX；修复 `\\~\\ref{fig}` 占位和 `\\cite` 中的全角逗号、句号位置；按冻结真实图面核对 Figure 7(c)=UTS-high,(d)=YS-high，必要时仅修正图注；完成 XeLaTeX→BibTeX→XeLaTeX→XeLaTeX 串行编译，**渲染检查整篇PDF**与引用编号/图件位置；推送一个新的 **Draft PR**（未合并），提供该次实编 PDF、commit、编译与保护审计、引文 L2/L3/L4 状态和待核清单。不得擅改 §4.1、4.2、4.4等章节、Figure7像素、冻结SHAP、模型或实验原件。

**科学边界**：PR #38文献审核仅是核验证据来源；其旧审阅正文**不是作者最终批准稿**，不可直接用它覆盖本轮锁定正文。新 G03 使用 Zhuang 等 2025 论文，Codex 必须实际核 DOI 10.1016/j.apsusc.2025.163085 与句子适配；Maresca/Varvenne/Toda/Yue/An 的部分全文仍 PENDING，不得谎报全部L3已闭合；若正文科学引用需实质调整，单列待作者审核，不能静默改写。

Codex 最终在Issue中回复新Draft PR链接和核验数据。本 Issue 仅为委派入口，尚不代表自动执行或编译成功。