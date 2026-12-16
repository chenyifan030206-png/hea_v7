# HEA_v7 文献语言蒸馏报告 v1.0

## 1. 语料口径

项目可见 14 个 PDF 文件，排除一个同 DOI 的 Gao 2024 重复文件后为 13 篇，合计 170 页。使用 pdftotext 读取全部 PDF 文本；12 篇取参考文献标题之前的文本，Nature 2025 单独取主文和 Methods（第1–7页，剔除 Online content/参考文献及 Data availability 之后部分），得到覆盖 142 页（含截断页）的统计文本，约 88,522 个英文正则词元。统计对象为 99 组预设表达，逐篇计数与页码索引见 CSV；脚本可重跑。计数采用大小写归一、软连字符与换行处理、部分复数/变体匹配，仍可能受到双栏、图表文字、分页及断字的影响。包含标题、图注、表格、页眉等前参考文献文本，并非严格正文词数。Nature Extended Data 不纳入统计。本次没有手工逐句标注全部全文，也没有做可靠的 POS/语态比例统计；不编造句长均值、被动句占比或作者 AI 使用情况。

## 2. 量化结果与写作选择

| 表达（按匹配规则） | 次数 | 出现论文数/13 | 采用方式 |
|---|---:|---:|---|
| yield strength | 182 | 6 | 力学指标术语固定 |
| we | 175 | 13 | 可以用第一人称，不机械改被动 |
| machine learning | 145 | 13 | 不换成 AI-driven paradigm |
| high-entropy alloy | 132 | 12 | 高熵合金标准拼法 |
| laser cladding | 111 | 4 | 工艺固定名称 |
| descriptor | 91 | 8 | 区分材料描述符与模型特征 |
| however | 83 | 13 | 真实转折可使用 |
| as shown in | 81 | 11 | 图文连接常见，但不要段段相同开头 |
| significantly | 74 | 12 | 已发表常见，使用仍要看依据 |
| phase structure | 68 | 9 | 按相结构语义使用，不替代相含量 |
| in this study/work | 65 | 12 | 引言末尾可用，不连续重复 |
| compared with/to | 62 | 13 | 全文倾向 compared with |
| therefore | 56 | 12 | 用于有真实推导关系的位置 |
| SHAP value | 55 | 8 | 解释模型输出 |
| composition space | 46 | 10 | 比抽象 landscape 更明确 |
| indicates that | 41 | 11 | 由结果支持的解释 |
| surrogate model | 35 | 4 | 代理模型术语 |
| multi-objective | 34 | 7 | 多目标筛选/优化按实际区分 |
| microhardness | 30 | 4 | 显微硬度 |
| consistent with | 27 | 11 | 对照证据，不宣称因果证明 |
| attributed to | 27 | 11 | 已具足够因果证据才使用 |
| experimental validation | 21 | 10 | 实验验证而非虚构独立测试集 |
| suggests that | 14 | 8 | 提示解释 |
| feature selection | 13 | 6 | 使用明确操作名 |
| Pareto front | 10 | 4 | 优先于 front-structured priority |
| strength–ductility synergy | 8 | 2 | 已有实际用法；与 balance 区分 |
| strength–ductility trade-off | 6 | 5 | 具体性能折中 |
| evidence line / ductility safety / reference profile / hardness benefit | 各0 | 各0 | 不作为领域通行术语；必要项目指标单独定义 |
| delve / seamless / holistic | 各0 | 各0 | 不推荐空泛词；零检出不等于禁用 |

计数以 phrase_summary.csv 为准，词组族不保证每一变体都是同样拼法。0 次不证明其他论文不存在该词；低频术语如 FWHM、CET、microvoid coalescence 可以是准确的专门表达，需另外核对领域文献/定义。适用域在本地语料中零检出，但 Schultz 2025 的正式论文提供直接术语来源。按语义判断，不以高频替代准确性。

## 3. 逐篇语言学习重点

- Wen 2019 Acta Materialia，PDF p1–2：从成分空间过大和传统设计困难，引入 ML 与实验设计，摘要直接给 7 次实验与约10%硬度提升。采用 `surrogate model`、`descriptors`、`desired properties`，科学目标是可测性质。
- Sohail 2025 Nature，p1–2、p5：用强度/均匀延伸率的已知上限设置问题，再把具体合金配比与实测组织机制、位错储存和加工硬化相连。学习证据驱动论证，不能照搬其 L1₂/B2 析出机制或将 uniform elongation 当作本论文 EL。
- Tan 2025 npj CM，p1–2：说明应用、已有材料局限、非等原子成分空间、ML 和热力学筛选，相关研究介绍给出材料体系与物性目标。避免照搬其宣传性形容词。
- Feng 2025 npj MD，p1–2：不同涂层文献围绕明确性能、制备与测试条件展开；模型比较用具体目标和误差。研究对象是 LBE 腐蚀环境，不引用作本论文力学结论。
- Gao 2024 npj CM，p1–2：用 hardness/corrosion trade-off 和相组成筛选解释多目标设计；SHAP 和分层筛选对应不同科学任务。
- He 2025 npj CM，p1–2：用相形成与强度/延性限制引出 CALPHAD、分类和实验；强度与延性组合比抽象综合性能更清晰。区分作者的相分类任务和本论文 phase-risk。
- Alvi 2025 npj CM，p1–2：用 `surrogate models`、`composition–property relationships`、不完整数据和模型预测能力讨论方法；本论文独立任务不翻译为 multi-task GP。
- Giles 2022 npj CM，p1–2：从庞大成分空间引出特征、屈服强度预测与筛选目标，避免笼统说智能赋能。
- Liu 2025 MSEA，p1–2、实验结果段及断口图：最直接的工艺词汇来源；采用 microstructure、dendritic/interdendritic、elemental distribution、dimples、cleavage、tearing ridges 等词，组织描述和性能数字并列；原文部分工艺/相机制表述仍需按本研究证据重新界定。
- Liu 2025 MCP，p1–2：laser cladding、phase prediction、dilution rate、non-equilibrium solidification；以具体输入特征表达加工影响。该文中的 SHAP 全称不能照搬，须用 Lundberg & Lee 原始术语。
- Gao 2025 Tribology International，p1–2：laser power、scanning speed、powder-feeding rate、microhardness 等实际参数；方法明确数据来源和制备条件。学习参数名，不移植磨损指标。
- Zhu 2026 MSEA，p1–2：strength–ductility synergy、candidate composition、UTS、elongation；由数据不足引出生成模型，报告验证结果。本文没有 GAN，不套用算法叙事。
- Liu 2025 JAC，p1–2：用具体的成分/热处理和非支配排序连接实测 UTS 与 EL，再讨论组织。其迭代实验不是本项目单次实验设计。

其余具体词组按 `phrase_page_index.csv` 查对应 PDF 页，读完整上下文后使用，不能仅凭频率抄写。

## 4. 常见句型功能（通用语法，以下为自拟模板）

| 功能 | 推荐结构 | 使用边界 |
|---|---|---|
| 引出领域问题 | Achieving X while retaining Y remains challenging. | X/Y 具体，避免抽象 grand challenge 堆叠 |
| 介绍单篇文献 | X et al. used M to investigate A and found that R. | 方法/材料/结果真实，引用紧邻 |
| 引出本工作 | In this study, we developed X to Y. | 只在需明确作者工作处 |
| 方法陈述 | X was measured using Y under Z. | 实验真实条件完整 |
| 图表引入 | Fig. X shows ... / As shown in Fig. X, ... | 图号正确，交替使用，不每段机械套用 |
| 定量比较 | X increased from a to b; compared with A, B exhibited ... | 基准明确，精度保留 |
| 共同变化 | The increase in X was accompanied by a decrease in Y. | 不暗示因果 |
| 证据相符 | This trend is consistent with ... | 后接具体文献/物理关系 |
| 推断 | These observations suggest that ... | 主语必须指向具体观察 |
| 机制 | X can impede dislocation glide and contribute to Y. | 文献机制与本研究测量区别 |

## 5. Humanizer 与审稿人视角的落地

来源与规范见 sources.md。EASE 强调简单直接的句法、适当主动/被动、术语一致、引文与图注自包含；Nature 编辑建议清楚易读而非词汇高级；Mensh & Kording 提倡按读者逻辑组织段落。Rahman & DeBlasio 的审稿建议聚焦科学有效性和原创性，不意味着审稿人共享某种固定词汇偏好。生物医学摘要的词频研究表明 LLM 可改变某些风格词的总体使用量，但不能当作本领域个体稿件是否 AI 生成的检测规则。开源 humanizer 提供可定位模式检查；学术翻译 Skill 提供标记保护和源文核对。将这些方法改为 HEA_v7 的证据优先流程。

| 不推荐写法（自拟） | 建议写法（自拟） | 原因 |
|---|---|---|
| This study establishes a sophisticated evidence-integrated collaborative optimization paradigm. | We developed a multi-objective screening framework for alloy composition design. | 指明方法，删除没有定义的抽象标签 |
| It is worth noting that the hardness of alloy B was remarkably elevated. | Alloy B had the highest microhardness (472.60 ± 3.19 HV0.2). | 数值代替评价词 |
| The ductility-safety evidence line demonstrates the robustness of plasticity preservation. | T3 was used to rank candidates according to the EL-good classifier. | 不将模型分数升级为延性安全证明 |
| The SHAP results unveiled the underlying mechanism governing strength. | SHAP analysis identified the descriptors that contributed most to the strength classifiers. | 贡献不是因果机制 |
| Not only did the composition design enhance mechanical response, but it also facilitated the realization of synergistic optimization. | Alloy A combined a UTS of 1040.35 MPa with a total elongation of 26.61%. | 删除无信息总结 |
| The EDS maps confirmed Ti-rich B2 precipitation. | The EDS maps showed stronger Ti signals along some interdendritic regions. | 不把元素分布变成相鉴定 |
| The toughness of alloy D reached 42.83%. | Alloy D had a total elongation of 42.83%. | 指标物理含义正确 |
| The model achieved significant improvements in accuracy. | Feature selection increased the out-of-fold R² from 0.787 to 0.811. | 明确评价指标和增量 |

## 6. 目前仍须作者确认

1. 2026-12-15 精简分支是否为唯一翻译源；历史 master、旧交接文件和其他分支不得混用。参考分支是只读发现的版本，尚未经本次用户明确指定。
2. T1–T5 推荐采用 score 系列简化标签；已批准图件/表格标签若需更换，应统一调整后再锁定。reference profile 等自定义名必须定义。
3. 正式拉伸报告的 Rp0.2 和 EL/At 定义、测量方式与现正文是否一致；原子半径/剪切模量“离散度”的准确公式；PR-AUC 是否等同 average precision；这些问题不在翻译环节自行纠正。
4. 选定目标期刊与全文拼写规则；本 Skill 暂定美式。摘要长度、Highlights、数据可用性、AI 辅助声明等以最终期刊官网为准。
5. 未对所有正文引用逐篇重新审核，也未读取全部图件和 SI；词表是覆盖参考正文主要术语及相关扩展术语的候选锁表，不宣称每个词都有顶刊原文逐词证据。A/B/C/D 四种来源等级用于区分直接语料、外部核证、项目定义、编辑选择/待核。
