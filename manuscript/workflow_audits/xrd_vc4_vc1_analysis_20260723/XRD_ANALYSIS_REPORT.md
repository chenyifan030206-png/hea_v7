# VC-4 (A) and VC-1 (B) XRD analysis

## 1. Data and measurement metadata

The user identified A as VC-4 (`Fe22Co21Ni32Cr16Al4Ti5`) and B as VC-1 (`Fe25Co19Ni23Cr23Al4Ti6`). Both UXD files contain 4,114 points from 10.0001 to 89.9912 degrees 2theta with a median step of 0.019448 degrees. The recorded instrument metadata are Bruker D8 theta/theta geometry, Cu anode, Kalpha1 = 1.5406 A, Kalpha2 = 1.54439 A, 40 kV and 40 mA. The measurement dates are 2026-07-23.

Sample state, coating thickness, scan footprint, substrate contribution, surface preparation and any post-cladding heat treatment are not encoded reliably in the sample ID and remain unresolved. Accordingly, the analysis is phase-screening evidence rather than a final phase refinement.

## 2. Processing route

The raw UXD intensities were processed using asymmetric-least-squares background subtraction and light Savitzky--Golay smoothing. Prominent features were detected from the corrected signal. The three dominant cubic-FCC regions were fitted against the raw counts with a constrained Cu Kalpha1/Kalpha2 pseudo-Voigt doublet using the recorded Kalpha2/Kalpha1 intensity ratio of 0.5.

No ICDD/PDF database search-match or Rietveld refinement was performed. No phase fractions or crystallite sizes were calculated. In particular, the reported FWHM values have not been corrected using an instrumental-broadening standard.

## 3. Main diffraction result

Both samples show a dominant FCC-compatible triplet:

| Sample | VC | Kalpha1 FCC(111) | Kalpha1 FCC(200) | Kalpha1 FCC(220) | Mean fitted FWHM |
|---|---|---:|---:|---:|---:|
| A | VC-4 | 43.7925 deg | 50.9054 deg | 74.7637 deg | 0.1279 deg |
| B | VC-1 | 43.6017 deg | 50.7266 deg | 74.6032 deg | 0.2516 deg |

The fits have R2 values of 0.983--0.999. No corroborating BCC/B2(200) and BCC/B2(211) peaks are resolved near their calculated reference positions. No strong additional peak set attributable to Laves or sigma is detected. A broad low-intensity feature in A near 32.7 degrees has an apparent width above 11 degrees and is not assigned as a crystalline phase.

### Peak-width difference

The mean fitted FCC width of B/VC-1 is about 1.97 times that of A/VC-4 under the same recorded scan settings. This is a reproducible pattern-level difference, but it is not uniquely diagnostic. It may reflect one or more of smaller coherent scattering domains, greater microstrain, chemical gradients, unresolved overlapping components, surface condition or sampling geometry. Without an instrument standard and microstructural corroboration, it must not be converted into a crystallite-size or defect-density claim.

### Peak-position difference

The raw A maxima occur approximately 0.16--0.19 degrees above B. However, a joint FCC-lattice/zero-shift fit gives an apparent zero offset of +0.2506 degrees for A and +0.0315 degrees for B. Once this fitted offset is included, the cubic parameters are close (3.5992 and 3.5968 A, respectively). Because only three peaks and no external standard are available, this observation is more consistent with a sample-height/zero-shift contribution than with a defensible lattice-strain conclusion. The manuscript should not claim residual stress or composition-induced lattice contraction from these peak positions alone.

## 4. Comparison with frozen machine-learning evidence

| Quantity | A / VC-4 | B / VC-1 | XRD comparison |
|---|---:|---:|---|
| FCC probability | 0.9300 | 0.9015 | Both show a strong FCC-compatible triplet; qualitatively aligned |
| BCC probability | 0.0015 | 0.2548 | No bulk BCC peak set is resolved; VC-1 probability is not a phase fraction and is not experimentally confirmed |
| B2 probability | 0.0000 | 0.0000 | No resolved B2 set; qualitatively consistent with low screening probability |
| L12 probability | 0.9687 | 0.2065 | Conventional XRD fundamentals cannot test this contrast; VC-4 L12 remains a hypothesis for TEM/SAED |
| Laves probability | 0.0000 | 0.0000 | No strong Laves-type extra peak set detected |
| Sigma probability | 0.0000 | 0.0000 | No strong sigma-type extra peak set detected |
| T4 phase-safety evidence | 0.9787 | 0.9787 | FCC-dominant patterns contain no obvious high-intensity competing-phase signature |
| T5 applicability evidence | 0.350 | 0.750 | This describes model support, not experimental phase content |

The most defensible agreement is therefore at the broad phase-compatibility level: both frozen candidates were retained as phase-compatible and both measurements are FCC-dominant without an obvious high-volume brittle competing-phase peak set. The comparison does **not** validate the numerical probabilities or convert them into phase fractions.

The key unresolved contrast is L12. VC-4 has a much higher frozen L12 label probability, but disordered FCC A1 and ordered FCC L12 share fundamental reflections. A weak or absent laboratory-XRD superlattice signal does not exclude coherent nanoscale L12. Conversely, the high model probability is not proof of L12. Candidate-specific confirmation requires superlattice diffraction in SAED/FFT together with dark-field TEM or HRTEM and Ni-Al-Ti partitioning by STEM-EDS/APT.

## 5. Literature comparison

Kaspar et al. studied the adjacent Al-Co-Cr-Fe-Ni-Ti space using laser-directed energy deposition. Their full-text results show that low combined Al+Ti compositions were FCC A1-dominant in the as-built state, while B2 became more evident as combined Al+Ti increased; they also emphasized measured composition rather than nominal composition. VC-4 has Al+Ti = 9 at.% and VC-1 has Al+Ti = 10 at.%, so the present FCC-dominant patterns are qualitatively compatible with that adjacent-system trend. This is not direct phase proof because the base composition, thermal history and actual coating compositions differ. Source: https://link.springer.com/article/10.1007/s44210-023-00023-x

Wang et al. established FCC+B2 in an adjacent Al-containing HEA using high-energy XRD/Rietveld together with EBSD and SAED, reporting FCC and B2 lattice parameters of 3.593 and 2.874 A. This supports requiring a corroborating BCC/B2 peak set and complementary microscopy before assigning B2 in the present patterns. Source: https://www.nature.com/articles/s41467-021-23689-6

Zhang et al. established coherent L12 nanoprecipitates in a FeCoNiAlTi-type alloy using XRD together with L12 superlattice spots in SAED, dark-field TEM and composition mapping. Their evidence chain is the appropriate standard for testing the VC-4 L12 hypothesis; the present laboratory XRD alone does not meet that standard. Source: https://doi.org/10.1016/j.apmate.2023.100113

## 6. Current conclusion and next gates

1. Both VC-4 and VC-1 are experimentally **FCC-dominant at the laboratory-XRD resolution used here**.
2. No high-confidence bulk BCC/B2, Laves or sigma phase is resolved.
3. The broad phase-compatible outcome is qualitatively consistent with the frozen T4 evidence and FCC probabilities.
4. VC-4's high L12 screening probability remains neither confirmed nor contradicted by these patterns.
5. VC-1 shows broader FCC peaks, but the physical source of broadening is unresolved.
6. Before manuscript-facing phase claims, confirm sample state and scan geometry, review actual coating composition from EDS/EPMA, measure a standard or blank/substrate reference, and prioritize VC-4 for TEM/SAED/HRTEM/STEM-EDS.

