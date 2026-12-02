# B/C 局部扰动证据链：SEM 复拍待接续研究包

**状态**：`SEM_RECAPTURE_PENDING`（2026-11-12 保存；非最终机制定论）  
**用途**：新 B/C SEM 照片完成后，从本目录直接恢复 EDS—SEM—拉伸—断口研究，不重新梳理 13 份 EDS。  
**保护边界**：研究记录，只在独立 Draft PR 保存；不修改正式 `tex`、`bib`、原始 `exp`、冻结排序和已批准 Fig. 9。

## 新会话怎样恢复

可直接向 ChatGPT/Codex 发出：

> 请继续 HEA_v7 的 B/C 局部扰动组织机制研究。首先阅读 `manuscript/workflow_audits/bc_local_perturbation_sem_pending_20261112/README.md`、`BC_EVIDENCE_CHAIN.md`、`SEM_RESHOOT_AND_RESUME_GATE.md`、`LITERATURE_CLAIM_MAP.md`，再对照新上传的 B/C SEM 原始照片及中间层位置。先核对图片、旧 EDS 测区和拉伸证据，审核能否支持组织—变形—断裂机制；不修改已批准 4.5 开篇和正式主稿。

如新图与现有预期不一致，以新图和真实测区为准，不能为迎合论证链选择性排除照片。

## 本包有哪些文件

- `BC_EVIDENCE_CHAIN.md`：名义 1 at.% Fe→Co → 熔池混合/基体稀释/溶质分配（候选机制）→ 实测局部化学状态 → 局部阻力/持续承载/损伤，逐节点列证据和不足。
- `SEM_RESHOOT_AND_RESUME_GATE.md`：B/C 新 SEM 的成像、位置/倍率对应要求与恢复审核流程。
- `LITERATURE_CLAIM_MAP.md`：4 篇核实 DOI 的作用、证据级别和不能支持的推断。
- `FIGURE_DESIGN_AND_CLAIMS.md`：B/C 组图面板建议、不得重复 Fig.9 的内容、各类标注适用范围。
- `RESUME_WITH_CODEX.md`：后续一键复制的 Codex 审核指令。
- `data/BC_EDS_long_line_comparison.csv`：B2-X/C2-X1 的六元素名义与实测对照，含两份局部 M1 检查。
- `data/BC_EDS_7_reports_detail.csv`：B/C 七份报告全部六元素原始 Wt.%/Sigma/换算 At.% 的单项条目，保留源 SHA256。
- `data/EDS_13_reports_raw_and_derived.csv`：为后续 D/A 预留全部 13 份报告的处理结果（A 原始谱含 C，已区分归一化口径）。
- `data/HEA_v7_EDS_13_reports_audit.xlsx`：已保存的13份EDS审核工作簿与公式，保持原生成结果不变。
- `data/Nominal_compositions_wt_and_at.csv`：名义原子分数转质量分数的统一表。
- `data/EDS_report_comparability_audit.csv`：13 份测区尺寸、C 口径及可比性。
- `data/RAW_SOURCE_MANIFEST.csv`：冻结来源路径、Git Blob 和仪器报告 SHA256；同名 `B2-0.tif` 有不同含义。
- `docs/EDS科学审核与组图逻辑报告.md`：13 份 EDS 全部科学审核原文，直接保留，不以摘要代替原报告。
- `scripts/plot_bc_eds.py`：只读审核表生成 B/C 分析线位置的描述性对比图（`python scripts/plot_bc_eds.py`）；不是统计显著性检验。
- `figures/`：原 EDS 审阅图与由脚本复现的图，均不是相分数或显著性检验。

## 相关冻结版本

- 原实验文件路径：`manuscript/latex/exp/20261014-DUAN/20261014-DUAN/EDS/`，其源文件不复制到本研究包中，避免新旧原件并存。
- 最新已批准 Fig. 9/4.5 开篇：PR #47，commit `3c7eb6c9f719172eccd9db6059e692972e3f8040`（仍为 Draft，不要使用旧 PPT 硬度替换）。
- 文献审核与 T4 源线索：PR #46，commit `82357448952f0790d6bbda1dda596778a90baa78`。
- 写作 Skill：PR #45 的 `local_skills/cn-materials-top-journal-writing/`，应读 README / SKILL / figure_to_argument / citation_and_literature。

## 永久审稿提醒

- B/C 名义上仅 Fe25Co19 → Fe24Co20（at.%），不代表熔覆后仅 Fe、Co 变化。
- B2-X/C2-X1 的累积谱 Wt.% 是各自扫描线所测区域结果，不是整层体成分；线图 cps 不是逐点 Wt.%。
- Fe/Co 变化影响熔池热物性、流速、Ti 分配等均**尚未在 B/C 中量化证实**。
- 现有 B/C 的腐蚀 SEM 显影不足，不能把腐蚀沟槽标为枝晶间连续脆相、裂纹或第二相。
- 新 SEM 拍摄完成后，先更新证据级别，才能考虑论文新段落。**不要改已批准的前七段。**
