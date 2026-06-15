# SHAP Panel Publication QC Report v2

## Color fix: green bar eliminated via direct module-level patching

## Selected dependence features
- HV-high P1: atomic_radius_weighted_mean (n=530, ux=351)
- HV-high P2: metallic_radius_weighted_mean (n=530, ux=347)
- HV-high P3: metallic_radius_weighted_std (n=530, ux=366)
- HV-high P4: FCC_stabilizer_sum (n=530, ux=170)
- YS-high P1: atomic_radius_weighted_std (n=1067, ux=377)
- YS-high P2: atomic_radius_weighted_mean (n=1067, ux=366)
- YS-high P3: melting_point_K_weighted_std (n=1067, ux=395)
- YS-high P4: shear_modulus_GPa_weighted_std (n=1067, ux=353)
- UTS-high P1: atomic_radius_weighted_std (n=538, ux=228)
- UTS-high P2: valence_electrons_weighted_mean (n=538, ux=186)
- UTS-high P3: BCC_B2_stabilizer_sum (n=538, ux=114)
- UTS-high P4: shear_modulus_GPa_weighted_std (n=538, ux=205)
- EL-good P1: atomic_radius_weighted_std (n=617, ux=241)
- EL-good P2: melting_point_K_weighted_std (n=617, ux=253)
- EL-good P3: melting_point_K_range (n=617, ux=51)
- EL-good P4: metallic_radius_weighted_std (n=617, ux=237)
- phase-risk P1: valence_electrons_weighted_mean (n=1500, ux=502)
- phase-risk P2: shear_modulus_GPa_weighted_mean (n=1500, ux=685)
- phase-risk P3: atomic_radius_weighted_mean (n=1500, ux=673)
- phase-risk P4: electronegativity_pauling_weighted_mean (n=1500, ux=717)

## Phase-risk
Global multilabel aggregation: mean(|SHAP|) across 9 OvR estimators.
Supports phase-compatibility interpretation, not single-phase attribution.

No frozen models, SHAP values, features, candidates, T1-T5, Pareto, profiles, VC modified.
