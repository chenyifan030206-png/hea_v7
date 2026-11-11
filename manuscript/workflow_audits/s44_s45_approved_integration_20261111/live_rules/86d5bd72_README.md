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
