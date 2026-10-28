# Figure 4a source-level repair specification (review only, not authorization to regenerate frozen science)

Source script: `manuscript/workflow_audits/s4_1_fig4_dataset_coverage_final_v4/plot_fig4_coverage_v4.py`; current publication figure: `manuscript/latex/figures/fig4/fig4.png`, referenced by `fig4_data_task_role.tex`.

## Problem
Current code combines all `data/releases/*.csv` into `comp_df`, derives `comp_key`, then runs:
`unique_comp = comp_df.drop_duplicates("comp_key")`
and computes/plots `unique_5role` by first-seen unique `task`. In `draw_parallel_v4`, `sub=data_norm[data_norm["task"]==task]` is used whenever the task occurs even once. Records belonging to that task but first allocated to another task are omitted. The subtler fallback with `task_membership` does NOT fix this. If ratios are undefined, `dropna(subset=PC_VARS)` excludes complete records rather than showing partial-axis missingness. Hence task medians/IQR and visual sample sizes cannot be treated as all task records.

## Suggested read-only verification
- Per-task unique groups: `comp_df.drop_duplicates(["task","comp_key"])`, then draw task-specific curves, or use membership for every task and correctly distribute shared composition into **each** task membership.
- HV regression and HV-high from shared input records may be grouped only once in figure, not double-counted in coverage. Check result against task counts unique compositions 377/395/238/253/2563.
- Return `n_task_rows`, `n_unique_comp`, `n_full_axis_plotted`, `n_missing_Ti_or_ratio` and exclusion fractions; if many Ti=0 rows, consider per-axis marginal boxplots or plot 0-compatible derived ratios with explicitly defined missingness rather than hiding them. Do not invent finite ratios for Ti=0.
- If keeping the parallel plot, keep 1st/99th percentile scaling and log1p descriptors clear in the caption and mark figure as a visualization subset.
- Compare corrected panel against original in a source audit; verify script path vs actual LaTeX wrapper and central composite image. Only change Fig4 asset if author authorizes a figure repair, and never overwrite original raw/frozen tables.

## Figure caption audit
Old caption says "task records" without disclosing merging of HV tasks, and implies task-wise shaded coverage across raw records. Proposed wording after corrected figure:
"(a) Task-specific coverage of Fe–Co–Ni–Cr–Al–Ti composition descriptors. HV regression and HV-high are combined because they share the same hardness release; independent task-composition memberships are retained for the other groups. Values are axis-wise normalized for visualization; the two composition ratios are shown as log(1+x). Thin curves indicate sampled complete-case records, bold curves task-wise medians, and shaded regions the interquartile range."
English should be refined according to final physical plot design; do not update caption now.
