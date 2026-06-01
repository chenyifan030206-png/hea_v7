# Chapter 1 Paragraph Logic Plan

## P1 Engineering Validation Scene / Laser Cladding Carrier

- Function: Open with the engineering need for a validation route that can connect data-informed HEA candidate selection to coating-level assessment.
- Logic start: Laser cladding is an experimentally relevant route for producing HEA coatings on engineering substrates.
- Logic end: In this manuscript, 316L laser cladding is used as the validation carrier for candidate compositions, not as the primary scientific novelty.
- Citation needs: Laser cladding HEA coating overview and ML-assisted cladding/coating references.
- Figure/table link: Foreshadow Fig. 1 validation route only; no standalone result figure.
- Forbidden claims: Do not state coating validation is completed; do not make 316L the main innovation; do not mention corrosion/wear as current main line.

## P2 HEA/MPEA Design Potential And FeCoNiCrAlTi Composition Complexity

- Function: Establish the materials-design opportunity and why FeCoNiCrAlTi is nontrivial.
- Logic start: HEA/MPEA concepts expand alloy design beyond single-principal-element systems.
- Logic end: FeCoNiCrAlTi provides a high-dimensional composition space where phase compatibility, strengthening potential, and mechanical-property balance must be considered together.
- Citation needs: HEA/MPEA foundational and review references; optional system-specific references if verified.
- Figure/table link: No result figure; may point conceptually to Fig. 1 data foundation.
- Forbidden claims: Do not imply FeCoNiCrAlTi candidates are already optimal; do not state L1_2 exists in the coating without TEM evidence.

## P3 Trial-And-Error Limitation And ML-Assisted HEA Design

- Function: Justify why data-driven screening is needed.
- Logic start: Trial-and-error exploration becomes inefficient as composition and processing dimensions expand.
- Logic end: ML-assisted HEA design can provide useful prediction and prioritization signals when handled with explicit data and applicability boundaries.
- Citation needs: HEA ML design, Matbench/materials ML, small-data materials ML.
- Figure/table link: Foreshadow Fig. 1 screening engine; no model-performance figure in Introduction.
- Forbidden claims: Do not claim ML predictions directly prove coating performance; do not report model metrics here.

## P4 Single-Objective Optimization Limitation And Strength-Ductility / Phase Compatibility Need

- Function: Create the logical gap that the proposed collaborative screening framework solves.
- Logic start: Single-property optimization may rank candidates that are strong in one signal but weak in ductility safety, phase compatibility, or applicability.
- Logic end: A useful candidate-selection protocol must jointly consider hardness/strength signals, ductility safety, phase-compatibility support, and applicability-domain evidence.
- Citation needs: Strength-ductility/toughness HEA references; phase prediction/phase criteria references; active learning or multi-signal design references.
- Figure/table link: Introduce the need for Fig. 1 multi-signal structure.
- Forbidden claims: Do not write phase-support as phase fraction prediction; do not write ductility safety as measured ductility validation.

## P5 Proposed Multi-Objective Collaborative Screening Framework

- Function: State the manuscript approach without drifting into Methods details.
- Logic start: The design problem requires combining multiple task-specific signals rather than using a single score alone.
- Logic end: The manuscript proposes `Framework_v2_final`, a multi-objective collaborative screening framework for claim-bounded prioritization.
- Citation needs: Materials ML design and active-learning/small-data design logic; no unresolved citations.
- Figure/table link: End the paragraph by directing the reader to Fig. 1 as the framework anchor.
- Forbidden claims: Do not present routine model tuning as the main novelty; do not imply SHAP/descriptors prove mechanisms.

## P6 Validation-Priority CAND Compositions And 316L Validation Route

- Function: Close the Introduction by defining what the framework outputs and how the rest of the paper is organized.
- Logic start: The framework outputs validation-priority CAND compositions, not final optimum alloys.
- Logic end: These candidates are routed to planned 316L laser cladding and subsequent composition, phase, mechanical, and TEM-based L1_2 verification targets.
- Citation needs: Laser cladding validation references; precipitation-strengthened HEA/L1_2 motivation references if verified.
- Figure/table link: Introduce Fig. 1; do not introduce Fig. 7/Table 2 as results.
- Forbidden claims: Do not list full CAND result claims; do not say L1_2 is proven; do not say actual coating composition is known before EDS/EPMA.
