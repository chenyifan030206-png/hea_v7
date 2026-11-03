# Section 4.3 — 图示结论、科学论证与引用位置审核

**DRAFT_READY**。基准PR33 commit 3051ca2b90e9b0af4f4b2577fd0b5de53419c66d；readme核验自分支 docs/writing-workflow-s41-polish-20261102。本材料为作者审阅稿，不修改正式Tex/Bib/PDF/模型。

## 科学链和源数据（Figure7 真实显示排名，不是模型全特征排名）

| P | 实际数值/图件 | 论证作用 | 不能写成 |
|---|---|---|---|
| 1 | 4.2 OOF → Figure7六任务60显示项 | 从预测表征进入可解释特征 | SHAP就是物理因果或实测相分数 |
| 2 | HV reg (a) FCC sum 21.3633HV、BCC/B2 sum17.2221HV、shear modulus std14.4932HV | 相倾向与弹性/尺寸描述符被模型共同使用；模量/尺寸依赖非线性 | 已证实FCC或B2占据一定相比例；峰位为普适材料学阈值 |
| 3 | HV-high (b) radius mean .02855、metallic radius mean .02820、metallic-radius std .02694 | 同一硬度测量的不同预测目标使用不同的判别特征 | 两个独立的硬度原始实验数据集 |
| 4 | 实际图面(c) UTS：radius std .02736、VEC mean .02509、shear std .01990；(d)YS:radius std .02943、radius mean .01942、melting std .01855 | 各强度目标共用尺寸家族，但额外电子与组成组合重要性不同 | 旧稿称test temperature为当前c/d前列；直接证明强度强化分解 |
| 5 | EL-good(e):radius std .02519、melting std .02463、melting range .02338 | 延性关联更集中于尺寸分布/热物性家族，部分依赖图非线性 | 全区间严格单调趋势；把熔点离散当实测熔池冷却速率 |
| 6 | Phase global(f):VEC mean .00776、shear mean .00735、radius mean .00711 | 九相聚合预测的重要变量 | 单一相风险概率或具体B2结论 |
| 7 | 冻结逐标签90条：FCC valence/VEC; SS atomic delta; B2 Ni×Al/Al/Ni/(Al+Ti); Laves cohesive energy spread/radius range | 单独相标签与global使用不同家族；这项不是Figure7f绘出的具体小图 | A–D有相应XRD可见B2/Laves，或已观察到纳米共格析出 |
| 8 | 四任务归因→T1–T5筛选→A–D真实表征 | 将模型归因转化为需要真实EDS/XRD/SEM/力学检验的竞争机制假说 | 4.3中提前完成4.5的因果解释 |

**额外核验**：旧保存的530×50硬度回归signed SHAP阵列已与Figure7显示的10条 mean(abs)一致；其中signed SHAP与FCC sum描述符的Spearman为-0.79524，与BCC/B2 sum为+0.78192，与shear std为+0.92314。它们是阵列内的描述性相关，不是因果偏导数，且其他五任务无同等级签名数组核验，本次正文未引入这些新数字。Figure7显示的是intrinsic-filtered subset，不能视为全模型绝对top10；个别分类任务的SHAP输出是概率还是margin仍待确认。

## 引用推荐：先论点，后文献

| 文中位置 | 键（仅审稿建议） | DOI | 实际支持 | 证据与边界 |
|---|---|---|---|---|
| P1 | Lundberg2017_SHAP（旧bib已存在） | 既有原始方法来源 | 对模型输出的局部特征贡献解释 | 只引用一次 |
| P2 | YinCurtin2019_FCCMisfit | 10.1038/s41524-019-0151-x | RhIrPdPtNiCu FCC合金第一性原理错配体积与弹性常数结合位错阻力理论预测屈服强度 | 全文定量L4；非A–D强度分解 |
| P5 | Guo2025_CellDislocation | 10.1038/s41467-025-56710-3 | LPBF Ni35Co35Cr25Ti3Al2胞状结构与位错储存/塑性演化的原位实验证据 | L4；不同加工工艺，不能冒充A–D TEM |
| P7 | Lee2022_MPEAPhaseInterpretability | 10.1038/s41524-022-00704-y | 通过相类别局部归因揭示全局变量重要性无法直接表达个体相类的输入依赖 | 全文L3；原论文多类别，我们是多标签 |
| 留给4.5 | Ren2023_RapidSolidification | 10.1038/s41467-023-43563-x | 熔池流动/溶质传输/快凝胞状组织机制 | 与我方实际EDS/SEM对照时更合适；不机械添加于4.3 |

Yin2019、Guo2025、Lee2022三篇 DOI 已经与正式4.3之前的引文及当前BibTeX核对，不重复此前出现的同一DOI。**三个新建议键尚未进入正式references.bib；本次不向正式bib写入任何记录，正文草稿不可直接用于编译。**

## 作者尚需决定的编辑问题

1. Figure7活动组合图片(c)=UTS、(d)=YS；figure wrapper caption正好相反。**此阶段不改图注/科学图片**。
2. B2、Laves逐相标签解释来自单独冻结90条数据，Figure7f仅显示整体聚合；后续可把已有CSV非AI制成附表/补充图。论文定稿前需保证读者有图表证据。
3. 原稿突出test temperature/high-temp flags在强度/延性面板，是目前显示前十名无法支持的段落；新稿按实际排序修改。
4. A–D本地组成级SHAP未定位；A/B原始XRD与C/DXRD/EDS样件位置配准的限制仍留给4.5，不能以global rank给每个样件分配具体解释值。
5. 非线性依赖的主要结论限于实际图中的取值范围；特别是高端数据稀疏处，不建立元素最优阈值。
6. 当前章节 4.1 和 4.2 作者定稿、Fig4/5/6、冻结候选排序、所有实验原件和模型均保留。

**状态 DRAFT_READY；作者通过并另行授权时才能将4.3回填活动TeX及正式编译。**
