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

Section 5 must follow [hea-v7-conclusions-writing](local_skills/hea-v7-conclusions-writing/SKILL.md) as its dedicated writing and review protocol. Read its [source casebook](local_skills/hea-v7-conclusions-writing/references/source_casebook.md) and [checklist](local_skills/hea-v7-conclusions-writing/references/conclusion_checklist.md), then lock the current manuscript and authoritative evidence. Section 4.5 remains governed by its separate composition-mechanism skill. ChatGPT drafts and scientifically reviews; Codex only integrates author-approved text and compiles/logs. The [PR #58 evidence-stage draft](manuscript/workflow_audits/conclusions_writing_20261126/CONCLUSIONS_REVIEW_DRAFT.md) is not approved for formal integration; B/C mechanisms and the full discussion must be completed before final Conclusions. Do not edit scientific artifacts or formal Conclusions merely because this skill is registered.
