# SI Figure Insertion Summary

## What was done

1. Copied `spearman@2x@2x.png` -> `si_spearman/figS_taskwise_spearman_maps.png`
2. Created `figS_taskwise_spearman_maps.tex` wrapper with caption
3. Created `supplementary_information.tex` as standalone SI compilation
4. Inserted Spearman diagnostic paragraph at end of S3.2 (`03_materials_methods.tex` line 51)
5. Build verified: main 13 pages, SI 2 pages, both clean

## Reference format

Uses manual `Supplementary Fig.~S1` (not `\ref{figS:taskwise_spearman_maps}`) to avoid cross-document undefined references in the main build.

## Caption

The SI figure caption covers all 6 panels: (a1) HV regression, (a2) HV-high, (b1) UTS-high, (b2) YS-high, (c) EL-good, (d) phase-risk.
