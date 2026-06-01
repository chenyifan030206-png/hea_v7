# 05_SKIPPED_OR_PLACEHOLDER_ASSETS.md

## Assets generated as schematic-only (no real data)

| Asset | Why schematic | What would be needed |
|---|---|---|
| R0 Design constraint | Conceptual overview — no quantitative data | N/A |
| R1 Dataset preprocessing | No real task coverage matrix or label distribution found in accessible CSVs | Task record counts, label distributions, missingness rates from gap closure audit |
| R3B Profile consensus | No real reference-profile scalarization or weight-sensitivity consensus matrix found in project CSVs | `09_REFERENCE_PROFILE_SCALARIZATION.csv` or `10_WEIGHT_SENSITIVITY_CONSENSUS.csv` — these columns exist but format not directly usable as heatmap |
| R4A Laser cladding | Conceptual schematic | Experimental setup photographs or CAD drawings (not yet available) |
| R4B Experimental readouts | No EDS/SEM/TEM/XRD data approved for figure use | Real experimental images and spectra |

## Assets NOT generated

| Asset | Why skipped |
|---|---|
| R2D Model evidence mini-panel (OOF/OOD/SHAP) | OOF error quantile CSV exists but generating mini chart from it would require verification of specific columns; SHAP data not directly accessible |
| Dedicated OOD/calibration mini chart | `07_OOD_CALIBRATION_UNCERTAINTY_TRACKB_VALUES.csv` exists but format requires verification before plotting |

## R3B consensus note

The Pareto CSV includes `consensus_score` column but the values are primarily 0.0 or single scores — not a full consensus matrix. The reference profile scalarization CSV exists (`09_REFERENCE_PROFILE_SCALARIZATION.csv`) but was not read for this figure generation pass. Future iterations could use this data to upgrade R3B from schematic to real-data heatmap.

## R4 experimental note

All experimental panels (R4A, R4B) are schematic only. When real EDS, SEM, XRD, hardness, or TEM data becomes available and is approved for manuscript use, these panels should be upgraded.
