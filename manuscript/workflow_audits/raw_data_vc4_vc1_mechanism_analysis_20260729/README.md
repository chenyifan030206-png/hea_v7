# VC-4 / VC-1 raw-data and non-L1_2 mechanism analysis

Date: 2026-07-29

## Objective

Inventory and process the user-provided experimental package under `manuscript/latex/exp/raw data/`, with sample mapping A = VC-4 and B = VC-1; verify the two frozen machine-learning roles; generate derived publication-style diagnostic figures; and prepare an evidence-gated mechanism analysis that does not rely on L1_2.

## Scope

- Read-only inspection of raw SEM/image, EDS, tensile, and XRD files.
- Derived CSVs, scripts, previews, and figures are written only to this audit directory or `manuscript/figures_demo/raw_data_vc4_vc1_mechanism/20260729/`.
- Literature claims require DOI/publisher verification and an explicit evidence level.
- The final analysis separates measured facts, frozen-model context, literature-supported interpretation, and unresolved hypotheses.

## Protected boundaries

No raw experimental file, dataset, frozen model, feature-selection output, candidate prediction, T1--T5 score, Pareto rank, reference profile, validation composition, SHAP artifact, bibliography entry, active LaTeX manuscript section, or formal manuscript figure may be modified in this task.

## Completed outputs

- `RAW_DATA_INVENTORY.csv`
- `SOURCE_TRACE_MAP.csv`
- processed tensile and EDS tables
- reproducible plotting/analysis scripts
- demo figures under `manuscript/figures_demo/raw_data_vc4_vc1_mechanism/20260729/`
- `LITERATURE_EVIDENCE_MATRIX_30.csv`
- `VC4_VC1_NON_L12_MECHANISM_ANALYSIS.md`
- data, figure, citation, and protected-artifact QA reports

## Key result

The frozen ML evidence anticipated stronger T1/T2 support for B/VC-1 and stronger T3 support for A/VC-4. The single-specimen tensile report instead shows A/VC-4 at 922.2 MPa UTS with a long plastic load-bearing trace and B/VC-1 at 719.9 MPa UTS with 0.7% reported total elongation. The evidence-gated interpretation attributes this discrepancy to the unresolved composition-transfer, rapid-solidification heterogeneity, and defect-state layer between nominal-composition predictions and coating tensile response. It does not alter the frozen ranking and does not make a unique phase or fracture-mechanism assignment.

## Verification

- 24/24 raw files retained identical SHA-256 hashes.
- 30 literature rows have 30 unique DOI values.
- Four new demo figures have PDF, PNG, and SVG outputs.
- No active LaTeX source or formal figure was changed.
