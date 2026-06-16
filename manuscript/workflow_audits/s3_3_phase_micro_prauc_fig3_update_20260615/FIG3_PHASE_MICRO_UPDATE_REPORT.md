# Fig.3 Phase Micro-PR-AUC Update Report

Date: 2026-06-15

## Metric change

Old manuscript-facing phase-risk metric:
- Macro PR-AUC.

New manuscript-facing phase-risk metric:
- Micro-averaged PR-AUC.

Rationale:
- S3.3 now defines phase-risk as a multilabel task whose primary score pools all label-sample decisions before computing precision-recall response.

## Six-model micro values

The complete six-model micro comparator set was not found as a ready-made table in the latest source summaries. Per user instruction, it was generated in this audit using the previous six phase-risk comparators and the existing phase-risk feature/label sources.

Locked Fig.3 phase-risk selection scores:
- ovr-RF: 0.924
- ovr-ET: 0.894
- ovr-KNN: 0.878
- ovr-LogReg: 0.791
- ovr-LinearSVC: 0.777
- ovr-GNB: 0.564

Value-lock file:
- `FIG3_PHASE_MICRO_VALUE_LOCK.csv`

## Figure update

Formal output files updated:
- `manuscript/latex/figures/fig3/fig3_vertical_deconflicted_no_dummy_benchmark.pdf`
- `manuscript/latex/figures/fig3/fig3_vertical_deconflicted_no_dummy_benchmark.png`
- `manuscript/latex/figures/fig3/fig3_vertical_deconflicted_no_dummy_benchmark.svg`

Backups of previous formal outputs:
- `before_fig3_vertical_deconflicted_no_dummy_benchmark.pdf`
- `before_fig3_vertical_deconflicted_no_dummy_benchmark.png`
- `before_fig3_vertical_deconflicted_no_dummy_benchmark.svg`

The original Fig.3 visual template was reused. Only the phase-risk panel values were replaced; the other five panels were loaded from the previous active Fig.3 data and left unchanged.

Panel QA:
- `FIG3_PANEL_QA_CHECKLIST.csv` reports PASS for all panels.
- Phase-risk panel contains six model bars, uses `micro_PR_AUC`, has no dummy baseline, has no negative score and has matching tick labels.

## Text update

Modified:
- `manuscript/latex/sections/03_materials_methods.tex`

Summary:
- Replaced the phase-risk macro PR-AUC definition with micro-averaged PR-AUC.
- Added `eq:micro_prauc` and `eq:micro_precision_recall`.
- Updated the candidate model pool and Fig.3 explanation to state that phase-risk uses micro-averaged PR-AUC.

Compile-required support:
- `manuscript/latex/main_elsevier.tex` now loads `array` and `tabularx`, because active Table 3 uses `tabularx` and the build otherwise fails before reaching a complete PDF.

## Build and QA

Final PDF:
- `manuscript/latex/main_elsevier.pdf`
- Page count: 20.

Final log scan from `main_elsevier_temp.log`:
- Fatal errors: 0.
- Undefined citations/references: 0.
- Duplicate labels: 0.
- Overfull hbox: 0.
- Underfull hbox: 27.
- Overfull vbox: 2, both associated with the existing float-only page 10 behavior.

Visual QA:
- Pages 5--9 were rendered and inspected.
- S3.3 equations fit in-column.
- Fig.3 displays normally.
- The phase-risk panel shows micro-PR-AUC values.
- Table 2 remains visible and unbroken.
- Section 3.4 and Section 4 transition normally after the updated Fig.3 area.

## Git diff note

`git diff --stat` reports changes in:
- `manuscript/latex/sections/03_materials_methods.tex`
- `manuscript/latex/main_elsevier.tex`
- Fig.3 wrapper/figure state under `manuscript/latex/figures/fig3/`

The working tree has pre-existing figure filename state around `fig3_model_benchmark.png` versus the active `fig3_vertical_deconflicted_no_dummy_benchmark.*` files. The active wrapper continues to point to the vertical deconflicted no-dummy benchmark figure.

## Protected artifacts

Confirmed not modified:
- Datasets.
- Frozen model pipelines.
- Saved model files.
- Candidate predictions.
- T1--T5 scores.
- Pareto ranks.
- Reference profiles.
- Validation compositions.
- Candidate screening outputs.

No model retraining/refreeze was performed. The six-model micro comparison was an audit-only performance calculation with transient fitted estimators and no saved model artifacts.

