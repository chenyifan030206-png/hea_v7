# 独立投稿精简稿（初始副本）

此目录为作者要求的独立工作副本，基线 PR #71 / cc5075226dbecea7fd89ba45012e7c307cdeef0c。五章源文件按原样复制，入口仅重定向五条 sections input。原文没有被精简，也没有被替换。规划入口：../../../workflow_audits/condensed_manuscript_plan_20261209/README.md（仓库根路径 manuscript/workflow_audits/condensed_manuscript_plan_20261209/README.md）。

## 执行要求

先读取规划、逐阶段执行手册、科学QA和阶段台账，再开展P0。后续所有正文编辑限定于本目录。使用独立Git worktree，避免干扰作者的原工作区。样式、原图、数据和参考文献初始为原路径只读依赖；若需改动，复制到本目录并重定向相应input、includegraphics、bibliography；绝不修改正式路径。SI在本目录另建，不覆盖正式SI。项目级handoff与仓库管理原件保持不变；本目录README和规划README是本次副本专用handoff索引，不定义第二条正式科研主线。

## 构建隔离（供Codex在P0实际验证，尚未编译）

从 manuscript/latex/ 作为工作目录启动，以保留既有共享图片、样式、bibliography相对路径。建议命令：
```sh
mkdir -p drafts/condensed_20261209/build
latexmk -cd- -xelatex -interaction=nonstopmode -halt-on-error -outdir=drafts/condensed_20261209/build -jobname=hea_v7_condensed drafts/condensed_20261209/main_elsevier.tex
```
按真实环境核实BibTeX与XeLaTeX搜索路径，不改正式入口和正式输出；如需调整命令，只改副本构建脚本。B/C图片及完整PDF在#71仍未获上传批准，P0需在具备合法本地资产的独立worktree内验证，未获授权不得复制至远端。检查实际PDF而非仅判断退出码；原PDF不得覆盖。输出只能写入副本build或独立审计目录。

状态 P1_PARTIAL_REVIEW_REQUIRED。P0 已验证隔离编译；P1 已按作者文件集成第2章及3.1、3.2、3.5并编译双份 PDF。3.3/3.4 缺少独立审定的上一轮精简全文，保留基线和本轮授权修正。参见 [执行报告](P1_EXECUTION_REPORT.md)、[版式核验](P1_PDF_QA.md)及[待确认项](P1_PENDING_ITEMS.md)。暂不进入 P2，不合并、不推广至正式稿。
