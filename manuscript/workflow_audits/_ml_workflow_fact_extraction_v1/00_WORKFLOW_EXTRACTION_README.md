# Workflow Fact Extraction README

## 任务目的
- 按实际研究工作流抽取事实，而不是按论文章节组织。
- 输出供主规划助手后续重设 manuscript logic 使用。

## 为什么 workflow-first
- 当前项目事实跨越数据 release、ML、SHAP、候选筛选、实验执行模板和审计文件。
- 直接按章节整理会掩盖 workflow 中的 artifact 来源、legacy/current mismatch 和缺口。

## 已搜索文件/文件夹
- framework files: 14 found；其中 `manuscript/latex/framework.doc` 状态：found; size=1109504; modified=2026-05-13T14:45:33
- explicit paths: 33
- read-only search patterns: 33
- indexed source files: 487

## 限制
- `manuscript/latex/framework.doc` 为 OLE `.doc` 二进制；本次未将其作为可核验文本来源，只记录文件存在。
- 当前找到的实验执行路线主要来自 `reports/`，其中 C0/C1/C3/R1 命名与当前 final innovation CAND 命名不同，已标为 legacy/current mismatch 风险。
- 不进行新文献搜索。

## 操作确认
- 未写 manuscript prose。
- 未规划 manuscript logic。
- 未编辑 `manuscript/latex/sections/`。
- 未修改 ML artifacts、candidate artifacts、datasets。
- 未 retrain models、未 rerun screening、未生成 figures、未移动文件。
