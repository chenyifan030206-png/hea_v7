# Asset provenance and numerical checks

- C: manuscript/latex/figures/sem/C/ccombo.png (6146 x 8346 px, SHA-256 in CSV);
  the author image was used unchanged in the local PDF. Displayed subpanels
  (a), (a1), (b), (b1), (c), (d) are complete. Visible scale bars are 40, 20,
  200, 100 and 50 micrometres in (a), (a1), (b), (b1), (c), respectively.
  Local same-folder 2-00 to 2-03 TIFFs, enhanced views, fracture composite,
  EDS exports and PSD provide leads, not a verified panel-to-native calibration.
  Box-to-high-magnification field registration, native EDS spectra/map registration,
  line trace-to-map alignment and physical x-axis definition remain unverified.
  The displayed ticks run 0–6 with no unit; the color bar is a within-channel
  robust deviation from median, not elemental concentration. CET, unmelted
  particle and microcracks are annotations, not independent compositional or
  timing evidence. Neither the raster nor the caption was altered to resolve
  these open issues.
- B: manuscript/latex/figures/sem/B/bcombo.png rendered unchanged. Retain the
  prior B audit's scale, field registration, EDS and labeling issues. B and C
  are local-only assets in this handoff. Conditional figure dependencies warn
  explicitly when those files are absent. No raster or review PDF is published.
- Nominal recipes match Table 5: D Fe20Co16Ni34Cr24Al4Ti2, B Fe25Co19Ni23Cr23Al4Ti6,
  C Fe24Co20Ni23Cr23Al4Ti6, A Fe22Co21Ni32Cr16Al4Ti5. B to C replaces 1 at.% Fe
  with Co. Local composition formatting does not change these numbers.
- Official tensile table and matching raw CSVs read at
  15b6bae04ac95c8ba6a272c75f63bd3080f2b9b0. Report values for C: 578.10 MPa
  offset yield, 896.69 MPa UTS, 8.69% fracture strain. Raw peak: 896.9286 MPa at
  8.4979% strain (A/D peak strain: 24.3221%/35.3408%). These are distinct
  quantities. Nearest measured points at target 1/2/4/6/8% reproduce the C
  values 682.6311/746.1560/811.1732/853.2140/892.7327 MPa; A and D points also
  match the handoff. No smoothing or fitting used.
- Trapezoidal integration of engineering stress vs strain fraction with linear
  interpolation at report EL (B 0.60%, C 8.69%) gives 2.73384 and 68.90247
  MJ/m3, matching the approved 2.73 and 68.90 values. Integrating the complete raw
  tails instead gives 2.76972 and 69.05950; those are not the approved quantities.
  This is tensile energy absorbed per unit volume, not fracture toughness.
- C local native EDS quantitative composition, particle chemistry, crack
  initiation chronology and raw microhardness indent identities are not
  re-established by this integration. Values in the approved text were kept.
