# Phase global and label-wise attribution

The formal plotting source `scripts/generate_shap_formal_final.py`, lines171–186, averages the signed positive-class TreeSHAP arrays across the multilabel estimators **before** taking mean absolute contributions for the display. This is not the mean of per-label absolute importances: cancellation is possible. It is not B2 probability, phase fraction, measured phase content, or the transformed T4 compatibility score.

The existing nine-label top10 CSV is preserved in source; this audit registers its90 rows in PHASE_LABELWISE_EXISTING_TOP10.csv. Feature rank and unsigned magnitude can be checked per label, but that CSV alone does not establish the sign, an A–D local attribution, or a phase identity in any micrograph. Positive risk-model attribution cannot be called positive compatibility without checking the frozen target transformation.

Formal image inspection finds an independent mapping discrepancy: the actual image labels (c) UTS-high and (d) YS-high; the wrapper caption says (c) YS-high and (d) UTS-high. The audit reports the conflict; no image, caption or manuscript was edited. The image's intrinsic ranking intentionally excludes context descriptors. A caption or old prose describing these bars as full-model processing/testing importance would be inaccurate.

No model was loaded; no SHAP was recomputed. Full signed arrays for five tasks and composition-specific A–D local SHAP were not located in the searched source sets. Existing HV-regression arrays were only summarized read-only and remain a separate lineage until numerical identity is demonstrated.
