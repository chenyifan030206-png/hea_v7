# Fig.6 SHAP Repair Summary

## Task styles
- HV-high: bar=#4F8B5E, cmap=PuOr_r, label=P(HV-high)
- YS-high: bar=#3F6E9F, cmap=YlGnBu_r, label=P(YS-high)
- UTS-high: bar=#A14646, cmap=RdBu_r, label=P(UTS-high)
- EL-good: bar=#6F5AA8, cmap=PuOr_r, label=P(EL-good)
- phase-risk: bar=#9A4C7C, cmap=magma_r, label=Phase-risk score

## Dependence features
- HV-high: r_at mean;r_met mean;FCC prox.;VEC
- YS-high: r_at mean;r_at std;VEC mean;G std
- UTS-high: r_at mean;r_at std;FCC prox.;BCC/B2 prox.
- EL-good: r_at std;Al at.%;FCC prox.;T melt std
- phase-risk: VEC mean;r_at mean;Ni/(Al+Ti);L12_readiness_he

## Phase-risk note
Phase-risk SHAP: multilabel global aggregation (mean|SHAP| across 9 estimators).
Label-wise directions reserved for extended analysis.

No models, data, SHAP values, or candidate artifacts modified.
HV regression unchanged.
