# SHAP Formal Final v4 Report

## Changes from v2
- Fixed dependence features per task (no auto-selection)
- Comprehensive FINAL_DISPLAY_NAME_MAP applied
- Forbidden token check: PASS
- Phase-risk score label fixed
## Forbidden features excluded
- HV-high: BCC_B2_stabilizer_sum (BCC B2 stabilizer sum) ！ forbidden_token
- HV-high: FCC_stabilizer_sum (FCC stabilizer sum) ！ forbidden_token
- HV-high: B2_risk_heuristic (B2 risk heuristic) ！ forbidden_token
- HV-high: Laves_risk_heuristic (Laves risk heuristic) ！ forbidden_token
- HV-high: equiatomicity_score (equiatomicity score) ！ forbidden_token
- HV-high: L12_readiness_heuristic (L12 readiness heuristic) ！ forbidden_token
- HV-high: Cr_over_AlTi_safe (Cr over AlTi safe) ！ forbidden_token
- HV-high: Ni_over_AlTi_safe (Ni over AlTi safe) ！ forbidden_token
- YS-high: equiatomicity_score (equiatomicity score) ！ forbidden_token
- YS-high: omega_missing_flag (omega missing flag) ！ forbidden_token
- YS-high: Al_over_Ti_safe (Al over Ti safe) ！ forbidden_token
- YS-high: Ni_over_AlTi_safe (Ni over AlTi safe) ！ forbidden_token
- YS-high: Cr_over_AlTi_safe (Cr over AlTi safe) ！ forbidden_token
- YS-high: FCC_stabilizer_sum (FCC stabilizer sum) ！ forbidden_token
- YS-high: BCC_B2_stabilizer_sum (BCC B2 stabilizer sum) ！ forbidden_token
- YS-high: Laves_risk_heuristic (Laves risk heuristic) ！ forbidden_token
- UTS-high: equiatomicity_score (equiatomicity score) ！ forbidden_token
- UTS-high: omega_missing_flag (omega missing flag) ！ forbidden_token
- UTS-high: Al_over_Ti_safe (Al over Ti safe) ！ forbidden_token
- UTS-high: Ni_over_AlTi_safe (Ni over AlTi safe) ！ forbidden_token
- UTS-high: Cr_over_AlTi_safe (Cr over AlTi safe) ！ forbidden_token
- UTS-high: FCC_stabilizer_sum (FCC stabilizer sum) ！ forbidden_token
- UTS-high: BCC_B2_stabilizer_sum (BCC B2 stabilizer sum) ！ forbidden_token
- UTS-high: Laves_risk_heuristic (Laves risk heuristic) ！ forbidden_token
- EL-good: omega_missing_flag (omega missing flag) ！ forbidden_token
- EL-good: Ni_over_AlTi_safe (Ni over AlTi safe) ！ forbidden_token
- EL-good: FCC_stabilizer_sum (FCC stabilizer sum) ！ forbidden_token
- EL-good: B2_risk_heuristic (B2 risk heuristic) ！ forbidden_token
- phase-risk: equiatomicity_score (equiatomicity score) ！ forbidden_token
- phase-risk: omega_missing_flag (omega missing flag) ！ forbidden_token
- phase-risk: Al_over_Ti_safe (Al over Ti safe) ！ forbidden_token
- phase-risk: Ni_over_AlTi_safe (Ni over AlTi safe) ！ forbidden_token
- phase-risk: Cr_over_AlTi_safe (Cr over AlTi safe) ！ forbidden_token
- phase-risk: FCC_stabilizer_sum (FCC stabilizer sum) ！ forbidden_token
- phase-risk: BCC_B2_stabilizer_sum (BCC B2 stabilizer sum) ！ forbidden_token
- phase-risk: L12_readiness_heuristic (L12 readiness heuristic) ！ forbidden_token
- phase-risk: B2_risk_heuristic (B2 risk heuristic) ！ forbidden_token
- phase-risk: Laves_risk_heuristic (Laves risk heuristic) ！ forbidden_token

## Fixed dependence features
- HV-high P1: atomic radius mean (n=530,ux=351)
- HV-high P2: metallic radius mean (n=530,ux=347)
- HV-high P3: metallic radius std. (n=530,ux=366)
- HV-high P4: shear modulus std. (n=530,ux=349)
- YS-high P1: atomic radius std. (n=1067,ux=377)
- YS-high P2: atomic radius mean (n=1067,ux=366)
- YS-high P3: melting point std. (n=1067,ux=395)
- YS-high P4: shear modulus std. (n=1067,ux=353)
- UTS-high P1: electronegativity std. (n=538,ux=233)
- UTS-high P2: atomic radius mean (n=538,ux=221)
- UTS-high P3: melting point std. (n=538,ux=238)
- UTS-high P4: shear modulus std. (n=538,ux=205)
- EL-good P1: atomic radius std. (n=617,ux=241)
- EL-good P2: electronegativity mean (n=617,ux=246)
- EL-good P3: melting point std. (n=617,ux=253)
- EL-good P4: metallic radius std. (n=617,ux=237)
- phase-risk P1: VEC mean (n=1500,ux=502)
- phase-risk P2: shear modulus mean (n=1500,ux=685)
- phase-risk P3: atomic radius mean (n=1500,ux=673)
- phase-risk P4: electronegativity mean (n=1500,ux=717)

## Phase-risk
SHAP values globally aggregated across multilabel phase estimators.
Interpreted as phase-compatibility screening signals, not phase fractions.

No frozen models, candidates, T1-T5, Pareto, profiles, VC modified.
