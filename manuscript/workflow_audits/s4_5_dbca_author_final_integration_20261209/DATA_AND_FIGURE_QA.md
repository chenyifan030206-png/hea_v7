# Data and figure cross-check

Nominal recipes were compared with Table 5 and the Word lock; HV0.2 means
and SD were compared with the displayed Fig. 9 values/approved project
records. Indent-level specimen provenance was not reopened in this integration.
The authoritative reported tensile table and native raw curves were read from
15b6bae04ac95c8ba6a272c75f63bd3080f2b9b0 without changing any files.

| Alloy | HV0.2 (mean ± SD) | Rp0.2/UTS (MPa) | EL (%) | Raw peak strain (%) | Integral to report EL (MJ/m3) |
|---|---|---|---:|---:|---:|
| D | 311.58 ± 16.82 | 384.23/717.86 | 42.83 | 35.3408 | 265.63038 |
| B | 472.60 ± 3.19 | 646.16/740.93 | 0.60 | 0.5981 | 2.73384 |
| C | 402.54 ± 24.15 | 578.10/896.69 | 8.69 | 8.4979 | 68.90247 |
| A | 376.77 ± 8.98 | 665.19/1040.35 | 26.61 | 24.3221 | 246.34159 |

Trapezoid integration uses strain fractions and interpolates at report EL.
Raw maxima do not override the report UTS. For C the points are
(1.0010%, 682.6311 MPa) and (1.9997%, 746.1560 MPa); difference 63.5249 MPa.
Existing component analyses and local EDS, descriptor and model result limits
are inherited from the author handoff, PR #69 fact index and prior alloy audits;
there is no new specimen calibration or quantitative EDS reanalysis.

Compiled Fig. 9 preserves its four screening/hardness/tensile/XRD panels.
Fig. 10–13 all show real rasters, unchanged A/B/C/D composites and caption
strings. All SEM and fracture panels, both EDS components and scale-bar
markings remain visible. B/C source scale calibration and field/EDS
registration are not verified by the rendered raster; line scan relative
signals are not concentration maps. The B/C local assets do not appear in
the PR tree, so a remote-only rebuild would take the explicit missing-asset
warning branches. The delivered local PDF takes neither branch.
