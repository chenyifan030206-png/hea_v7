# A/VC-4 与 B/VC-1 的实验响应及非 L1$_2$ 机制分析

## 1. 结论摘要

本报告比较 A/VC-4 与 B/VC-1 的冻结机器学习角色、XRD、SEM、EDS 线扫和单次室温拉伸结果。按用户要求，**本报告不采用 L1$_2$ 作为解释变量，也不讨论其存在与否**。

主要结论如下。

1. A 对应 VC-4（Fe22Co21Ni32Cr16Al4Ti5），冻结角色为 **ductility-safe and phase-compatible**，Pareto rank 0，T3 = 0.751，T4 = 0.979，但处于 out-of-domain。B 对应 VC-1（Fe25Co19Ni23Cr23Al4Ti6），冻结角色为 **near-domain phase-safe**，Pareto rank 0，T1 = 0.844、T2 = 0.945、T4 = 0.979、T5 = 0.750。
2. 两者 XRD 均以 FCC 基本峰组为主，当前数据未解析出足以支持高体积分数 BCC/B2、Laves 或 sigma 的独立峰组。B 的平均 FCC 峰宽约为 A 的 1.97 倍，但峰宽同时受晶畴尺寸、微应变、缺陷和仪器展宽影响，不能单独换算成位错密度或相含量。
3. A 的腐蚀态 SEM 呈连续、定向的柱状/胞状枝晶层级；B 呈更明显的胞状主体与深色胞间网络。深色网络可能来自腐蚀响应、成分偏聚、第二组分或局部缺陷，现阶段不能直接命名为裂纹或特定相。
4. 单次拉伸中，A 的仪器报告值为 Rp0.2 = 762.5 MPa、UTS = 922.2 MPa、总延伸率 75.5%；B 的 UTS = 719.9 MPa、总延伸率 0.7%，且未报告 Rp0.2。A 显示长距离持续承载与加工硬化，B 接近线性加载后早断。由于视频引伸计数据存在复位/丢点，本报告只把横梁位移用于曲线形状对照，总延伸率仅引用仪器报告值；两种成分目前均只有一件试样，不能给出统计显著性。
5. 最可信的非 L1$_2$ 解释不是“名义成分直接决定强塑性”，而是：**名义成分改变 FCC 稳定性与局部偏聚驱动力；激光熔覆的稀释、熔池流动、热梯度和快速凝固将其转化为不同的胞状/枝晶层级与界面化学；连续、可协调的异质结构可促进位错储存和持续加工硬化，而连续胞间弱化区或工艺缺陷可触发局部化与早断。** 当前证据支持这一框架，但尚不足以确定 B 的早断究竟由胞间化学脆化、孔隙/未熔合、试样加工缺口、织构还是其组合主导。

## 2. 数据与证据边界

### 2.1 样品映射

| 实验标识 | 验证成分 | nominal composition (at.%) | 冻结候选 ID | 主角色 | AD 状态 |
|---|---|---|---|---|---|
| A | VC-4 | Fe22Co21Ni32Cr16Al4Ti5 | CAND_28842 | ductility-safe and phase-compatible | out-of-domain |
| B | VC-1 | Fe25Co19Ni23Cr23Al4Ti6 | CAND_46825 | near-domain phase-safe | near-domain |

![A/B nominal chemistry and frozen evidence scores](../../figures_demo/raw_data_vc4_vc1_mechanism/20260729/fig1_vc4_vc1_nominal_chemistry_ml_evidence.png)

这里的 T1--T5 是冻结筛选证据，不是实验测量值。T1--T4 分别表示 hardness-benefit、strength-threshold、ductility-safety 和 phase-compatibility evidence；T5 是 applicability-boundary evidence，不是 Pareto objective。尤其需要注意，A 的 out-of-domain 状态意味着其数值可用于角色审查，但不应被解释成具有与 B 相同的文献域支持强度。

### 2.2 数据完整性和限制

- XRD：A/B 各有一条原始衍射曲线；本轮 raw-data 文件与 2026-07-23 XRD 包逐字节一致，因此沿用已审计处理结果。
- SEM：包含两张大幅拼图和四张 1.00/2.00 kX 原始 TIF。现有图像为腐蚀态二次电子像，灰度不等同于相或成分。
- EDS：四条线扫为计数通道，不是校准后的 at.% 或 wt.%；不同元素通道的绝对计数不能互相比大小。派生图只做通道内归一化和稳健偏差显示。
- 拉伸：A/B 各一件板状试样，试验速度 1 mm min$^{-1}$，平行段 5 mm。视频引伸计序列存在复位/失锁，因此不能从原始 CSV 重建可靠的全程工程应变。
- 尚缺：粉末与实际涂层定量成分、重复拉伸、断口 SEM、孔隙率/CT、EBSD 相图与取向、BSE-EDS/EPMA 面扫、TEM/SAED。

## 3. 冻结机器学习预期与实验结果

| 指标 | A/VC-4 | B/VC-1 | 解释 |
|---|---:|---:|---|
| T1 hardness benefit | 0.541 | 0.844 | 冻结筛选预期 B 的强化收益更高 |
| T2 strength threshold | 0.457 | 0.945 | 冻结筛选预期 B 更接近高强标签 |
| T3 ductility safety | 0.751 | 0.349 | 冻结筛选预期 A 的延性安全证据更强 |
| T4 phase compatibility | 0.979 | 0.979 | 两者均具有高相兼容性证据 |
| T5 applicability boundary | 0.350 | 0.750 | B 的文献域支持更强；A 为外推验证位置 |
| Pareto rank | 0 | 0 | 均在第一非支配前沿 |

实验与冻结证据有一处一致和一处明显反差。A 的长塑性段与较高 T3 方向一致；两者以 FCC 基本峰为主，也与高 T4 的筛选方向相容。但实验中 A 的 UTS 高于 B，与 T1/T2 的相对排序相反。这个反差不能直接标记为模型错误，原因是模型评估的是**名义成分在文献数据中的 task-wise surrogate response**，而拉伸测得的是经历粉末制备、熔池稀释、快速凝固、热循环、试样切取和表面加工后的实际涂层/沉积体。两者之间存在尚未量化的 composition-transfer 和 defect-state 中间层。

## 4. 实验事实

### 4.1 拉伸响应

![A/B tensile response](../../figures_demo/raw_data_vc4_vc1_mechanism/20260729/fig2_vc4_vc1_tensile_response.png)

| 样品 | 截面积 (mm$^2$) | Rp0.2 (MPa) | UTS (MPa) | 最大载荷 (kN) | 仪器报告总延伸率 (%) |
|---|---:|---:|---:|---:|---:|
| A/VC-4 | 2.8457 | 762.5 | 922.2 | 2.624 | 75.5 |
| B/VC-1 | 2.8000 | 未报告 | 719.9 | 2.016 | 0.7 |

A 在屈服后继续承载并逐步升至 UTS，说明在该试样中塑性变形没有立即局部化，存在持续加工硬化。B 则在达到约 720 MPa 后迅速失载，说明该试样的有效塑性储备极低。这里不能把 A 的 75.5% 直接当作已经可靠复现的材料常数：短标距、单试样以及视频引伸计异常均要求用至少三件试样和独立标距测量复核。报告中的弹性模量数值（A 11.846 GPa、B 58.630 GPa）明显受装夹/顺应性/应变测量影响，本报告不用于机理推断。

### 4.2 SEM 组织

![A/B SEM comparison](../../figures_demo/raw_data_vc4_vc1_mechanism/20260729/fig4_vc4_vc1_sem_microstructure.png)

A 显示沿热流方向延伸的连续柱状/胞状枝晶区域，胞间起伏存在但整体骨架连续。B 的主体单元更接近等轴或短柱状胞体，胞间深色网络更醒目，部分区域呈连通或半连通形态。因为图像是腐蚀态 SE2 像，B 的深色区域至少有四种竞争解释：局部成分差异造成的腐蚀选择性、细小第二组分、孔隙/脱落、或真实微裂纹。没有 BSE、截面抛光未腐蚀像、断口和元素面分布时，不能在这些解释之间作唯一选择。

### 4.3 EDS 线扫

![A/B EDS line scans](../../figures_demo/raw_data_vc4_vc1_mechanism/20260729/fig3_vc4_vc1_eds_line_scans.png)

跨界面线扫均显示从 316L 基板侧向涂层侧的多元素响应变化。数据驱动变化点位于 A 线扫约 124.0 µm、B 线扫约 55.8 µm，但两条线的起点、总长度和几何路径不同，因此这两个数值只用于**扫描配准**，不能比较为物理稀释层宽度。

局部线扫中，A 与 B 都存在通道内化学调制。B 在约 2.7--3.5 µm 位置出现一组空间上较集中的相对变化：Al、Cr、Fe 通道降低，而 Ti、Co、Ni 通道升高。它与 SEM 中明显胞间对比在方向上相容，提示 B 可能具有更集中的局部成分分配；但由于数据是计数且没有标准化，这一现象只能写成“共定位的通道调制”，不能报告为元素富集百分比，也不能据此命名为 B2 或其他相。A 也存在明显通道调制，但在本条局部线扫上呈多个较宽的起伏区，而非 B 中约 3 µm 附近的单一强对比区。

### 4.4 XRD

![A/B XRD comparison](../../figures_demo/xrd_vc4_vc1/20260723/vc4_vc1_xrd_comparison.png)

两种样品均显示 FCC(111)、FCC(200) 和 FCC(220) 基本峰组。A 的三个主峰约位于 43.7925°、50.9054°、74.7637°，B 约位于 43.6017°、50.7266°、74.6032°。峰位整体偏移可由样品高度/零点误差解释，因而不据此声称残余应力或晶格收缩。A 和 B 的平均 FCC FWHM 分别为 0.1279° 和 0.2516°。依据 Williamson--Hall 原理，峰宽是晶畴尺寸、微应变和仪器贡献的叠加；当前只有有限峰组且没有标准样品的仪器展宽校正，所以只能结论为“B 的 FCC 基本峰更宽”，不能继续换算位错密度或晶粒尺寸。

## 5. 非 L1$_2$ 机制链

### 5.1 第一层：名义成分定义不同的化学起点

A 比 B 高 9 at.% Ni、低 7 at.% Cr、低 3 at.% Fe，并少 1 at.% Ti；两者 Al 相同。Ni 增加通常有利于 FCC 化学环境，而提高 Fe/Cr 并降低 Ni 会改变价电子浓度、混合焓和相间分配倾向。冻结模型因此给 A 更高的 FCC probability（0.930 vs 0.902），同时给 B 更高的 BCC probability（0.255 vs 0.001）。这只是模型响应，不是实际相分数。当前 XRD 未解析出独立的高体积分数 BCC/B2 峰组，因此最稳妥的表述是：**B 位于相竞争敏感性更高的名义化学位置，但现有衍射证据仍以 FCC 基本峰为主。**

FCC 多主元固溶体的强度可以来自位错与局部浓度波动、尺寸失配和弹性失配的相互作用，而不要求析出相 [5--7]。局部化学有序或成分涨落还可改变层错能和位错路径的粗糙度 [9--11]。这些机制说明 A 的较高 Ni 和 B 的较高 Cr/Fe/Ti 不仅影响平均相稳定性，也可能改变 FCC 基体的滑移阻力与加工硬化路径；但本项目尚无原子尺度证据，因此只能作为材料学解释框架。

### 5.2 第二层：激光熔覆把名义化学转换为实际组织

激光熔覆中的基板稀释、Marangoni 流动、凝固速度和热梯度共同决定实际涂层成分和枝晶生长。金属增材研究表明，快速凝固可以形成熔池、柱状晶、亚微米胞状结构、位错网络和胞壁偏聚等多尺度层级 [17--21]。在相邻 Al--Co--Cr--Fe--Ni--Ti 体系中，激光沉积后的 as-built 组织随 Al+Ti 和基体比例发生明显的枝晶/胞间分配变化，目标成分与实测成分也需要逐层核对 [28]。Co--Cr--Fe--Ni 涂层研究进一步证明，基板稀释足以改变相结构和力学响应 [29]。

A 的连续定向枝晶表明其凝固前沿具有较稳定的择优生长；如果胞壁和胞内的强度差适中，这类层级结构可以存储位错并维持稳定加工硬化，类似激光制造 FCC 合金中报道的机制 [17,19]。B 更醒目的胞间网络说明凝固末期组分或腐蚀响应更集中。若这些网络只是连续的成分调制且界面结合良好，它们也可能强化；若它们包含脆性组分、孔隙、未熔合或腐蚀脱落，则会转化为贯通弱路径。两类结果的差异不在于“有无胞状结构”，而在于**胞间对比的化学性质、连续性、界面承载能力和缺陷状态**。

### 5.3 第三层：A 的持续加工硬化路径

A 的载荷曲线在屈服后持续上升，说明位错存储速率在较大变形区间内足以抵消动态回复和截面减薄。FCC 合金中，位错滑移、交滑移、部分位错活动和在适当应力下启动的孪生均可延长加工硬化区间 [2--4,8]。激光制造形成的胞壁、低角度边界和固溶偏聚还可提供分级障碍，使位错在多个长度尺度上累积 [17,19]。

对 A 最可信的现阶段解释是“FCC 固溶基体 + 连续凝固层级 + 位错储存”的组合。这个解释与 A 的 FCC 主峰、连续柱状/胞状形貌和长塑性载荷段同时相容，而且不要求假设当前未被观测的纳米析出相。是否存在孪生、层错或高密度胞壁位错必须由变形前后 EBSD/TEM 验证，不能从拉伸曲线形状单独得出。

### 5.4 第四层：B 的早断更可能由局部化控制

B 的 nominal T1/T2 较高，但实际 UTS 和总延伸率均低于 A。若仅用平均基体强度解释，这一结果难以成立；更合理的是 B 的有效承载截面或局部稳定性先失效。金属激光制造中的孔隙、未熔合颗粒和不规则缺陷可作为裂纹起点，显著降低应变至断裂 [22--24]。同时，边界偏聚既可能通过位错钉扎强化，也可能在化学反差过强、界面连续或出现脆性组分时促进应变局部化 [25,26]。

B 的 SEM 深色胞间网络、约 3 µm 处的共定位 EDS 通道调制、较宽的 FCC 峰以及早断现象共同支持“B 具有更强局部异质性”的判断，但尚不能区分以下四条路径：

1. **胞间化学弱化路径**：凝固末期组分分配形成连续低韧性区域，裂纹沿胞间传播。
2. **工艺缺陷路径**：孔隙、未熔合或试样边缘缺口缩小有效承载截面并提前起裂。
3. **织构/取样路径**：柱状晶或熔池方向相对拉伸轴不利，导致滑移协调不足。
4. **复合路径**：局部化学反差与几何缺陷叠加，使名义上较高的基体强度无法转化为整体 UTS 和延性。

在没有断口 SEM、未腐蚀 BSE、CT 和 EBSD 前，不应把 B 定义为“本征脆性合金”，也不应把深色网络称为裂纹、B2 或其他特定相。

### 5.5 为什么机器学习排序与单次拉伸不矛盾

冻结模型没有使用本次熔覆后的 actual coating composition、孔隙、熔池几何、胞间偏聚、织构或试样加工状态。它预测的是文献域内 nominal-composition-derived evidence。B 的 T1/T2 高说明其名义化学具有高强化信号；实验早断则说明该信号可能被 composition transfer、局部组织或缺陷状态截断。A 的 out-of-domain 身份也意味着其优秀实验响应具有重要验证价值，但不能反向把 T1/T2 数值改写或重排。

因此，当前最有信息量的结论不是“模型选错了 B”，而是：**强度证据需要通过工艺可实现性和局部组织连续性才能兑现；T5/AD 审查也不能代替实际 composition-transfer 与 defect-state 表征。** 这正是 experimental-feedback route 应增加的证据层，而不是修改冻结排名。

## 6. 需要优先完成的验证

1. **重复拉伸**：每种成分至少 3 件；使用可靠引伸计或 DIC，报告均值、标准差、屈服、均匀延伸和总延伸。优先确认 A 的 75.5% 与 B 的 0.7% 是否可复现。
2. **断口 SEM + 断面 EDS**：定位 B 的起裂源，区分韧窝、解理/准解理、胞间断裂、孔隙和未熔合。
3. **未腐蚀截面 BSE + 定量 EPMA/WDS**：测量胞内/胞间及基板到涂层的 Fe、Cr、Ni、Co、Al、Ti at.%；给出实际涂层平均成分和偏聚幅度。
4. **X-ray CT 或金相统计**：量化孔隙率、最大缺陷尺寸、形貌与相对拉伸方向。
5. **EBSD**：获得 FCC/BCC 相图、晶粒尺寸、柱状晶取向、KAM/GND proxy 和断裂附近局部取向差。
6. **TEM/SAED/STEM-EDS**：仅在前述结果指向纳米尺度界面或第二组分时开展，用于确认胞壁位错、层错/孪晶和相结构。本报告不预设 L1$_2$ 路径。
7. **显微硬度/纳米压痕网格**：跨胞内、胞间、熔合区和涂层厚度建立局部强度分布，判断 B 是否存在高硬脆弱网络。

## 7. 30 篇机制文献及本项目用途

以下文献均通过 DOI/出版社页面核对。完整 evidence level、用途和 claim limit 见 `LITERATURE_EVIDENCE_MATRIX_30.csv`。

1. Cantor B, Chang ITH, Knight P, Vincent AJB. *Microstructural development in equiatomic multicomponent alloys*. **Materials Science and Engineering A** (2004). [DOI](https://doi.org/10.1016/j.msea.2003.10.257). FCC 多主元基线。
2. Otto F et al. *The influences of temperature and microstructure on the tensile properties of a CoCrFeMnNi high-entropy alloy*. **Acta Materialia** (2013). [DOI](https://doi.org/10.1016/j.actamat.2013.06.018). FCC 滑移与组织依赖拉伸。
3. Gludovatz B et al. *A fracture-resistant high-entropy alloy for cryogenic applications*. **Science** (2014). [DOI](https://doi.org/10.1126/science.1254581). 持续变形机制与损伤容限。
4. Gludovatz B et al. *Exceptional damage-tolerance of a medium-entropy alloy CrCoNi at cryogenic temperatures*. **Nature Communications** (2016). [DOI](https://doi.org/10.1038/ncomms10602). 稳态加工硬化、位错与纳米孪晶。
5. Toda-Caraballo I et al. *Modelling solid solution hardening in high entropy alloys*. **Acta Materialia** (2015). [DOI](https://doi.org/10.1016/j.actamat.2014.11.014). 多主元固溶强化。
6. Varvenne C, Luque A, Curtin WA. *Theory of strengthening in fcc high entropy alloys*. **Acta Materialia** (2016). [DOI](https://doi.org/10.1016/j.actamat.2016.07.040). 局部浓度涨落与位错阻力。
7. Wu Z, Gao Y, Bei H. *Thermal activation mechanisms and Labusch-type strengthening analysis for a family of high-entropy and equiatomic solid-solution alloys*. **Acta Materialia** (2016). [DOI](https://doi.org/10.1016/j.actamat.2016.08.047). FCC 浓合金热激活流动。
8. Laplanche G et al. *Reasons for the superior mechanical properties of medium-entropy CrCoNi compared to high-entropy CrMnFeCoNi*. **Acta Materialia** (2017). [DOI](https://doi.org/10.1016/j.actamat.2017.02.036). 层错能、部分位错、孪生与硬化。
9. Ding J et al. *Tunable stacking fault energies by tailoring local chemical order in CrCoNi medium-entropy alloys*. **PNAS** (2018). [DOI](https://doi.org/10.1073/pnas.1808660115). 局部化学有序调控层错能。
10. Li QJ, Sheng H, Ma E. *Strengthening in multi-principal element alloys with local-chemical-order roughened dislocation pathways*. **Nature Communications** (2019). [DOI](https://doi.org/10.1038/s41467-019-11464-7). 粗糙位错路径与晶格摩擦。
11. Tong Y et al. *Tuning element distribution, structure and properties by composition in high-entropy alloys*. **Nature** (2019). [DOI](https://doi.org/10.1038/s41586-019-1617-1). 成分涨落、交滑移与应变硬化。
12. Guo S et al. *Effect of valence electron concentration on stability of fcc or bcc phase in high entropy alloys*. **Journal of Applied Physics** (2011). [DOI](https://doi.org/10.1063/1.3587228). FCC/BCC 经验趋势及其边界。
13. Ma E, Wu X. *Tailoring heterogeneities in high-entropy alloys to promote strength-ductility synergy*. **Nature Communications** (2019). [DOI](https://doi.org/10.1038/s41467-019-13311-1). 多尺度异质性综述。
14. Miracle DB, Senkov ON. *A critical review of high entropy alloys and related concepts*. **Acta Materialia** (2017). [DOI](https://doi.org/10.1016/j.actamat.2016.08.081). HEA 概念与过度归因边界。
15. Brif Y, Thomas M, Todd I. *The use of high-entropy alloys in additive manufacturing*. **Scripta Materialia** (2015). [DOI](https://doi.org/10.1016/j.scriptamat.2014.11.037). HEA 激光增材的非平衡组织。
16. Joseph J et al. *Tension/compression asymmetry in additive manufactured face centered cubic high entropy alloy*. **Scripta Materialia** (2017). [DOI](https://doi.org/10.1016/j.scriptamat.2016.10.023). 织构、滑移/孪生与加载路径。
17. Zhu ZG et al. *Hierarchical microstructure and strengthening mechanisms of a CoCrFeNiMn high entropy alloy additively manufactured by selective laser melting*. **Scripta Materialia** (2018). [DOI](https://doi.org/10.1016/j.scriptamat.2018.05.015). 熔池--柱状晶--胞状结构--位错层级。
18. Qiu Z et al. *Cryogenic deformation mechanism of CrMnFeCoNi high-entropy alloy fabricated by laser additive manufacturing process*. **International Journal of Lightweight Materials and Manufacture** (2018). [DOI](https://doi.org/10.1016/j.ijlmm.2018.02.001). 激光制造 FCC HEA 的位错主导变形。
19. Wang YM et al. *Additively manufactured hierarchical stainless steels with high strength and ductility*. **Nature Materials** (2018). [DOI](https://doi.org/10.1038/nmat5021). 凝固胞、低角度界面、偏聚与渐进硬化。
20. DebRoy T et al. *Additive manufacturing of metallic components: process, structure and properties*. **Progress in Materials Science** (2018). [DOI](https://doi.org/10.1016/j.pmatsci.2017.10.001). 工艺--热史--凝固--组织框架。
21. Herzog D et al. *Additive manufacturing of metals*. **Acta Materialia** (2016). [DOI](https://doi.org/10.1016/j.actamat.2016.07.019). 快速凝固、织构和缺陷综述。
22. Khairallah SA et al. *Laser powder-bed fusion additive manufacturing: physics of complex melt flow and formation mechanisms of pores, spatter, and denudation zones*. **Acta Materialia** (2016). [DOI](https://doi.org/10.1016/j.actamat.2016.02.014). 熔池流动与孔隙形成。
23. Wang Z et al. *Premature failure of an additively manufactured material*. **NPG Asia Materials** (2020). [DOI](https://doi.org/10.1038/s41427-020-0212-0). 孔隙/未熔颗粒诱发早断。
24. Choo H et al. *Deformation and fracture behavior of a laser powder bed fusion processed stainless steel: in situ synchrotron X-ray computed microtomography study*. **Additive Manufacturing** (2021). [DOI](https://doi.org/10.1016/j.addma.2021.101914). 未熔合缺陷形貌/方向与断裂。
25. Park JM et al. *Nano-scale heterogeneity-driven metastability engineering in ferrous medium-entropy alloy induced by additive manufacturing*. **Acta Materialia** (2021). [DOI](https://doi.org/10.1016/j.actamat.2021.117426). 胞壁位错和溶质偏聚。
26. Thapliyal S et al. *Segregation engineering of grain boundaries of a metastable Fe-Mn-Co-Cr-Si high entropy alloy with laser-powder bed fusion additive manufacturing*. **Acta Materialia** (2021). [DOI](https://doi.org/10.1016/j.actamat.2021.117271). 边界偏聚与凝固层级。
27. Feng R et al. *Enhancing fatigue life by ductile-transformable multicomponent B2 precipitates in a high-entropy alloy*. **Nature Communications** (2021). [DOI](https://doi.org/10.1038/s41467-021-23689-6). 用作 B2 声称所需多技术验证标准；本报告不据此指认 A/B 相。
28. Kaspar J et al. *Combinatorial alloy design and microstructure evolution in laser-cladded Al-Co-Cr-Fe-Ni-Ti compositionally complex alloys*. **High Entropy Alloys and Materials** (2023). [DOI](https://doi.org/10.1007/s44210-023-00023-x). 与本项目最接近的化学/工艺对照。
29. Wang et al. *Dilution induced variation of microstructure and mechanical properties on Co-Cr-Fe-Ni high entropy alloy coatings prepared by laser cladding*. **Surface and Coatings Technology** (2024). [DOI](https://doi.org/10.1016/j.surfcoat.2024.131256). 稀释改变实际成分、组织和性能。
30. Williamson GK, Hall WH. *X-ray line broadening from filed aluminium and wolfram*. **Acta Metallurgica** (1953). [DOI](https://doi.org/10.1016/0001-6160(53)90006-6). XRD 峰宽的尺寸/应变非唯一性。

## 8. 可用于后续正文的谨慎表述

> A/VC-4 and B/VC-1 both retained an FCC-dominant diffraction signature after laser deposition, yet they developed markedly different solidification morphologies and tensile responses. A/VC-4 exhibited a continuous directional cellular/dendritic hierarchy and sustained load-bearing after yielding, whereas B/VC-1 showed a more pronounced intercellular network and failed at low reported elongation. Together with the counts-only EDS line scans, these observations indicate that composition transfer and solidification-scale chemical heterogeneity are necessary intermediate variables between nominal-composition surrogate evidence and coating-level mechanical response. The present data do not identify a unique phase or fracture mechanism; quantitative composition mapping, defect statistics, EBSD and fractography are required to distinguish beneficial cellular heterogeneity from intercellular weakening or process-defect-controlled failure.

该段只适合作为待审批文字。当前不应写入 active LaTeX，直至重复拉伸、断口与定量成分证据完成。
