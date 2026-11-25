# hea_v7

Dilution-aware FeCoNiCrAlTi high-entropy alloy candidate screening with phase-risk gating.

## 当前唯一指定的第 4.5 节机制与中文写作 Skill（2026-11-23）

**唯一规范**：[`local_skills/hea-v7-s45-composition-mechanism/SKILL.md`](local_skills/hea-v7-s45-composition-mechanism/SKILL.md)

应用于 A–D 四组激光熔覆验证成分的 4.5 节机制分析、中文结果与讨论撰写、SEM/EDS/XRD/断口图文对应、文献引用及语言审校。最高优先级的因果起点是：**四组的主动设计差别只有名义元素配比**；所有比较按“配比→实际成分和成分转移→相结构/凝固亚组织→变形与断裂→力学性能→模型设计响应”递进。不得将其他工艺参数假设为组间独立变量。

Codex 从 [`.agents/skills/hea_v7_s45_composition_mechanism/SKILL.md`](.agents/skills/hea_v7_s45_composition_mechanism/SKILL.md) 进入；Claude 从 [`.claude/skills/hea_v7_s45_composition_mechanism/SKILL.md`](.claude/skills/hea_v7_s45_composition_mechanism/SKILL.md) 进入。**两处只做指向同一规范的入口，不存在第二版 Skill。** 其他存量 skills 作为数据核查、文献元数据、图件和编译的辅助工具使用，其写作规则不得覆盖本规范。旧的 L1₂/纳米共格析出叙事不适用于当前机制讨论。

阅读顺序：① 最新 [`manuscript/PROJECT_HANDOFF_LOG.md`](manuscript/PROJECT_HANDOFF_LOG.md)（项目真实主线与材料边界）；② 唯一 Skill 主文件；③ 仅按任务读取 `references/` 中的证据、中文引用或量化案例。统计 CSV 是对照数据，不是语言硬指标。

**范围与保护**：这次仅统一 4.5 节的机制和写作规则；A–D 属于当前项目闭环的四个初始实验锚点，后续迁移校准/主动学习路线由 handoff 独立管理。新 Skill 不授权改动正式 `.tex`、原始 SEM/EDS/XRD、实验数据、模型、候选排序或参考文献库。正式稿的具体结论仍需原始数据支持。

## Environment

This project must run inside the Anaconda environment `hea_v7`.

```bash
conda env create -f environment.yml
conda activate hea_v7
python -m pip install --no-user -e .
python scripts/preflight_check.py
```

## Preliminary setup verification

```bash
conda run -n hea_v7 python scripts/env_report.py
conda run -n hea_v7 python scripts/check_command_policy.py
conda run -n hea_v7 python scripts/preflight_check.py
conda run -n hea_v7 pytest
```

## Authoritative tensile experiment data / 唯一正式拉伸数据

**AUTHOR_APPROVED / 2026-11-24.** The only authorized A–D room-temperature tensile dataset is [tensile_authoritative_20261124](manuscript/latex/exp/tensile_authoritative_20261124/README.md). All manuscript, Fig. 9, validation and mechanism analyses must use this source: the four original PDF instrument reports for Rp0.2/UTS/EL, and their four matching raw CSV files for engineering stress–strain curves. Historical tensile datasets and plots are retained for provenance only and are superseded for manuscript use. One formal tensile specimen per alloy. Do not override the report values with CSV peak or terminal samples.

| Alloy | Rp0.2 (MPa) | UTS (MPa) | EL (%) |
|---|---:|---:|---:|
| A | 665.19 | 1040.35 | 26.61 |
| B | 646.16 | 740.93 | 0.60 |
| C | 578.10 | 896.69 | 8.69 |
| D | 384.23 | 717.86 | 42.83 |

See [formal results](manuscript/latex/exp/tensile_authoritative_20261124/TENSILE_RESULTS.csv), [raw-curve QC](manuscript/latex/exp/tensile_authoritative_20261124/RAW_CURVE_QC.csv), and [SHA-256 source manifest](manuscript/latex/exp/tensile_authoritative_20261124/SOURCE_MANIFEST.csv). This data designation does not itself change the formal manuscript or figures.
