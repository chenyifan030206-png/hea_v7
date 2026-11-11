# 中文材料科学论文：证据驱动写作 Skill（v1.0）

> 面向材料科学论文的中文正文撰写、深度分析、引用核实与图文一致性审核。适用于 HEA_v7、SLA_ML45 及相似项目；不依赖某一论文的固定数据。

## 一、这是什么，如何使用

本目录是一套**可供作者、Codex 和 ChatGPT 按文件执行**的本地写作规范，不是自动生成论文的程序，也不是能检测或掩盖 AI 写作痕迹的工具。核心目标是让文章围绕真实科学问题，做到图有任务、数据有出处、引用能支持论点、机理推断有边界、中文表达符合科研写作习惯。

**最短使用路径：** 阅读 [`SKILL.md`](SKILL.md) → 确认当前项目已认可的原文和数据 → 逐图建立证据卡与段落论证卡 → 核实文献 → 撰写完整中文正文 → 按审核量表复核 → 作者批准后才整合正式稿。

> 此目录在 `local_skills/cn-materials-top-journal-writing/`。GitHub 存放不等于 Codex 或 ChatGPT 已自动安装该 Skill；应在任务提示中明确指定路径并要求读取。如使用其他支持本地 Skills 的工具，按该工具自己的发现/安装规则配置。

## 二、目录结构

```text
cn-materials-top-journal-writing/
├── README.md                         # 本使用说明
├── SKILL.md                          # 总规则、写作流程和否决条件
├── references/
│   ├── chinese_syntax.md             # 中文主题链、谓语与句式承接
│   ├── chinese_corpus_study.md       # 两篇中文论文语料与量化观察
│   ├── english_paper_argument_maps.md# 六篇研究论文的论证路径
│   ├── figure_to_argument.md         # 图像→数据→比较→机理的证据链
│   ├── citation_and_literature.md    # 文献池、引文责任、出处核验
│   └── rubric_and_gates.md           # 审稿量表与停工门槛
├── scripts/
│   ├── style_metrics_cli.py          # 对 txt/md/tex/docx/pdf 计算统计诊断
│   └── analyze_chinese_style.py      # 多个语料批量对照分析
├── docs/
│   └── 中文材料科学论文论证与语言研究报告.md
└── data/
    ├── 中文样本统计.json
    └── 全篇提示性诊断.json
```

## 三、首次使用的顺序

1. **锁定原稿**：明确项目、章节、作者批准的正文和图版、样品命名、统计口径及不可改文件。不要把报告里的历史数值当成现行定稿。
2. **核对真实材料**：阅读现有论文、图、源数据、文献池与项目 README/AGENTS/论文写作规范。图像只作为可追溯的实测或模型输出，不允许按预定结论调整真实峰形、误差棒、拉伸曲线。
3. **提出本节主问**：用一句具体的话说明本节要解释的科学问题，例如“为什么 B 硬度最高，而其拉伸塑性低于 C？”；只泛谈“组织影响性能”则继续查证据。
4. **建立图文责任表**：每张图记录来源、试样、位置、测量单位、必须讨论的 1–2 个观察、支持的结论和未回答的问题。依 `references/figure_to_argument.md`。
5. **建立段落论证卡**：每段写一个问题、一个主观察、一段有证据的解释、引文作用和下一段应解答的事。依 `SKILL.md` 模板；严禁先拼概念后找图。
6. **建立/审阅文献池**：写清 DOI、材料、方法、结果、能支持的句子和不能支持的扩大解释；优先采用“明确科学论点＋引用”，必要时以“作者等＋具体研究＋实际结果”说明独特证据。
7. **撰写并最小润色**：以用户认可的文字风格为优先，不机械置换词汇、不重写已批准段落。避免重复“不是……而是……”和冒号式工整排比；不为短句删掉条件与数据。
8. **独立审核和作者批准**：检查数值来源、图表标签、统计独立性、中文句法、科学推断、引文责任。输出完整正文与待核点；正式 GitHub 主稿仅在明确授权后改动。

## 四、在 HEA_v7 仓库中使用

先阅读项目根目录 `README.md`、`AGENTS.md`（如存在）、`manuscript/README.md`、`manuscript/PROJECT_HANDOFF_LOG.md`，再读本 Skill。文献协作遵循项目仓库的顺序：

**ChatGPT 收集证据并将文献池 push 到 GitHub → Codex 扩充、核验并提交未合并 PR → ChatGPT 独立审核 → 通过后按本 Skill 撰写完整中文草稿 → 作者决定是否整合。**

HEA_v7 的 A–D、真实实验记录、模型分数与图件均以当前作者批准的来源为准。L1₂ 不能被重新写成已经得到的实验强化机制；FCC 型 XRD 主峰不等于完成了所有少量相的定量排除。10 次硬度压痕是一个合金样品内的技术重复，不能当作 10 个独立合金样本。

### 给 Codex 的一键复制指令

```text
请在 HEA_v7 中使用 local_skills/cn-materials-top-journal-writing/SKILL.md。
先完整阅读同目录 README.md 和 references/ 下六份规范，随后读取项目 README、AGENTS（若有）、PROJECT_HANDOFF_LOG、当前章节已批准原文、全部相关图件及文献池。
本轮先只读审核：提出该节唯一科学问题，逐图填写图文责任表，逐段建立论证卡，并给出“数据/图像→推理→文献”的证据映射；核对每项数据、单位、样品和文献支持范围。按 rubric_and_gates.md 给出审稿报告。
在确认论证链完整后，依据作者已批准中文稿进行最小必要修改，提交完整正文与逐项变更说明。不要改正式主稿或冻结原始数据；如需要 GitHub 写入，请使用独立分支、Draft PR，未经作者批准不合并。
请勿以调整句序和近义词替换为目标，也不宣称可以通过任何 AI 检测。
```

### 可直接用于 ChatGPT 的请求

```text
请依据 HEA_v7 仓库 local_skills/cn-materials-top-journal-writing/ 的 SKILL.md 和 README.md 对第 4.5 节做证据驱动写作审核。先阅读现有版本与全部关键图，逐图说明观察和解释责任，找出尚未闭合的逻辑链与引文支持缺口，之后再给出完整正文；对已批准段落只做最小必要改动。先不要更改正式 GitHub 主稿。
```

## 五、统计脚本：安装与运行

脚本只给出写作**描述性统计**，不能判断是否由 AI 写作，也不能替代科学审核。推荐 Python 3.10+。如需读取 `.docx` / `.pdf`，安装：

```bash
python -m pip install python-docx PyMuPDF
```

单文件统计：

```bash
python local_skills/cn-materials-top-journal-writing/scripts/style_metrics_cli.py \
  manuscript/latex/sections/04_results_discussion.tex --out /tmp/s44_metrics.json
python local_skills/cn-materials-top-journal-writing/scripts/style_metrics_cli.py \
  /path/to/chinese_thesis.pdf --pages 90-99 --out /tmp/thesis_metrics.json
```

多文件对照（作者自行提供路径；不再依赖原开发机器路径）：

```bash
python local_skills/cn-materials-top-journal-writing/scripts/analyze_chinese_style.py \
  --file /path/to/chinese_thesis.pdf --label 硕士论文 --pages 90-99 \
  --file /path/to/other.docx --label 本科论文 \
  --out /tmp/corpus_comparison.json
```

统计句长、图文引入句、因果/转折标记等，只用于定位需人工细读的段落。短句比例、英文词数、某个词出现次数都**不是“AI 味”的充分证据**。

## 六、研究来源和版本说明

- 详细方法论与例句：[`docs/中文材料科学论文论证与语言研究报告.md`](docs/中文材料科学论文论证与语言研究报告.md)。
- 中文语料：用户提供的《赵峻嘉硕士毕业论文》和《数值模拟辅助优化 FeMnCoCr 系高熵合金涂层制备工艺研究》。这些文件本身不纳入仓库，以免传播原始个人文件；仅保存已完成的分析与必要的短例句。
- 英文研究及其论证逻辑：见 `references/english_paper_argument_maps.md`；具体引用仍须与实际论文/出版社来源复核。
- v1.0 发布日期：2026-11-11。本 Skill 是写作及研究复核规范，不修改正式论文和科研结果。新增示例或统计规则应在新 PR 中附来源及变更说明。

## 七、交付检查清单

- [ ] 本节唯一科学问题明确，段落论证链逐步深入
- [ ] 每张关键图至少有一项实测/计算观察被正文真正分析
- [ ] 每个数字、单位、样品、误差棒、测试位置与来源对应
- [ ] 引文贴合明确论点，未使用“作者做了什么”的罗列代替推理
- [ ] 区分模型输出、实验观察、文献机理及本文推断
- [ ] 保留作者批准内容，中文句式自然，结尾不套用通用总结模板
- [ ] 交付完整正文、审核报告、未解决问题和明确的 GitHub 写入状态
