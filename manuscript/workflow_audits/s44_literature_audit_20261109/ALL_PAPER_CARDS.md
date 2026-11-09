# Paper-by-paper scientific audit

Reading depth is this round, not inherited from initial labels. No paper proves project scores or mechanisms.

### 1. Wen2025_RHEAMultiObjectiveExperimental

- **DOI**：10.1016/j.eng.2023.11.026
- **核实状态**：full_text_checked
- **独立关键论点**：不同 Pareto 权衡位置可通过聚类选取代表成分进入实验，而不只取最大单目标预测值。
- **材料/工艺/方法**：难熔合金；电弧熔炼。两个独立 SVR 任务、EI、NSGA-II 与 K-means；六轮每轮四组，共24组合金。室温与高温均采用圆柱压缩试样。
- **结果和证据位置**：Sec.2; Sec.3.2/3.3; Fig.1c, Fig.3; Sec.4.1 Fig.4/Table1：新前沿由E24/E19/E17/E21构成；高温YS范围714–1061 MPa，室温压缩断裂应变17.2–50%。
- **适用段落与引用方式**：P1/P5；优先支持 P5 代表性选样；具体案例用 Wen等+难熔合金+聚类+六轮24组；不复述 Introduction 的 Wen2019 七轮硬度设计。
- **不能支持的推论**：压缩断裂应变不是拉伸延伸率；不支持激光熔覆、四组A–D实测性能、本项目采用主动学习或NSGA-II。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2023.11.026

### 2. Khatamsaz2023_ConstrainedMOBO

- **DOI**：10.1038/s41524-023-01006-7
- **核实状态**：full_text_checked
- **独立关键论点**：可行域边界和多目标 Pareto 权衡应分开评价；满足约束的前沿仍有多种成分选择。
- **材料/工艺/方法**：Mo–Nb–Ti–V–W；DFT/力学模型与CALPHAD约束；GPC熵学习、GPR和EHVI；非新制备实验。
- **结果和证据位置**：Deployment of framework, Fig.2; Fig.4/Table2：约700次查询、21个满足约束的Pareto成分；高强侧富W，延性指标侧富Nb。
- **适用段落与引用方式**：P1/P3；P3 作为有约束权衡的具体计算案例；不要在P1和P3重复同一句方法概括。
- **不能支持的推论**：延性指标非实测拉伸延伸率；不能说本项目使用其BO、EHVI、约束分类器。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-023-01006-7

### 3. Aitchison1982_CompositionalData

- **DOI**：10.1111/j.2517-6161.1982.tb01195.x
- **核实状态**：abstract_checked
- **独立关键论点**：定和成分以单纯形为样本空间，常规独立变量假设不宜直接套用。
- **材料/工艺/方法**：成分数据统计理论及应用，不是合金实验；Summary讨论单纯形独立性与transformed-normal分布。
- **结果和证据位置**：Publisher Summary / Crossref abstract；44(2):139–160为DOI登记主文；139–177包含讨论，不能将后者简单判作伪造。
- **适用段落与引用方式**：P2；P2简短方法句，与Greenacre择一或一组使用；不扩展成一般综述。
- **不能支持的推论**：未获得并逐节核实全文；不证明本项目零值处理、缩放、PCA投影或距离保真。
- **判定**：method_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1111/j.2517-6161.1982.tb01195.x

### 4. Greenacre2021_CompositionalData

- **DOI**：10.1146/annurev-statistics-042720-124436
- **核实状态**：abstract_checked
- **独立关键论点**：成分比值携带相对信息；对数比变换要求正值，零值需要另行处理。
- **材料/工艺/方法**：统计方法综述，不是原始合金研究；摘要明确对数比、降维和零值问题。
- **结果和证据位置**：Publisher Abstract，Vol8:271–299；不是FULLTEXT检查。
- **适用段落与引用方式**：P2；P2仅作为clr与零值限制的方法来源；已有Aitchison时可不新增复引。
- **不能支持的推论**：不能把加epsilon、标准化PCA、asinh和jitter后的图形距离解释为完整Aitchison距离。
- **判定**：method_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1146/annurev-statistics-042720-124436

### 5. Schultz2025_ApplicabilityDomain

- **DOI**：10.1038/s41524-025-01573-x
- **核实状态**：full_text_checked
- **独立关键论点**：训练特征密度可用于识别模型适用域，但域内状态不等于每个预测都准确。
- **材料/工艺/方法**：KDE距离和阈值域分类；材料任务为溶质扩散激活能、反应堆钢辐照脆化、钢屈服强度、超导临界温度，另有Friedman合成数据；RF、bagged SVR/NN/OLS；非统一制备状态。
- **结果和证据位置**：Results: Definition of Model Types / Chemical Intuition / Notes of Caution; Methods Data Curation; Table3。
- **适用段落与引用方式**：P4；本地第2节已引。P4优先采用Li2023独立分布迁移案例；若复引，仅针对化学域与误差域不同这一新论点并说明理由。
- **不能支持的推论**：本项目T5不是其KDE模型；0.75/0.35不是正确率或置信概率；near-domain不能保证涂层性能。
- **判定**：reuse_only_if_needed
- **与前文去重**：local:manuscript/latex/sections/02_collaborative_screening_framework.tex:4
- **来源**：https://doi.org/10.1038/s41524-025-01573-x

### 6. Liao2026_TransitionHEAMultiobjective

- **DOI**：10.1016/j.jallcom.2026.187111
- **核实状态**：abstract_checked
- **独立关键论点**：强度与延伸率的联合设计可产生不同折中组合。
- **材料/工艺/方法**：铸态过渡金属HEA拉伸数据库、双步特征筛选、Bayesian调参和NSGA-II；实验细节尚未核到全文。
- **结果和证据位置**：Publisher Abstract/Highlights：Co5.5Cr19.2Al17.5Fe27.3Ni30.5，1540.9 MPa/8.0%；另一成分1464.6 MPa/15.1%；仅摘要报告，不作为L4量化全文证据。
- **适用段落与引用方式**：P3；作为P3待下载备用；Wen已提供充分全文证据时不堆砌。
- **不能支持的推论**：不能写其具体制备/拉伸条件或用其宣称本研究性能已验证；不得沿用1540.9为屈服强度。
- **判定**：pending_fulltext
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1016/j.jallcom.2026.187111

### 7. Cao2025_HEADS_Multiobjective

- **DOI**：10.1021/acs.jctc.5c00143
- **核实状态**：abstract_checked
- **独立关键论点**：相预测与力学模拟可分层耦合后进行多目标计算设计。
- **材料/工艺/方法**：FeNiCrCoCuAlMg，HEADS：ML相分类→MD拉伸→DNN多任务回归→弹性模量和UTS优化。
- **结果和证据位置**：ACS Abstract及PubMed40591513；21(14):7051–7061；只核到摘要。
- **适用段落与引用方式**：P1/P3备用；仅计算流程备用，不与Wen实验案例并列宣称同等验证强度。
- **不能支持的推论**：MD拉伸不是实验；优化目标EM/UTS不是强度/延性；不能用于证明本项目涂层强塑性协同。
- **判定**：backup_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1021/acs.jctc.5c00143

### 8. Li2023_MaterialsDistributionShift

- **DOI**：10.1038/s41524-023-01012-9
- **核实状态**：full_text_checked
- **独立关键论点**：随机划分的优良基准结果不能保证模型在新增材料分布上的预测表现。
- **材料/工艺/方法**：Materials Project2018→2021，ALIGNN/XGB/RF/linear forest；DFT形成能，不是HEA涂层拉伸实验。
- **结果和证据位置**：Results Failure to generalize; Fig.1/Table3：新AoI测试形成能MAE0.297 eV/atom，原随机MP18测试MAE0.022 eV/atom；单位与测试集不同必须保留。
- **适用段落与引用方式**：P4；P4可用独立新文献支持高响应与域支持需分开，避免重复第2节Schultz概括。
- **不能支持的推论**：不可把形成能误差倍数移植为本项目误差；本文没有进行其数据追加或模型更新。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-023-01012-9

### 9. Liao2024_UnsupervisedExtrapolation

- **DOI**：10.1038/s41524-024-01358-8
- **核实状态**：full_text_checked
- **独立关键论点**：代表性选样可联合预测响应、成分差异与训练分布位置，避免从同一预测高值簇重复取样。
- **材料/工艺/方法**：Co–Al–W、Co–Ni、Ni基高温合金；179条训练记录；t-SNE、SHAP和成分相似度；电弧熔炼，1200°C/12h固溶、900°C/24h时效，DSC10 K/min。
- **结果和证据位置**：Results Unsupervised learning-based sampling, Fig.4a–d/Table1; Methods Experiments：每体系3组，共9组，其中3组合金γ′固溶温度提高约50°C。
- **适用段落与引用方式**：P5；P5仅用采样方法或具体选样案例；不引入其γ′机制为本项目强化依据。
- **不能支持的推论**：不是1 at.% Fe→Co同体系扰动实验；γ′相温度、热处理和DSC结果不能迁移为本项目证据。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-024-01358-8

### 10. Gao2024_LW_RHEA

- **DOI**：10.1038/s41524-024-01457-6
- **核实状态**：full_text_checked
- **独立关键论点**：不同筛选目标可按相结构和性能分层筛选后实验检验。
- **材料/工艺/方法**：Al–Nb–Ti–V–Zr–Cr–Mo–Hf；真空电弧熔炼、氩气保护、至少五次重熔；铸态XRD/EPMA；硬度500g/15s、五点均值，室温3.5wt.%NaCl极化；非本项目HV0.2。
- **结果和证据位置**：Results Fig.8硬度/比硬度，Fig.9及Table4腐蚀；三组目标均为bcc_A2；不从摘要最高值推每组合金指标。
- **适用段落与引用方式**：P1/P3备用；已在本地第2节引用且有相同方法论点，保留审核但不推荐在4.4重复采用。
- **不能支持的推论**：不是本项目FCC/相风险验证；不得将其样品A1–A3映射为本项目A–D。
- **判定**：duplicate_preceding_argument
- **与前文去重**：local:manuscript/latex/sections/02_collaborative_screening_framework.tex:4; remote:manuscript/latex/sections/04_results_discussion.tex:63
- **来源**：https://doi.org/10.1038/s41524-024-01457-6

### 11. Moitzi2024_TradeoffAlloys

- **DOI**：10.1038/s41524-024-01342-2
- **核实状态**：full_text_checked
- **独立关键论点**：多目标前沿在组成空间中可以形成分离区域，单一成分高值或二维邻近不足以概括权衡结构。
- **材料/工艺/方法**：MoNbTi与MoNbTiTa随机bcc固溶体；CPA、ab-initio训练MTP、固溶强化模型、Rice–Thomson本征延性指标、GP/NSGA-II。
- **结果和证据位置**：Results Fig.2/3：MoNbTi前沿连续，MoNbTiTa前沿存在两个分离的组成区域。
- **适用段落与引用方式**：P3；P3若需支持前沿空间结构，这是与Wen代表实验选样不同的具体计算证据。
- **不能支持的推论**：计算CRSS与本征延性指标非涂层UTS/EL，不能据此解释本项目胞状组织机制。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-024-01342-2

### 12. Dolar2026_CollaborativeBO

- **DOI**：10.1016/j.matdes.2025.115331
- **核实状态**：partial_text_checked
- **独立关键论点**：异质组成—性能区域可由局部代理与协同采样分别处理。
- **材料/工艺/方法**：出版社可检索摘要及部分正文描述多个GP/局部数据、采样点共享与consensus；完整材料及试验条件本轮未闭合。
- **结果和证据位置**：Publisher Abstract及可检索Sec. collaborative BO/Fig.3；Crossref卷261:115331，印刷年2026，DOI含2025不等于发表年2025。
- **适用段落与引用方式**：P5备用；只作研究设计备用，待取得完整方法/结果后再考虑；不用于主推荐段。
- **不能支持的推论**：名称中的collaborative BO不等于本项目collaborative screening，不能借词声称方法相同；无本轮量化结果入稿资格。
- **判定**：pending_fulltext
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1016/j.matdes.2025.115331

### 13. Myung2025_MaterialExtrusionMOBO

- **DOI**：10.1039/D4DD00281D
- **核实状态**：partial_text_checked
- **独立关键论点**：多目标实验优化的结果是一组速度—质量折中，而不是两个目标同时最大的一点。
- **材料/工艺/方法**：材料挤出自主打印AM-ARES，不是金属激光熔覆；六项工艺输入，打印相似度与耗时两个目标；MOBO/MOSA/随机对照。
- **结果和证据位置**：出版社检索可读正文Sec.4/Fig.8A–C、Fig.9A–C说明少于100次实验得到前沿；直连HTML/PDF均403，未取得完整可复核全文，故仅partial_text_checked。
- **适用段落与引用方式**：P3备用；跨材料方法备用；Wen/Moitzi已足够时不为增加数量引用。
- **不能支持的推论**：不能声称其金属合金强度—延性效果；不满足高相关合金实验的直接证据等级。
- **判定**：backup_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://pubs.rsc.org/en/content/articlehtml/2025/dd/d4dd00281d

### 14. Khatamsaz2022_ConstrainedRHEA

- **DOI**：10.1016/j.actamat.2022.118133
- **核实状态**：abstract_checked
- **独立关键论点**：多信息BO可同时处理多个性能目标和设计约束。
- **材料/工艺/方法**：Mo–Nb–Ti–V–W；DFT延性指标与受约束优化；不是新制备的拉伸验证。
- **结果和证据位置**：NSF-PAR合法论文首屏/摘要，Acta Materialia236:118133；完整PDF下载TLS失败，未认定全文。由Wen2025和Khatamsaz2023参考文献追溯。
- **适用段落与引用方式**：P1/P3备用；与原池Khatamsaz2023方法重叠，仅保留上游来源，不同时堆入4.4。
- **不能支持的推论**：未核实全文结果数值，不能借后续2023论文的21个成分或700次查询填到2022论文。
- **判定**：pending_fulltext
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://par.nsf.gov/servlets/purl/10343399
