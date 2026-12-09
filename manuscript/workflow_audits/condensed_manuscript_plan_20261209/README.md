# HEA_v7 全文精简总纲 V1.0（作者确认的独立副本路线）

日期：2026-12-09。状态：PLAN_READY / COPY_INITIALIZED / STAGE_0_REVIEW_PENDING。
目标：保留完整科研母稿，将独立投稿审阅副本凝练至22–24页双栏（含参考文献），条件合适再争取20–22页；不以页数牺牲论证、可复现性或图像可读性。最终页数由实际英文翻译、期刊要求及编译决定。

## 1. 权威基线和保护方式

全文审核使用 PR #70（4333522df1a19caa922c409e70b08d3908d929f4）。本次创建副本使用更新的 PR #71（cc5075226dbecea7fd89ba45012e7c307cdeef0c），后者已集成作者审定中文 Abstract V4（9/9句对账），其他五章正文与#70一致。#71记录本地30页、87篇引用文献、37项保护哈希一致；B/C图像及完整PDF尚未获来源发布批准，不声称本分支可直接在远端完整编译。4.5逻辑总纲取 PR #69 的9146d133b9196a212efafa0788b171aec9ad1bfd；该总纲在独立历史分支上，不假定已合并到#71。#70的作者最终稿优先于#69的早期段落安排（例如A末段为正文结尾，不自动恢复旧总结）。

原文永久保留。本次分支 docs/condensed-manuscript-plan-20261209 中已建立独立正文副本：
- manuscript/latex/drafts/condensed_20261209/main_elsevier.tex
- manuscript/latex/drafts/condensed_20261209/sections/01_introduction.tex 至 05_conclusions.tex（实际文件名见 COPY_MANIFEST.csv）。

五章初始副本与原文Git blob完全相同；入口仅重定向五个章节input。Abstract V4、标题、关键词、全部图注与正文均未改写。共享样式、图像、参考文献及数据按只读依赖使用。后续需要调整图表、参考文献或补充材料时，在副本目录创建独立文件并重定向引用，不修改原件。禁止将副本覆盖 manuscript/latex/main_elsevier.tex、sections/、bib/、figures/ 或原有 supplementary_information.tex。保护范围含冻结模型、特征、SHAP、候选排序、实验原始记录、AL-CAL1/AL-OPT1及未合并PR；不更改项目主线路线。不得 reset、force push、自动merge或关闭已有PR。该规划不是新主线，不替代已有Skill。若作者本地稿晚于#71，先报告差异及基线哈希，经作者确认后只同步副本。

## 2. 全文唯一科学主线

强塑性及相兼容性权衡 + 异构标签覆盖 → 六独立任务及任务专用特征 → 预测性能/误差 → SHAP的跨任务物性响应差异 → 四目标非支配排序与独立适用域 → 75,885记录→978第一前沿→4个事先定义的实验角色 → 同工艺熔覆与实际成分、相结构、凝固组织、力学及断口证据 → D→B→C→A机制递进 → 初始强化、持续承载、损伤容纳相协调。

三层贡献：方法（异构数据的任务级建模与筛选整合）、设计（保留非支配组合、角色化选样、近邻扰动）、材料（A多尺度组织与强塑性匹配）。SHAP提供模型关联线索，不是微观因果证明；A不是前三组逐轮优化所得，也不称全局最优。正文只保留支撑主线的证据，通用算法定义、全量诊断、重复机理和复现技术细节移入补充材料或引用已保留的论证。

## 3. 篇幅对标与预算

上一轮审核的13篇出版PDF针对性样本页数：Wen Acta Mater 2019 9；Liu Mater Chem Phys 2025 9；Zhu MSEA 2026 11；Liu JAC 2025 11；Giles npj Comput Mater 2022 11；He npj Comput Mater 2025 11；Gao npj Comput Mater 2024 13；Feng npj Mater Degrad 2025 14；Alvi npj Comput Mater 2025 15；Liu MSEA 2025 16；Gao Tribol Int 2025 16；Tan npj Comput Mater 2025 16；Sohail Nature 2025 18（含Methods和Extended Data）。算术均值13.0页，中位数13页。不同期刊排版不直接可比。该表沿用上一轮审核统计，本次未重新逐篇核验PDF或期刊字数上限。直接参考：
- Liu MSEA 2025：https://www.sciencedirect.com/science/article/pii/S0921509325010123 （16页，14图5表，计算到实验及解释性）
- Zhu MSEA 2026：https://www.sciencedirect.com/science/article/pii/S0921509326002182 （11页，12图，详细模型配置/数据进补充材料）
- Liu JAC 2025：https://www.sciencedirect.com/science/article/pii/S0925838825034206 （11页，9图4表，按强度/延性机制组织）
- Sohail Nature 2025：https://www.nature.com/articles/s41586-025-09160-2 （期刊页码119–124，下载PDF含扩展数据）
- Wen Acta Mater 2019：https://doi.org/10.1016/j.actamat.2019.03.010 （9页，实验发现主导）
借鉴信息层级而非复制语句/篇幅。原始对标样本的确切作者、DOI、图表数量在需要用于新论证时重新打开原文核查。

| 章节 | 现稿汉字 | 目标汉字 | 唯一职责 |
|---|---:|---:|---|
| 1 Introduction | 1821 | 1550–1750 | 科学问题、研究缺口、研究目的 |
| 2 Framework | 898 | 300–450 | 只说明计算→筛选→验证框架 |
| 3 Methods | 4990 | 3200–3600 | 可复现关键方法，技术细节转SI |
| 4.1 Dataset | 1206 | 650–800 | 覆盖异构、阈值分布、相标签不均衡 |
| 4.2 Model | 1365 | 900–1100 | 预测能力和影响筛选的误差 |
| 4.3 SHAP | 3181 | 1500–1900 | 四类跨任务物性规律 |
| 4.4 Pareto | 1116 | 900–1050 | 选样证据、适用域、排序定义 |
| 4.5 Experiment/mechanisms | 14664 | 8800–10100 | D→B→C→A实测及机制闭环 |
| 5 Conclusions | 683 | 550–650 | 回答研究问题、定量结果 |
| 合计 | 29924 | 18350–21400 | 约减少28.5%–38.7% |

统计口径：#70 LaTeX 汉字数（不含英文术语、数值、公式及标点，不等同英文词数）；#71仅摘要变化，不影响上述统计。4.5约49.0%，4.3+4.5约59.6%。预算是目标不是硬性删减指标。完整母稿保留一切已有分析；精简以删除同义重复、合并证据和迁移技术附录为主。

## 4. 执行入口与文件

- STAGED_EXECUTION.md：详细阶段任务、逐段保留/迁移/验收。
- SCIENTIFIC_QA.md：必须核查的逻辑缺口、数据与术语锁、证据边界。
- COPY_MANIFEST.csv：五章和入口副本对账。
- STAGE_LEDGER.csv：初始阶段状态（未开始优化）。
- manuscript/latex/drafts/condensed_20261209/README.md：副本工作方式和编译隔离。

必须先读 manuscript/PROJECT_HANDOFF_LOG.md、manuscript/REPOSITORY_MANAGEMENT.md、现行 local_skills/hea-v7-s45-composition-mechanism/SKILL.md 及 references、local_skills/hea-v7-abstract-writing/SKILL.md 及 references，必要时核对原始文献、表征及计算记录。PR #69 总纲规定各组职责；本文件仅规划提炼，不授权重新生成科研结论。

## 5. 交付边界

本次只创建规划和未精简的独立副本；后续逐阶段给出逻辑、完整候选正文、删改迁移清单、引用依据和篇幅变化，作者认可后Codex仅集成该阶段，提交独立commit并停止等待下一阶段。不得一键压缩全文。实际编译和PDF验收属于后续任务；B/C未批准资产不得上传或嵌入公开交付。除非作者明确授权，不发布到正式稿、不合并分支、不替换图像、不改变科研数据或参考文献来源。
