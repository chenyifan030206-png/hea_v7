# 4.1 Figure-led review and evidence gate (2026-10-28)

## Status: PROVISIONAL (4b/4c quantitative claims GO; 4a figure-source correction required)

**Source reviewed**: active `manuscript/latex/sections/04_results_discussion.tex`, and the **actual compiled Figure 4 shown on physical page 10** of the PR #1 20-page PDF via `manuscript/workflow_audits/s34_final_integration_20261028/pdf_remote/page-10.png`. The LaTeX figure wrapper `manuscript/latex/figures/fig4/fig4_data_task_role.tex` uses `fig4.png` (13.6 MB; GitHub file API too large to download in this audit). The compiled page directly confirms panel layout and legibility. Read the figure v4 generator and original source tables; this is not interpretation from caption alone.

## Source-derived corrections to original S4.1
1. **Figure 4a visual grouping**: The rendered legend shows FIVE plotted groups because HV regression and HV-high are combined, although six computational tasks exist. Its nine coordinates include Fe,Co,Ni,Cr,Al,Ti,Al+Ti,`log(1+Al/Ti)`,`log(1+Ni/(Al+Ti))`; normalized y-values are not raw at.%. Plot source uses first/99th percentile clipping and log1p ratios. Original sentence “六条task line” is misleading for the visual.
2. **Task coverage** from `s4_1_dataset_coverage_fig4_20260605/Fig4_source_task_counts.csv`: n rows=530/530/1067/538/617/4957, unique compositions=377/377/395/238/253/2563 respectively. Do not sum these to claim independent task-overlap coverage.
3. **Threshold class imbalance** from `Fig4_source_binary_label_balance.csv`: HV159/530=30%, YS322/1067=30.18%, UTS162/538=30.11%, EL309/617=50.08%. Old prose “阈值附近有较充分密度” was unsupported without direct neighborhood-window counts; revised prose focuses on verifiable global positive/negative counts.
4. **Distribution quantiles** from `Fig4_source_property_distributions.csv`: HV median479.15, Q1=319.5, Q3=624.75; YS median822, Q1=408,Q3=1260; UTS median1004,Q1=673.9375,Q3=1453; EL median27.5,Q1=10.7,Q3=50.0. Keep corresponding units, no invented CI.
5. **Phase multilabel imbalance** from `Fig4_source_phase_label_prevalence.csv`: 4957 rows; SS4090(82.51%), BCC2465(49.73%), FCC2106(42.49%), IM1616(32.60%), B2 448(9.04%), Laves207(4.18%), L12 176(3.55%), Sigma64(1.29%), unknown251(5.06%). Within-record cooccurrence appears as chord links; no claimed exact pair frequency or phase fraction.
6. **Citation audit**: Old Section 4.1 has five-, five-, six- and four-reference clusters, many only cite general materials/ML background, not the actual plotted results. These clusters were removed in the standalone rewrite; original self-generated data should be anchored to Fig 4 and source data. No bibliography edits made.

## Blocker: Figure 4a plotting code likely misattributes task membership
In `manuscript/workflow_audits/s4_1_fig4_dataset_coverage_final_v4/plot_fig4_coverage_v4.py`:
- `unique_comp = comp_df.drop_duplicates("comp_key")` occurs **before** construction of per-task groups. Hence shared compositions retain only their first encountered task in the `task` field.
- `draw_parallel_v4` usually groups by `data_norm["task"]==task`; it only falls back to the true `task_membership` when a task is completely absent, **not for all shared compositions**. This can bias plotted task-specific medians, quartiles and background traces.
- `dropna(subset=PC_VARS)` discards any record lacking one of all nine axes, including undefined Al/Ti when Ti=0 and Ni/(Al+Ti) when Al+Ti=0. Consequently the plotted data are not the full set of records in each task.
- 1st–99th percentile clipping further means the graphic is a truncated normalized *visual summary* rather than raw full-range coverage.

This does **not** invalidate independent sources behind panel (b) and (c), nor frozen model/score/selection data. **Do not claim that Figure 4a's median/IQR curves quantify complete task membership until redrawn or independently verified.** A proposed correction is in `FIG4A_PLOTTING_REPAIR_SPEC.md`.

## Editorial status and protection
The new `SECTION_4_1_REVIEW_DRAFT.tex` contains a complete reviewed draft in author-like Chinese and references the existing unchanged figure. The section's introductory/background overcitation was removed, and the trajectory description was corrected. No scientific article prose is copied from benchmark literature. The exact final 4.1 should remain PROVISIONAL until the Fig.4a plot correction is completed and new figure caption/graphics are checked.

**Active Sections 3/4, all figures, original task releases, frozen models, rankings, and reference library are unchanged.** Standalone draft and audit only; no PDF compilation and no final acceptance claimed.

## Author feedback and scientific narrative rewrite (2026-10-28, second review)
The author rejected the earlier Section 4.1 as sequential numeric inventory and panel-reading instructions. The complete standalone `SECTION_4_1_REVIEW_DRAFT.tex` has been replaced with a 4-paragraph argument: **shared descriptors despite task-level label incompleteness → upper-tail strength/hardness selection versus median-level EL safety → multilabel phase-risk information under severe rare-label imbalance → complementarity requiring model-level OOF checks**. Numbers are retained only where they establish the contrast (HV530/377 vs phase4957/2563, strength ≈30% positive vs EL ≈50%, SS82.5% vs rare competitive phases including Sigma64). Original read-the-panel instructions and quartile inventory have been removed. Benefit described is architectural capacity for separate evidence streams, **not** an empirically measured improvement in model accuracy or proof of a causal strength–ductility trade-off.

The **Figure 4a plotting-data membership blocker remains unresolved**; this review text only makes qualitative observations visible in the archived panel, and it must not be promoted to final until the source group assignment is verified/corrected. No active manuscript or original figure was edited.

## Author-directed revision — original figure-led scientific narrative (2026-10-28)
The author explicitly rejected two previous rewrites as overly mechanical, asking to retain the ORIGINAL section’s five-part progression: scientific motivation/data heterogeneity → observed composition coverage → visually apparent wide performance distributions and upper tails, then selected data → multilabel phase prevalence and co-occurrence → synthesis into task roles.

The standalone SECTION_4_1_REVIEW_DRAFT.tex was revised accordingly with original opening style, qualitative figure-first observation, and only necessary quantitative anchors: HV n=530 and 94.7–1183.0 HV, high-HV 159/530, YS/UTS positive ratios around 30%, EL threshold 27.5% with nearly balanced classes; phase n=4957, SS 4090, B2 448, Laves 207, L12 176, Sigma 64. Exhaustive quartiles, chart-encoding description and generic model-superiority claims were removed.

Fig4a task grouping/global deduplication remains an OPEN blocker for final promotion; revised wording relies only on qualitative coverage visible in the existing plot. Active Section4 and figures/frozen data unchanged. No compilation claimed.
