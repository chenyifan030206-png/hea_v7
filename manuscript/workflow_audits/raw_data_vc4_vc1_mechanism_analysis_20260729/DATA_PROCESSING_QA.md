# Data processing QA

## Inventory

- Raw folder: `manuscript/latex/exp/raw data/`
- Files inventoried: 24
- Raw types: SEM images, EDS reports/line scans, tensile report/acquisition, XRD packages.
- Sample mapping: A = VC-4; B = VC-1.

## Tensile

- The RTF report was parsed from positioned text shapes and cross-checked against the raw acquisition CSV.
- A report values: Rp0.2 762.5 MPa, UTS 922.2 MPa, maximum force 2.624 kN, total elongation 75.5%.
- B report values: Rp0.2 not reported, UTS 719.9 MPa, maximum force 2.016 kN, total elongation 0.7%.
- Video-extensometer resets/loss events prevent a defensible complete engineering-strain reconstruction.
- The plotted direct trace uses crosshead displacement only and is explicitly not treated as tensile strain.
- Reported elastic moduli were excluded from mechanism interpretation because they are setup/compliance sensitive.
- Current limitation: one specimen per composition; no uncertainty or significance claim.

## EDS

- Four source CSVs were preserved unchanged.
- Interface scans were plotted after within-channel endpoint normalization.
- Local scans were plotted as within-channel robust deviations from each channel median.
- Derived scan-registration change points: A 124.0211 µm; B 55.8307 µm.
- These positions are not interpreted as physical dilution widths because scan geometry and total length differ.
- Counts were not converted to at.% or wt.%; no phase was assigned from line-scan contrast.

## XRD

- All six raw-data XRD files are byte-identical to the package processed in `xrd_vc4_vc1_analysis_20260723`.
- The prior protected analysis was reused; no new peak fitting was required.
- Both patterns retain an FCC-type fundamental triplet.
- Broader B peaks are reported descriptively only; no crystallite-size, microstrain, stress, dislocation-density, or phase-fraction value was inferred.

## Machine-learning context

- A/VC-4 and B/VC-1 rows were read directly from frozen candidate score/ranking tables.
- No score, rank, profile, applicability status, candidate identity, or composition was recalculated or modified.
