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

## Manuscript literature-to-writing workflow

Before starting new manuscript sections, read [the manuscript workspace README](manuscript/README.md) and follow its **literature-pool → Codex audit → independent review → manuscript-draft** gate.

For Section 4.4, the evolving evidence pool and Codex handoff are at [`manuscript/material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/README.md`](manuscript/material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/README.md). These research materials are review inputs, not approved replacements for the protected manuscript. No automatic merge or direct edits to frozen artifacts.
