"""
SHAP Code Pool v1 — General, reusable SHAP analysis and plotting for frozen ML models.

Key principles:
- Frozen model READ-ONLY: no fit, no refit, no HPO.
- Intrinsic-only SHAP view by default (context/test-condition features excluded from display).
- SHAP = model sensitivity, not causal mechanism proof.
- All figures annotated with manuscript-safe captions.
- No threshold fabrication. No fake data.
"""
__version__ = "1.0.0"
