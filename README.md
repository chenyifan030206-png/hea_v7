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
