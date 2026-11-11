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

## 中文材料科学论文写作 Skill（v1.0）

- [使用指南及安装路径](local_skills/cn-materials-top-journal-writing/README.md)：完整写作流程、Codex/ChatGPT 示例及脚本命令。
- [SKILL.md](local_skills/cn-materials-top-journal-writing/SKILL.md)：以科学问题、图证据、真实文献和中文论证链为中心的规范。配套参考文件、统计工具和研究报告均在同一目录；不自动修改正式论文。
