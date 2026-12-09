# HEA_v7 §4.5 C 合金作者审阅稿集成、D→B→C→A 顺序及编译修正

状态：AUTHOR_TEXT_ACCEPTED_FOR_INTEGRATION / INTEGRATION_PENDING / FIGURE_QA_PENDING。
日期：2026-12-08。作者认可上一轮完整十一段 C 中文正文，要求 Codex 整合原文、图注、引用，按 D→B→C→A 撰写并修正截图排版问题。本目录仅为交付输入；未直接修改正式 LaTeX、图像或 BibTeX。

## 1. 基线与最新 Skill
- 以 PR #66 的 exact commit 2105c55d41b9e5fe09bbe85d9323fe51fb988953 或包含它的作者更新本地工作树为正文基线。先读最新 PROJECT_HANDOFF_LOG.md、REPOSITORY_MANAGEMENT.md；检查 git status 与未提交修改，禁止覆盖。
- 最新唯一 4.5 Skill 为 PR #65 exact commit 920110afeed658b4672caf1c9620e1e87a89049b 下 local_skills/hea-v7-s45-composition-mechanism/。#66 的 SKILL.md 未出现“论证优先，知识提炼后随引”最新版标题。核对并同步最新版 SKILL.md、references/chinese_style_and_citations.md、references/mechanism_claim_citation_examples.md、references/citation_pair_reverse_audit.md，保留更晚作者确认更新。无需改写已认可正文。
- 读取 C_APPROVED_ZH.md（11段，10处引用，9个唯一键）。只做必要的 LaTeX 转换、动态引用和明确授权的排版修正。不得新增机制、删减段落、恢复作者删除内容或把文献讨论改写为全文研究介绍。
- 仅在新的独立 Draft PR 工作，不合并或改动原 #63/#64/#65/#66、正式主分支。保留 A、B、D 已认可文字、1–4.4、模型、原始实验及冻结结果。整合 C 后仍保留 4.5 总结 TODO，待作者独立审核。

## 2. 顺序与引用
manuscript/latex/sections/04_results_discussion.tex 的 #66 版已按 D、B、C TODO、A 排列（D 第120行、B 第143行、C TODO 第169行、A 第171行；行号仅为定位提示）。把 C 的十一段正文替换 % TODO(S4.5-C)，不得移至 A 后或重排实验样品名称。
- 最终机制讨论和四个机制组图均按 D→B→C→A。A 用作强塑性平衡收束。已有 D/B/A 段落允许保留对其他合金的比较，不因顺序调整而删改科学内容。
- 图号必须由编译后的 \ref 自动确定。C 原稿的 Fig.13(a,a1,b,b1,c,d) 是旧顺序的暂定图号，全部换成对应 Fig.~\ref{fig:alloy_c_microstructure_fracture_eds} 子图引用；Fig.9(c,d) 对应总验证图现有 label（从最新源文件核实，不能凭号猜测）。现有 D/B/A 同样检查动态引用，禁止固定编号。
- #66 的 PR 描述称 B 在 Fig.12，实际源顺序应核对全篇编号和编译 .aux/.lof，不预设具体 Fig.10–13 编号；如存在其他浮动图，报告实际 D/B/C/A 图号和首次出现页。正文首次引用顺序、图组出现顺序和图注合金身份都要一致。先保持 A/B/D figure* 的现行版式，必要时仅调整浮动体位置；不要为了排序破坏原有总验证组图 a–d 或其他章节。
- 名义配比核验依据 #66 Table 5 及冻结成分记录：D Fe20Co16Ni34Cr24Al4Ti2；B Fe25Co19Ni23Cr23Al4Ti6；C Fe24Co20Ni23Cr23Al4Ti6；A Fe22Co21Ni32Cr16Al4Ti5。不要把历史 VC 标签或旧会话中的别名混入当前 A–D。

## 3. 图注和图环境
C 组图沿用 A/B 已确认的英文图注结构：
Microstructure, fracture morphology and elemental distribution of alloy C. (a, a1) Low- and high-magnification SEM micrographs; (b, b1) low- and high-magnification fractographs; (c) SEM image and EDS maps; (d) heatmap of within-channel robust deviations from median EDS signals along the line scan.

```latex
\begin{figure*}[!t]
\centering
\includegraphics[width=\textwidth,height=0.77\textheight,keepaspectratio]{figures/sem/C/Ccombo.png}
\caption{Microstructure, fracture morphology and elemental distribution of alloy C. (a, a1) Low- and high-magnification SEM micrographs; (b, b1) low- and high-magnification fractographs; (c) SEM image and EDS maps; (d) heatmap of within-channel robust deviations from median EDS signals along the line scan.}
\label{fig:alloy_c_microstructure_fracture_eds}
\end{figure*}
```

上述文件名仅为候选，按实际本地资产定位 ccombo/Ccombo 的大小写与扩展名；不凭空创建正式图。建议插入第2段 SEM 讨论附近，保持 D/B/A 同类版式。
- 核对原始图像、比例尺、放大框对应关系、线扫坐标单位、EDS 原始谱与面扫配准。CET、Unmelted particle、Microcracks 等图内标注须与现有原生证据核对；正文没有将颗粒成分、起裂位置或特定裂纹形成时序当成实测。未经作者授权不重绘或改变原图。
- #66 的 B 图只在本地存在，PR 采用缺图时 TeX warning；继续检查 B 图真实路径和 provenance，不能将占位图或缺图编译算成最终通过。若 B/C 图未归档或未获图像 QA，分别交付本地审阅稿与未决说明，禁止发布未批准图像。
- 不硬编码 normalized scan position 或 µm 单位，直到原轴定义核实。

## 4. 引用集成与证据核验
C 正文共10处 citation group、9个唯一文献键，Guo 使用2次。#66 已有4个键：
Varvenne2016_StrengtheningFCC、Liu2023_DED_PBF_Microstructure、Guo2025_CellDislocation、Pardoen2000_VoidCoalescence。
新增5个 DOI，见 C_NEW_REFERENCES.bib。先对最新版 manuscript/latex/bib/references.bib 进行 DOI 与 key 去重，若已存在同 DOI 则使用已有 key，并登记映射。不新增正文未引用的文献；采用现行 Elsevier BibTeX 样式，编号由编译自动生成。

| key | 具体物理命题 | 原文定位/证据范围 |
| --- | --- | --- |
| Zhao2024_CoCrNiCET | 异质形核及竞争生长限制原有棒状凝固胞延伸 | §3.3、Fig.8；https://par.nsf.gov/servlets/purl/10553130；应用于C的机制解释 |
| PartiallyMeltedPowder2023_DED | 残余固态颗粒可作为凝固形核位置 | 出版页 highlights、abstract、结论；https://doi.org/10.1016/j.ijmachtools.2023.104072；不得确认C颗粒成分或实际形核过程 |
| Kou2015_SolidificationCracking | 固相分离与搭接、液相补缩竞争 | Eqs.10–12；https://doi.org/10.1016/j.actamat.2015.01.034；不能判定Fe→Co使开裂敏感性升高多少 |
| Zheng2021_CETDeformationHEA | 不同方向滑移迹线交汇处的局部应变集中 | §4.3、Fig.13；https://doi.org/10.1016/j.addma.2020.101660；作者公开全文线索 https://19491962.s21i.faiusr.com/61/ABUIABA9GAAg2peyjQYovOKvjwM.pdf；C无EBSD或原位应变直接证据 |
| RiceTracey1969_VoidGrowth | 静水拉应力促进微孔扩展 | https://esag.harvard.edu/rice/020_RiceTracey_DuctileVoid_JMPS69.pdf；不反演C应力三轴度 |
既有 Liu、Guo、Pardoen、Varvenne 按最新 Skill 检查实际物理命题及适用边界。上述新增文献本轮核验出版元数据；机制原文位置沿用此前会话的核验记录，部分出版商全文访问受限。Codex 逐条锁定全文和位置并在审计中标明访问程度，若不支持正文命题则向作者报告，不擅改稿。

## 5. 截图对应的 LaTeX 排版修正
已定位 #66 的 04_results_discussion.tex 第120行：
```latex
D 作为延性优先候选，其名义配比为\newline Fe\(_{20}\)Co\(_{16}\)Ni\(_{34}\)Cr\(_{24}\)Al\(_{4}\)Ti\(_{2}\)。
```

截图首行在“为”之后被 \newline 强制截断，形成明显空白。删除此 \newline 并恢复自然行内排版，统一 A–D 化学式格式，例如：
```latex
D 作为延性优先候选，其名义配比为 Fe\(_{20}\)Co\(_{16}\)Ni\(_{34}\)Cr\(_{24}\)Al\(_{4}\)Ti\(_{2}\)。
```

若实际两栏排版仍发生 overfull 或不自然断行，可在元素单元之间局部使用 \allowbreak，并在四组合金中统一使用，优先保持元素符号与下标不可分割。不要使用 \newline、\\、缩小字号、强行扩展列宽、全局 \sloppy 来遮盖问题。不改变科学数值或化学式。核对该处编译前后页面截图，检查全篇相同问题、非法数学模式、缺字、引用溢出及 underfull/overfull 产生的可见异常；只改确实有问题的局部格式。

## 6. 实测数据与保护
- 原始拉伸数据来源：commit 15b6bae04ac95c8ba6a272c75f63bd3080f2b9b0，manuscript/latex/exp/tensile_authoritative_20261124/raw/{A,B,C,D}_1.csv；正式报告数值优先用于最终性能。正文 C 的 UTS 896.69 MPa、Rp0.2 578.10 MPa、EL 8.69%；原始最大采样应力 896.9286 MPa 对应应变 8.4979%，是不同提取口径，严禁把它静默替换报告值。
- 曲线前期最近原始采样点（C/A/D，MPa）：约1% 682.6311/742.7131/423.5286；约2% 746.1560/783.0152/442.5985；约4% 811.1732/819.2135/471.2617；约6% 853.2140/849.7477/494.8945；约8% 892.7327/881.0618/519.1226。A/D 峰值应变24.3221%/35.3408%。逐点核对，无平滑、无拟合。工程应力增量不是加工硬化率；代表性压痕对角线是按均值硬度与0.2 kgf 载荷推算。
- C 原生 EDS 区域定量、缺陷局部谱和原始面扫配准待核；不补造实际成分及强化贡献。原文中的局部机制属于基于表征与文献的解释，保持其限定。正文中的拉伸吸收功密度须与正式积分口径对账，不当作断裂韧性。
- 冻结数据、原始实验、模型、图像原始资产不变，A/B/D 科学文字保持原样，除动态交叉引用及截图所示排版修正外。

## 7. 编译、验收与交付
1. 按当前仓库实际 XeLaTeX/BibTeX 流程从干净构建目录完整编译至交叉引用稳定；不要使用旧 aux/bbl/lof 掩盖缺图、编号和引用问题。
2. 输出正文顺序、图号、图注、首引页码/实物页码核验表；检查正文无 undefined citations/references、duplicate labels/keys、missing files、missing characters、实质性 overfull box；记录其余警告并检查对应页面。
3. 逐页渲染 D/B/C/A 及相关图注和参考文献，检查两栏、化学式自然换行、页间浮动体顺序、图组大小、图与图注配对、编号与正文对应。单独给出 D 截图问题修正前后对照。
4. C 11段文字做排版归一化 diff（引用标签、公式及百分号转换除外）；A/B/D 文本做最小变更 diff；记录引用核验、源数据对账、保护文件哈希及实际图像 QA。报告缺失图像或文献访问等 blocker，不假称全通过。
5. 更新项目交接日志与独立审计目录；提交新的 Draft PR，报告 exact commit、实际编译日志、页数、图号、引用组/唯一文献/新增 DOI 数量、截图对照和待审核事项。停在作者审核节点，不合并。
