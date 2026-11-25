# HEA_v7 全文引用方式专项审核 v1.0（待作者确认）
日期：2026-11-25；审核人：ChatGPT；固定基线 PR #56 / 49f3fed26166d66001f93460cc894746036158f2。只读扫描五个已输入的章节，Introduction 保留。本文档不是正文修改授权，不替换引用键，不新增文献，不启动B/C撰写。

## 扫描结果
| 章节 | cite 命令数 | 明确作者领句数 | 处理 |
|---|---:|---:|---|
| 01_introduction | 17 | 10 | 引言承担研究背景介绍，全部保留 |
| 02_collaborative_screening_framework | 3 | 0 | 无作者领句；L4“不同研究中的……”属于数据来源说明，非机械引用 |
| 03_materials_methods | 8 | 3 | L34三处必改 |
| 04_results_discussion | 54 | 0 | 四处非人名综述式引导语建议调整，另有一处引文落点核对 |
| 05_conclusions | 0 | 0 | 占位 |
| 合计 | 82 | 13 | 引言以外3处明确机械引用；4处可优化间接引导语 |

统计按正文中实际 `\\cite{` 命令计数，不是文献数。明确作者领句按逐句“作者等＋引文＋研究动作”人工核对；早期报告把每行多个作者领句合并统计导致低估，引言本轮实为10处。其他正常的理论随引、数据来源随引及具体材料先例不视为机械引用。基线行号为固定commit的源码行号，不是PDF页码。

## A. 必改：3.2节作者领句三处（全部位于03_materials_methods.tex L34）

### C01
原文：Dunn 等~\\cite{Dunn2020_Matbench}在材料性能预测研究中，将成分和结构信息转化为描述符，并结合特征筛选与模型训练建立预测流程。

建议：材料的成分与结构信息可以通过描述符转化为机器学习模型的输入，并结合特征筛选建立材料性能预测模型~\\cite{Dunn2020_Matbench}。

依据：https://doi.org/10.1038/s41524-020-00406-3 （出版页，Matbench/Automatminer及基于描述符的模型）。避免将其特定嵌套交叉验证说成本文所用流程。

### C02
原文：Qi 等~\\cite{Qi2022_HEAIntermetallicML}结合相图和物理信息构建特征，对高熵合金中的固溶体及金属间相进行分类，并通过特征分析讨论相形成倾向。

建议：结合相图信息与元素物理性质构建的描述符，可用于高熵合金中固溶体及金属间化合物的分类与预测~\\cite{Qi2022_HEAIntermetallicML}。

依据：https://doi.org/10.1007/s44210-023-00017-9 （摘要，phase-diagram-based and physics-based features）。BibTeX key含2022而原条目year=2023，本轮不改key及书目。

### C03
原文：针对激光熔覆合金，Liu 等~\\cite{Liu2025_LaserCladPhaseML}将稀释率和碳当量纳入相预测特征，用于描述熔覆工艺和基板对相形成的影响。

建议：对于激光熔覆合金，稀释率和碳当量也可作为相预测模型的输入特征，以引入熔覆工艺及基板成分的影响~\\cite{Liu2025_LaserCladPhaseML}。

依据：https://www.sciencedirect.com/science/article/pii/S0254058424014111 （出版页摘要明确列出dilution rate and carbon equivalent）。这是外部研究实际特征，不暗示本项目冻结模型采用相同输入。

### L34 整段建议稿（提交作者审核；仅为替换建议）
任务标签确定后，需要构建能够反映材料物理性质的输入描述符。Fe、Co、Ni、Cr、Al 和 Ti 的原子分数确定了候选合金的成分配比，但仅凭元素含量难以充分描述相选择、晶格畸变、热力学稳定性及加工和测试状态的差异。将成分与结构信息转化为描述符，并结合特征筛选建立材料性能预测模型，是材料机器学习中常用的方法~\\cite{Dunn2020_Matbench}。在高熵合金的相预测中，结合相图信息与元素物理性质构建的描述符可用于固溶体及金属间化合物的分类~\\cite{Qi2022_HEAIntermetallicML}。对于激光熔覆合金，稀释率和碳当量也可作为相预测模型的输入特征，以引入熔覆工艺及基板成分的影响~\\cite{Liu2025_LaserCladPhaseML}。

## B. 建议优化：第四章间接综述式引导语（并非作者领句）
文件：04_results_discussion.tex

### C04 — L53
原文：相关激光熔覆研究表明，Ti 合金化能够调节 AlCoCrFeNi 基涂层中 B2 相的形成与分布，较高 Ti 含量下还可出现 Laves 相~\\cite{Yue2025_TiSpinodalCladding}。

建议：在 AlCoCrFeNiTi$_x$ 激光熔覆合金中，Ti 含量的变化能够调节 B2 相的形成与分布，较高 Ti 含量下还可形成 Laves 相~\\cite{Yue2025_TiSpinodalCladding}。

依据：https://doi.org/10.1016/j.jmrt.2024.12.123 （出版页，B2与Laves相；具体含量变化沿用既有原稿结论，正式采用前核对全文对应图表）。

### C05 — L118
原文：已有研究表明，FCC 高熵合金能够通过成分调节、快速凝固组织细化及变形亚结构调控，在保持较好塑性的同时获得较高强度，即使主要晶体结构相同，其硬度、强度和延性仍具有较大的调节范围 \\cite{Lin2020_SiFeCoCrNiSLM,Fan2021_StrengthHardnessHEA}。

建议：即使具有相近的 FCC 相结构，成分及凝固组织的差异仍可使合金表现出不同的强度和延性~\\cite{Lin2020_SiFeCoCrNiSLM}。Fan 文献应另用于硬度与强度关系的直接论点；如需完整保留原引用，则可另写“高熵合金的强度与硬度之间存在关联，其关系还需结合具体材料状态分析~\\cite{Fan2021_StrengthHardnessHEA}。”待作者结合全文决定是否迁移该引文至L112/L114，不自行移动或删引。

依据：Lin https://doi.org/10.1016/j.addma.2020.101340 （既有书目）；Fan https://www.met-adv.cn/EN/10.1007/s40195-021-01252-y （出版页/题名核对）。两个引文各自支撑具体命题，不再用并列引用笼统覆盖不同机制。本轮未复核Lin全文，不能借改句增加新机制事实。

### C06 — L120
原文：同组元激光熔覆合金的研究进一步表明，在较低 Al+Ti 含量范围内，Ti 的固溶强化作用较为显著，而较高的 Al/Ti 合金化水平还会促进枝晶间 B2 组织的形成~\\cite{Kaspar2023_LaserCladdedAlCoCrFeNiTi}。

建议：在 Al--Co--Cr--Fe--Ni--Ti 激光熔覆体系中，较低 Al+Ti 含量范围内 Ti 的固溶强化作用较为显著，进一步提高 Al/Ti 合金化水平还会促进枝晶间 B2 组织的形成~\\cite{Kaspar2023_LaserCladdedAlCoCrFeNiTi}。

依据：https://doi.org/10.1007/s44210-023-00023-x （同组元激光熔覆体系、微组织；既有文献核验结论保留）。不直接推断A–D实际B2相存在。

### C07 — L131
原文：激光重熔多主元合金的原位衍射研究表明，初生枝晶与后续凝固的枝晶间区域可以在保持 FCC 晶体结构的同时形成不同的局部化学组成，凝固后的元素互扩散又会在一定程度上减弱这种差异~\\cite{Schneiderman2021_InSituMnFeCoNiCu}。

建议：MnFeCoNiCu 多主元合金的原位同步辐射衍射结果显示，初生枝晶及后续凝固的枝晶间区域均可保持 FCC 晶体结构，但具有不同的局部化学组成；凝固后的固态互扩散又会在一定程度上减弱这种成分差异~\\cite{Schneiderman2021_InSituMnFeCoNiCu}。

依据：https://doi.org/10.1038/s41598-021-85430-z （出版页明确识别FCC dendrite solidification、FCC interdendritic region solidification、solid-state interdiffusion）。保留具体材料和方法；该句原引导语本身不是错误，修改是提高具体性。不能将该文献的局部相判定迁移为本研究EDS结论。

## C. 引文落点待核（不计入七处机械式引用）
04_results_discussion.tex L61：“B2 标签对 Ni×Al、Al 含量及 Ni/(Al+Ti) 较为敏感，这与相关研究中观察到的富 Ni、Al 有序 B2 相相对应。” 该句自身无紧邻引用，下一句引用Yue文献讨论Ti调控及Laves形成。核对具体富Ni/Al B2证据及原文后决定是否将现有引用落在对应命题处；禁止无依据移动/新增引文。

## D. 未来全文写作规则
- Introduction：可用作者＋具体材料/方法＋实际结果交代研究进展。
- Methods：方法、理论、计算式、材料物理依据随引；不重复综述。
- Results and Discussion：本研究图表陈述现象，文献支撑明确物理命题；保留外部文献的具体材料/工艺/条件，不能为消除作者姓名将特定结果泛化。引用优先紧随其所支持的命题。
- 不机械删除“已有研究表明”；当该引导语确有多篇文献归纳或证据来源的功能时可以保留。禁止改用另一种固定句首模板。
- 4.5 A 的8段已批准正文没有作者领句，不因本项审查重新润色；D两处为建议，不直接修改。
- 未重审全部76篇原文。本轮是引用句法及所涉及论文身份/术语和紧邻命题的定向核查。全文术语规范见 ACADEMIC_TERMINOLOGY_DICTIONARY.md 与 TERMINOLOGY_DICTIONARY.csv。
