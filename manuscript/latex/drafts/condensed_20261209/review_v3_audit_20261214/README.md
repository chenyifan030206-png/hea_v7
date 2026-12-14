# HEA7-DBCA-1210 | V3 固定脚本执行记录 | 2026-12-14

PR #72，独立工作树 hea_v7_dbca_1210_review。唯一基线 3f11a80e8067c7c66e1c078dcd06b24d274ed734。仅在精简目录登记，不向正式稿写回。

## 来源和变更

- 输入：作者 Downloads/HEA_v7_V3_apply_locked.py，SHA-256 83e8aa288cfeaa057ae5f57e676771e6a7a0b03a1de0b30013eeb438dc332de3。审计副本保留原始字节。
- 在上述基线的仓库根执行 python HEA_v7_V3_apply_locked.py --diff HEA_v7_V3_locked.diff，核对范围后加 --apply。两次 diff SHA-256 均为 74fec51b8dcbc76331bcc340862497365ad6a9e4d52cfdefd9e7f79b9b92b39d。请勿在已集成版本重新 apply。
- main_elsevier.tex、sections/02 至 05 和 supplementary_information.tex 与固定变换结果逐文件一致（仅规范行尾）。不另做文字、公式或版式修补。脚本比较章节中的图表块与 input，手工核对主文公式及 SI 迁移见 SOURCE_TRACE_MAP.csv。主文式（6）含缺失项，SI 式（S20）为扰动惩罚，非重号。S1–S9 为描述符及筛选，S10–S17 为评价，S18–S26 为筛选、扰动及空间表达。
- 核查依据：原项目交接与规划、独立副本 README、DBCA_EXECUTION.md、chat_handoff_20261210/PENDING_AND_TRACE.md、V2 审计与上列六份源码、编译 AUX/日志、渲染页。check.py before/after 比较原工作树状态与 V2 保护清单（扣除授权改动的精简章节，加入两份 V2 PDF）。PROTECTED_HASHES.csv 的 review: 指独立副本，其余相对于正式项目。660 项 SHA-256 一致。未重算或训练，未删除补充 CSV，未改变实验或图件文件。未列入清单的文件不主张已逐字节复核。
- 本目录外仅更新独立副本 README 和上述六个脚本目标。审阅 PDF、图像、编译中间文件和本地日志均留在 build/review_v3_20261214/，不随提交上传。verify.py 在工作树根通过 python -B 调用，读取同目录固定脚本及本地编译结果。

## 仅记录，不改变锁定内容

1. Fig. 4 相数据：档案 2,563 与当前 canonical 1,670、1e-3 指纹 1,588 的分组来源仍待确认。
2. Fig. 6(d)：历史 macro 0.752 与九标签展示值均值约 0.7074 的汇总来源未闭合。未用后者覆盖或解释前者。
3. EDS 热图：稳健偏差的具体参数、坐标与物理单位对应需原始导出及绘图记录确认。不从图片推算。

## 构建与逐页检查

在 manuscript/latex 下调用 latexmk -cd- -xelatex -interaction=nonstopmode -file-line-error -halt-on-error，-outdir=drafts/condensed_20261209/build/review_v3_20261214。依次构建副本 supplementary_information.tex、main_elsevier.tex（含 BibTeX）、supplementary_information.tex。jobname 分别为 HEA_v7_condensed_SI_V3、HEA_v7_condensed_review_V3。首次 SI 无主文 AUX，最终双向 xr 读取 V3 AUX。两份最终日志均无未定义引用、重复标签、缺图、缺字、Overfull 或致命错误。主文 17 处 Underfull hbox 和 1 条 xeCJK 默认等宽字体族提示，SI 无；不调整样式。75 个引用键与 bibcite 集合相同。未发现跨文档重复的整块公式；迁移符号的上下文见来源表，未修改科学定义。

pdftoppm 90 dpi 逐页渲染，按每组六页检查全部页面，配合 pdftotext 与 AUX 页码（LAYOUT.csv）。未见空白页、明显裁切或栏间覆盖；不替代原图科学复核。

|主文页|检查对象|
|---|---|
|1 / 2|首页双栏摘要与引言 / 框架、方法和式1|
|3 / 4 / 5 / 6|图1和表1 / 图2与式2–3 / 图3与式4–6 / 表2及第4章开头|
|7 / 8 / 9 / 10|图4三面板 / 图5及双栏文字 / 图6诊断面板 / 图7六任务|
|11 / 12 / 13|4.4至4.5衔接 / 图8与表3 / 图9四面板|
|14 / 15 / 16|图10 D / 双栏讨论连续 / 图11 B|
|17 / 18 / 19|图12 C / A讨论 / 图13 A及结论起始|
|20 / 21 / 22 / 23 / 24|结论与文献1–12 / 13–31 / 32–51 / 52–70 / 71–75，末页下部留白|

SI 第1页表S1及式S1–8；第2页表S2及式S9–11；第3页唯一 Spearman 组图S1；第4页式S12–17、表S3及第S3节入口；第5页表S4–6与式S18–19；第6页式S20–26。仅三节，未恢复第二幅图、S4实验章节或数据总索引。

本地 PDF SHA-256：主文 0f9c46105e0ab6442cc377324fa71ee530b182f250254f5071cc19d454c80ffe；SI fa1412b3ce6bef164f60c6c82db29f3904ccc092dd8e033417da8309b5d33f44。
