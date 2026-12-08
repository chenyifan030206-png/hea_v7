# Final Figure and Table Plan: VC Mainline

> Historical planning below; current authoritative titles and Fig. 1–11 captions are recorded in `workflow_audits/title_heading_caption_integration_20261201/` and the active LaTeX sources.

## Main figures

### Fig. 1. Multi-objective collaborative screening framework
Purpose: 展示全文框架，从 data foundation and task-role definition 到 feature-optimized surrogate evidence，再到 validation-composition prioritization 和 validation paths。

Recommended panels:
- a. Data foundation and task-role definition
- b. Feature-optimized surrogate evidence
- c. Pareto-guided validation prioritization
- d. L1₂-targeted and transferability validation paths

### Fig. 2. Data readiness for task-role screening
Purpose: 展示各任务的数据覆盖、标签分布和 release QA。

Recommended panels:
- task coverage matrix
- label distribution
- release QA summary
- evidence-role mapping

### Fig. 3. Feature and surrogate modelling workflow
Purpose: 展示 descriptor hierarchy、task-specific feature optimization、model pool、OOF protocol 和 frozen surrogate outputs。

Recommended panels:
- descriptor group hierarchy
- task-specific feature optimization
- model/evaluation workflow
- output artifact structure

### Fig. 4. Validation-composition prioritization schematic
Purpose: 展示 virtual composition library、group score construction、Pareto front、reference profiles、weight sensitivity consensus 和 chemistry plausibility review。

Recommended panels:
- FeCoNiCrAlTi virtual composition library
- evidence-line group scores
- Pareto/profile/consensus sequence
- precipitation-readiness / applicability-domain boundary

### Fig. 5. Screening performance of feature-optimized models
Purpose: 展示 feature-optimized surrogate models 是否足以作为 screening evidence。

Recommended panels:
- task-wise benchmark
- feature optimization effect
- OOF parity / residual
- error quantile
- compact tuning audit summary

### Fig. 6. Descriptor interpretation and applicability-domain evidence
Purpose: 展示模型行为是否依赖材料上合理的 descriptor signals，并显性化 prediction-boundary。

Recommended panels:
- descriptor importance distribution
- mean absolute contribution summary
- descriptor dependence
- applicability-domain / OOD summary

### Fig. 7. Selection map of validation compositions
Purpose: 展示 VC-1 至 VC-6 和 VC-S1 的选择逻辑与角色分布。

Recommended panels:
- virtual composition library
- Pareto front assignment
- reference-profile consensus
- evidence-line contribution / role assignment
- selected VC map

### Fig. 8. Composition transfer in laser-clad validation compositions
Purpose: 展示 nominal design 到 actual coating composition 的转移。

Recommended panels:
- EDS/EPMA composition map
- nominal vs actual composition
- dilution rate
- line scan / area scan

### Fig. 9. Mechanical response of validation compositions
Purpose: 展示 hardness、coating integrity、crack resistance 和可能的 strength–ductility evidence。

Recommended panels:
- hardness map
- coating cross-section / crack observation
- HV comparison
- optional strength–ductility plot if data are available

## Main tables

### Table 1. Task-role evidence map
Purpose: 说明每个 ML task 对应哪条 evidence line。

Recommended columns:
- Task
- Label / target
- Evidence role
- Main use
- Boundary

### Table 2. Role-defined validation compositions
Purpose: 给出 VC 系列的 nominal at.% composition 和 validation role。

Recommended columns:
- VC ID
- nominal at.% composition
- validation role
- evidence-line support
- precipitation-readiness tag
- chemistry-plausibility note
- applicability-domain flag
- validation objective

## SI table suggestions

### SI Table S1. Full release and label statistics
包括各任务样本量、标签分布、阈值、release QA 和 duplicate QA。

### SI Table S2. Feature subsets and model configurations
包括 task-specific selected features、model family、feature set、validation protocol 和 tuning audit pointer。

### SI Table S3. Full candidate library summary
包括 virtual composition library 的 composition ranges、available score columns 和 applicability-domain flags。

### SI Table S4. Full validation-prioritization ranking
包括 full Pareto/profile/consensus ranking、VC membership 和 chemistry plausibility notes。

### SI Table S5. Experimental matrix
包括 single-track 7 × 2 matrix、多道样、aging plan、EDS/EPMA、XRD、HV 和 TEM 表征安排。

## Excluded table types

不要加入历史路线对比表。

不要加入旧 artifact ranking 表作为主文候选表。

不要将 nominal powder recipes 写成 actual coating composition table，除非后续 EDS/EPMA 已给出实际成分。

