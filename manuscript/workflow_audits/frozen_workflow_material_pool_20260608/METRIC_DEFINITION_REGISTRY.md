# Metric Definition Registry

## R² (Coefficient of Determination)
- **Use:** HV regression primary metric
- **Definition:** 1 − SS_res / SS_tot
- **Appears in:** S4.2 feature optimization, tuning sensitivity, OOF diagnostics, Fig.5a
- **Values:** FS0=0.7872, optimized=0.7955, OOF=0.811, tuning baseline=0.7951, tuned=0.7993

## RMSE (Root Mean Squared Error)
- **Use:** HV regression error diagnostic
- **Definition:** sqrt(mean((y_pred − y_true)²))
- **Appears in:** S4.2 OOF diagnostics
- **Value:** OOF=92.4 HV

## MAE (Mean Absolute Error)
- **Use:** HV regression error diagnostic
- **Definition:** mean(|y_pred − y_true|)
- **Appears in:** S4.2 OOF diagnostics
- **Value:** OOF=59.5 HV

## Spearman ρ (Rank Correlation)
- **Use:** HV regression ranking quality, descriptor correlation
- **Definition:** Pearson correlation on ranks
- **Appears in:** S4.2 OOF diagnostics, S3.2 Spearman pruning, SI Spearman maps
- **HV OOF value:** ρ=0.907

## PR-AUC (Precision–Recall Area Under Curve)
- **Use:** Binary classification primary metric (HV-high, YS-high, UTS-high, EL-good)
- **Definition:** Average precision score; area under precision–recall curve
- **Appears in:** S4.2 feature optimization, tuning, OOF diagnostics, Fig.5
- **HV-high OOF:** 0.943; **YS-high OOF:** 0.866; **UTS-high OOF:** 0.860; **EL-good OOF:** 0.852

## ROC-AUC (Receiver Operating Characteristic Area Under Curve)
- **Use:** Binary classification discrimination diagnostic
- **Appears in:** S4.2 OOF diagnostics
- **Values:** HV-high=0.967, YS-high=0.935, UTS-high=0.923, EL-good=0.865

## F1 Score
- **Use:** Binary classification threshold-level performance (at threshold=0.5)
- **Definition:** Harmonic mean of precision and recall
- **Values:** HV-high=0.858, YS-high=0.792, UTS-high=0.805, EL-good=0.788

## Macro PR-AUC
- **Use:** phase-risk primary metric (benchmark selection)
- **Definition:** Unweighted mean of per-label PR-AUC across L phase labels
- **IMPORTANT:** Sealed (0.8585) ≠ OOF per-seed (≈0.71). Use OOF value for diagnostics.
- **Appears in:** S4.2 feature optimization, tuning, Fig.5a

## Micro PR-AUC
- **Use:** phase-risk overall multilabel discrimination
- **Definition:** PR-AUC computed on globally concatenated y_true and y_score vectors
- **Value:** 0.932 (OOF)
- **Appears in:** S4.1/S4.2 OOF diagnostics

## Micro ROC-AUC
- **Use:** phase-risk overall multilabel ranking
- **Value:** 0.975 (OOF)
- **Appears in:** S4.1/S4.2 OOF diagnostics

## Label-wise PR-AUC
- **Use:** phase-risk per-phase-label discrimination diagnostic
- **Values:** SS=0.977, FCC=0.969, BCC=0.963, IM=0.818, L12=0.720, B2=0.666, Laves=0.578, Unknown=0.406, Sigma=0.269

## Brier Score
- **Use:** Binary classification probability calibration
- **Values:** HV-high=0.063, YS-high=0.092, UTS-high=0.102, EL-good=0.156
