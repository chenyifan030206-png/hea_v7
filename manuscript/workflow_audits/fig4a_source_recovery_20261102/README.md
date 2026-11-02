# Fig.4a frozen task releases: source recovery

Date: 2026-11-02. The six required releases were already present under the author's actual local repository root `data/releases/`. They were omitted from other workspaces because the repository `.gitignore` ignores `data/`. The original local CSV files were not modified.

| Task | File | Records |
|---|---|---:|
| HV regression | `data/releases/performance_hv_regression.csv` | 530 |
| HV-high | `data/releases/performance_hv_high_cls.csv` | 530 |
| YS-high | `data/releases/performance_ys_high_cls.csv` | 1067 |
| UTS-high | `data/releases/performance_uts_high_cls.csv` | 538 |
| EL-good | `data/releases/performance_elong_good_cls.csv` | 617 |
| phase-risk | `data/releases/phase_risk_internal.csv` | 4957 |

`DATA_RELEASE_PROVENANCE.csv` lists exact SHA256, byte sizes, column counts, valid six-element record counts and ratio denominators. Each file's hash matches the previous frozen baseline in `manuscript/workflow_audits/s41_final_integration_20261028/PROTECTED_BEFORE.csv`. The two HV tasks have the same six-element compositions in the same row order but remain separate task releases.

These are curated project task releases from the literature-derived dataset, not instrument raw data or synthesized records. Identical byte copies are explicitly included in the private review branch at the root `data/releases/` paths, overriding the ignore rule only for these six files. No other ignored files, raw experimental records, models, scores or rankings are included.

## Figure repair boundary

The active legacy `scripts/plot_fig4_coverage_v4.py` globally assigns a repeated six-element projection to the first task and uses complete-case filtering across ratio axes. It is not a corrected redraw script. The existing independent audit shows the resulting loss of task membership, notably almost all EL and UTS projections. `s41_final_integration_20261028/FIG4A_REPAIR_PROPOSAL.md`, `FIG4A_MEMBERSHIP_AUDIT.csv`, and `FIG4A_QUANTILE_BIAS.csv` describe the evidence.

For a corrected implementation, retain per-task membership; distinguish full alloy identities from six-axis projected composition; document the statistical unit and duplicate policy; preserve records with Ti=0 and show undefined Al/Ti or Ni/(Al+Ti) as missing line segments; report per-axis effective counts. The existence of the six CSVs alone does not repair the legacy script or validate any resulting figure.

This delivery supplies the exact requested source files and provenance. No figure was redrawn or promoted, no manuscript or frozen source was altered, and no models were trained. An independently provided corrected drawing script can consume these six files after its own path and method checks.
