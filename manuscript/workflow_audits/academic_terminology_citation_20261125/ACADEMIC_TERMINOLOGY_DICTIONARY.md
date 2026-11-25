# HEA_v7 全文学术术语字典 v1.0（待作者确认）

日期：2026-11-25；基线 PR #56，49f3fed26166d66001f93460cc894746036158f2。范围：当前实际生效的1–4.5节、图注、表格以及今后B/C、摘要和结论。依据现有主稿、专用skill及本轮核对的论文、标准、官方文档。287条术语记录。**仅为术语统一建议，不修改科学结论、冻结字段、实验、图件、正式正文或BibTeX。**

## 执行原则
1. 首次给中文全称和英文缩写，后续统一简称；引文中的材料、工艺、原作者命名保留。不得用同义词变化制造多种概念。
2. 冻结代码、任务ID、图中变量和指标计算不变。T1–T5 是本研究定义的候选排序指标，不冒充现成学术术语。正文名称调整须作者批准后再同步图注、图内标签、表头；不能先改图或上游代码。
3. 比较名义/实测成分使用at.%；相对性能增幅用%；工程应变变化直接写“由x%增至y%”。不使用“百分点”作为正文常用词。
4. 文献通用术语优先，项目专用词必须有公式和实际含义；不要创造“证据线/响应层/模型专注度”等抽象术语。
5. 逐条核对使用语境；禁止全局批量替换改变原义。例如基板≠基体，枝晶间≠晶界，延性≠断裂韧度，EDS信号≠浓度，SHAP≠物理贡献。
6. 现有方法学未明确的字段（半径/模量离散度公式、概率是否校准、九相标签、线扫轴、OVR包装器、适用域阈值等）标为待核。术语统一不补造方法；实际科研记录优先。
7. 引言可保留作者领句；方法和结果采用科学命题＋引用；引用审核另见 CITATION_STYLE_AUDIT.md。Codex仅按作者最终认可的术语表执行排版，不进行自主科学审核。

## 研究对象与制备

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| 高熵合金/HEAs | 高熵合金（HEA） | high-entropy alloy (HEA) | L01,L02 | 使用领域通称，不单凭元素数判定严格熵条件 |
| 多主元合金/MPEA | 多主元合金（MPEA） | multi-principal-element alloy (MPEA) | L01,L02 | 数据库跨体系总称；不与HEA无条件互换 |
| 成分复杂合金 | 成分复杂合金（CCA） | compositionally complex alloy (CCA) | L03,L04 | 用于文献中的CCA体系，不强行改称HEA |
| Fe–Co–Ni–Cr–Al–Ti/FeCoNiCrAlTi | Fe–Co–Ni–Cr–Al–Ti 合金体系 | Fe–Co–Ni–Cr–Al–Ti alloy system | P,L03 | 体系名称用连接号；具体化学式用下标 |
| 名义配比/名义成分 | 名义成分 | nominal composition | P,L03 | 与实测成分区分；对照配比用at.%差值 |
| 实际化学状态/实际化学组成 | 实测成分 | measured composition | P,L05 | 仅用于EDS等实测；整体与局部分开 |
| 元素原子分数/原子百分含量 | 原子分数；原子百分含量 | atomic fraction; atomic percent (at.%) | P,L01 | 原子分数总和为1；原子百分含量总和100% |
| 质量分数/质量百分含量 | 质量分数；质量百分含量 | mass fraction; weight percent (wt.%) | S03,P | 不能直接与at.%比较 |
| 百分点/原子含量提高x% | 增加或减少 x at.% | difference in atomic percentage (at.%) | P | 绝对成分差用at.%；相对增幅才用% |
| 激光熔覆/激光沉积 | 激光熔覆 | laser cladding | L03,L05,L06 | 本文工艺称laser cladding；外文L-DED或LPBF按原工艺称呼 |
| 激光定向能量沉积 | 激光定向能量沉积（L-DED） | laser directed energy deposition (L-DED) | L04,L07 | 不把L-DED与LPBF混称激光熔覆 |
| 激光粉末床熔融 | 激光粉末床熔融（LPBF） | laser powder bed fusion (LPBF) | L08 | Guo文献工艺是LPBF，不是L-DED；不能移植其特有位错结构 |
| 基材/基板/基体 | 基板（制备对象）；基体（组织中的matrix） | substrate; matrix | L05,L06 | 316L不锈钢基板；FCC基体；两者不能混用 |
| 多道多层沉积体 | 多道多层熔覆沉积体 | multi-track, multilayer laser-clad deposit | P | 本文样件描述，不等同薄涂层性能 |
| 熔覆层/沉积层/涂层 | 熔覆层 | clad layer / laser-clad layer | L03,L05 | 本文主称clad layer；引用coating论文时按原文 |
| 中间区域/中间层代表区域 | 中间层代表区域 | representative middle-layer region | P | 必须与实际采样位置对应 |
| 熔池/熔池边界 | 熔池；熔池边界 | melt pool; melt-pool boundary | L06,L07 | 不将熔池边界等同晶界 |
| 层间重熔区域 | 层间重熔区 | interlayer remelted region | P,L07 | 按实际截面位置使用 |
| 基材参与混合/成分转移 | 基板稀释引起的成分变化 | composition change associated with substrate dilution | L06,P | 可描述实测Fe上升等；未测稀释率不报定量稀释率 |
| 稀释率 | 稀释率 | dilution ratio / dilution rate | L06 | 明确几何或化学定义；零稀释为模型输入条件 |
| 熔覆工艺/相同制备条件 | 激光熔覆工艺参数 | laser-cladding process parameters | P | 四组使用相同设定工艺参数，不保证实际热史完全相同 |
| 沉积态/制备态 | 沉积态 | as-deposited condition | L03,L04 | as-clad亦见文献；本文固定as-deposited描述状态 |
| 快速凝固 | 快速凝固 | rapid solidification | L07,L08,L09 | 不从形貌推算具体冷却速率 |
| 固液界面 | 固–液界面 | solid–liquid interface | L09 | 凝固过程对象，不等同熔池边界 |
| 热物性参数/热物性差异 | 热物性；元素热物性差异 | thermophysical properties; differences in elemental thermophysical properties | P,L09 | 不将描述符直接当作实际合金热导率、冷却速率 |

## 数据、任务与特征

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| 数据层/数据流/任务线 | 任务数据集 | task-specific dataset | L01,L10,P | 按标签构建；不要使用层、流、线的抽象比喻 |
| 异源数据/文献来源记录 | 文献汇编数据 | literature-derived data | L01 | 描述材料、加工和测试状态差异 |
| 数据充分性/任务支持 | 数据分布与覆盖范围 | data distribution and coverage | L01,P | 建议4.1标题；不预设数据已充分 |
| 记录/样本 | 数据记录；样本 | record; sample | L01,P | 530条记录不等于530种独立成分；独立成分另计 |
| 标签缺失/性能缺失 | 缺失标签 | missing labels | L01,P | 区分标签缺失和输入缺失 |
| 任务特异/任务适配 | 任务专用 | task-specific | P,L10 | 不堆叠task-adapted、task-wise同义修饰 |
| 六个任务模型 | 六项预测任务及其模型 | six prediction tasks and their models | P | HV regression及五个分类任务；不是六个独立筛选目标 |
| HV regression | 硬度回归 | hardness regression | P,L10 | 代码任务名不改 |
| HV-high | 高硬度分类 | high-hardness classification | P | HV≥586，冻结任务标签不改 |
| YS-high | 高屈服强度分类 | high-yield-strength classification | P | YS≥1170 MPa，冻结任务标签不改 |
| UTS-high | 高抗拉强度分类 | high-tensile-strength classification | P | UTS≥1344 MPa，冻结任务标签不改 |
| EL-good/延性安全任务 | 延伸率阈值分类 | elongation-threshold classification | P | EL≥27.5%；不是使用安全判定 |
| phase-risk/相风险任务 | 多标签相分类 | multilabel phase classification | L11,P | 冻结phase-risk ID保留；九标签非互斥 |
| 高值识别/工作阈值 | 分类阈值（性能标签阈值） | property threshold for class labeling | P | 区分0.5分类概率判别阈值；不写安全下限 |
| 正例/正类记录 | 正类样本 | positive sample | D02,P | 标签为1的记录 |
| 类别不均衡/低频标签 | 类别不平衡；低频相标签 | class imbalance; rare phase label | D02,P | 有标签频率依据 |
| 相标签共现 | 相标签共现 | phase-label co-occurrence | P,L11 | 同一记录可存在多个标签 |
| 描述符/特征 | 描述符；输入特征 | descriptor; input feature | L10,L11 | 物理量派生变量称描述符；模型输入列称特征 |
| 底层描述符体系/共享描述符池 | 共享描述符集 | shared descriptor set | P,L10 | 不用层级、底层等装饰词；真实层次结构除外 |
| 特征构建/特征工程 | 特征构建；特征工程 | feature construction; feature engineering | L10,L11 | 具体计算派生特征称构建；工程为总称 |
| 任务特异特征子集 | 任务专用特征子集 | task-specific feature subset | P | 明确保留的输入特征 |
| 成分描述符 | 成分描述符 | composition descriptor | L10,L11 | 元素原子分数及成分派生变量 |
| 物理描述符 | 元素物性描述符 | elemental-property descriptor | L11,L12 | 由元素性质统计得到，不是实测整体性质 |
| 热力学参数/热力学描述符 | 热力学描述符 | thermodynamic descriptor | L11,P | 区分代理量与实际热力学计算 |
| 机制相关代理变量 | 物理冶金相关派生描述符 | metallurgy-informed derived descriptor | P | 项目分组名称，逐项给公式；不是机制的直接测量 |
| 加工和测试条件描述符 | 加工与测试条件特征 | processing and testing-condition features | L01,P | 工艺或类别信息 |
| 成分派生变量 | 成分派生描述符 | composition-derived descriptor | P,L11 | 如Al+Ti、Al/Ti、Ni/(Al+Ti) |
| 缺失标记 | 缺失值指示变量 | missing-value indicator | P,D03 | 有缺失指示编码时才用 |
| 相关性剪枝 | 相关性特征筛选 | correlation-based feature pruning | P | Spearman阈值与实际保留规则需对照源码 |
| Spearman 秩相关系数 | Spearman 秩相关系数 | Spearman rank correlation coefficient | P | 符号r_s，使用真实计算口径 |
| ExtraTrees特征重要性排序 | ExtraTrees 特征重要性排序 | ExtraTrees feature-importance ranking | D03,P | 仅在冻结流程确认使用该方法时使用 |
| GA-style multi-objective pilot search | 基于遗传算法思想的多目标特征子集搜索 | GA-inspired multi-objective feature subset search | P | 项目方法名；不冒称标准GA/NSGA-II |
| 特征优化/特征压缩 | 特征子集优化；特征数量减少 | feature subset optimization; feature-count reduction | P,L11 | 未做降维时不称降维 |
| 冗余描述符 | 冗余特征 | redundant features | P | 需有相关性或重复信息依据 |
| 特征简洁性奖励 | 特征数量惩罚的反向奖励项 | inverse feature-count bonus | P | 优先简写“特征数量奖励项”；B=1/N_feat，项目定义，不是标准正则项 |
| 特征冻结/冻结模型 | 最终选定特征子集；最终选定模型 | selected feature subset; selected model | P | 冻结仅用于内部版本追踪，论文写最终选定/固定 |
| 模型族敏感性 | 模型类型敏感性分析 | sensitivity analysis across model families | P | 明确实际比较的模型，不称独立验证 |

## 描述符物理含义

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| 原子半径均值 | 原子半径加权均值 | composition-weighted mean atomic radius | P,L12 | 核实具体统计量是否加权；不得把元素表统计量叫实测晶格常数 |
| 原子半径离散度 | 原子半径离散度 | atomic-radius dispersion | P,L12 | 实际公式若为加权标准差则称加权标准差；不与δ混同 |
| 金属半径均值 | 金属半径加权均值 | composition-weighted mean metallic radius | P | 须与冻结特征定义一致 |
| 金属半径离散度 | 金属半径离散度 | metallic-radius dispersion | P | 保持不同半径数据源的区别 |
| 原子尺寸错配/尺寸失配 | 原子尺寸失配 | atomic-size mismatch | L12,P | 原子尺寸错配参数δ另列；不等同失配体积 |
| 原子尺寸错配参数 | 原子尺寸失配参数 δ | atomic-size mismatch parameter δ | P | 按实际特征公式；与原子半径标准差区分 |
| 失配体积/错配体积 | 失配体积 | misfit volume | L12 | 固溶强化理论参数，不是由半径离散度直接测得 |
| 剪切模量均值 | 剪切模量加权均值 | composition-weighted mean shear modulus | P,L12 | 统计描述符非实测合金模量 |
| 剪切模量离散度 | 剪切模量离散度 | shear-modulus dispersion | P,L12 | 描述元素模量分布；不等同实测弹性失配强度 |
| 体积模量 | 体积模量 | bulk modulus | P | 均值/标准差按冻结公式 |
| 电负性均值/离散度 | 电负性加权均值；电负性离散度 | composition-weighted mean electronegativity; electronegativity dispersion | P | 保持元素物性表和统计规则 |
| 价电子均值/VEC | 价电子浓度（VEC） | valence electron concentration (VEC) | L13,P | 仅在两个字段定义等价时统一；否则保留各自名称 |
| 价电子平均占据水平 | 平均价电子数 | mean valence electron count | L13 | 不把VEC当作直接电子结构测量 |
| 熔点均值/平均熔点 | 熔点加权均值 | composition-weighted mean melting temperature | P | 非合金实际熔点或液相线温度 |
| 熔点离散度 | 熔点离散度 | melting-temperature dispersion | P | 按实际公式；与最大最小值范围区别 |
| 熔点范围 | 熔点极差 | range of elemental melting temperatures | P | 相同元素集合普通极差不随配比变；核实字段定义 |
| 密度均值 | 元素密度加权均值 | composition-weighted mean elemental density | P | 非实测熔覆合金密度 |
| 构型熵/理想构型熵 | 构型熵；理想构型熵 | configurational entropy; ideal configurational entropy | L02,P | 仅按实际公式区分；不虚构两个不同量 |
| Omega/Ω | 热力学参数 Ω | thermodynamic parameter Ω | P | 明确原计算公式，不以名称暗示相必然稳定 |
| FCC stabilizer sum | FCC稳定化元素含量之和 | sum of FCC-stabilizing element fractions | P | 项目特征，元素集合及权重需登记；不直接表示FCC相分数 |
| BCC/B2 stabilizer sum | BCC/B2相关元素含量之和 | sum of BCC/B2-associated element fractions | P | 项目定义，不能解释为实际相含量 |
| L1₂ readiness | L1₂形成倾向描述符（历史特征） | L1₂ formation-tendency descriptor | P | 真实上游字段保留；不引入A–D析出机制 |
| B2 risk/Laves risk | B2/Laves相形成倾向描述符 | B2/Laves formation-tendency descriptor | P | 输入代理描述符，不是模型预测概率 |
| Al+Ti 总量 | Al、Ti总原子百分含量 | combined Al and Ti content | L03,P | 用at.%或原子分数，按公式口径 |
| Al/Ti 合金化水平 | Al、Ti合金化程度 | Al/Ti alloying level | L03,P | 涉及总量时写Al+Ti含量；涉及比例时写Al/Ti原子比 |
| Ni/(Al+Ti) | Ni与Al、Ti总量的原子比 | atomic ratio Ni/(Al+Ti) | P | 零分母处理按原代码 |
| 成分集中度 | 成分集中度 | compositional concentration | P | 待核具体定义，不替换为熵或主元素比例 |

## 模型与统计评价

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| 代理模型 | 代理模型 | surrogate model | L14,P | 优先使用常规名称，不称响应层或证据模型 |
| 基准模型/对照模型 | 对照模型；基准模型 | comparator model; baseline model | L10,P | baseline指实际基准，comparator指参与比较 |
| 模型比较/benchmark | 模型性能比较 | model benchmarking | L10 | 不把选模评分称实验精度 |
| 回归/分类 | 回归；分类 | regression; classification | D03,L10 | 连续预测与离散标签区别 |
| 二分类/阈值型分类 | 二分类 | binary classification | D03 | 阈值标签定义在首次出现说明 |
| 多标签分类 | 多标签分类 | multilabel classification | D01,L11 | 区别于互斥多分类 |
| one-vs-rest/ovr-RF | 一对其余随机森林分类器 | one-vs-rest random forest classifier | D01,P | 依实际包装器实现；MultiOutputClassifier不擅自改为OVR |
| RF | 随机森林（RF） | random forest (RF) | D03 | 具体分类/回归写classifier/regressor |
| ET/ExtraTrees | 极端随机树（ExtraTrees, ET） | extremely randomized trees (ExtraTrees) | D03 | 保留软件类名 |
| Ridge | 岭回归 | ridge regression | D03 | 不改实际参数 |
| ElasticNet | 弹性网络回归 | elastic net regression | D03 | 回归任务 |
| HGB | 直方图梯度提升 | histogram-based gradient boosting | D03 | 区分一般GBM |
| GBM/GradientBoosting | 梯度提升 | gradient boosting | D03 | 分类/回归按实际模型 |
| KNN | k近邻（KNN） | k-nearest neighbors (KNN) | D03 | 与适用域k近邻距离区分 |
| SVR/SVC | 支持向量回归；支持向量分类 | support vector regression (SVR); support vector classification (SVC) | D03 | 线性SVC单独说明 |
| LogReg-L2 | L2正则化逻辑回归 | L2-regularized logistic regression | D03 | 不称线性回归 |
| GNB | 高斯朴素贝叶斯 | Gaussian naive Bayes (GNB) | D03 | 保持模型名称 |
| 三折K-fold交叉验证 | 三折交叉验证 | three-fold cross-validation | D04,P | 实际随机划分不称独立外部验证 |
| 三折分层交叉验证 | 三折分层交叉验证 | stratified three-fold cross-validation | D04,P | 仅对应真实分类划分 |
| 折外预测/OOF | 折外预测（OOF） | out-of-fold predictions (OOF) | D04,P | 每条记录由未包含该记录的训练折模型预测 |
| 随机种子 | 随机种子 | random seed | D04,P | 如实记录 |
| 缺失值中位数填补 | 中位数填补 | median imputation | D03 | 是否训练折内拟合依代码 |
| 标准化 | 标准化 | standardization | D03 | 特征中心化/尺度变换与百分位归一化不同 |
| 模型选择分数 | 模型选择评分 | model selection score | P | 项目评分公式，非标准性能指标 |
| 主评价指标 | 主要评价指标 | primary evaluation metric | P,D02 | R²/AP等按任务 |
| R² | 决定系数 R² | coefficient of determination | D02 | 不称相关系数 |
| MAE | 平均绝对误差（MAE） | mean absolute error (MAE) | D02 | 单位与预测目标一致 |
| RMSE | 均方根误差（RMSE） | root mean squared error (RMSE) | D02 | 单位与预测目标一致 |
| PR-AUC | 平均精度（AP；本文PR-AUC按AP计算） | average precision (AP) | D02,P | 按实际非插值AP；图中PR-AUC标签保留并说明口径 |
| micro PR-AUC | 微平均精度（micro-AP） | micro-averaged average precision | D02,P | 汇总标签后计算；正文可沿用micro PR-AUC并定义 |
| macro PR-AUC | 宏平均精度（macro-AP） | macro-averaged average precision | D02,P | 逐标签AP平均；不与micro混用 |
| 精确率/查准率 | 精确率 | precision | D02 | TP/(TP+FP) |
| 召回率/查全率 | 召回率 | recall | D02 | TP/(TP+FN) |
| ROC/ROC-AUC | 受试者工作特征曲线；ROC曲线下面积 | receiver operating characteristic (ROC); ROC AUC | D02 | 区别于PR |
| 混淆矩阵 | 混淆矩阵 | confusion matrix | D02 | 实际TP/FP/FN/TN |
| 假阳性/误判 | 假阳性 | false positive | D02 | 正类判错方向；“误判”泛指两类 |
| 正例比例 | 正类比例 | positive-class prevalence | D02 | 不等于预测正类比例 |
| Brier分数 | Brier 分数 | Brier score | D02 | 概率预测误差指标；不可只据一个分数证明校准充分 |
| 概率校准 | 概率校准 | probability calibration | D03,P | 原始输出与校准输出区别，未校准不称校准概率 |
| 等渗校准 | 保序回归校准 | isotonic regression calibration | D03,P | 仅在实际候选输出使用时说明 |
| 对角线图/奇偶图 | 预测值–实测值散点图 | predicted-versus-observed plot / parity plot | P | 图中1:1线称理想一致线 |
| 残差 | 残差 | residual | D02 | 方向按实际定义 |
| 误差棒 | 误差棒 | error bars | P | 明确SD、SE或区间，不混用 |
| SHAP特征归因 | SHAP特征归因 | SHAP feature attribution | L15 | SHAP为模型解释，非因果效应 |
| 平均绝对SHAP贡献 | 平均绝对SHAP值 | mean absolute SHAP value | L15,P | 全局重要性统计，不是强化贡献 |
| 带符号贡献/正向贡献 | 带符号SHAP值；正SHAP值 | signed SHAP value; positive SHAP value | L15 | 解释相对基准输出的变化 |
| SHAP依赖图 | SHAP依赖图 | SHAP dependence plot | L15,P | 同任务尺度；不能证明单因素因果 |
| 描述符敏感性/模型响应 | 模型输出对描述符取值的响应 | model response to descriptor values | L15,P | 不写为实测材料敏感性或机制验证 |

## 多目标筛选与项目自定义指标

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| 多目标协同筛选 | 多目标成分筛选 | multi-objective composition screening | L14,L16,P | 保留研究特色，不额外造“协同证据链”；框架标题需作者批准 |
| 筛选证据线/响应层/任务响应层 | 筛选指标；模型输出 | screening metric; model output | P | 按语境选择，删除抽象层/线 |
| 候选空间/虚拟空间 | 候选成分空间 | candidate composition space | L14,L16 | 与训练描述符空间区别 |
| 候选库/候选池 | 候选成分集合 | candidate composition set | P,L16 | 75884组六元+1四元参照，共75885条 |
| 名义候选/核心候选 | 候选成分；实验验证成分 | candidate composition; composition selected for experimental validation | P | A–D优先称实验合金/验证成分 |
| 成分窗口/化学窗口 | 成分约束范围 | composition constraints / composition window | L14,P | 区分初始、较窄与惩罚参考窗口 |
| 化学比例约束 | 元素比例约束 | elemental-ratio constraints | P | 直接写实际比值 |
| 经验百分位秩/归一化 | 百分位秩归一化 | percentile-rank normalization | P | 候选集合内rank_avg/N，非概率、非min–max缩放 |
| 硬度收益 T1 | 硬度综合得分 T1 | combined hardness score | P | 本文自定义：连续HV预测和HV-high概率百分位均值；不称收益或硬度预测值 |
| 强度阈值 T2 | 强度阈值响应得分 T2 | strength-threshold response score | P | 本文自定义：YS-high和UTS-high概率百分位均值；不是实际强度阈值 |
| 延性安全 T3 | 延伸率阈值响应得分 T3 | elongation-threshold response score | P | 本文自定义：EL-good概率百分位；不代表失效安全或绝对EL |
| 相兼容性 T4/phase safety | 竞争相风险反向得分 T4 | reverse-ranked competing-phase risk score | P | 本文自定义：1−相风险惩罚百分位；非FCC相分数或相容性直接测量 |
| 适用域边界/适用域支持 T5 | 适用域支持得分 T5 | applicability-domain support score | L17,P | 本文自定义离散状态赋值；不参与Pareto排序 |
| 四条独立证据/4项任务平均 S1–4 | 四项目标平均得分 S1–4 | mean score across T1–T4 | P | 算术均值；不是四个模型任务或不同权重 |
| 相风险惩罚 q_phase | 竞争相风险惩罚项 | competing-phase risk penalty | P | 严格使用冻结B2/Laves/σ组合；不新设权重 |
| Pareto非支配排序 | Pareto 非支配排序 | Pareto non-dominated sorting | L14,L16 | 四目标，分数越高越有利 |
| Pareto第一前沿/第0层 | 第一非支配前沿（Pareto rank 0） | first non-dominated front (Pareto rank 0) | L14,L16,P | 后续rank 1/2；rank 3为合并余项，不是真实完整第四前沿 |
| Pareto最优合金 | 非支配候选成分 | non-dominated candidate composition | L14,L16,P | 限于当前目标和候选集，不称全局实验最优 |
| 多目标权衡/折中 | 性能目标之间的权衡 | trade-offs between property objectives | L16 | 具体写强度与延性，不空泛谈协同 |
| 参考剖面/reference profile | 参考权重方案 | reference weighting scheme | P | 本文5组预设权重；内部profile字段原样保留 |
| Balanced strong-tough | 均衡强塑性权重方案 | balanced strength–ductility weighting scheme | P | 不译为强韧性，未测断裂韧度 |
| High-strength | 强度优先权重方案 | strength-prioritized weighting scheme | P | 权重定义保持 |
| Ductility-safe | 延性优先权重方案 | ductility-prioritized weighting scheme | P | 不暗示安全认证 |
| Phase-safe | 竞争相风险抑制权重方案 | competing-phase-risk-prioritized weighting scheme | P | 目标是低预测竞争相风险 |
| Boundary-exploration | 适用域权重提高方案 | higher applicability-domain weighting scheme | P | T5权重提高不等于主动最大化域外探索 |
| 综合评分 | 加权综合得分 | weighted composite score | P | 含修正和惩罚项，按原公式 |
| 最小相对得分修正 | 最小得分–权重比修正项 | minimum score-to-weight ratio term | P | 直接按公式定义，不称均衡机制 |
| 化学惩罚/成分惩罚 | 成分偏离惩罚项 | composition-deviation penalty | P | 按参考范围偏离计算 |
| 竞争相风险预警/风险门控 | 竞争相风险预警指示变量 | competing-phase risk flag | P | 只在按冻结阈值规则赋值时使用 |
| 权重扰动/共识得分 | 权重扰动敏感性分析；排名稳定性得分 | weight-perturbation sensitivity analysis; rank-stability score | P | 后者定义为前20/50/100频率加权；原代码consensus_score保留 |
| profile rank | 权重方案内排名 | rank within a weighting scheme | P | 与Pareto rank区别 |
| 适用域/域边界 | 适用域（AD） | applicability domain (AD) | L17 | 训练分布支持，不是准确率或置信区间 |
| in-domain/near-domain/out-of-domain/extreme-OOD | 域内/近域/域外/极端域外 | in-domain/near-domain/out-of-domain/extreme out-of-domain | L17,P | near和extreme为本项目分级，需定义；不得说B/C域内 |
| 训练数据覆盖较弱 | 训练分布支持较弱 | limited support from training distribution | L17 | 不直接判定预测失效 |
| 分布迁移 | 分布偏移 | distribution shift | L17 | 与实际工艺差异关联时避免因果夸张 |
| 外推风险/泛化性 | 外推风险；泛化能力 | extrapolation risk; generalization performance | L17 | 四组实验不证明任意域外泛化 |
| 中心化对数比变换 | 中心化对数比变换（CLR） | centered log-ratio transformation (CLR) | L18,P | 实际零值处理需登记 |
| PCA/二维成分投影 | 主成分分析（PCA）；二维成分投影 | principal component analysis (PCA); two-dimensional composition projection | L18,P | 显示坐标不是完整成分距离 |
| 稳健显示缩放 | 绘图坐标的稳健缩放 | robust scaling of display coordinates | P | 仅显示变换，方法按实际脚本 |
| 角色化筛选/候选收缩 | 按验证目的选取候选成分 | candidate selection by validation purpose | P | 不是通用专有算法名 |
| 主候选B | 主验证成分 B | primary validation composition B | P | 实际排序定义保持 |
| 近邻扰动/局部扰动候选C | 近邻成分扰动验证 C | near-neighbor composition perturbation C | P | 1 at.% Fe→Co；不是敏感性因果定量 |
| 相兼容性方向A | 低竞争相风险与延性兼顾的验证成分 A | validation composition A selected for low predicted competing-phase risk and ductility | P | 保留原角色；不暗示A独占最高T4 |
| 延性安全方向D | 延性优先验证成分 D | ductility-prioritized validation composition D | P | 实测延性最高 |
| 实验闭环/实验验证 | 实验验证 | experimental validation | L14,P | 除非实际发生反馈迭代，不写closed-loop optimization |
| 候选优化/最优配比 | 候选筛选；筛选所得成分 | candidate screening; selected composition | L16,P | 不把A–D写成已证明全局最优 |

## 相结构、凝固组织与表征

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| XRD | X射线衍射（XRD） | X-ray diffraction (XRD) | L03,L05 | 首次定义 |
| SEM/OM | 扫描电子显微镜（SEM）；光学显微镜（OM） | scanning electron microscopy (SEM); optical microscopy (OM) | L05,P | 仪器与观察方法语境区分 |
| EDS/EDX | 能量色散X射线能谱（EDS） | energy-dispersive X-ray spectroscopy (EDS) | S03,L05 | 不混用EDS、EDX、EDXS |
| SEM/EDS | 扫描电镜与能谱分析 | SEM/EDS characterization | L05,S03 | SEM定形貌，EDS定元素 |
| BSE/SE | 背散射电子像；二次电子像 | backscattered-electron image (BSE); secondary-electron image (SE) | S03,P | 按实际探测器，不从SE对比直接定相 |
| 面扫/线扫/点扫 | EDS面扫描；EDS线扫描；EDS点分析 | EDS elemental mapping; EDS line scan; EDS point analysis | S03,L05 | 正文首次全称，图注用elemental maps |
| 元素分布图/面扫图 | EDS元素分布图 | EDS elemental map | L05,L06 | 图像亮度为信号，不等同浓度 |
| 区域谱/面扫定量 | 测区EDS定量结果 | area-integrated EDS composition | S03,P | 注明at.%/wt.%及测区 |
| 六金属归一化 | 六种金属元素原子分数归一化 | normalization over the six metallic elements | P | 排除C等后重新归一化，保持源报告 |
| 线扫热图/通道稳健偏差 | EDS线扫相对信号热图 | heatmap of relative EDS line-scan signals | P | 各通道偏差，不是跨元素绝对浓度或富集系数 |
| 归一化扫描位置 | 归一化扫描位置 | normalized scan position | P | 仅D已明确0–1；A横轴单位待核 |
| 任意单位/a.u. | 任意单位（a.u.） | arbitrary units (a.u.) | P | 稳健偏差为无量纲时可标dimensionless；沿用实际图定义 |
| 晶体结构/相结构 | 晶体结构；相组成 | crystal structure; phase constitution | L03,L04 | FCC为结构，实际有哪些相为相组成 |
| FCC | 面心立方（FCC） | face-centered cubic (FCC) | L03,L13 | FCC主峰不证明完全单相 |
| BCC | 体心立方（BCC） | body-centered cubic (BCC) | L03,L13 | 与有序B2区分 |
| SS | 固溶体（SS） | solid solution (SS) | L11 | 相标签SS定义以数据字典为准 |
| IM | 金属间化合物（IM） | intermetallic compound (IM) | L11 | 不将所有第二相统称IM |
| B2 | B2有序相 | ordered B2 phase | L03,L04,L11 | 不是普通无序BCC的同义词 |
| Laves | Laves相 | Laves phase | L03,L11 | 不写Lave |
| Sigma/σ | σ相 | sigma (σ) phase | L11 | 正文统一σ相；内部标签不改 |
| L1₂/γ′ | L1₂有序相；γ′相 | ordered L1₂ phase; γ′ phase | L03,P | 文献和历史特征可保留；禁止作为A–D实测机制 |
| 九相标签/未知相 | 多标签相标注；未知相标签 | multilabel phase annotation; unknown-phase label | P | 完整九标签依据冻结标签表，未知相不能擅定为非晶 |
| 竞争相/有害相 | 竞争相 | competing phase | P,L03 | 明确B2/Laves/σ；不无条件称有害相 |
| 相稳定性/相形成倾向 | 相稳定性；相形成倾向 | phase stability; phase formation tendency | L13,L11 | 热力学稳定性与模型预测倾向区分 |
| FCC型主要衍射特征 | FCC型主要衍射峰 | principal FCC-type diffraction peaks | L03,P | 主要(111)/(200)/(220)反射，不称绝对FCC单相 |
| 未观察到额外强峰 | 未检出可独立分辨的BCC/B2强衍射峰 | no separately resolved strong BCC/B2 reflections | P | 只限当前XRD分辨能力 |
| 主峰/峰形/半峰宽 | 主要衍射峰；峰形；半峰全宽（FWHM） | principal diffraction peak; peak profile; full width at half maximum (FWHM) | P | 峰位、峰高、峰宽分别使用 |
| 凝固组织/凝固亚组织 | 凝固组织；凝固亚结构 | solidification microstructure; solidification substructure | L07,L09 | 凝固亚结构不等同位错胞 |
| 柱状枝晶 | 柱状枝晶 | columnar dendrites | L03,L07 | 按形貌识别 |
| 胞状枝晶 | 胞状枝晶 | cellular dendrites | L07,P | 与独立胞状结构区分 |
| 枝晶主体/枝晶区 | 枝晶区 | dendritic region | L03,L09 | 形貌描述可用枝晶主体；不写dendritic phase除非判相 |
| 枝晶间轮廓/枝晶间组织 | 枝晶间区域 | interdendritic region | L03,L09 | 蚀刻轮廓称etched interdendritic contour；非晶界 |
| 胞内/胞间/胞壁 | 胞内；胞间区域；胞壁 | cell interior; intercellular region; cell wall | L08,L07 | 需对应实际形貌，不自动等同晶界或位错壁 |
| 定向条纹/细尺度亚组织 | 定向细尺度亚结构 | aligned fine-scale substructure | P,L07 | 描述可见形貌；未经TEM不命名dislocation cell |
| 晶界 | 晶界 | grain boundary | L07,L08 | 需要晶粒/取向证据；不能代替枝晶间区域 |
| 局部化学环境/固溶化学环境 | 局部成分 | local composition | L09,P | 成分差异写局部成分差异；EDS未判相不写局部固溶体组成 |
| 局部化学分异/元素偏聚 | 凝固溶质偏析 | solidification-induced solute segregation | L08,L09 | 有空间对应时用；不等同晶界偏聚 |
| 元素分配/溶质重新分配 | 溶质分配 | solute partitioning | L09 | 凝固物理过程；不称平衡分配系数 |
| 元素信号增强/减弱 | EDS相对信号增强/减弱 | relative EDS signal increase/decrease | P,S03 | 未做定量时用信号术语 |
| Ti富集/缺少 | Ti相对富集；Ti相对贫化 | relative Ti enrichment; relative Ti depletion | L09,L05 | 依面扫空间对应；量值需定量谱 |
| 剩余液相/初生固溶体 | 剩余液相；初生固溶体 | remaining liquid; primary solid solution | L09 | 凝固过程解释 |
| 互扩散 | 固态互扩散 | solid-state interdiffusion | L09 | 文献或实测支持，不能由单张面扫确定 |
| 多尺度凝固形貌 | 多尺度凝固组织 | multiscale solidification microstructure | P,L07 | 必须列明枝晶、胞状亚结构等实际尺度；未量化不宣称层级强化 |

## 力学性能、变形与断裂

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| 强塑性协同/强韧协同 | 强塑性协同 | strength–ductility synergy / combination | L04,L08,L19 | 正文首选“强度与延性的匹配”或“强塑性协同”；断裂韧度未测不称强韧协同 |
| 最佳综合强塑性匹配 | 较高强度与良好延性的组合 | high strength combined with good ductility | P,L19 | A强度最高而D延性与吸收功最高；不无定义称全指标最优 |
| 显微硬度/维氏显微硬度 | 维氏显微硬度 | Vickers microhardness | S02 | 载荷标记HV 0.2（按期刊格式统一）；不是HV/MPa单位换算 |
| 压痕数/技术重复 | 压痕数；技术重复测量 | number of indentations; technical replicate measurements | P,S02 | 每组10压痕不等同10独立样件 |
| 平均值±标准差 | 均值±标准差（SD） | mean ± standard deviation (SD) | P | n=10压痕；不误写标准误 |
| 变异系数 | 变异系数（CV） | coefficient of variation (CV) | P | SD/mean；仅测区硬度离散性 |
| 室温拉伸/拉伸实验 | 室温拉伸试验 | room-temperature tensile test | S01 | 使用实际拉伸条件 |
| 狗骨状试样 | 哑铃形拉伸试样 | dog-bone-shaped tensile specimen | P | 标准形状名；实测尺寸与名义尺寸区别 |
| 屈服强度/YS/Rp0.2 | 0.2%规定塑性延伸强度 R_p0.2 | 0.2% proof strength / 0.2% offset yield strength | S01 | 本实验简称屈服强度；文献数据YS标签不强行改口径 |
| 抗拉强度/UTS/Rm | 抗拉强度（UTS） | ultimate tensile strength (UTS) | S01,L04 | 标准Rm与论文UTS含义对应，本文统一UTS |
| EL/延伸率/总延伸率 | 断裂工程应变（EL） | engineering strain at fracture (EL) | P,S01 | 本实验为仪器报告断裂工程应变；数据库EL保留原定义；不默认标准断后伸长率A |
| 断后伸长率 | 断后伸长率（A） | percentage elongation after fracture | S01 | 仅在实际依据断后标距计算时使用 |
| 均匀延伸率/峰值应变 | 抗拉峰值处工程应变 | engineering strain at maximum stress | P,S01 | 若正式测得Agt/Ag方可命名最大力总/塑性延伸率；不凭曲线直接重命名 |
| 延性/塑性/韧性 | 延性；塑性变形能力；韧性 | ductility; plastic deformability; toughness | S01,L08,L19 | 延伸率表征延性；韧性断裂是断口机制；断裂韧度另需测试 |
| 工程应力–应变曲线 | 工程应力–应变曲线 | engineering stress–strain curve | S01 | 不混用真实应力–应变曲线 |
| 真实应力/真实应变 | 真实应力；真实应变 | true stress; true strain | S01,L08 | 转换条件需说明，颈缩后不能直接用均匀变形公式 |
| 屈服后承载/屈服后工程应力增量 | 屈服后工程应力增量 Δσ_eng | post-yield engineering stress increment | P | UTS−Rp0.2；本文定义，不是加工硬化率 |
| 初始承载水平/初始强化水平 | 屈服强度；初始滑移阻力 | yield strength; initial slip resistance | S01,L12 | 实测用前者，机制用后者，二者不完全等价 |
| 拉伸吸收功密度 | 拉伸吸收功密度 W | tensile energy absorption per unit volume | P,L20 | 积分工程应力–应变至报告断裂应变；MJ/m³；不是冲击韧性或断裂韧度 |
| UTS×EL/强塑积 | 强塑积（UTS×EL） | strength–elongation product | P | 仅定义并实际比较时用；D高于A，不称A最高 |
| 固溶强化 | 固溶强化 | solid-solution strengthening | L12,L03 | 文献理论支持，不用EDS独立定量贡献 |
| 晶格畸变/局部晶格扰动 | 局部晶格畸变 | local lattice distortion | L12 | 描述符只能提示，非实测局部畸变 |
| 弹性失配/模量失配 | 弹性失配；模量失配 | elastic mismatch; modulus mismatch | L12 | 不把模量离散度直接写成局部实测失配 |
| 局部能量障碍/滑移阻力 | 位错运动能垒；滑移阻力 | energy barrier to dislocation motion; slip resistance | L12 | 有理论依据，不能由硬度直接得能垒值 |
| 初始变形阻力 | 初始塑性变形阻力 | resistance to the onset of plastic deformation | L12,P | 与屈服联系；不写成已定量分解的强化机制 |
| 临界滑移应力 | 临界分切应力（CRSS） | critical resolved shear stress (CRSS) | L12 | 只有原理论明确为resolved shear stress时用；非宏观Rp0.2 |
| 塑性滑移/位错滑移 | 位错滑移 | dislocation slip | L08,L12 | 材料机制名；不能由SEM直接确定滑移系 |
| 变形协调/塑性协调 | 塑性变形协调 | plastic strain accommodation | L08,P | 结合连续组织、拉伸和断口解释 |
| 应变分配/应变梯度 | 应变分配；应变梯度 | strain partitioning; strain gradient | L08,P | 未有局部应变测量不声称量化 |
| 位错增殖/储存 | 位错增殖；位错储存 | dislocation multiplication; dislocation storage | L08 | 文献支持动态机制，当前无直接TEM证据 |
| 位错交互/相互作用 | 位错相互作用 | dislocation interactions | L08,L12 | 区分位错–溶质和位错–位错 |
| 滑移带/微带 | 滑移带；微带 | slip band; microband | L07,L08 | 引文实际观察才用；凝固条纹不是滑移带 |
| 加工硬化/应变硬化 | 加工硬化 | strain hardening / work hardening | L08,L04 | 全文中文固定加工硬化；英文建议strain hardening |
| 加工硬化率 | 加工硬化率 | strain-hardening rate | L08 | 真实流动应力对塑性应变的导数；不等同Δσ_eng |
| 均匀塑性变形 | 均匀塑性变形 | uniform plastic deformation | L08,S01 | 峰前应变可辅助分析，非直接标准Ag测量 |
| 应变局部化 | 应变局部化 | strain localization | L08,L21 | 不是简单塑性不足的同义词 |
| 颈缩 | 颈缩 | necking | S01,L21 | 有实际断口/试样形貌支持 |
| 断面/断口 | 断口 | fracture surface | L21 | SEM断口形貌fractography |
| 宏观颈缩形貌/曲折断口 | 颈缩断口；曲折起伏的断口 | necked fracture surface; tortuous fracture surface | P | 按图像实际特征 |
| 韧窝 | 韧窝 | dimple | L21 | 按断口形貌，不凭大小确定形核相 |
| 撕裂棱 | 撕裂棱 | tearing ridge | L21,P | 实际可见形貌 |
| 孔洞/孔状凹陷/pores | 孔状凹陷 | cavity-like depression / cavity | P,L21 | 没有证据证明预存气孔时不标pores；孔洞形核仅机制解释 |
| 气孔/孔隙 | 气孔；孔隙 | gas pore; porosity | P | 需成因/定量证据；断口凹陷不等同气孔 |
| 微孔形核/长大/聚合 | 微孔形核、长大与聚合 | void nucleation, growth and coalescence | L21 | 典型韧性断裂机制；不能直接定位起裂源 |
| 剩余承载韧带 | 孔洞间韧带 | intervoid ligament | L21 | 微孔模型术语 |
| 韧性断裂/微孔聚合型断裂 | 微孔聚合型韧性断裂 | ductile fracture by microvoid coalescence | L21 | 断口韧窝与拉伸支持，不等同断裂韧度 |
| 早期失效/塑性损失 | 早期断裂；延性降低 | early fracture; reduced ductility | P | B按实测低EL描述；断裂模式需B断口证据 |
| 断裂韧度/冲击韧性 | 断裂韧度；冲击韧性 | fracture toughness; impact toughness | S01,P | 本研究未测，不得作为实际结果 |

## 非专业抽象表达与编辑规则

| 现有词/变体 | 推荐中文 | 推荐英文 | 依据 | 使用边界 |
|---|---|---|---|---|
| 研究主线/证据链/闭环 | 成分筛选与实验验证；具体结果关系 | composition screening and experimental validation | P | 正文优先具体科学关系；内部审核可用证据链 |
| 模型专注度 | 模型评价指标或具体分类表现 | model performance / classification performance | P | 删除无定义词，不捏造新指标 |
| 具有一定的响应/有效响应 | 模型输出变化（注明指标） | change in model output | P | 用实际升降、数值、非单调性 |
| 多目标协同证据/筛选证据 | 多目标筛选指标 | multi-objective screening metrics | P | 不用evidence line/layer作为术语 |
| 局部力学响应/实际力学响应 | 局部硬度；拉伸性能 | local hardness; tensile properties | P | 按实测量写，避免反复响应 |
| 适用程度/模型支持程度 | 适用域状态；预测支持范围 | applicability-domain status | L17,P | 按实际T5状态，非置信概率 |
| 表征证据/表征结果 | SEM形貌、EDS元素分布或XRD衍射结果 | SEM morphology, EDS elemental distribution or XRD pattern | P | 明确数据来源 |
| 组织条件/化学基础 | 具体凝固亚结构或成分差异 | specific solidification substructure or compositional difference | P | 不作为固定术语堆砌；只写确有物理含义的对象 |
| 进一步揭示/体现/反映/提供依据 | 直接陈述具体结果和物理关系 | state the specific observation and relation | P | 禁止批量替换为另一抽象动词 |
| 图/ Fig./Figure | 正文统一“图 1”；英文图注 Fig. 1 | Fig. 1 | P | LaTeX交叉引用保留；中文Table统一“表 1” |
| 百分数格式 | 26.61%；4 at.%；0.2 kgf；1.961 N；MPa；MJ/m³ | 26.61%; 4 at.%; 0.2 kgf; 1.961 N; MPa; MJ/m³ | P,S01,S02 | at.%/wt.%前空格；普通百分号前不空格；数值与SI单位间空格 |
| 图中角色和代码字段 | A–D、T1–T5、S1–4、冻结任务ID保持不变 | A–D, T1–T5, S1–4, frozen task identifiers | P | 术语建议批准后统一正文和图注；图内旧标签先建映射，不自行重绘 |
| 最高/最优/显著 | 最高（比较集内）；较高；差异为具体数值 | highest within the tested set; higher; numerical difference | P | 无显著性检验不写统计显著；最高与最优区别 |

## 来源索引及核验口径

- P：本项目 PR #56 固定源码、Fig.1–11 图注、3.4 公式、冻结记录及 4.5 规范。本文自定义名词、推荐翻译和项目编辑规则不声称来自外文标准。原始字段、计算、实验记录不改。
- L01 Borg et al., *Expanded dataset of mechanical properties and observed phases of multi-principal element alloys*, Scientific Data 2020. https://doi.org/10.1038/s41597-020-00768-9 （出版页；MPEA、机械性能与相数据）
- L02 Yeh/Cantor 奠基文献按原主稿；Borg 上述文献关于 HEA/MPEA 术语说明。项目采用领域常用分类，不新设熵判据。
- L03 Kaspar et al., *Combinatorial Alloy Design and Microstructure Evolution in Laser-cladded Al–Co–Cr–Fe–Ni–Ti Compositionally Complex Alloys*. https://doi.org/10.1007/s44210-023-00023-x （出版页；CCA、laser cladding、microdendritic structure）
- L04 Gerdt et al., *Tuning the Microstructure and Mechanical Properties of Al-Co-Cr-Fe-Ni-Ti Compositionally Complex Alloys Manufactured by Means of L-DED*. https://doi.org/10.1007/s11666-024-01902-4 （出版页；L-DED、组织与性能）
- L05 Yu et al., *Microstructures and Properties of Laser-Cladded FeCoCrNiAlTi High-Entropy Alloy with Intensive Repair Potential*. https://doi.org/10.3390/coatings14081068 （出版页；laser-cladded alloy、SEM/EDS、成分与组织）
- L06 Liu et al., *Phase prediction in laser-clad high-entropy alloy coatings through metaheuristic optimization algorithms and interpretable machine learning*. https://www.sciencedirect.com/science/article/pii/S0254058424014111 （摘要/出版页；dilution rate、carbon equivalent、phase prediction）；相关同体系EDS例见 https://www.mdpi.com/2079-6412/14/12/1608 及 https://www.mdpi.com/2079-6412/10/4/373 。
- L07 Liu et al., *Microstructure and mechanical behavior of additively manufactured CoCrFeMnNi high-entropy alloys: Laser directed energy deposition versus powder bed fusion*. https://doi.org/10.1016/j.actamat.2023.118884 （原主稿/已登记文献；工艺和组织术语，当前轮未独立逐页复审）
- L08 Guo et al., *Segregation-dislocation self-organized structures ductilize a work-hardened medium entropy alloy*. https://doi.org/10.1038/s41467-025-56710-3 （开放全文出版页；LPBF、dislocation multiplication and storage、dynamic slip band refinement、strain hardening；其特定SD-SOS不是A–D实测结论）
- L09 Schneiderman et al., *In situ synchrotron diffraction and modeling of non-equilibrium solidification of a MnFeCoNiCu alloy*. https://doi.org/10.1038/s41598-021-85430-z （开放全文出版页；FCC dendrite/interdendritic region、solid-state interdiffusion、solute partitioning）
- L10 Dunn et al., *Benchmarking materials property prediction methods: the Matbench test set and Automatminer reference algorithm*. https://doi.org/10.1038/s41524-020-00406-3 （出版页；descriptor-based model、benchmark、regression/classification）
- L11 Qi et al., *Machine Learning-Based Classification, Interpretation, and Prediction of High-Entropy-Alloy Intermetallic Phases*. https://doi.org/10.1007/s44210-023-00017-9 （摘要核验；phase-diagram-based / physics-based features，SS、IM、B2、Laves、Sigma）
- L12 Varvenne et al., *Theory of strengthening in fcc high entropy alloys*. https://doi.org/10.1016/j.actamat.2016.07.040 （出版页；misfit volume、shear modulus、solid solution）；同时参见 https://www.sciencedirect.com/science/article/pii/S1359645419304240 （实验与模型研究的标题/摘要）
- L13 Guo et al., *Effect of valence electron concentration on stability of fcc or bcc phase in high entropy alloys*. https://doi.org/10.1063/1.3587228 （现有主稿引文；当前轮主要核对书目信息，不重新声明相阈值）
- L14 Khatamsaz et al., *Multi-objective materials bayesian optimization with active learning of design constraints: Design of ductile refractory multi-principal-element alloys*. https://www.sciencedirect.com/science/article/pii/S1359645422005146 （出版页；multi-objective、design constraints、Pareto front；不是本研究采用BO的依据）
- L15 Lundberg & Lee, *A Unified Approach to Interpreting Model Predictions*. https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html （会议官方页；SHAP feature attribution）
- L16 Moitzi et al., *Ab initio framework for deciphering trade-off relationships in multi-component alloys*. https://doi.org/10.1038/s41524-024-01342-2 （出版页；trade-off、Pareto-optimal compositions、composition space）
- L17 Schultz et al., *A general approach for determining applicability domain of machine learning models*. https://doi.org/10.1038/s41524-025-01573-x （开放全文出版页；applicability domain、in-domain、out-of-domain；本文近域/极端域外分级自定义，不借用其KDE算法）
- L18 Greenacre, *Compositional Data Analysis*. https://doi.org/10.1146/annurev-statistics-042720-124436 （出版页；log-ratio、成分数据定和与零值问题；项目实际CLR–PCA来自绘图脚本）
- L19 Liu et al., *Machine learning-enhanced laser cladding process for high-entropy alloy coatings with concurrent strength and ductility optimization*. https://www.sciencedirect.com/science/article/pii/S0921509325010123 （摘要/出版页；strength and ductility）
- L20 工程力学中应力–应变曲线面积对应单位体积变形功的一般术语，可参见 LBNL 教学资料 https://www-eng.lbl.gov/~shuman/NEXT/MATERIALS%26COMPONENTS/Pressure_vessels/Cu_stress-strain_curve.pdf 的检索摘要；本项目W的具体积分终点来自PR55 A_TENSILE_CURVE_ANALYSIS.csv，而非宣称采用统一标准韧性试验。
- L21 Pardoen & Hutchinson, *An extended model for void growth and coalescence*. https://doi.org/10.1016/S0022-5096(00)00019-3 （出版页；void growth/coalescence、strain hardening、ductile fracture；tearing ridge等常用断口形貌词依据本项目原始图与学术惯例，并非断言该文逐字使用所有词）
- S01 GB/T 228.1-2021《金属材料 拉伸试验 第1部分：室温试验方法》官方登记 https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=199802936CD7F87F7E148344384BD6EE ；术语区分见标准内容检索及 https://ebook.chinabuilding.com.cn/zbooklib/book/detail/show?SiteID=1&bookID=149514 。本次术语规范不宣称本试验完全按该标准实施。
- S02 GB/T 4340.1-2024《金属材料 维氏硬度试验 第1部分：试验方法》官方登记 https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=F648B87D22B9D24EAFC3544B088B18BB 。
- S03 ISO 22309:2011，EDS定量微区分析官方说明 https://www.iso.org/standard/57850.html 。
- D01 scikit-learn OneVsRestClassifier 官方文档 https://scikit-learn.org/stable/modules/generated/sklearn.multiclass.OneVsRestClassifier.html 。
- D02 scikit-learn 模型评价与AP官方文档 https://scikit-learn.org/stable/modules/model_evaluation.html ; https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html 。
- D03 scikit-learn 官方术语/算法文档索引 https://scikit-learn.org/stable/user_guide.html ；StandardScaler https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html 。不据当前文档版本推定本项目使用的软件版本。
- D04 scikit-learn CV及折外预测官方文档 https://scikit-learn.org/stable/modules/cross_validation.html ；https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_predict.html 。

**证据等级：** 出版页/摘要可确认术语和题名，不代表全文机制审核；P 表示项目公式、字段或编辑建议；中文译名是基于规范术语的本项目统一建议，不宣称每个中文词均逐字见于英文论文。S01–S03仅作术语/定义参考，不新增实验标准符合性声明。未重新审查全部76篇文献；新词典不自动新增BibTeX。
