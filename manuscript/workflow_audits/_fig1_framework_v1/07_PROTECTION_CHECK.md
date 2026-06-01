# 07_PROTECTION_CHECK.md — Protected Artifact Confirmation

## Protected artifacts — NOT modified

| Category | Status |
|---|---|
| LaTeX manuscript sections | NOT TOUCHED |
| `references.bib` | NOT TOUCHED |
| `.bbl` | NOT TOUCHED |
| datasets | NOT TOUCHED |
| model files | NOT TOUCHED (read-only during prior hyperparameter recovery) |
| candidate artifacts | NOT TOUCHED |
| SHAP artifacts | NOT TOUCHED |
| figures (existing) | NOT OVERWRITTEN (new files in new directory) |
| experimental files | NOT TOUCHED |
| rankings | NOT TOUCHED |
| frozen artifacts | NOT TOUCHED |
| old ML outputs | NOT TOUCHED |
| previous screening outputs | NOT TOUCHED |

## Actions NOT performed

| Action | Status |
|---|---|
| Training run | NOT PERFORMED |
| HPO rerun | NOT PERFORMED |
| Candidate screening | NOT PERFORMED |
| Ranking overwrite | NOT PERFORMED |
| Model saving | NOT PERFORMED |

## Allowed output

| Directory | Files |
|---|---|
| `manuscript/figures/fig1_framework_v1/` | 23 figure assets + caption |
| `manuscript/workflow_audits/_fig1_framework_v1/` | Audit files |

## Real data loaded read-only

| File | Usage |
|---|---|
| `08_PARETO_FRONT_ASSIGNMENT.csv` | Scatter plot data (read via pd.read_csv) |
| `final_hyperparameter_provenance_table.csv` | Model workbench labels |
| `02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv` | Feature count bar chart |

No data was written back to any source directory.
