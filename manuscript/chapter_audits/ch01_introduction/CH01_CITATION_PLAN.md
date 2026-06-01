# Chapter 1 Citation Plan

Policy: use only verified keys present in `manuscript/latex/bib/references.bib`. Missing or system-specific citation needs are marked as TODO rather than cited.

## P1 Engineering Validation Scene / Laser Cladding Carrier

- Claim function: Laser cladding is a relevant validation route for HEA coatings.
- Verified keys: `Gong2023_LaserCladdingOverview`
- Claim function: ML-assisted coating/cladding design exists as a recent context, but should not be overstated as this manuscript's proof.
- Verified keys: `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`
- TODO: Confirm whether these 2025 references should be used in Introduction or reserved for methods/discussion context.

## P2 HEA/MPEA Design Potential And FeCoNiCrAlTi Composition Complexity

- Claim function: HEA/MPEA concept and design-space expansion.
- Verified keys: `Yeh2004_HEA`, `Cantor2004_Equiatomic`, `Miracle2017_CriticalReview`, `George2019_NatRev`
- Claim function: General HEA microstructure-property complexity.
- Verified keys: `Tsai2014_Review`, `Zhang2014_Progress`
- TODO: Add only if verified: direct FeCoNiCrAlTi or CoCrFeNi-Al-Ti composition-space / L1_2 references.

## P3 Trial-And-Error Limitation And ML-Assisted HEA Design

- Claim function: ML-assisted HEA design can accelerate candidate prioritization.
- Verified keys: `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`
- Claim function: Materials ML benchmarking and small-data caution.
- Verified keys: `Dunn2020_Matbench`, `ZhangLing2018_SmallData`
- Claim function: General materials discovery/design by ML.
- Verified keys: `Ling2017_MLMaterialsDesign`

## P4 Single-Objective Optimization Limitation And Strength-Ductility / Phase Compatibility Need

- Claim function: Strength-ductility/toughness trade-off in HEA mechanical design.
- Verified keys: `Gludovatz2014_CantorToughness`, `Li2016_TRIPHEA`, `Zhang2014_Progress`
- Claim function: Phase-compatibility and phase-prediction context.
- Verified keys: `Zhou2019_PhaseML`, `Huang2019_PhasePredictionHEA`, `Guo2011_VEC`, `Zhang2008_SolidSolutionHEA`, `Troparevsky2015_SinglePhaseCriteria`
- Claim function: Active/small-data design supports multi-signal prioritization logic.
- Verified keys: `Lookman2019_ActiveLearning`, `ZhangLing2018_SmallData`

## P5 Proposed Multi-Objective Collaborative Screening Framework

- Claim function: Multi-signal, uncertainty-aware, or adaptive materials design motivation.
- Verified keys: `Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`, `Dunn2020_Matbench`
- Claim function: Descriptor-based materials ML supports feature-informed screening, but not mechanism proof.
- Verified keys: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`
- Citation caution: `Lundberg2017_SHAP` should be used only if the Introduction explicitly mentions model interpretability; otherwise reserve for Methods/Results.

## P6 Validation-Priority CAND Compositions And 316L Validation Route

- Claim function: Validation route via laser cladding HEA coatings.
- Verified keys: `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`
- Claim function: L1_2 or precipitation-strengthening motivation, only as target/motivation.
- Verified keys: `He2016_PrecipitationHEA`
- TODO: Verify/add direct FeCoNiCrAlTi or CoCrFeNi-Al-Ti L1_2/gamma-prime references before making system-specific L1_2 motivation claims.

## Citation Readiness

- General HEA/MPEA background: ready.
- General HEA mechanical trade-off: ready.
- ML-assisted HEA/materials design: ready.
- Laser cladding HEA coating context: usable but paragraph placement still needs confirmation.
- Direct FeCoNiCrAlTi/L1_2 system-specific motivation: not ready; TODO only.
- Paragraph-level citation map: missing.
