# XRD processing QA

- A and B each contain 4,114 monotonically increasing 2theta points.
- Both cover 10.0001--89.9912 degrees with the same median step.
- Instrument metadata agree for wavelength, voltage, current and scan layout.
- All six raw source files remain present and have SHA-256 entries in `RAW_XRD_PROTECTION_HASHES.csv`.
- Final SHA-256 recomputation produced 0 raw-file mismatches.
- Each processed data table contains 4,114 rows; the fit table contains 6 fitted reflections and the ML comparison contains 18 sample--phase rows.
- Three FCC regions were fitted for each sample; all fit R2 values exceed 0.98.
- Processed CSVs contain raw counts, baseline, corrected counts, smoothed counts and normalized intensity.
- Demo figure exists in PDF, PNG and SVG and was visually inspected for labels, nonblank rendering and panel alignment.
- No formal LaTeX figure was created or replaced.
- No Rietveld refinement, phase fraction, crystallite size, residual stress or causal mechanism was claimed.
- Sample-state, actual-composition and substrate-contribution uncertainties are explicitly retained.

Automated final check: `QA_PASS`; minimum doublet-fit R2 = 0.9825; mean fitted FWHM A = 0.1279 degrees, B = 0.2516 degrees; B/A width ratio = 1.9676.
