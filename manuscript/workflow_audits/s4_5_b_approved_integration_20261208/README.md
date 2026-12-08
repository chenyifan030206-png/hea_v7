# B 合金 4.5 正文集成交付（2026-12-08）

**状态：AUTHOR_TEXT_APPROVED / INTEGRATION_PENDING / FIGURE_QA_PENDING。** 作者已认可 B 中文正文及命题级引用风格；本目录为 Codex 集成输入，不是正式 LaTeX 稿。PR #64 研究审计的未决原始图像/空间配准证据仍保留。

## 1. 输入、版本与权限
- 本分支来自 PR #64 commit 6e50a05947a56fc09d0dac8db103cad360723509（完整恢复的 4.5 Skill）。
- 正文集成基线至少包含 PR #63 commit 792253b51dd93918b744a69717b2f6f085f1ef39（A、D 正文、图注与较新文献库）。先读最新本地 PROJECT_HANDOFF_LOG.md 和 REPOSITORY_MANAGEMENT.md，核对 git status、当前工作树及作者未提交修改。不得把 #64 的较旧基线覆盖到 #63 或更晚的本地稿。
- 将本分支更新的三个 Skill 文件按路径移植到当前工作分支（先比较是否有新版本，不直接合并旧分支）；同步本交付目录。若其他修改冲突，记录并保留，不擅自覆盖。
- B_APPROVED_ZH.md 是 2026-12-08 作者最后确认的完整九段正文；不得恢复已删除的 VEC 句、Wang 引句或末尾 C 过渡，不润色、不翻译、不增减机制。允许纯 LaTeX 转义、数字/化学式/单位排版和动态引用标签转换。其他内容变化需另行批准。
- 仅集成 B 正文、B figure 环境、必要的一个 BibTeX 条目及 handoff/audit；A、D、1–4.4、C TODO、总讨论 TODO、模型/数据/冻结结果不改。作者授权的是正文集成；原图的更换/重新标注/正式提升依图像审批规则单独处理。

## 2. 正文插入
在 manuscript/latex/sections/04_results_discussion.tex 中定位 % TODO(S4.5-B)，用九段正文替换该 TODO；在第二段后插入 B figure 环境，顺序 D→A→B→C。不得硬编码 Fig.12；使用 \ref 标签，Fig.9 对应 fig:validation_evidence_heatmap；B 对应 fig:alloy_b_microstructure_fracture_eds。参照 A/D 规范转换 at.\%、百分号、Fe\(_{25}\) 等、\(\pm\)、\(T_1\)、MJ/m\(^3\)；保留原文句子与引用键。文本对账时归一化这些排版变化。

## 3. B 图注与 figure 环境
拟定图注（仿照 A、D，纯表征说明，不含机制推论）：
Microstructure, fracture morphology and elemental distribution of alloy B. (a, a1) Low- and high-magnification SEM micrographs; (b, b1) low- and high-magnification fractographs; (c) SEM image and EDS maps; (d) heatmap of within-channel robust deviations from median EDS signals along the line scan.

候选 figure 结构（图文件名需在本地核实，不能虚构图片或写入未经批准资产）：
```latex
\begin{figure*}[!t]
\centering
\includegraphics[width=\textwidth,height=0.77\textheight,keepaspectratio]{figures/sem/B/bcombo.png}
\caption{Microstructure, fracture morphology and elemental distribution of alloy B. (a, a1) Low- and high-magnification SEM micrographs; (b, b1) low- and high-magnification fractographs; (c) SEM image and EDS maps; (d) heatmap of within-channel robust deviations from median EDS signals along the line scan.}
\label{fig:alloy_b_microstructure_fracture_eds}
\end{figure*}
```

先核对实际使用的 bcombo（本地研究记录为 PNG，不假定 webp 存在），并核对原生 TIFF/比例尺、放大框同视场、面扫配准及线扫横轴单位。图中 TG、Pore、Particle pull-out pit 等标注仍与认可正文存在术语差异；不得自行改图或用假图。若未通过图像 QA，在独立审阅稿中集成可用文字，报告图像待作者确认，不宣称最终出版图已验收；不改原始图像。正式图不存在/未获批准时不要静默跳过依赖，报告具体 blocker。图注不使用 normalized scan position 或 distance (µm)，直到实际轴定义核实。

## 4. 引用与 BibTeX
本稿有 10 篇独立引用、10 个引用位置（其中 Guo 重复使用，一处双引）。以实际脚本统计为准。九篇复用 PR #63 文献库：
- Kaspar2023_LaserCladdedAlCoCrFeNiTi
- Varvenne2016_StrengtheningFCC
- He2022_FeCrNiMnAlCET
- Schneiderman2021_InSituMnFeCoNiCu
- Liu2023_DED_PBF_Microstructure
- Fan2021_StrengthHardnessHEA
- Guo2025_CellDislocation
- Zhao2024_LDEDCrCoNiHardening
- Pardoen2000_VoidCoalescence
唯一新增：Choo2021_LPBF316LFracture，见 B_NEW_REFERENCE.bib（出版商 DOI https://doi.org/10.1016/j.addma.2021.101914；作者接受稿 https://www.osti.gov/servlets/purl/1829823）。作者顺序与卷/article number 已核验。先以 DOI 在最新 references.bib 去重；若已存在则复用同 DOI 条目，记录必要 key 映射；不为 Wang 或已删除内容增加引用。沿用现行 Elsevier 样式，不手写参考文献序号。逐条核对原文物理命题及适用条件，记录精确原文位置；若发现实质科学冲突，提交审阅，不擅改已批准文字。

## 5. QA 和交付
1. 读取新增 Skill 实例；锁定原文九段、实际引用组、十篇独立键及新旧 DOI。
2. 运行现行 XeLaTeX/BibTeX 构建流程并检查 undefined citation/ref、duplicate key、图号、图注、浮动体和版面；核对 A/D 及其余正文保持原样。编译预览与正式图 QA 分开记录。
3. 生成本文本与实际插入内容的排版归一化 diff，引用/DOI 审计、图像 provenance/QA、受保护文件前后哈希、SOURCE_TRACE_MAP.csv 及 build log；审计写入 workflow_audits 下独立目录，更新 PROJECT_HANDOFF_LOG.md（仅增本轮记录，保留当前主线）。若无法编译或图像未核验，明确记录。
4. 在新的独立 Draft PR 交付，未获另行授权不得合并、不得改变 #63/#64 原 PR 或正式主分支。报告 PR、exact commit、实际改动文件、图号、引用统计、构建结果及未决问题。停止于作者审核。

## 6. 来源
本目录保存用户当轮认可文本；A/D 图注和引用风格来自 #63；数据及图像限制来自 #64 的 B_FACT_LOCK.csv、B_DESCRIPTOR_COMPARISON.csv、B_TENSILE_CURVE_ANALYSIS.csv、B_EDS_SOURCE_AND_SPATIAL_ALIGNMENT.md、B_FIGURE_ANNOTATION_AUDIT.md。Choo 的原文研究对象为 LPBF 316L，不能用来判定 B 的起裂位置或预存孔隙。未直接表征的局部机制为解释而非实测。
