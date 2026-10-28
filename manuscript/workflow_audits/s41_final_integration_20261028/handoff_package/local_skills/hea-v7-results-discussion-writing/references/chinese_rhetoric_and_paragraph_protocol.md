# 中文 Results and Discussion 表达训练：项目已确认中文稿与论文论证方式的分离

## 来源声明

本次可读取的用户上传 PDF 均为**英文论文**（含 MSEA 2025、MSEA 2026、Acta 2019、JAC 2025、Nature 2025 等）；当前没有可以被确认的已发表中文期刊正文供逐段引用。中文句式依据**用户亲自确认**的 HEA_v7 §3.4/§3.5、GitHub 现有 `04_results_discussion.tex` 的中文叙述及作者前序润色规则整理，属于**项目自有中文学术表达训练**，并非对某篇未提供的中文论文的引用或逐字转写。

## 1. 可迁移的中文学术结果句型（供改写，不能填空造数）

| 论证功能 | 推荐的专业中文句法 | 需附带的真实材料 |
|---|---|---|
| 图示总览 | “图 Xa 给出了……；在……区间，A 与 B 表现出不同的……分布。” | 面板、坐标、分组和范围 |
| 定量对比 | “在相同的……测试条件下，A 的……为 x±s，较 B 的 y±t 高/低 Δ（或 Δ%）。” | 单位、误差定义、基准与独立样本 n |
| 结构/空间区别 | “从中间层至过渡区，……的面/线扫描信号呈……变化，与……位置相对应。” | 扫描位置、EDS 信号是否经校准定量 |
| 相组成 | “XRD 在 2θ=……处出现……衍射峰，结合……特征，将其初步归属于……。” | 峰索引、重叠/择优取向风险；不能由峰形直接声称纳米共格析出 |
| 组织–性能联系 | “B 的……增大，同时……区域的……特征更加明显；两者在该组样品中呈现一致的变化趋势。” | 两种独立测量；不自动升级为因果 |
| 模型结果 | “在……OOF 划分下，……模型取得指标……；相对于……基线，差值为……，误差集中于……。” | 真实 folds、OOF、标签定义、主副指标 |
| 解释边界 | “这一变化与……解释一致，但……同样可能影响……；需结合……测量区分。” | 实际存在的竞争解释和已做/待做测试 |
| 段落推进 | “这种……差异说明，需要进一步比较……，以明确……与……之间的关系。” | 前段已确证趋势与后段提供的实测证据 |

**高质量中文不等于固定句模板**：句法随证据变换，不重复以“如图所示”“可以看出”“这表明”“值得注意的是”开头。用“图……显示/……升高/……分布/……对应/……可能与……有关”等**具体动词**。写“模型归因”“相风险信号”“实测 HV0.2”“断裂工程应变”，而不是将所有结果统称“综合性能”。

## 2. 自有原文与新写作的边界

- §3.4 用户最终确认的写法优点：准确写 75,884+1=75,885；使用平均秩、T1–T5、Pareto 和五剖面公式，区分 30,271 的审查窗口和 D 的例外。**第 4 章应展示这些计算产生了什么具体分布、角色与差异**，不要重讲计算规则。
- §3.5 用户最终确认的写法优点：A–D 真实配比表、316L 200×200×5 mm、1800 W/5 mm/s、3 层、熔覆厚度 ≥6 mm、具体 XRD/EDS/硬度/拉伸条件。**第 4 章应展示每组实测组织和性能的差异**，不能以“采用该方法测试……”作为结果段落。
- 现有 §4.1 中文句式多使用“图 4a 显示…中位轨迹…覆盖区间…”和“相标签频次分别为……”的结构。保留“图示观测+数值+解释”优点，但应修剪没有对照数值的概括性长句，引用频次不能替代作者的数据说明。
- 现有 §4.5–4.7 可能保留历史机制/七组合金叙事；现行项目 handoff 明确只用 A–D 和**不主张共格纳米析出**。不可把旧正文当新的实测事实。

## 3. 实际段落结构（观察与解释顺序）

**P1 观察句**：实验对象、位置与图板。例如“图 Xa 比较了 A–D 在……位置的……”。若图无实测数据，段落不能写。

**P2 对比句**：给一个主要绝对值、差值/相对变化和误差/样本层级。例如“在相同的 HV0.2 条件下，A 的平均值为……，B 为……；两组各自的压痕数和独立沉积体数分别为……”。只可填已验证的数字。

**P3 解释句**：以相结构/成分转移/缺陷与机械曲线的**证据链**解释差异。可写“与……一致/提示……可能参与”，只有能排除备选解释才使用“导致/证实”。

**P4 过渡句**：提出下段将用什么独立测量检验解释（如 XRD→EDS、硬度→拉伸、名义→实际成分）。不要使用“为后续研究提供有力支撑”之类空泛收束。

## 4. 低 AI 味/高密度写作规则

- 研究对象和测试条件首现准确说明；后文不反复说明“机器学习的优势”“合金成分设计十分复杂”。
- 不机械复用“首先/其次/此外/最后”“本研究表明”“显著”“优异”“成功验证”；写具体效应和数值。
- 句子可以长但含义精确。材料术语前后一致：胞状、枝晶、层间重熔、中间区域、实际成分、名义成分、相兼容性、适用域。
- 括号用于短符号和单位；不要将整段塞进英文括号；`at.\%`、`HV0.2`、`R_{p0.2}`、`MPa`、`mm/min`、`2\theta` 单位统一。
- 不用免责声明“并非……不能……”堆砌，使用明确的源类型：“模型推断的……”，“XRD 可分辨的……”，“EDS 扫描观察到的……”，“在这一加工条件下……”。

## 5. 可直接用于审稿的问题

1. 这一段介绍的是结果，还是重述 §3 的方法？若找不到新数值或新图示，返回数据核实。
2. “明显/显著/更高/改善”是否有 A 对 B 的确切数值和单位？“显著”如用于统计意义是否有统计检验？
3. 硬度压痕是同一试样内重复，还是独立熔覆样/拉伸样？是否混淆自由度？
4. 是否把 SHAP、L1₂-readiness 或相风险概率解释成实验相/位错/析出机制？
5. 当前句子若去掉“本研究/值得注意的是/从而/具有重要意义”，信息量是否下降？否则删去。
6. 这段讨论能否将读者自然引向下一张图、下一项实验核验，而不是泛泛结束？

## 6. 引用/语言和版权
中文表述示例均为本技能原创的**可选句型**，不含用户 PDF 的逐字译文。用户未要求复制论文原文，也不应这样做。若后来补充真正的中文已发表论文，按作者/DOI/页码/图段建立单独的中文出处矩阵后再比对，禁止逆向冒认来源。

## 7. Lessons from Section 4.1 author revision (2026-10-28)
The author rejected a Figure 4 passage that merely enumerated sample sizes, medians, quartiles and phase-label counts with a long primer on how to read each panel. In Results and Discussion, **do not spend the main text narrating graphic encodings or transcribing the whole source table**. Reserve chart-mark definitions, normalization and panel construction for the caption/Methods. Select only quantitative contrasts with explanatory value, then state what those differences require of the scientific design and what they do not establish.

For Figure 4, the actual logical argument is: differing property-label coverage under common chemistry → justification for complementary task-specific evidence; high-tail HV/YS/UTS thresholds versus median-level EL threshold → different candidate-ranking roles but no empirical strength–ductility correlation proof; phase-data volume versus rare-phase label counts → value of multilabel risk representation but low support for rare labels. Unverified gains ('improved accuracy', 'sufficient samples for all rare phases') are still forbidden. The plotting bug in panel a remains a scientific gate.
