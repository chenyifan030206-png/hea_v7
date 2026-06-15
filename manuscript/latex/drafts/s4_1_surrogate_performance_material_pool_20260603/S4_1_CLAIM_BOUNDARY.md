# S4.1 Claim Boundary

## Allowed
- Frozen task-wise surrogate models provide screening-ready computational evidence.
- HV regression captures hardness-response variation (R²=0.818).
- PR-AUC supports threshold-label discrimination for high hardness/strength/ductility tasks.
- phase-risk macro PR-AUC (0.858) supports use as phase-compatibility evidence.
- Model outputs are computational screening signals used for downstream evidence-line construction.
- Selection scores balance primary metric, seed stability, and feature parsimony.

## Forbidden
- Models predict actual laser-cladded coating properties.
- EL-good predicts coating elongation.
- phase-risk predicts phase fraction or actual phase constitution.
- Frozen models prove experimental performance.
- HPO/challenger models replace mainline.
- Selected models are globally best.
- Benchmark proves universal HEA performance prediction.
- Model performance claims not supported by sealed metrics in `02_final_model_composition.csv`.
