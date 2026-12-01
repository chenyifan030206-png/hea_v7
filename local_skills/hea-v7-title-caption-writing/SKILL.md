---
name: hea-v7-title-caption-writing
description: HEA_v7及相关材料科学论文的英文总标题、章节标题、图注、表注设计、精简和审核规范。依据真实英文论文语料与实际图件，保持科学信息自包含，避免抽象术语堆叠及重复正文。
---

# HEA_v7 title and caption writing

## 1. Scope and authority
只管理论文总标题、章节标题、图注和表注，不覆盖 Abstract、Conclusions、Section 4.5 机制讨论的专用 skills。ChatGPT 负责科学判断、拟稿及审核，Codex 仅精确整合作者批准的文字、编译和留痕。依据目标期刊作者指南、现行 manuscript/FORMAT_GOVERNANCE_ELSEVIER.md、本 skill 的作者认可规则依次执行；词数建议不是期刊硬性要求。
开始前读取 README.md、AGENTS.md、manuscript/README.md、manuscript/PROJECT_HANDOFF_LOG.md、最新实际主稿及每个实际图件/表格；记录 commit 和本地未提交文件。对照 references/casebook.md、references/manuscript_proposals.md、references/checklist.md。不得以旧图注或历史角色替代作者最新图件。

## 2. Corpus-grounded targets
本规范的针对性样本：12 篇核心 PDF + 9 篇独立出版社网页标题；另有 1 篇补充 PDF 不计入核心统计。英文总标题 n=21，中位数13词，P25–75=11–15；研究性小标题 n=96，中位数4，P25–75=2–5；图注 n=123，中位数33，P25–75=18–62；其中框架图注 n=15，中位数35，P25–75=19.5–66.5；表注 n=32，中位数11，P25–75=7–15。样本按相关性选取，不是系统综述，SJR Q1 不等于中科院一区；PDF 提取可能存在少量断词或分栏误差。详细口径和 DOI 见 casebook。
- 总标题：9–15词；一级通用标题1–4词；二级研究标题2–6词。
- 总流程/单一示意图：10–35词；单数据图5–20词；多面板 ML 图20–55词；SEM/EDS/力学组图25–70词；表注5–15词。
- 因科学信息、必要图例和期刊自包含规则超出范围时保留信息，记录原因；不以词数代替科学审核。连字符复合词计一词，统一空格分词并仅统计含字母或数字的 token；LaTeX 命令转为显示形式。

## 3. Titles
总标题直接组合研究对象、真实方法、设计目标或关键贡献。优先常见名词短语，避免叠加 framework、layer、response、evidence、role、support 等抽象词，不为显示创新创造新术语。不得宣称首次、全局最优、普适、创纪录、AI-discovered 或未经验证的强化机制。
HEA_v7 的研究对象是固定激光熔覆工艺下的 Fe–Co–Ni–Cr–Al–Ti 名义成分设计；创新是六项独立预测任务的证据整合、四目标 Pareto 与独立适用域辅助审查、不同验证角色的候选实验。ML、SHAP、Pareto 本身不是首创。题目应避免误读为工艺参数优化、端到端多任务学习、实验迭代闭环。
小标题用具体对象或分析任务，如 Data collection、Feature selection、Model performance、SHAP analysis、Candidate selection。避免把段落论证写进标题。章节标题采用 sentence case（通用一级标题按现有稿件格式），同级粒度一致，不强制相同句法。保持 label、章节结构和交叉引用不变。
总标题已获作者批准并回填（`AUTHOR_APPROVED_FINAL_TITLE`）；章节标题已整合（`AUTHOR_APPROVED_HEADINGS_INTEGRATED`），Fig. 1–11 图注已整合（`FIGURE_CAPTIONS_INTEGRATED`）；表注未修改。 详见 proposals。

## 4. Figure captions
采用“整图主题 + 必要面板对应 + 必要图例/数据定义”。单图可用简短名词短语，组图按实际标号顺序说明，图内已经清晰展示的流程、数值、完整算法与现象解释不重复；正文负责方法细节、对比及机制。避免 This figure illustrates...、The panels establish... 等空泛句式。
不得删除理解图件必需的样品身份、单位、符号、颜色/线型、面板关系、统计口径、误差棒、样本数量、测量状态和数据处理定义。常用缩写是否逐图展开依目标期刊要求；外部素材的许可与署名不能因精简省略。
HEA_v7: T1–T4 是 Pareto 目标，T5 是独立适用域支持；75,885条为75,884组六元+一组四元参照，978条第一前沿；A强塑性平衡、B主候选、C局部名义1 at.% Fe→Co扰动、D延性优先，均rank0。图注不必重复正文已明确的全部数量与角色。
ML 图保留真实 OOF / R² / PR-AUC / micro PR-AUC 等指标及图例；不得把PR-AUC改称accuracy。SHAP只说明模型归因，不作因果证明。SEM/EDS图明确相对信号与定量成分的区别；FCC主要衍射特征不能等同完全单相；不写未经验证的L1₂机制。HV0.2硬度为每组10个压痕，均值±SD；拉伸为室温工程应力–应变、总延伸率，正式数据来自 tensile_authoritative_20261124，每组一个正式拉伸试样。Fig.10/11以作者最新本地图核对热图的 within-channel robust deviations、扫描坐标及实际子图。
Fig.1外部激光熔覆示意图的许可和底部拉伸曲线逐点来源尚未解决；简短图注不等于版权/溯源通过。图注提案不把全部子图宣称为实测。

## 5. Tables
以一句简短名词短语说明对象；单位保留在标题或对应列，必要符号/缩写及数据解释可放表下说明，不逐列重述。明确名义成分与实际成分、统计及单位口径。保留 LaTeX 原生表格、caption 在表上方、label 位置。

## 6. Execution and QA
先交作者完整标题和图表注提案及旧新对照（词数、理由、必要信息、待核问题），不得自行把建议作为批准稿。作者明确授权后才在独立任务分支精确回填 title/section/subsection/caption，保留全部正文、label/ref/input、图件、数据、模型、BibTeX及科学结果。若源图变化或许可未清楚，记录并提交作者判断。
使用 references/checklist.md；根据 work-logging-gate 保存审计 README、SOURCE_TRACE_MAP.csv 和 PROJECT_HANDOFF_LOG.md。正式回填后完整 XeLaTeX→BibTeX→XeLaTeX→XeLaTeX，实际渲染核对图号、子图、布局、交叉引用、无缺失引用。纯规范登记无需 LaTeX 编译；必须明确没有改正文、未运行科研计算。Draft PR 不自动合并。
