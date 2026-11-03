# HEA_v7 PR31实验素材 GitHub 完整性 + 统一机制独立审核

时间：2026-11-03。对照PR31提交 bf368c4349c05ac426566841220d8dc249baa5f6。

**审查结论**：GitHub exp不完整（Codex本地349路径，远端258 blob，202同路径，其中18字节数不同，147缺路径；缺路径中56有同名同大小的候选，91无该类候选）。本报告没有质疑用户已确认的实验真实性，仅审查可追溯文件、图片语义、样件对应与论文机制解释。

## 文件

- EXP_ALL_349_FILES_REMOTE_STATUS.csv — 所有本地登记路径的远端存在状态、local SHA256、git blob SHA1、字节数、疑似其他路径及同步优先级。
- EXP_GITHUB_56_EXTRA_PATHS.csv — GitHub已提交但349本地清单没有对应完整路径的56条文件。
- EXP_COMPLETENESS_IMAGE_AUDIT.md — Git tree审核、同路径字节差18条、图像类别与直接查看的接触图记录；C/D XRD/EDS/江西拉伸远端不足。
- UNIFIED_MECHANISM_EVIDENCE_FIGURE_PLAN.md — A–D一个可解释主线，Fig7六任务真实排序与(c)/(d)反置、逐相归因/相风险界限、四组SEM/EDS/XRD/硬度/拉伸/断口选图和12篇既有L3/L4高质量原始论文的具体论点。
- CODEX_NONDESTRUCTIVE_EXP_SYNC.md — 本地Codex按hash保留原始格式、分级同步高优先级真实文件的独立研究数据PR操作书，不覆盖科研图和任何正式稿。

本PR仅包含新的审计文件，**不包含实验原始文件上传、TeX/Bib/PDF改动、模型重算、Figure7修复或Codex执行声明**。任何大文件和18个版本冲突需先由本地Codex安全核对，随后单独开数据同步Draft PR。
