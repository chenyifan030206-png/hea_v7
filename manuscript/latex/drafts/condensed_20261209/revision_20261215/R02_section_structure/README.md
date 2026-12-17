# R02 章节结构合并（2026-12-15）

状态：AUTHOR_APPROVED / ARCHIVED / INTEGRATION_PENDING。
基线 V3 d9ffc7803ccf95f64b83e4c95cdd2371e964538a；上一归档提交 4998e6c31a6028a7aab1b35f4cfc8a9f891b0203。作者批准将原第2章作为 Materials and Methods 首个小节，并采用 APPROVED_FRAMEWORK_ZH.md 正文。

## 统一回填步骤（本次不执行）
1. 仅针对 manuscript/latex/drafts/condensed_20261209/ 独立稿。将 main_elsevier.tex 中独立输入 sections/02_collaborative_screening_framework 的一行移除（原文件保留，避免双重输入）。
2. 保留 sections/03_materials_methods.tex 的唯一 Materials and Methods section 标题及 sec:materials-methods 标签，在其后、原 Data collection and task definition 小节前插入 APPROVED_FRAMEWORK.tex（包含 sec:framework 标签和 Fig.1 原输入一次）。APPROVED_METHODS_HEADER.tex 仅供核对，不重复插入标题。
3. 保留原3.1–3.5的各 subsection/label，自动顺延为2.2–2.6；R03 后续批准正文只作用于这些小节，不覆盖2.1。Results and Discussion 自动成为第3章、Conclusions 第4章。原4.1–4.5对应3.1–3.5。
4. 保留图表、公式、引用键、SI 及其交叉引用。初查当前 main、五个 section 文件及 SI 未发现明显硬编码旧章节号；最终须检查所有嵌套输入、注释外的文字、PDF 交叉引用及标签，确认没有重复标题、标签或图1。统一编译后核对正文/SI。
5. 不修改正式主稿、原始数据、模型、图件，不合并 PR。所有 R01–R08 审核完毕再执行 R09 总指令。

## 修改原因
删除引言/摘要已解释的数据覆盖差异，保持六项独立任务、共享描述符、任务专用优化、SHAP、T1–T4 Pareto、T5辅助、参考偏好及实验验证的完整关系。
