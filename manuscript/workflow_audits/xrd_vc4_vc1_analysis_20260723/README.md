# VC-4 / VC-1 XRD processing and ML comparison

Date: 2026-07-23

## Objective

Process the user-identified XRD datasets A = VC-4 and B = VC-1, compare the diffraction evidence with frozen phase-risk outputs, and place the result against verified adjacent-system literature.

## Main outputs

- `A_VC-4_PROCESSED_XRD.csv` and `B_VC-1_PROCESSED_XRD.csv`
- `XRD_DETECTED_FEATURES.csv`
- `XRD_FCC_DOUBLET_FITS.csv`
- `XRD_SAMPLE_SUMMARY.csv`
- `VC4_VC1_FROZEN_ML_CONTEXT.csv`
- `XRD_ML_PHASE_COMPARISON.csv`
- `XRD_ANALYSIS_REPORT.md`
- Demo figure: `manuscript/figures_demo/xrd_vc4_vc1/20260723/vc4_vc1_xrd_comparison.{pdf,png,svg}`

## Processing

The script parses the Bruker UXD export, extracts scan metadata, applies asymmetric-least-squares background correction and light Savitzky--Golay smoothing, detects prominent features, and fits the FCC(111)/(200)/(220) regions with a constrained Cu Kalpha1/Kalpha2 pseudo-Voigt doublet. No ICDD/PDF database search-match, Rietveld refinement, phase-fraction calculation, Scherrer size calculation, or raw-file modification was performed.

## Claim boundary

Both patterns are FCC-dominant. Conventional XRD does not independently confirm or exclude coherent nanoscale L1_2 because its fundamental reflections overlap the FCC matrix and superlattice reflections may be weak. The ML phase probabilities are screening outputs, not experimental phase fractions. TEM/SAED/HRTEM and composition-resolved microscopy remain required for a nanoprecipitation claim.

## Protection

No raw XRD file, frozen model, candidate prediction, T1--T5 score, Pareto rank, profile, VC composition/role, bibliography entry, manuscript LaTeX, or formal figure was modified.

