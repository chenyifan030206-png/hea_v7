# Pending Issues for User Review

**Date:** 2026-06-08

## Issues requiring user decision

1. **Phase-risk macro PR-AUC discrepancy**  
   Sealed value (0.8585) vs OOF per-seed mean (0.714). Which should appear in manuscript tables/SI?  
   *Recommendation:* Use OOF value for diagnostic reporting; note the sealed value as pre-refreeze legacy.

2. **T1–T5 robust percentile normalization exact bounds**  
   S3.4 text mentions robust percentile normalization without specifying exact bounds. What bounds were used? (e.g., P5–P95, P1–P99?)  
   *Status:* Not documented in current manuscript text.

3. **Experimental validation data**  
   S3.5 (Laser-cladding methods) and S4.5–S4.7 (Experimental results) are placeholders. When will experimental data be available? What data types are expected (EDS, XRD, TEM, hardness, tensile)?

4. **Figure numbering migration**  
   Old Fig.4 is now Fig.5. Has the user verified this is acceptable for the current manuscript draft? Any cross-references in other sections (Introduction, Methods) that reference old Fig.4?

5. **Candidate-space implementation trace**  
   The exact script that generated the 75,885-candidate virtual library and applied ratio constraints has not been fully traced. Is the implementation file known?

6. **Supplementary Spearman figure reference**  
   Currently uses manual `Supplementary Fig.~S1` reference. Is this acceptable, or should it use `\ref{figS:taskwise_spearman_maps}` with a merged main+SI build?

## Issues NOT requiring user decision (already resolved)

- All frozen metrics verified and consistent
- Citation order verified (S4.1 [28]–[47] before S4.2 [48]–[55])
- Fig.4/Fig.5 mapping consistent
- Tuning is sensitivity check, not HPO
- EL-good is screening signal, not experimental ductility
- VC is role-defined, not global optimum
