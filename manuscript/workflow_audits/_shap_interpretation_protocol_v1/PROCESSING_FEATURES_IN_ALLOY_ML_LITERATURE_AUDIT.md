# Part 7: Processing Features in Alloy ML Literature Audit

## References found (verified peer-reviewed)

### 1. Ibarra-Hoyos, Simmons & Poon (2024)
- **Journal:** High Entropy Alloys & Materials
- **DOI:** 10.1007/s44210-024-00049-9
- **Title:** Comparing Machine Learning Models for Strength and Ductility in High-Entropy Alloys
- **Key finding:** T_test/T_melt identified by SHAP as critical predictor for YS and plasticity in BCC/BCC+B2 HEAs
- **Processing features handled as:** Context variable — test temperature normalized by melting temperature as a physically meaningful ratio
- **How SHAP is interpreted:** "Features that influence model prediction" — NOT "causal mechanism proof"

### 2. Sinha, Guye, Ma, Rehman, Yue & Armanfard (2024)
- **Journal:** Machine Learning with Applications
- **DOI:** 10.1016/j.mlwa.2024.100531
- **Title:** Neural network prediction of the effect of thermomechanical controlled processing on mechanical properties
- **Key finding:** Feature engineering transforms raw TMCP data into physically meaningful features; SHAP reveals thermomechanical processing effects
- **Processing features handled as:** Design variables that are transformed into physically meaningful features, interpreted through SHAP
- **Best match for:** Explicitly separating processing from composition in SHAP interpretation

### 3. Kedharnath, Kapoor & Sarkar (2024)
- **Journal:** Machine Learning: Science and Technology
- **DOI:** 10.1088/2632-2153/ad8061
- **Title:** Prediction of flow stress of Ta-W alloys using machine learning
- **Key finding:** Temperature and strain rate dominate SHAP for flow stress
- **Processing features handled as:** Explicitly non-composition features; labeled as test conditions

### 4. Liu, Wang, Cai, Yang & Su (2023)
- **Journal:** Materials (MDPI)
- **DOI:** 10.3390/ma16237354
- **Key finding:** Heat treatment temperature (TT) was the #1 SHAP feature for fatigue strength; features grouped into composition + heat-treatment + atomic
- **Processing features handled as:** Separate feature group from composition

### 5. Yang, Shi & Luo (2023)
- **Journal:** Journal of Magnesium and Alloys
- **Key finding:** Annealing time and temperature ranked above composition in SHAP for formability
- **Processing features handled as:** Separate processing category; SHAP used to show annealing > composition

## Common patterns across literature

### How processing features are framed
1. **As context variables** (most common): "test temperature," "strain rate," "heat treatment condition" are labeled as experimental conditions, not alloy design variables
2. **As separate feature groups**: Processing features are visually separated from composition features in SHAP plots (color-coded, separate panels)
3. **With explicit interpretive caution**: "SHAP values indicate model sensitivity" rather than "SHAP proves mechanism"

### Safe writing practices observed
- "Test temperature is the dominant feature in the model's sensitivity, reflecting the known temperature dependence of yield strength in the literature data"
- "Among composition-related features, X and Y show the strongest model sensitivity"
- "SHAP analysis reveals which features the model relies on for prediction, not which features causally control the property"

### Unsafe writing practices (avoid)
- "SHAP proves that temperature controls alloy strength" (overclaim)
- Presenting context features and composition features in the same ranked list without distinction
- Implying that context-feature sensitivity is a design discovery

## Recommendations for HEA_v7

1. **Follow the literature consensus**: Label context/processing features explicitly and separate them visually from alloy-intrinsic descriptors
2. **Use Ibarra-Hoyos et al. (2024)** as the closest HEA-specific precedent for test-temperature-aware SHAP
3. **Use Sinha et al. (2024)** as precedent for feature-group-aware SHAP interpretation
4. **Safe manuscript language**: "Among intrinsic alloy descriptors, ..." rather than "The most important features are ..."

## BibTeX candidates (DO NOT ADD without verification)

These are identified as potentially useful but were NOT added to references.bib in this audit. User decision required for any additions.
