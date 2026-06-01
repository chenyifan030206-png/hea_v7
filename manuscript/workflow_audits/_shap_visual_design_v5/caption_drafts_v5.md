# Caption Drafts v5

## Figure A: HV-high Advanced SHAP Panel v5 (main text)

**Fig. X. Intrinsic descriptor SHAP analysis for the HV-high frozen surrogate classification model (Strengthening benefit evidence line).**

Left: mean |SHAP| (top axis, background bars) with annotated values, overlaid with density-aware beeswarm showing per-sample SHAP distributions (bottom axis). Each dot represents one of 1,500 explanation samples; horizontal position indicates SHAP value for the positive (high-hardness) class; dot color indicates feature value from low (deep blue) to high (muted gold). Right: SHAP dependence for the top six intrinsic descriptors. Each sub-panel shows SHAP value versus descriptor value with per-sample scatter (colored by feature value), smoothed trend line (gold), and median feature value (dashed grey vertical). y = 0 line indicates no-impact reference. No thresholds were fabricated. Context and test-condition descriptors were excluded from this intrinsic-descriptor view for interpretability; their contributions are documented separately in the SHAP interpretation audit (Supplementary Information). Feature name abbreviations are defined in the Supplementary Information abbreviation table. SHAP values indicate frozen-model sensitivity and should not be interpreted as causal strengthening evidence. The frozen surrogate model and candidate ranking were not modified for this analysis.

## Figure B: HV-high Dependence Grid v5 (SI)

**Fig. SX. SHAP dependence grid for the top six intrinsic descriptors of the HV-high frozen surrogate model.**

Each panel shows SHAP value versus descriptor value for 1,500 explanation samples. Dots are colored by feature value (deep blue: low; gold: high). Solid trend line: smoothed model sensitivity. Dashed vertical: median feature value. Feature name abbreviations are defined in the SI abbreviation table. Context and test-condition descriptors were excluded. SHAP dependence indicates model sensitivity as a function of descriptor value and should not be interpreted as a physical mechanism curve.

## Abbreviation table (for SI)

| Abbreviation | Full name |
|---|---|
| r_at mean | Atomic radius, weighted mean |
| r_at std | Atomic-radius dispersion |
| r_met mean | Metallic radius, weighted mean |
| r_met std | Metallic-radius dispersion |
| delta | Atomic-size mismatch |
| VEC | Valence electron concentration |
| VEC mean | Valence electrons, weighted mean |
| VEC std | Valence-electron dispersion |
| G std | Shear-modulus dispersion |
| K std | Bulk-modulus dispersion |
| T melt std | Melting-point dispersion |
| FCC prox. | FCC-stabilizer proxy |
| BCC/B2 prox. | BCC/B2-stabilizer proxy |
| Al+Ti | Al+Ti content |
| Base sum | Fe+Co+Ni+Cr content |
