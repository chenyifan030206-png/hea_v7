# SHAP Code Pool v1 — Report

**Date:** 2026-05-22
**Model retraining:** NO
**Frozen model modified:** NO
**Protected files modified:** NO

## Files created (15)

| File | Module |
|---|---|
| `scripts/shap_code_pool/__init__.py` | Package init (v1.0.0) |
| `scripts/shap_code_pool/config.py` | YAML/JSON config loader with defaults |
| `scripts/shap_code_pool/io_utils.py` | File I/O utilities |
| `scripts/shap_code_pool/model_utils.py` | Frozen model loading (READ-ONLY) |
| `scripts/shap_code_pool/shap_compute.py` | Tree SHAP computation |
| `scripts/shap_code_pool/feature_labels.py` | Feature label mapping |
| `scripts/shap_code_pool/feature_filtering.py` | Intrinsic/context group filtering |
| `scripts/shap_code_pool/plotting_style.py` | Matplotlib style, colormap, axis cleanup |
| `scripts/shap_code_pool/plot_beeswarm_importance.py` | Dual-axis beeswarm + importance fusion |
| `scripts/shap_code_pool/plot_dependence.py` | Dependence mini-panels |
| `scripts/shap_code_pool/plot_composite.py` | Full composite figure assembly |
| `scripts/shap_code_pool/reports.py` | Audit report generation |
| `scripts/shap_code_pool/examples/hea_v7_hv_high_config.yaml` | Example config for HV-high |
| `scripts/shap_code_pool/examples/run_hv_high_example.py` | Example runner script |
| `scripts/shap_code_pool/README.md` | Usage documentation |

## Smoke test: PASSED

All core functions tested: config loading, label mapping, feature group filtering, colormap creation.

## Example run: PASSED

HV-high example script successfully reproduces the advanced intrinsic SHAP panel.
Output: `manuscript/figures/shap_code_pool_examples/hv_high/`

## How to reproduce

```bash
cd C:\Users\user\Desktop\科研小论文\hea_v7
python -m scripts.shap_code_pool.examples.run_hv_high_example
```

## Known limitations

1. `cli.py` not yet implemented (deferred — command-line interface is optional for v1).
2. Phase-risk multi-output SHAP aggregation not implemented (requires design decision).
3. Applicability-domain SHAP not applicable (AD uses non-SHAP indicators).
4. YS-high/UTS-high/EL-good require intrinsic-only mode with explicit context-exclusion annotation.

## Extension plan for five evidence lines

| Line | Status | What's needed |
|---|---|---|
| Strengthening benefit (HV-high) | **READY** — example working | Config only |
| Strength threshold (YS/UTS) | SHAP data ready | Copy config; add context-exclusion annotation to caption |
| Ductility safety (EL-good) | SHAP data ready | Copy config; add context-exclusion annotation |
| Phase compatibility | NOT YET | Multi-output SHAP aggregation design needed first |
| Applicability domain | N/A | Non-SHAP visualization needed |

## Log status

- **Unified project handoff log located:** YES — `manuscript/PROJECT_HANDOFF_LOG.md` (Section 14: Recent action log)
- **Handoff entry appended:** YES — 2026-05-22 entry added to Section 14
- **Log discovery report:** `manuscript/workflow_audits/_shap_code_pool_v1/LOG_DISCOVERY_REPORT.md`
- **No protected files modified except approved log entry:** YES
