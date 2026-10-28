# Results/Discussion 量化与因果强度审查表（非期刊硬性配额）

## 数字—统计核验
- 每条 **主结果句**均需标识 `source_file + figure_panel/column/row + units + n`; 若缺任一项且影响结论，则标红并输出 PROVISIONAL。
- 回归：使用与任务一致的 R²、MAE、RMSE、误差分布，必须分清 OOF、train、test 和 external。
- 二分类：先给 positives/negatives、prevalence，再给与不平衡相关的 PR-AUC（若计算过）及其他真实指标。不得从精确率/召回率表中逆算未经报告的“显著提升”。
- 多标签：先给各类正例数，再写 micro/macro/per-label 指标及基线；类别失衡时不得只报告单个整体 Accuracy。
- `Δ=x_A-x_B` 与 `r=100(x_A-x_B)/x_B` 采用相同统计单位；如果比较的是变化点，写“百分点”或“HV/MPa绝对差”，不要写“提高了xx%”而无分母。
- 单次训练 n_seed=...、k-fold、n_OOF 不能算成独立实验样品。所引SD如在训练折间，标注 fold/seed，而非实验测量SD。
- 实验 HV0.2：明示`n_indent` 与 `n_independent_clad`。压痕 20 与 10 不代表 A/B 有 20/10 个独立试样。误差条是压痕离散性还是独立样品均值差必须说明。
- 拉伸：标距、试样数、应变测量方式、Rp0.2/UTS、断裂/均匀延伸的定义须可溯源；只测到断裂应变时不得写“均匀延伸率”。
- EDS：区分 at.%/wt.% 与峰信号、实际区域；母材稀释率须有几何或元素混合模型来源；没有基板真实成分和定量规则不能仅根据名义量计算稀释率。
- XRD：峰位匹配仅在检测限内支持相归属，衍射峰宽/晶格参数不能单独证明 L1₂ 纳米析出、位错机制、相体积分数。
- 不把公开论文的结构、材料数据直接拿来证明 HEA_v7；只借鉴报告精度、组织/性能证据序列和讨论逻辑。

## Discussion 证据强度等级
1. **直接观察**：“SEM 显示……；XRD 在……处有……”。图/扫描对应位置明确。
2. **统计关联**：“……与……共同变化/相关”，需要各变量的成对原始观测、样本层级和统计方法。
3. **与机制一致**：“该变化与……可能有关/与……解释一致”，需要本研究中至少一类进一步证据，列备选解释。
4. **机制推断**：“可能由……共同影响”，需多个独立信号且假设未必唯一。
5. **因果证明**：“……导致……、证明……”只允许有鉴别实验/可排除竞争机制的实证；在当前 HEA_v7 证据中不预设任何机制达到此级。

## 人工审阅结果字段
每段给 `EvidenceStatus=GO/PROVISIONAL/NO-GO`、`NumAnchorsPresent`、`FigurePanelCited`、`UnitVerified`、`IndependentNConfirmed`、`ModelVsExperimentCorrect`、`CausalVerbDefensible`、`NovelClaimCitationVerified`、`PreviousSectionDuplication`，不能靠自动格式评分代替科学判断。

## 与旧 GitHub 章节的冲突
当前 `04_results_discussion.tex` 带有历史多组候选和机制叙述。只允许先做分段审计再精准改写；不要把“章节需要写”当作已有实验结果，尤其 4.5–4.7 的测量要查原始记录。3.4/3.5 的作者已确认版本为当前方法描述基准。
