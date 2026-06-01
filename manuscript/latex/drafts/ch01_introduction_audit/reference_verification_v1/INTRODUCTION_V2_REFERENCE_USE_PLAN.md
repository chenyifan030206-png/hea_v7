# Introduction V2 Reference Use Plan

## P1: strength--ductility / strength--stability problem

Recommended additions:

- `MaLiu2024_ChemicalInhomogeneity`
- `Sohail2025_FeNiCoAlTaML`
- optional `Yang2018_MulticomponentIntermetallicNanoparticles`

Use:

- Frame strength--ductility trade-off and chemical inhomogeneity as field-level design pressure.
- Mention that recent ML-guided MPEA work still relies on experimental closure, not prediction alone.

Boundary:

- Do not claim hea_v7 VC compositions already achieve strength--ductility synergy.

## P3: FeCoNiCrAlTi / Al-Ti opportunity-risk testbed

Recommended additions:

- `Joseph2022_AlTiWindow`
- `Joseph2021_ComputationalAlCoCrFeNiTi`
- `Xu2022_CoCrFeNiAlTiPrecipitation`
- optional `Zhao2019_TiAlRatioL12`
- optional `Ding2021_AlTiFeCoCrNiL12`
- optional `Fan2023_Al03CoCrFeNiTix`
- optional `Wang2024_NiCoCrAlTiSynergy`

Use:

- Al/Ti-containing CoCrFeNi and Al--Co--Cr--Fe--Ni--Ti spaces provide documented γ′/L1$_2$ precipitation-strengthening opportunities.
- Al/Ti content and ratio define a composition window rather than a monotonic strengthening axis.
- B2 or competing phase precipitation can emerge in Al/Ti alloying, supporting phase-compatibility caution.

Boundary:

- Do not say current VC compositions have L1$_2$ before TEM.
- Do not claim exact current coating phase constitution.
- Do not write phase-fraction prediction.

## P4: ML-assisted alloy design and limitations

Recommended additions:

- `Rao2022_MLHEADiscovery`
- `Sohail2025_FeNiCoAlTaML`

Use:

- ML has credible precedent in HEA/MPEA discovery and experimental closure.
- Current work should frame models as screening evidence, not as experimental facts.

Boundary:

- Do not use “AI-discovered optimum alloy” language.

## P5: contribution / framework statement

Recommended additions:

- `Rao2022_MLHEADiscovery`
- `Sohail2025_FeNiCoAlTaML`
- optional method references already in `references.bib`: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `Dunn2020_Matbench`, `Lundberg2017_SHAP`

Use:

- Support the broader idea of data-driven, descriptor-based, experimentally closed alloy design.
- The current manuscript contribution remains validation-composition prioritization through evidence lines and Pareto-guided consensus.

Boundary:

- Do not imply the exact hea_v7 method is copied from these references.

## P6: laser-cladding validation route

Recommended additions:

- `Kaspar2023_LaserCladdedAlCoCrFeNiTi`
- optional `Bo2022_FeCoNiCrAlTiCoating`

Use:

- Support Al--Co--Cr--Fe--Ni--Ti / Al-Ti-containing HEA laser-cladding or coating context.
- Introduce laser cladding only near the end of the Introduction.

Boundary:

- Do not introduce wear/corrosion as current mainline.
- Do not say laser-cladding validation is complete unless experimental results are present.

## Claim-strength after additions

If the direct/adjacent references are added, Introduction V2 can write:

- Strong: Al/Ti-containing CoCrFeNi / Al--Co--Cr--Fe--Ni--Ti spaces can support γ′/L1$_2$ precipitation-strengthening design.
- Moderate-to-strong: Al/Ti composition window and competing phase risk justify phase-compatibility evidence.
- Moderate: NiCoCrAlTi and FeCoNiCrAlTi direct/adjacent studies support system relevance.
- Conservative: exact current VC phase constitution and coating microstructure remain to be experimentally verified.
