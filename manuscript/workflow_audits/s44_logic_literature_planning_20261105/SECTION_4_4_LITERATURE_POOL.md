# §4.4 分论点文献池初版（真实身份、证据分级、跨章去重）

**阶段 RESEARCH_POOL / 不进入正式Bib。** 交叉核验：正式1–3章和4.1–4.2，共52个已用citation keys（包括当前PR38旧4.3的历史段落），另与作者2026-11-04批准4.3中的18个keys及主要DOI交叉对照。以下**7篇优先候选及2篇备用**未在正式4.3之前作为相同论点被引用，仍应在Codex工作流按统一 DOI 和发表家族重新机审。不为了避免重复而强行替换真正直接的来源。

证据等级：L1=已核身份；L2=作者/出版社摘要支持一般结论；L3=Codex旧审计已逐论点查原文并定位图/段，或本次正式HTML针对性复核；L4=确切定量图表复核。JIF=来自2026-10-29PR14 \`JOURNAL_JIF_VERIFICATION.csv\` 的官方 **2025 JIF**，2026新论文采用其所属期刊的**2025**指标，不能写成论文发表年份JIF。

## A. 正文优先选：5篇已建立具体证据的正式高质量原始研究

| ID | 完整文献身份 / DOI | 2025官方JIF与级别 | 4.4需要支撑的实际论点和定位 | 禁止扩大 |
|---|---|---|---|---|
| P44-01 | Khatamsaz, D., Vela, B., Singh, P. et al. **Bayesian optimization with active learning of design constraints using an entropy-based approach.** *npj Computational Materials* 9, 49 (2023). DOI **10.1038/s41524-023-01006-7** | 13.1，PR14 L3（Results Table1、Figs1–4） | 物理/化学可行区与多目标 Pareto 是不同设计层级；在Mo–Nb–Ti–V–W中按成分约束识别21个Pareto候选。优先用于从响应空间转向多目标优先级的一个实证方法类比 | 他们进行了**主动约束学习**，本研究是**冻结模型+全枚举后排序**，绝不写成本项目使用了主动学习/BO |
| P44-02 | Moitzi, F., Romaner, L., Ruban, A.V., Hodapp, M., Peil, O.E. **Ab initio framework for deciphering trade-off relationships in multi-component alloys.** *npj Computational Materials* 10, 152 (2024). DOI **10.1038/s41524-024-01342-2** | 13.1，PR14 L3（Fig1–3、7–8） | MoNbTi/ MoNbTiTa 强度与**内禀延性指数**的非支配折中、Pareto多位置的不同优化偏好。适合 Fig8b “不以综合平均挑一个最高分，而保留多样最优折中” | 延性D为**计算内禀指数**而非真实断裂延伸率，材料为难熔BCC体系，不得作为我方T3准确性证明 |
| P44-03 | Tan, X., Trehern, W., Sundar, A. et al. **Machine learning and high-throughput computational guided development of high temperature oxidation-resisting Ni-Co-Cr-Al-Fe based high-entropy alloys.** *npj Computational Materials* 11, 93 (2025). DOI **10.1038/s41524-025-01568-8** | 13.1，PR14 L3（原文Fig6、Fig7及Experimental validation） | 高维非等原子成分预筛后，结合ML、热力学相结构信息和**分相排序**选择少数候选进行氧化实验；适用于解释本节“角色覆盖与真实验证方向” | 目标为氧化不是延性、无Ti、不是316L熔覆，不得引用它证明T1–T5结果 |
| P44-04 | Feng, S., Sun, X., Cao, W., Chen, G. **Optimization of high-entropy alloy coating design using machine learning methods.** *npj Materials Degradation* 9, 164 (2025). DOI **10.1038/s41529-025-00709-0** | 7.5，PR14 L3（Results Pareto选择段、Fig2、Methods） | 对AlCrFeMoTi磁控溅射涂层，采用腐蚀厚度/硬度/模量多目标Pareto，并在非支配候选中根据性能与工艺可行性选择实际验证方案；支持A–D按不同角色而不只最高总分选样 | 磁控溅射、LBE腐蚀，与激光熔覆拉伸性质不同；不对照其绝对性能 |
| P44-05 | Huang, H., Yu, Y., Deng, W., Qian, Q., Zheng, H. **Breaking equiatomic constraints: knowledge-enhanced AI framework for function-oriented single-phase high-entropy alloy design.** *npj Computational Materials* 12, 209 (2026). DOI **10.1038/s41524-026-02071-4** | 13.1，PR14 L3（Fig4–5，样件XRD/EBSD/氧化） | 多元合金非等原子成分按功能选样，再用具体实验分别检验**相结构选择**和**目标功能**；可以支持A–D设计用途不同但实验都需真实指标检验的安排 | 他们的合金是CoCrFeNiMoMn、功能偏氧化，不可套用其最佳成分或预测性能 |

## B. 选择性备用（用来填确有必要的科学论点，不堆引用）

| ID | 完整文献/DOI | 证据等级 | 可能位置 | 适用界限 |
|---|---|---|---|---|
| P44-06 | Wei, Q., Wang, Y., Yang, G. et al. **Discovering novel lead-free solder alloy by multi-objective Bayesian active learning with experimental uncertainty.** *npj Computational Materials* 11, 10 (2025). DOI **10.1038/s41524-024-01480-7** | PR14 L3,官方2025JIF13.1 | 适用域/不确定性与实验验证的差别，预测空间越界引发偏差的具体外部实例 | 焊料体系+多轮主动学习，本项目T5只是适用域离散审查，绝不称本项目计算了它的贝叶斯方差/实验不确定性 |
| P44-07 | Rousseau, F., Belmonte, T., Sur, F., Nominé, A. **Inverse design of high-entropy superalloys using machine learning and generative artificial intelligence.** *Materials & Design* 266, 116097 (2026). DOI **10.1016/j.matdes.2026.116097** | 本轮出版社正式摘要 L2；2025JIF**PENDING**、原文L3待Codex | 比较接近本文的后处理决策流程：feasibility floor→Pareto→Ward-medoids形成兼具多样性的实验候选shortlist | 文中用了CVAE/generative模型，本文没有；摘要不能支持其定量结果，不把Ward-medoids写成我们的算法 |
| P44-08 | 《A machine learning framework augmented by generative models for accelerated design of refractory high-entropy alloys with superior strength-ductility synergy》 *Materials Science and Engineering A* 956, 149938 (2026), DOI **10.1016/j.msea.2026.149938** | PR14 C10 L3（用户PDF Sec2.3、4.1 Figs11–12、实验段），官方2025JIF **PENDING** | 其他强度/延性分任务SHAP与生成候选的实验核验先例，仅在4.4末段需要比较“候选响应到实验性状”时使用 | 难熔BCC/晶体变形机制不同，不能证明我方T1/T3预测有效；已有4.3机制解释尽量不重复 |

## C. 建议的正式正文实际引用分配（少而精）

- **Fig8a 成分二维投影：** §3.4已采用成分方法；原稿沿用 Aitchison/Greenacre 方法出处（若已有同论点无需新加），只有**零值处理、clr坐标原理**需要较具体的方法引用，优先 Greenacre et al. 2021 *Compositional Data Analysis*（DOI 10.1146/annurev-statistics-042720-124436，形式为综述/方法学，不纳入高IF原创论文池）。Figure8a自己的响应分布由冻结来源证明，外引不能替代。
- **Fig8b 非支配折中：** 优先 P44-02 实验/计算具体Pareto分区；P44-01 用于成分可行域条件区别Pareto，不重复§3.4公式定义。
- **Fig8c T5/适用域：** 主要引用前文已经建立的性质（训练覆盖/模型误差），数值自己证明；如需要外部不同分布时的预测偏差例证可用P44-06，严禁把外部主动学习说成本项目。
- **五剖面/角色：** P44-03 与P44-04任选1–2篇，分别强调“材料相结构支持+排序的实验反馈”和“非支配解按工艺可行性进一步选择”，不对每一项T1–T5重复加文献。
- **A–D从计算优先级引出实验：** P44-05为外部验证设计先例，或选择P44-07在全文L3核实后替换，不给自己结果贴“实验已证明”。

## D. 科学空缺、Codex搜索关键词及验收

| gap | 缺少的真实证据 | 精准英文检索式 | 验收标准 |
|---|---|---|---|
| GAP44-01 | 4目标Pareto真实的T1–T4联合分布/前沿分组形态，A–D坐标与是否“高响应区域聚集” | 内部 \`11_REP_CAND_FULL_RANKING.csv\`; \`FIG8 source fig8_compmap_coordinates_v7.csv\` | 原始表只读抽取，完整数目及源哈希/字段对应，按图实际证据量化 |
| GAP44-02 | A–D五profile实际排名、f20/f50/f100与200扰动中位秩/IQR | 内部 \`09_REFERENCE_PROFILE_SCALARIZATION.csv\`, \`weight perturbation consensus 20260514\` | 找原始冻结文件；缺项写 SOURCE_MISSING，不重算、不拟合 |
| GAP44-03 | 当前Fig8的(a)(b)(c)真实拼图顺序及二维相对位置、七组标记删除与零值显示偏移 | \`build_fig8_compmap_cloud_v8.py\`, \`fig8.png\`, \`fig8.tex\` | 实际打开图片与源码、坐标和图注核对；后续经批准才能重绘 |
| GAP44-04 | A–D如何从前沿+profile+敏感性严格形成实验角色 | \`A-D Pareto profile shortlist diversity validation composition HEA\` / 项目原始选择日志 | 必须有冻结评分+选样记录，非凭模型预测事后解释 |
| GAP44-05 | 多目标成分设计后按彼此差异选实验shortlist的新原始论文 | \`high entropy alloy constrained pareto diversity selected experimental candidates medoids feasibility 2024 2026\` | P44-07全文核到具体Fig/Methods和2025官方JIF；与pre4.4 DOI核对 |

**阶段结论**：已有足够高质量文献支撑4.4的方法背景和科学解释；关键不足是**自身冻结图件、四组扰动与选样证据的实际追溯**，不能用引用填补。优先完成这些内部数据和Figure8/9的科学对照，再对作者交付完整4.4中文稿。所有新引用优先确认官方IF2025>=6（P44-01/02/03/04/05/06已由PR14核）；P44-07/08未核不计合格。
