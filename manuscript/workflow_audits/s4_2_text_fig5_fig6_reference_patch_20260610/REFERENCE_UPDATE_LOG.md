# REFERENCE_UPDATE_LOG
## Patch: S4.2 citations
## Date: 2026-06-10

### New Citation Keys Added (9 entries)

| Key | Reference | Used In |
|---|---|---|
| MatFold2025 | Materials fold / cross-validation framework | S4.2 para 1 |
| Hu2024FeatureFilter | Feature filtering for small-sample ML | S4.2 para 1 |
| Zhang2024SmallSampleML | Small sample materials ML | S4.2 para 1 |
| Wang2025TwoStepHEAPhase | Two-step HEA phase prediction | S4.2 para 2 (feature gain) |
| Zhao2024DescriptorPhaseMap | Descriptor-based phase mapping | S4.2 para 2 (feature gain) |
| Guo2025MLPhaseFramework | ML phase framework | S4.2 para 2 (feature gain) |
| Liu2024HEAPhaseFraction | HEA phase fraction prediction | S4.2 para 5 (phase-risk OOF) |
| Umoru2026HEAPhaseML | HEA phase ML | S4.2 para 5 (phase-risk OOF) |
| Wu2025GANPhasePrediction | GAN phase prediction | S4.2 para 5 (phase-risk OOF) |

### Pre-existing Keys Used in S4.2 (3 entries)
| Key | Used In |
|---|---|
| Li2016_TRIPHEA | S4.2 para 4 (EL-good) |
| MaWu2019_HeterogeneityStrengthDuctility | S4.2 para 4 (EL-good) |
| George2019_NatRev | S4.2 para 4 (EL-good) |

### Citation Order in S4.2
- Para 1 (data→screening): [48, 49, 50, 51, 52] — SmallDataMaterialsML2023 through LLMHEALiteratureMining2026
- Para 2 (feature gain discussion): [53, 54, 55] — Wang2025TwoStepHEAPhase through Guo2025MLPhaseFramework
- Para 4 (EL-good): Existing Li2016_TRIPHEA, MaWu2019_HeterogeneityStrengthDuctility, George2019_NatRev
- Para 5 (phase-risk OOF): Liu2024HEAPhaseFraction, Umoru2026HEAPhaseML, Wu2025GANPhasePrediction

### Citation Numbering (in rendered PDF)
S4.1 ends at approximately [47]. S4.2 new citations start at approximately [48].
Exact numbering depends on bibtex sort order — verified via build.

### Verify
- All 9 new keys resolve in .bbl: CONFIRMED
- 0 undefined citations in build log: CONFIRMED
