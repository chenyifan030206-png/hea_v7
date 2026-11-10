# Fig. 9 microhardness panel: approved English caption

**Proposed panel caption (English, for later author-approved LaTeX integration)**

Vickers microhardness of alloys A–D measured in the central deposited region under a 0.2 kgf load (HV0.2). Bars show the mean of ten spatially distributed indentations for each alloy (n = 10). The **upper error bars indicate one sample standard deviation (SD) above the mean**; the lower SD segments are omitted from the visual display. Values above the bars give mean ± SD. The ten indentations are technical/spatial measurements within each alloy, not ten independently fabricated alloy samples.

**Notes for scientific traceability**
- Sample SD: `numpy.std(ddof=1)`. The displayed lengths are **not SEM** (`SD/sqrt(10)`).
- A and B use earlier author-confirmed fixed-ten summaries: 376.77 ± 8.981 and 472.60 ± 3.186778 HV0.2.
- C is recomputed from consecutive center points **5–14 of 18** in the provided top-to-bottom 400 μm scan; the selected range is fixed by position, not by hardness ranking.
- D uses all ten provided points from the 600 μm longitudinal scan.
- Legacy mean-only values C=399.92 and D=288.44 are superseded **for this figure only** by the newly supplied raw scans. These source-version differences need author-controlled reconciliation before whole-paper synchronization.
- The accepted 600 dpi image remains unchanged: `Microhardness_ABCD_V3_middle10_upperSD.png`; local SHA-256 **b67e9721b370277f74ea93e9806ee3a680d705c7a6445c347d6f3f911763cc95**. Running the included Python code reproduces the same figure design from the frozen values. The original experimental records are not modified.
- No updates to the formal manuscript, existing datasets, or other plots in this review branch.
