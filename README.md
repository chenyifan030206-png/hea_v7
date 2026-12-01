# hea_v7

Dilution-aware FeCoNiCrAlTi high-entropy alloy candidate screening with phase-risk gating.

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

## Conclusions writing skill / 结论写作规范

Section 5 follows [hea-v7-conclusions-writing](local_skills/hea-v7-conclusions-writing/SKILL.md), with its [source casebook](local_skills/hea-v7-conclusions-writing/references/source_casebook.md) and [checklist](local_skills/hea-v7-conclusions-writing/references/conclusion_checklist.md). Section 4.5 remains governed by its separate composition-mechanism skill. ChatGPT drafts and reviews the science; Codex only integrates author-approved text, compiles and logs. 作者已批准当前阶段正文回填，待B/C机制及4.5综合讨论完成后进行最终审核。See the [stage draft and evidence trace](manuscript/workflow_audits/conclusions_writing_20261126/). Registration alone does not authorize changes to scientific artifacts or formal Conclusions.

## Abstract writing skill / 摘要写作规范

The Abstract follows [hea-v7-abstract-writing](local_skills/hea-v7-abstract-writing/SKILL.md), with the [source casebook](local_skills/hea-v7-abstract-writing/references/source_casebook.md) and [checklist](local_skills/hea-v7-abstract-writing/references/abstract_checklist.md). The skill covers evidence tracing, selection of quantitative results, scientific contribution and language checks. ChatGPT drafts and reviews; Codex integrates only author-approved text. 作者已批准当前阶段 Abstract 正文回填，待 B/C 微观机制及4.5综合讨论完成后进行最终全文审核。See the [approved text and historical audit](manuscript/workflow_audits/abstract_writing_20261126/). Section 4.5 and Conclusions retain their dedicated skills.

## Title and caption writing skill / 标题与图表注规范

Use [hea-v7-title-caption-writing](local_skills/hea-v7-title-caption-writing/SKILL.md) for paper titles, section headings, figure captions and table captions, with the [quantified casebook](local_skills/hea-v7-title-caption-writing/references/casebook.md), [manuscript proposals](local_skills/hea-v7-title-caption-writing/references/manuscript_proposals.md) and [checklist](local_skills/hea-v7-title-caption-writing/references/checklist.md). 作者原则认可章节标题清单；总标题最终选择及图表注逐项审核尚待确认。Registration does not authorize formal manuscript edits. ChatGPT drafts/reviews; Codex integrates only author-approved text, compiles and logs. See [registration audit](manuscript/workflow_audits/title_caption_skill_20261201/README.md).
