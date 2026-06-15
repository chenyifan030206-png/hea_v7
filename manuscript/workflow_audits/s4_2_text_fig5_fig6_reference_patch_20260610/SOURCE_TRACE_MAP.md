# SOURCE_TRACE_MAP — S4.2 Text and Figure Patch
## 2026-06-10

| Claim/Data | Source File | Metric Layer | Value | Verification |
|---|---|---|---|---|
| HV reg R²=0.811 | s4_2_fig5_plotting_layer_alignment_20260609/FIG5_PLOTTING_LAYER_GAIN_SOURCE.csv | final OOF locked | 0.811 | Plotting layer seed-averaged |
| HV-high PR-AUC=0.943 | same | final OOF locked | 0.943 | Seed-averaged |
| YS-high PR-AUC=0.866 | same | final OOF locked | 0.866 | Seed-averaged |
| UTS-high PR-AUC=0.860 | same | final OOF locked | 0.860 | Seed-averaged |
| EL-good PR-AUC=0.852 | same | final OOF locked | 0.852 | Seed-averaged |
| phase-risk micro PR-AUC=0.932 | same | final OOF locked | 0.932 | Seed-averaged |
| HV reg FS0 R²=0.787 | same | benchmark FS0 | 0.787 | Seed1 benchmark |
| HV-high FS0 PR-AUC=0.931 | same | benchmark FS0 | 0.931 | Seed1 benchmark |
| YS-high FS0 PR-AUC=0.833 | same | benchmark FS0 | 0.833 | Seed1 benchmark |
| UTS-high FS0 PR-AUC=0.827 | same | benchmark FS0 | 0.827 | Seed1 benchmark |
| EL-good FS0 PR-AUC=0.834 | same | benchmark FS0 | 0.834 | Seed1 benchmark |
| phase-risk FS0 micro PR-AUC=0.924 | s4_2_phase_risk_same_protocol_rerun_20260609 | same-protocol rerun | 0.924 | Reproducibility gate: PASS |
| HV reg MAE=59.5 HV | _ml_manuscript_data_package_v1/ | OOF diagnostics | 59.5 | Final model OOF |
| HV reg RMSE=92.4 HV | same | OOF diagnostics | 92.4 | Final model OOF |
| HV reg Spearman ρ=0.907 | same | OOF diagnostics | 0.907 | Final model OOF |
| HV-high F1=0.858 | same | OOF diagnostics | 0.858 | Final model OOF |
| HV-high precision=0.903 | same | OOF diagnostics | 0.903 | Final model OOF |
| HV-high recall=0.818 | same | OOF diagnostics | 0.818 | Final model OOF |
| HV-high ROC-AUC=0.967 | same | OOF diagnostics | 0.967 | Final model OOF |
| UTS-high ROC-AUC=0.923 | same | OOF diagnostics | 0.923 | Final model OOF |
| UTS-high F1=0.805 | same | OOF diagnostics | 0.805 | Final model OOF |
| YS-high ROC-AUC=0.935 | same | OOF diagnostics | 0.935 | Final model OOF |
| YS-high F1=0.792 | same | OOF diagnostics | 0.792 | Final model OOF |
| EL-good ROC-AUC=0.865 | same | OOF diagnostics | 0.865 | Final model OOF |
| EL-good F1=0.787 | same | OOF diagnostics | 0.787 | Final model OOF |
| EL-good recall=0.816 | same | OOF diagnostics | 0.816 | Final model OOF |
| EL-good Brier=0.149 | same | OOF diagnostics | 0.149 | Final model OOF |
| phase-risk micro ROC-AUC=0.975 | same | OOF diagnostics | 0.975 | Final model OOF |
| SS PR-AUC=0.977 | same | OOF diagnostics | 0.977 | Label-wise |
| FCC PR-AUC=0.969 | same | OOF diagnostics | 0.969 | Label-wise |
| BCC PR-AUC=0.963 | same | OOF diagnostics | 0.963 | Label-wise |
| IM PR-AUC=0.818 | same | OOF diagnostics | 0.818 | Label-wise |
| L1₂ PR-AUC=0.720 | same | OOF diagnostics | 0.720 | Label-wise |
| B2 PR-AUC=0.666 | same | OOF diagnostics | 0.666 | Label-wise |
| Laves PR-AUC=0.578 | same | OOF diagnostics | 0.578 | Label-wise |
| unknown PR-AUC=0.406 | same | OOF diagnostics | 0.406 | Label-wise |
| Sigma PR-AUC=0.269 | same | OOF diagnostics | 0.269 | Label-wise |
| Citations [48]-[55] | references.bib | N/A | 9 new entries | bibtex resolved |

### Metric Lock Status
All values above are LOCKED. No further changes to plotting-layer metrics without explicit user authorization.
Phase-risk macro PR-AUC (0.7074) and sealed macro (0.8585) are EXCLUDED from manuscript.
