# HEA_v7 4.5 实验验证概述：独立论证与文献池（2026-11-11）

状态：**初始研究保留；2026-11-11 Codex扩充与独立审核已形成池内结果，待ChatGPT复核，未获准引入正式正文。**

## 当前唯一正文安排

- 4.4 标题建议：**候选成分的多目标排序与验证角色确定**。保留 Fig. 8 + Table 5，收束在“在 Pareto 优先级的基础上，角色化筛选继续收缩候选空间……”完整段落；Table 5 之后旧的 Fig.9 论述移到 4.5，不能在 4.4 重复分析实验。
- 4.5 标题建议：**激光熔覆合金的实验验证与强塑性响应机制**。正文只使用 4.5 这一个二级标题；4.5.1–4.5.4 为内部段落规划，**不输出三级标题**。
- 本池首先服务于内部 4.5.1（Fig.9 四面板 a 热图、b 10 点硬度带 SD、c XRD、d 工程应力–应变）。内部 4.5.2 讨论 B/C 局部扰动与域外，4.5.3 组织/断口，4.5.4 A 的强度–延性综合。

## 来源版本优先级

1. 用户当前认可的新 Fig.9 四面板，为当前图注及数值口径：C HV0.2=402.54±24.15，D=311.58±16.82；PPT 10.08.pptx 第3–4页是旧值 C=399.92、D=288.44，只学习其**逻辑框架**，不将旧值混入新正文。
2. B 472.60±3.19、A 376.77±8.98（n=10 组内技术压痕）、拉伸 A/B/C/D 以江西同批曲线对应的 UTS/YS/EL；不得声称 n=10 为10个独立合金样本。
3. 4.4 已获作者认可的段落以 `codex/s44-approved-manuscript-integration-20261109` 分支中 `manuscript/latex/sections/04_results_discussion.tex` 为比对基准；最新未合并 PR 亦应比对。绝不由本池直接改写正式TeX或参考库。
4. 科研写作 Skill 在 `docs/cn-materials-writing-skill-20261111` 分支的 `local_skills/cn-materials-top-journal-writing/`，读 README/SKILL及全部 references。

## 阅读文件
- `FIG9_EVIDENCE_AND_PARAGRAPH_CHAIN.md`：五段内部逻辑卡、每个面板实际必须观察的证据、数据差异与科学边界。
- `LITERATURE_POOL.csv`：已有独立网上核查的文献初池，含既有引文去重标记、验证深度、作用和不支持的结论。
- `CLAIM_EVIDENCE_MAP.md`：核心引用句、重要反例与正文放置方式。
- `CODEX_CONTINUE.md`：一键指令，Codex 扩池并阅读全文核查，提交到**本独立研究分支**。

## 工作阶段和不可更改事项

先完成“初池 → GitHub → Codex 扩充/审核 → GitHub PR → ChatGPT 独立复核 → 按 Skill 写 4.5 正文”的全流程。此提交为阅读材料/证据笔记，无论文主稿修改。不得加入 L1₂ 机制、未经证实的单相 FCC、B2 导致 B 早断或从 T4 反推出相分数。无源数据的T4“权重0.9”不得写入正文或图注。

## Codex审核结果（2026-11-11）

- 原7篇初池及四份规划/指令文件保留；新增6篇、共13个唯一DOI完成身份核实，7篇达到相关全文/主图表核实，6篇仍是摘要/出版社片段。请勿把身份核实数量当全文核实或正式采用数量。
- 优先读 `CODEX_CLAIM_FIGURE_EVIDENCE.md`、`CODEX_DEDUP_AND_T4_SOURCE_AUDIT.md`、`CODEX_451_PARAGRAPH_GATE.md`、`CODEX_OPEN_ISSUES.md`。
- 完整逐篇表：`CODEX_VERIFIED_LITERATURE_POOL.csv`；单句对证据：`CODEX_SENTENCE_TO_SOURCE_REVIEW.csv`；前文去重：`CODEX_DUPLICATION_AUDIT.csv`。
- 初池“Li2025”第一作者实际为Wei Yang。T4内部风险项实际为B2/Laves/Sigma的0.45/0.35/0.20组合，再作反向百分位；不含BCC独立惩罚，不是FCC占比。
- 图面新C/D硬度已核；原十点追溯仍有缺口。A原01–10号登记块与当前汇总值相符，但不能只靠算术替代中间层位置确认。江西拉伸已对账；T1/T3同序仅是四组成分次序对照，不能写绝对精度。
- 正式Fig9包装仍是旧单热图图注，本轮不修正；4.4截断与4.5图文同步须另经作者批准。正文标题继续英文，4.5.1–4.5.4只是内部规划，不生成三级标题。
- 不改正式主稿/BibTeX/PDF/图件/数据；全文缓存、Skill及原始材料的本地阅读副本不上传。原始科学文件935项和Git HEAD/index保护检查见 `CODEX_PROTECTED_ARTIFACT_CHECK.json`。所有新增研究文件仅在本目录提交，PR46保持Draft未合并。
