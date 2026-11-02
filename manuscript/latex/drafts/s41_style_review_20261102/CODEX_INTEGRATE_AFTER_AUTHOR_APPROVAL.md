# Codex：作者确认 4.1 候选稿后的精准集成指令（当前仅作准备，不执行）

0. 阅读仓库 manuscript/WRITING_AND_CODEX_WORKFLOW_README.md；AGENTS.md；最新 handoff；Results/Discussion Skill；文献证据、图表、LaTeX QA Skills。检查本地正式稿是否比 GitHub PR18 更新。
1. **未获得用户明确的“将候选稿集成到正文”指令前，不修改活动 tex、bib、figures、PDF。** 当前 SECTION_4_1_POLISHED_CANDIDATE.tex 是作者审阅稿。应先和真实最新正式 §4.1 按句对照，优先保留本地更新的作者内容；不得整文件覆盖。
2. 对本章已用六篇 DOI、三组 \cite、全部 Figure4 的 \ref、\label、\input 做逐一对账。不得把 He/Zhao 的已有 DOI 再新增为其它键，也不得复引前三章相同论点。记录 Li2023 官方2025 JIF 待核。
3. 高优先级独立 blocker：FIG4A_MEMBERSHIP_AUDIT.csv 已证明 EL-good 轨迹全部丢失、YS/UTS/phase-task 也有错误归属。**未获专门修图授权，不改 Figure4 脚本或正式图，也不能将本次正文审核结论写成 Fig4a 科学完整通过。** 如作者之后授权修复，先验证脚本输入、独立任务去重、零 Al/Ti 比值缺测处理、每组样本数、图例、分位覆盖，再呈请审阅科学图。
4. 作者批准文字后，在可恢复的新工作树上备份本地最新正式源，精确替换 4.1 的正文片段，保留整个 4.2 及以后所有字节；不改数据、模型、源图、冻结排序、实验报告。
5. 静态查重、校验引用键和 DOI、对照修改 diff。按串行 xelatex→bibtex→xelatex→xelatex（或等价强制 latexmk）对主文**真实**编译；保留命令、退出码、PDF 的时间/大小/SHA256 和日志。
6. 每页渲染 PDF 检查 4.1、Figure4a/b/c、Figure5/6、Table3/4、参考文献位置和组内升序、双栏浮动/空白/警告；不得以 CI 代替实物 PDF 检查。
7. 提交新的 Draft PR，只 push 被批准的源码、最新真实编译 PDF（按 Git LFS）、audit/handoff 及精确保护校验。最终报告 PR、SHA、PDF、参考文献实际编号、所有编译警告与科学待核项；不合并 PR。

**作者批准前可以进行读取、文献和差异审计，不可执行第 4–7 步中的正式覆盖/构建上传。**
